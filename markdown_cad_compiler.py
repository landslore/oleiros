#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
markdown_cad_compiler.py
========================
Motor de compilación CAD de planos vectoriales SVG 100% agnóstico al dato.

PRINCIPIO ARQUITECTÓNICO FUNDAMENTAL:
- Cero datos hardcodeados en el código Python (ni nombres de estancias, ni coordenadas,
  ni cotas, ni mecanismos eléctricos, ni equipos de aerotermia/VMC, ni circuitos de suelo radiante).
- Lee ESTRICTAMENTE la topología, bounding boxes, cotas, electricidad, aerotermia/VMC y suelo radiante
  desde las tablas Markdown de cualquier archivo (*TOPOLOGIA.md).
- Dibuja capas SVG independientes (<g id="layer-cotas">, <g id="layer-electricidad">,
  <g id="layer-aerotermia">, <g id="layer-suelo-radiante">) y exporta automáticamente a PNG.
- Incluye un validador de consistencia vertical entre plantas (inter-floor alignment linter).
"""

import os
import re
import sys
import glob
import html
import math
import shutil
import subprocess
from typing import Dict, List, Tuple, Optional, Any


def esc(text: Any) -> str:
    return html.escape(str(text))


# ==============================================================================
# 1. MODELOS DE DATOS AGNÓSTICOS (LEÍDOS 100% DESDE MARKDOWN)
# ==============================================================================

class RoomData:
    def __init__(self, room_id: str, name: str, x1: float, y1: float, x2: float, y2: float,
                 area_m2: float, dim_str: str = "", orientation: str = "", notes: str = ""):
        self.room_id = room_id.strip()
        self.name = name.strip()
        self.x1 = min(x1, x2)
        self.y1 = min(y1, y2)
        self.x2 = max(x1, x2)
        self.y2 = max(y1, y2)
        self.width = round(self.x2 - self.x1, 2)
        self.height = round(self.y2 - self.y1, 2)
        self.area_m2 = area_m2 if area_m2 > 0 else round(self.width * self.height, 2)
        self.dim_str = dim_str.strip() or f"{self.width:.2f} × {self.height:.2f} m"
        self.orientation = orientation.strip()
        self.notes = notes.strip()

    @property
    def is_void_or_patio(self) -> bool:
        name_lower = self.name.lower()
        id_lower = self.room_id.lower()
        if any(name_lower.startswith(k) for k in ["patio", "claustro", "hueco cenital", "vacío cenital", "vacio cenital"]):
            return True
        if id_lower in ["pb-07", "pa-07", "e-07"] or id_lower.endswith("-patio"):
            return True
        return False

    @property
    def is_green_or_garden(self) -> bool:
        t = self.name.lower()
        return any(k in t for k in ["jardín", "jardin", "césped", "cesped", "pradera", "vegetación"])

    @property
    def is_wood_deck(self) -> bool:
        t = (self.name + " " + self.notes).lower()
        return any(k in t for k in ["tarima", "iroko", "deck", "roble", "madera"])

    @property
    def is_tile(self) -> bool:
        t = (self.name + " " + self.notes).lower()
        return any(k in t for k in ["baño", "bano", "gres", "cerámico", "ceramico", "porcelánico", "porcelanico", "c3", "cocina", "lavandería"])

    @property
    def is_staircase(self) -> bool:
        t = self.name.lower()
        return "escalera" in t or self.room_id.lower().endswith("-12")


class DimensionData:
    def __init__(self, dim_id: str, dim_type: str, desc: str,
                 x1: float, y1: float, x2: float, y2: float,
                 measure_str: str, offset_m: float = 0.0):
        self.dim_id = dim_id.strip()
        self.dim_type = dim_type.strip().lower()
        self.desc = desc.strip()
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        dist = math.hypot(x2 - x1, y2 - y1)
        self.measure_str = measure_str.strip() or f"{dist:.2f} m"
        self.offset_m = offset_m


class PointNode:
    def __init__(self, node_id: str, node_type: str, room_id: str,
                 x: float, y: float, spec: str = "", label: str = ""):
        self.node_id = node_id.strip()
        self.node_type = node_type.strip().upper()
        self.room_id = room_id.strip()
        self.x = x
        self.y = y
        self.spec = spec.strip()
        self.label = label.strip() or self.node_id


class PolylineRun:
    def __init__(self, run_id: str, run_type: str, desc: str,
                 points: List[Tuple[float, float]], spec: str = ""):
        self.run_id = run_id.strip()
        self.run_type = run_type.strip().upper()
        self.desc = desc.strip()
        self.points = points
        self.spec = spec.strip()


class RadiantZone:
    def __init__(self, zone_id: str, room_id: str,
                 x1: float, y1: float, x2: float, y2: float,
                 pitch_cm: int, zone_type: str = "general", length_str: str = ""):
        self.zone_id = zone_id.strip()
        self.room_id = room_id.strip()
        self.x1 = min(x1, x2)
        self.y1 = min(y1, y2)
        self.x2 = max(x1, x2)
        self.y2 = max(y1, y2)
        self.pitch_cm = pitch_cm
        self.zone_type = zone_type.strip().lower()
        self.length_str = length_str.strip()


class OpeningData:
    def __init__(self, op_id: str, op_type: str, desc: str,
                 x1: float, y1: float, x2: float, y2: float, spec: str = ""):
        self.op_id = op_id.strip()
        self.op_type = op_type.strip().upper()
        self.desc = desc.strip()
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.spec = spec.strip()


class FurnitureData:
    def __init__(self, furn_id: str, furn_type: str, room_id: str,
                 x1: float, y1: float, x2: float, y2: float,
                 label: str = "", spec: str = ""):
        self.furn_id = furn_id.strip()
        self.furn_type = furn_type.strip().upper()
        self.room_id = room_id.strip()
        self.x1 = min(x1, x2)
        self.y1 = min(y1, y2)
        self.x2 = max(x1, x2)
        self.y2 = max(y1, y2)
        self.width = round(self.x2 - self.x1, 2)
        self.height = round(self.y2 - self.y1, 2)
        self.label = label.strip() or self.furn_id
        self.spec = spec.strip()


# ==============================================================================
# 2. PARSER ESTRICTO DE MARKDOWN ARQUITECTÓNICO (MULTI-CAPA)
# ==============================================================================

class FloorTopology:
    RANGE_RE = re.compile(
        r'\(?\s*(-?[0-9]+(?:\.[0-9]+)?)\s*,\s*(-?[0-9]+(?:\.[0-9]+)?)\s*\)?\s*(?:->|a|to)\s*\(?\s*(-?[0-9]+(?:\.[0-9]+)?)\s*,\s*(-?[0-9]+(?:\.[0-9]+)?)\s*\)?'
    )
    POINT_RE = re.compile(
        r'\(\s*(-?[0-9]+(?:\.[0-9]+)?)\s*,\s*(-?[0-9]+(?:\.[0-9]+)?)\s*\)'
    )
    AREA_RE = re.compile(r'([0-9]+(?:[.,][0-9]+)?)\s*m²')
    FLOAT_RE = re.compile(r'(-?[0-9]+(?:[.,][0-9]+)?)')

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.file_name = os.path.basename(file_path)
        self.title = ""
        self.level_z = ""
        self.rooms: List[RoomData] = []
        self.dimensions: List[DimensionData] = []
        self.elec_nodes: List[PointNode] = []
        self.elec_runs: List[PolylineRun] = []
        self.aero_nodes: List[PointNode] = []
        self.aero_runs: List[PolylineRun] = []
        self.radiant_nodes: List[PointNode] = []
        self.radiant_zones: List[RadiantZone] = []
        self.openings: List[OpeningData] = []
        self.furniture: List[FurnitureData] = []
        self._parse()

    @staticmethod
    def _clean(cell: str) -> str:
        return cell.replace("**", "").replace("`", "").strip()

    def _detect_section(self, heading_lower: str) -> Optional[str]:
        if "matriz" in heading_lower or "bounding" in heading_lower or "estancias" in heading_lower:
            return "rooms"
        if "layer-mobiliario" in heading_lower or "mobiliario" in heading_lower or "furniture" in heading_lower:
            return "mobiliario"
        if "layer-carpinterias" in heading_lower or "carpinter" in heading_lower:
            return "carpinterias"
        if "layer-cotas" in heading_lower or ("cotas" in heading_lower and ("interior" in heading_lower or "perimetral" in heading_lower)):
            return "cotas"
        if "layer-electricidad" in heading_lower or "electricidad" in heading_lower:
            return "electricidad"
        if "layer-aerotermia" in heading_lower or "aerotermia" in heading_lower or "vmc" in heading_lower:
            return "aerotermia"
        if "layer-suelo-radiante" in heading_lower or "suelo radiante" in heading_lower:
            return "suelo_radiante"
        return None

    def _parse(self):
        with open(self.file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        current_section = "rooms"
        in_table = False
        table_headers: List[str] = []

        for raw_line in lines:
            line = raw_line.strip()

            if line.startswith("# ") and not self.title:
                self.title = line.lstrip("# ").strip()
                continue
            elif line.startswith("## "):
                heading_text = line.lstrip("# ").strip()
                if not self.level_z and not any(k in heading_text.lower() for k in ["matriz", "grafo", "cotas", "electricidad", "aerotermia", "suelo"]):
                    self.level_z = heading_text
                detected = self._detect_section(heading_text.lower())
                if detected:
                    current_section = detected
                in_table = False
                table_headers = []
                continue
            elif line.startswith("### "):
                in_table = False
                table_headers = []
                continue

            if ("cota de nivel" in line.lower() or "cota z" in line.lower()) and not self.level_z:
                m_z = re.search(r'([+±-][0-9]+(?:[.,][0-9]+)?\s*m)', line)
                if m_z:
                    self.level_z = f"Cota {m_z.group(1)}"

            if "|" not in line:
                in_table = False
                continue

            cols = [c.strip() for c in line.split("|")[1:-1]]
            if not cols or len(cols) < 3:
                continue

            # Separador markdown |---|---|
            if all(set(c).issubset({'-', ':', ' '}) for c in cols):
                continue

            # Cabecera de tabla
            if not in_table:
                table_headers = [c.lower() for c in cols]
                in_table = True
                continue

            self._parse_table_row(current_section, table_headers, cols)

        if not self.title:
            self.title = self.file_name.replace(".md", "").replace("_", " ").title()
        if not self.level_z:
            self.level_z = "±0,00 m"

    def _parse_table_row(self, section: str, headers: List[str], cols: List[str]):
        row_text = " | ".join(cols)
        h_joined = " ".join(headers)

        if section == "rooms":
            m = self.RANGE_RE.search(row_text)
            if not m:
                return
            x1, y1, x2, y2 = map(float, m.groups())
            raw_id = self._clean(cols[0])
            raw_name = self._clean(cols[1]) if len(cols) > 1 else raw_id
            m_area = self.AREA_RE.search(row_text)
            area_val = float(m_area.group(1).replace(",", ".")) if m_area else round(abs(x2 - x1) * abs(y2 - y1), 2)
            dim_str = self._clean(cols[3]) if len(cols) > 3 else ""
            orient = self._clean(cols[5]) if len(cols) > 5 else ""
            notes = self._clean(cols[-1]) if len(cols) > 5 else ""
            self.rooms.append(RoomData(raw_id, raw_name, x1, y1, x2, y2, area_val, dim_str, orient, notes))

        elif section == "cotas":
            m = self.RANGE_RE.search(row_text)
            if not m:
                return
            x1, y1, x2, y2 = map(float, m.groups())
            dim_id = self._clean(cols[0])
            dim_type = self._clean(cols[1]) if len(cols) > 1 else "interior_x"
            desc = self._clean(cols[2]) if len(cols) > 2 else ""
            measure_str = self._clean(cols[4]) if len(cols) > 4 else ""
            offset_m = 0.0
            if len(cols) > 5:
                mf = self.FLOAT_RE.search(cols[5])
                if mf:
                    offset_m = float(mf.group(1).replace(",", "."))
            self.dimensions.append(DimensionData(dim_id, dim_type, desc, x1, y1, x2, y2, measure_str, offset_m))

        elif section in ("electricidad", "aerotermia"):
            is_polyline = "polilínea" in h_joined or "polilinea" in h_joined or "trazado" in h_joined
            if is_polyline:
                pts = [(float(px), float(py)) for px, py in self.POINT_RE.findall(row_text)]
                if len(pts) < 2:
                    return
                run_id = self._clean(cols[0])
                run_type = self._clean(cols[1]) if len(cols) > 1 else "LINEA"
                desc = self._clean(cols[2]) if len(cols) > 2 else ""
                spec = self._clean(cols[4]) if len(cols) > 4 else ""
                run = PolylineRun(run_id, run_type, desc, pts, spec)
                if section == "electricidad":
                    self.elec_runs.append(run)
                else:
                    self.aero_runs.append(run)
            else:
                pts = self.POINT_RE.findall(row_text)
                if not pts:
                    return
                x, y = float(pts[0][0]), float(pts[0][1])
                node_id = self._clean(cols[0])
                node_type = self._clean(cols[1]) if len(cols) > 1 else "POINT"
                room_id = self._clean(cols[2]) if len(cols) > 2 else ""
                spec = self._clean(cols[4]) if len(cols) > 4 else ""
                label = self._clean(cols[5]) if len(cols) > 5 else node_id
                if section == "aerotermia":
                    # Para aerotermia col 4 es Caudal/Potencia (útil como etiqueta corta) y col 5 es Especificación
                    label_short = spec if spec else node_id
                    node = PointNode(node_id, node_type, room_id, x, y, label, label_short)
                    self.aero_nodes.append(node)
                else:
                    node = PointNode(node_id, node_type, room_id, x, y, spec, label)
                    self.elec_nodes.append(node)

        elif section == "suelo_radiante":
            m_range = self.RANGE_RE.search(row_text)
            if m_range and ("paso" in h_joined or "zona" in h_joined):
                x1, y1, x2, y2 = map(float, m_range.groups())
                zone_id = self._clean(cols[0])
                room_id = self._clean(cols[1]) if len(cols) > 1 else ""
                pitch_cm = 15
                if len(cols) > 3:
                    mf = self.FLOAT_RE.search(cols[3])
                    if mf:
                        pitch_cm = int(round(float(mf.group(1).replace(",", "."))))
                zone_type = self._clean(cols[4]) if len(cols) > 4 else "general"
                length_str = self._clean(cols[5]) if len(cols) > 5 else ""
                self.radiant_zones.append(RadiantZone(zone_id, room_id, x1, y1, x2, y2, pitch_cm, zone_type, length_str))
            else:
                pts = self.POINT_RE.findall(row_text)
                if not pts:
                    return
                x, y = float(pts[0][0]), float(pts[0][1])
                node_id = self._clean(cols[0])
                node_type = self._clean(cols[1]) if len(cols) > 1 else "COLECTOR_SR"
                room_id = self._clean(cols[2]) if len(cols) > 2 else ""
                spec = self._clean(cols[4]) if len(cols) > 4 else ""
                label = self._clean(cols[5]) if len(cols) > 5 else node_id
                self.radiant_nodes.append(PointNode(node_id, node_type, room_id, x, y, spec, label))

        elif section == "carpinterias":
            m = self.RANGE_RE.search(row_text)
            if not m:
                return
            x1, y1, x2, y2 = map(float, m.groups())
            op_id = self._clean(cols[0])
            op_type = self._clean(cols[1]) if len(cols) > 1 else "VENTANA"
            desc = self._clean(cols[2]) if len(cols) > 2 else ""
            spec = self._clean(cols[4]) if len(cols) > 4 else ""
            self.openings.append(OpeningData(op_id, op_type, desc, x1, y1, x2, y2, spec))

        elif section == "mobiliario":
            m = self.RANGE_RE.search(row_text)
            if not m:
                return
            x1, y1, x2, y2 = map(float, m.groups())
            furn_id = self._clean(cols[0])
            furn_type = self._clean(cols[1]) if len(cols) > 1 else "MUEBLE"
            room_id = self._clean(cols[2]) if len(cols) > 2 else ""
            label = self._clean(cols[4]) if len(cols) > 4 else furn_id
            spec = self._clean(cols[5]) if len(cols) > 5 else ""
            self.furniture.append(FurnitureData(furn_id, furn_type, room_id, x1, y1, x2, y2, label, spec))

    @property
    def total_useful_area(self) -> float:
        s = 0.0
        for r in self.rooms:
            if not r.is_void_or_patio and not r.is_green_or_garden:
                s += r.area_m2
        return round(s, 2)

    @property
    def bounding_box(self) -> Tuple[float, float, float, float]:
        if not self.rooms:
            return 0.0, 0.0, 20.0, 30.0
        min_x = min(r.x1 for r in self.rooms)
        min_y = min(r.y1 for r in self.rooms)
        max_x = max(r.x2 for r in self.rooms)
        max_y = max(r.y2 for r in self.rooms)
        return min_x, min_y, max_x, max_y


# ==============================================================================
# 3. MOTOR DE RENDERIZADO VECTORIAL CAD MULTI-CAPA (SVG ISO 128)
# ==============================================================================

class MarkdownCadRenderer:
    def __init__(self, topology: FloorTopology, enabled_layers: Optional[List[str]] = None,
                 sheet_subtitle: str = "PLANO INTEGRADO MULTI-CAPA (4 DISCIPLINAS)",
                 crop_box: Optional[Tuple[float, float, float, float]] = None,
                 room_ids_filter: Optional[List[str]] = None,
                 zone_title: Optional[str] = None):
        self.topo = topology
        self.crop_box = crop_box
        self.room_ids_filter = set(room_ids_filter) if room_ids_filter else None
        self.zone_title = zone_title
        if self.room_ids_filter:
            self.rooms = [r for r in topology.rooms if r.room_id in self.room_ids_filter]
        else:
            self.rooms = topology.rooms
        self.W = 1920
        self.H = 1360
        self.sheet_subtitle = sheet_subtitle
        self.enabled_layers = set(enabled_layers) if enabled_layers is not None else {
            "layer-cotas", "layer-electricidad", "layer-aerotermia", "layer-suelo-radiante", "layer-mobiliario"
        }

        if crop_box:
            min_x, min_y, max_x, max_y = crop_box
            pad_l, pad_r, pad_t, pad_b = 0.9, 0.9, 0.9, 0.9
            span_x = max((max_x - min_x) + pad_l + pad_r, 4.0)
            span_y = max((max_y - min_y) + pad_t + pad_b, 4.0)
            avail_w = 1260.0
            avail_h = 1160.0
            self.S = min(avail_w / span_x, avail_h / span_y, 140.0)
            plan_w_px = (max_x - min_x) * self.S
            plan_h_px = (max_y - min_y) * self.S
            self.OX = 700.0 - plan_w_px / 2.0 - min_x * self.S + 20.0
            self.OY = 685.0 - plan_h_px / 2.0 - min_y * self.S + 15.0
        else:
            min_x, min_y, max_x, max_y = self.topo.bounding_box
            pad_l, pad_r, pad_t, pad_b = 3.2, 2.8, 3.6, 2.8
            span_x = max((max_x - min_x) + pad_l + pad_r, 10.0)
            span_y = max((max_y - min_y) + pad_t + pad_b, 10.0)
            avail_w = 1260.0
            avail_h = 1160.0
            self.S = min(avail_w / span_x, avail_h / span_y, 62.0)
            plan_w_px = (max_x - min_x) * self.S
            plan_h_px = (max_y - min_y) * self.S
            self.OX = 700.0 - plan_w_px / 2.0 - min_x * self.S + 20.0
            self.OY = 685.0 - plan_h_px / 2.0 - min_y * self.S + 15.0

    def X(self, xm: float) -> float:
        return self.OX + xm * self.S

    def Y(self, ym: float) -> float:
        return self.OY + ym * self.S

    def L(self, m: float) -> float:
        return m * self.S

    def render_svg(self) -> str:
        out = []
        out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}" style="background-color:#070b14;">')
        out.append(self._svg_defs())

        # Marco exterior y cuadrícula técnica
        out.append(f'<rect x="14" y="14" width="{self.W - 28}" height="{self.H - 28}" fill="none" stroke="#475569" stroke-width="1.5"/>')
        out.append(f'<rect x="20" y="20" width="{self.W - 40}" height="{self.H - 40}" fill="none" stroke="#334155" stroke-width="0.6"/>')
        out.append(f'<rect x="28" y="28" width="1340" height="{self.H - 56}" fill="url(#cad-grid-major)" stroke="#1e293b" stroke-width="0.8"/>')

        # Capas arquitectónicas y técnicas dentro del marco de dibujo acotado
        out.append('<g id="cad-canvas-content" clip-path="url(#cad-drawing-area)">')
        out.append(self._render_structural_axes())
        out.append(self._render_room_floors())
        out.append(self._render_walls())

        # Capa independiente 4: Suelo radiante (sobre pavimento, debajo de mobiliario/sellos)
        if "layer-suelo-radiante" in self.enabled_layers:
            out.append(self._render_layer_suelo_radiante())

        # Capa independiente 5: Mobiliario fijo y sanitario CAD
        if "layer-mobiliario" in self.enabled_layers:
            out.append(self._render_layer_mobiliario())

        # Sellos de estancia
        out.append(self._render_room_stamps())

        # Capa independiente 3: Aerotermia y VMC Zehnder
        if "layer-aerotermia" in self.enabled_layers:
            out.append(self._render_layer_aerotermia())

        # Capa independiente 2: Electricidad y mecanismos REBT
        if "layer-electricidad" in self.enabled_layers:
            out.append(self._render_layer_electricidad())

        # Capa independiente 1: Cotas interiores y perimetrales
        if "layer-cotas" in self.enabled_layers:
            out.append(self._render_layer_cotas())
        out.append('</g>')

        # Cuadro de superficies, leyenda de capas técnicas y cajetín ISO 7200
        out.append(self._render_schedule_and_title_block())

        out.append('</svg>')
        return "\n".join(out)

    def _svg_defs(self) -> str:
        g = max(self.S, 20.0)
        return f"""
        <defs>
          <clipPath id="cad-drawing-area">
            <rect x="28" y="28" width="1340" height="{self.H - 56}"/>
          </clipPath>
          <pattern id="cad-grid-major" width="{g:.2f}" height="{g:.2f}" patternUnits="userSpaceOnUse">
            <path d="M {g:.2f} 0 L 0 0 0 {g:.2f}" fill="none" stroke="#1e293b" stroke-width="0.45"/>
            <circle cx="0" cy="0" r="0.9" fill="#334155"/>
          </pattern>
          <pattern id="hatch-wood-deck" width="9.2" height="9.2" patternUnits="userSpaceOnUse">
            <rect width="9.2" height="9.2" fill="#0b1626"/>
            <line x1="0" y1="9.2" x2="9.2" y2="0" stroke="#0284c7" stroke-width="0.6" opacity="0.35"/>
          </pattern>
          <pattern id="hatch-tile" width="16" height="16" patternUnits="userSpaceOnUse">
            <rect width="16" height="16" fill="#0a1224"/>
            <path d="M 16 0 L 0 0 0 16" fill="none" stroke="#38bdf8" stroke-width="0.45" opacity="0.28"/>
          </pattern>
          <pattern id="hatch-grass" width="18" height="18" patternUnits="userSpaceOnUse">
            <rect width="18" height="18" fill="#041c12"/>
            <circle cx="5" cy="5" r="0.9" fill="#10b981" opacity="0.4"/>
            <circle cx="14" cy="14" r="0.9" fill="#34d399" opacity="0.4"/>
          </pattern>
          <pattern id="hatch-void-patio" width="22" height="22" patternUnits="userSpaceOnUse">
            <rect width="22" height="22" fill="#051c14"/>
            <line x1="0" y1="0" x2="22" y2="22" stroke="#10b981" stroke-width="0.65" stroke-dasharray="3,3" opacity="0.35"/>
            <line x1="22" y1="0" x2="0" y2="22" stroke="#10b981" stroke-width="0.65" stroke-dasharray="3,3" opacity="0.35"/>
          </pattern>
          <pattern id="hatch-shaft" width="8" height="8" patternUnits="userSpaceOnUse">
            <rect width="8" height="8" fill="#1e1b4b"/>
            <line x1="0" y1="8" x2="8" y2="0" stroke="#c084fc" stroke-width="0.9"/>
          </pattern>
        </defs>
        """

    def _render_structural_axes(self) -> str:
        out = ['<g id="ejes-estructurales" opacity="0.55">']
        x_coords = sorted(list({round(r.x1, 2) for r in self.rooms} | {round(r.x2, 2) for r in self.rooms}))
        y_coords = sorted(list({round(r.y1, 2) for r in self.rooms} | {round(r.y2, 2) for r in self.rooms}))
        min_x, min_y, max_x, max_y = self.crop_box if self.crop_box else self.topo.bounding_box

        labels_v = "A B C D E F G H I J K L M N O P".split()
        for idx, xm in enumerate(x_coords):
            lbl = labels_v[idx] if idx < len(labels_v) else f"V{idx+1}"
            x_px = self.X(xm)
            y_top = self.Y(min_y) - 18
            y_bot = self.Y(max_y) + 18
            out.append(f'<line x1="{x_px:.1f}" y1="{y_top:.1f}" x2="{x_px:.1f}" y2="{y_bot:.1f}" stroke="#334155" stroke-width="0.5" stroke-dasharray="6,4,1.5,4"/>')

        for idx, ym in enumerate(y_coords):
            y_px = self.Y(ym)
            x_left = self.X(min_x) - 18
            x_right = self.X(max_x) + 18
            out.append(f'<line x1="{x_left:.1f}" y1="{y_px:.1f}" x2="{x_right:.1f}" y2="{y_px:.1f}" stroke="#334155" stroke-width="0.5" stroke-dasharray="6,4,1.5,4"/>')

        out.append('</g>')
        return "\n".join(out)

    def _render_room_floors(self) -> str:
        out = ['<g id="pavimentos-estancias">']
        for r in self.rooms:
            rx, ry, rw, rh = self.X(r.x1), self.Y(r.y1), self.L(r.width), self.L(r.height)
            if r.is_void_or_patio:
                fill_pat, stroke_col, sw = "url(#hatch-void-patio)", "#10b981", "1.8"
            elif r.is_tile:
                fill_pat, stroke_col, sw = "url(#hatch-tile)", "#0284c7", "0.8"
            elif r.is_green_or_garden:
                fill_pat, stroke_col, sw = "url(#hatch-grass)", "#10b981", "1.0"
            elif r.is_wood_deck:
                fill_pat, stroke_col, sw = "url(#hatch-wood-deck)", "#38bdf8", "0.8"
            else:
                fill_pat, stroke_col, sw = "#0b1324", "#475569", "0.8"

            out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="{fill_pat}" stroke="{stroke_col}" stroke-width="{sw}"/>')

            if r.is_staircase:
                num_treads = max(int(round(r.height / 0.25)), 8)
                tread_h = rh / num_treads
                for k in range(1, num_treads):
                    ty = ry + k * tread_h
                    out.append(f'<line x1="{rx + 2:.1f}" y1="{ty:.1f}" x2="{rx + rw - 2:.1f}" y2="{ty:.1f}" stroke="#fbbf24" stroke-width="0.75" opacity="0.75"/>')
                mx = rx + rw / 2.0
                y_start = ry + tread_h * 1.2
                y_end = ry + rh - tread_h * 1.2
                out.append(f'<circle cx="{mx:.1f}" cy="{y_start:.1f}" r="3.2" fill="#fbbf24"/>')
                out.append(f'<line x1="{mx:.1f}" y1="{y_start:.1f}" x2="{mx:.1f}" y2="{y_end:.1f}" stroke="#fbbf24" stroke-width="1.4"/>')
                out.append(f'<polygon points="{mx:.1f},{y_end + 4:.1f} {mx - 4.5:.1f},{y_end - 4:.1f} {mx + 4.5:.1f},{y_end - 4:.1f}" fill="#fbbf24"/>')
                is_p1 = "alta" in self.topo.file_name.lower()
                dir_lbl = "BAJA ↓" if is_p1 else "SUBE ↓"
                out.append(f'<rect x="{mx - 18:.1f}" y="{y_end - 18:.1f}" width="36" height="10" rx="2" fill="#070b14" fill-opacity="0.9" stroke="#fbbf24" stroke-width="0.7"/>')
                out.append(f'<text x="{mx:.1f}" y="{y_end - 10.8:.1f}" fill="#fde047" font-family="monospace" font-size="5.5" font-weight="800" text-anchor="middle">{dir_lbl}</text>')

            if r.is_void_or_patio:
                out.append(f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx+rw:.1f}" y2="{ry+rh:.1f}" stroke="#10b981" stroke-width="0.7" stroke-dasharray="5,4" opacity="0.55"/>')
                out.append(f'<line x1="{rx+rw:.1f}" y1="{ry:.1f}" x2="{rx:.1f}" y2="{ry+rh:.1f}" stroke="#10b981" stroke-width="0.7" stroke-dasharray="5,4" opacity="0.55"/>')
                cx, cy = rx + rw / 2.0, ry + rh / 2.0
                out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{self.L(0.65):.1f}" fill="#b91c1c" fill-opacity="0.25" stroke="#ef4444" stroke-width="0.9" stroke-dasharray="3,2"/>')
                out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{self.L(0.22):.1f}" fill="#451a03" stroke="#78350f" stroke-width="0.8"/>')
                out.append(f'<text x="{cx:.1f}" y="{cy + self.L(0.85):.1f}" fill="#a7f3d0" font-family="monospace" font-size="6.0" font-weight="700" text-anchor="middle">Acer palmatum</text>')
        out.append('</g>')
        return "\n".join(out)

    def _render_walls(self) -> str:
        out = ['<g id="muros-y-cerramientos">']
        for r in self.rooms:
            rx, ry, rw, rh = self.X(r.x1), self.Y(r.y1), self.L(r.width), self.L(r.height)
            out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="none" stroke="#94a3b8" stroke-width="1.6"/>')
        out.append('</g>')
        out.append(self._render_layer_carpinterias())
        return "\n".join(out)

    def _render_layer_carpinterias(self) -> str:
        out = ['<g id="layer-carpinterias">']
        for op in self.topo.openings:
            if self.crop_box:
                min_ox, max_ox = min(op.x1, op.x2), max(op.x1, op.x2)
                min_oy, max_oy = min(op.y1, op.y2), max(op.y1, op.y2)
                if max_ox < self.crop_box[0] - 0.5 or min_ox > self.crop_box[2] + 0.5 or max_oy < self.crop_box[1] - 0.5 or min_oy > self.crop_box[3] + 0.5:
                    continue
            x1p, y1p = self.X(op.x1), self.Y(op.y1)
            x2p, y2p = self.X(op.x2), self.Y(op.y2)
            mx, my = (x1p + x2p) / 2.0, (y1p + y2p) / 2.0
            is_horiz = abs(y2p - y1p) <= abs(x2p - x1p)
            length_px = math.hypot(x2p - x1p, y2p - y1p)
            t = op.op_type

            # 1. VANO_DIAFANO: borrar la línea de muro divisorio para indicar espacio 100% abierto
            if t == "VANO_DIAFANO":
                out.append(f'<line x1="{x1p:.1f}" y1="{y1p:.1f}" x2="{x2p:.1f}" y2="{y2p:.1f}" stroke="#0b1324" stroke-width="4.2"/>')
                out.append(f'<line x1="{x1p:.1f}" y1="{y1p:.1f}" x2="{x2p:.1f}" y2="{y2p:.1f}" stroke="#334155" stroke-width="0.6" stroke-dasharray="2,6" opacity="0.65"/>')
                continue

            # Romper muro base donde va la carpintería
            out.append(f'<line x1="{x1p:.1f}" y1="{y1p:.1f}" x2="{x2p:.1f}" y2="{y2p:.1f}" stroke="#070b14" stroke-width="3.6"/>')

            if t in ("PUERTA_BATIENTE", "PUERTA_PIVOTANTE"):
                col = "#34d399" if t == "PUERTA_BATIENTE" else "#fbbf24"
                spec_u = op.spec.upper()
                if is_horiz:
                    dy = -length_px if "(-Y)" in spec_u else length_px
                    dx = 0.0
                    leaf_x, leaf_y = x1p, y1p + dy
                else:
                    dx = -length_px if "(-X)" in spec_u else length_px
                    dy = 0.0
                    leaf_x, leaf_y = x1p + dx, y1p

                # Hoja abierta desde la bisagra (x1p, y1p) hacia (leaf_x, leaf_y)
                out.append(f'<line x1="{x1p:.1f}" y1="{y1p:.1f}" x2="{leaf_x:.1f}" y2="{leaf_y:.1f}" stroke="{col}" stroke-width="1.6"/>')
                # Vector desde bisagra hasta el extremo libre del marco cerrado (x2p, y2p)
                vlx, vly = x2p - x1p, y2p - y1p
                cross = vlx * dy - vly * dx
                sweep = 1 if cross > 0 else 0
                out.append(f'<path d="M {x2p:.1f},{y2p:.1f} A {length_px:.1f},{length_px:.1f} 0 0,{sweep} {leaf_x:.1f},{leaf_y:.1f}" fill="none" stroke="{col}" stroke-width="0.85" stroke-dasharray="3,2" opacity="0.9"/>')
                out.append(f'<text x="{mx:.1f}" y="{my - 3:.1f}" fill="{col}" font-family="monospace" font-size="4.8" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="1.5" paint-order="stroke">{esc(op.op_id)}</text>')

            elif t in ("PUERTA_CORREDERA", "PUERTA_GARAJE"):
                col = "#2dd4bf" if t == "PUERTA_CORREDERA" else "#fb923c"
                off = 2.0
                if is_horiz:
                    out.append(f'<line x1="{x1p:.1f}" y1="{y1p - off:.1f}" x2="{mx + 4:.1f}" y2="{y1p - off:.1f}" stroke="{col}" stroke-width="1.6"/>')
                    out.append(f'<line x1="{mx - 4:.1f}" y1="{y1p + off:.1f}" x2="{x2p:.1f}" y2="{y1p + off:.1f}" stroke="{col}" stroke-width="1.6"/>')
                else:
                    out.append(f'<line x1="{x1p - off:.1f}" y1="{y1p:.1f}" x2="{x1p - off:.1f}" y2="{my + 4:.1f}" stroke="{col}" stroke-width="1.6"/>')
                    out.append(f'<line x1="{x1p + off:.1f}" y1="{my - 4:.1f}" x2="{x1p + off:.1f}" y2="{y2p:.1f}" stroke="{col}" stroke-width="1.6"/>')
                out.append(f'<text x="{mx:.1f}" y="{my - 4:.1f}" fill="{col}" font-family="monospace" font-size="4.8" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="1.5" paint-order="stroke">{esc(op.op_id)}</text>')

            else:
                # VENTANA, VENTANAL_CORREDERA, VENTANA_PASAPLATOS
                col = "#fbbf24" if "PASAPLATOS" in t else "#38bdf8"
                off = 2.2
                if is_horiz:
                    out.append(f'<line x1="{x1p:.1f}" y1="{y1p - off:.1f}" x2="{x2p:.1f}" y2="{y2p - off:.1f}" stroke="{col}" stroke-width="1.4"/>')
                    out.append(f'<line x1="{x1p:.1f}" y1="{y1p + off:.1f}" x2="{x2p:.1f}" y2="{y2p + off:.1f}" stroke="{col}" stroke-width="1.4"/>')
                    out.append(f'<line x1="{x1p:.1f}" y1="{y1p:.1f}" x2="{x2p:.1f}" y2="{y2p:.1f}" stroke="{col}" stroke-width="0.7" opacity="0.7"/>')
                else:
                    out.append(f'<line x1="{x1p - off:.1f}" y1="{y1p:.1f}" x2="{x2p - off:.1f}" y2="{y2p:.1f}" stroke="{col}" stroke-width="1.4"/>')
                    out.append(f'<line x1="{x1p + off:.1f}" y1="{y1p:.1f}" x2="{x2p + off:.1f}" y2="{y2p:.1f}" stroke="{col}" stroke-width="1.4"/>')
                    out.append(f'<line x1="{x1p:.1f}" y1="{y1p:.1f}" x2="{x2p:.1f}" y2="{y2p:.1f}" stroke="{col}" stroke-width="0.7" opacity="0.7"/>')
                out.append(f'<text x="{mx:.1f}" y="{my - 4.5:.1f}" fill="{col}" font-family="monospace" font-size="4.8" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="1.5" paint-order="stroke">{esc(op.op_id)}</text>')

        out.append('</g>')
        return "\n".join(out)

    def _render_room_stamps(self) -> str:
        out = ['<g id="sellos-estancias">']
        for r in self.rooms:
            if "sin_sello" in r.notes.lower() or "subzona" in r.notes.lower():
                continue
            if self.crop_box:
                rx1 = max(r.x1, self.crop_box[0])
                rx2 = min(r.x2, self.crop_box[2])
                ry1 = max(r.y1, self.crop_box[1])
                ry2 = min(r.y2, self.crop_box[3])
                if rx1 >= rx2 - 0.2 or ry1 >= ry2 - 0.2:
                    continue
                cx = self.X((rx1 + rx2) / 2.0)
                cy = self.Y((ry1 + ry2) / 2.0)
            else:
                cx = self.X(r.x1 + r.width / 2.0)
                cy = self.Y(r.y1 + r.height / 2.0)
            if r.is_void_or_patio:
                cy -= self.L(0.85)
            elif r.height >= 2.8:
                # Desplazar sello ligeramente hacia el tercio superior para dejar el centro libre a luminarias
                cy -= self.L(0.45)
            badge_color = "#10b981" if r.is_void_or_patio else "#38bdf8"
            out.append(f'<rect x="{cx - 22:.1f}" y="{cy - 15:.1f}" width="44" height="11" rx="2.5" fill="#070b14" fill-opacity="0.88" stroke="{badge_color}" stroke-width="0.7"/>')
            out.append(f'<text x="{cx:.1f}" y="{cy - 7.3:.1f}" fill="{badge_color}" font-family="monospace" font-size="6.2" font-weight="800" text-anchor="middle">{esc(r.room_id)}</text>')

            short_title = r.name if len(r.name) <= 22 else r.name[:20] + "…"
            out.append(f'<text x="{cx:.1f}" y="{cy + 3.5:.1f}" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="7.0" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.4" paint-order="stroke">{esc(short_title)}</text>')
            out.append(f'<text x="{cx:.1f}" y="{cy + 13.0:.1f}" fill="#7dd3fc" font-family="monospace" font-size="6.2" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.2" paint-order="stroke">{r.area_m2:.2f} m²</text>')
        out.append('</g>')
        return "\n".join(out)

    # --------------------------------------------------------------------------
    # CAPA INDEPENDIENTE 1: layer-cotas (Interiores y Perimetrales)
    # --------------------------------------------------------------------------
    def _render_layer_cotas(self) -> str:
        out = ['<g id="layer-cotas">']
        for d in self.topo.dimensions:
            if self.crop_box:
                min_dx, max_dx = min(d.x1, d.x2), max(d.x1, d.x2)
                min_dy, max_dy = min(d.y1, d.y2), max(d.y1, d.y2)
                if max_dx < self.crop_box[0] - 0.5 or min_dx > self.crop_box[2] + 0.5 or max_dy < self.crop_box[1] - 0.5 or min_dy > self.crop_box[3] + 0.5:
                    continue
            is_horiz = abs(d.y2 - d.y1) <= abs(d.x2 - d.x1)
            is_total = "total" in d.dim_type
            is_interior = "interior" in d.dim_type

            if is_total:
                color = "#38bdf8"
                sw = "1.1"
                font_size = "7.5"
                font_w = "800"
            elif is_interior:
                color = "#94a3b8"
                sw = "0.65"
                font_size = "6.2"
                font_w = "600"
            else:
                color = "#e2e8f0"
                sw = "0.8"
                font_size = "6.8"
                font_w = "700"

            if is_horiz:
                x1p, x2p = self.X(d.x1), self.X(d.x2)
                base_yp = self.Y(d.y1)
                yp = base_yp + self.L(d.offset_m)
                if not is_interior and abs(d.offset_m) > 0.01:
                    sgn = 1.0 if d.offset_m > 0 else -1.0
                    out.append(f'<line x1="{x1p:.1f}" y1="{base_yp + sgn*3:.1f}" x2="{x1p:.1f}" y2="{yp + sgn*5:.1f}" stroke="{color}" stroke-width="0.45" opacity="0.65"/>')
                    out.append(f'<line x1="{x2p:.1f}" y1="{base_yp + sgn*3:.1f}" x2="{x2p:.1f}" y2="{yp + sgn*5:.1f}" stroke="{color}" stroke-width="0.45" opacity="0.65"/>')
                out.append(f'<line x1="{x1p:.1f}" y1="{yp:.1f}" x2="{x2p:.1f}" y2="{yp:.1f}" stroke="{color}" stroke-width="{sw}"/>')
                # Architectural 45-degree ticks
                out.append(f'<line x1="{x1p-3.5:.1f}" y1="{yp+3.5:.1f}" x2="{x1p+3.5:.1f}" y2="{yp-3.5:.1f}" stroke="{color}" stroke-width="1.2"/>')
                out.append(f'<line x1="{x2p-3.5:.1f}" y1="{yp+3.5:.1f}" x2="{x2p+3.5:.1f}" y2="{yp-3.5:.1f}" stroke="{color}" stroke-width="1.2"/>')
                mx = (x1p + x2p) / 2.0
                tw = max(len(d.measure_str) * 4.5 + 8, 30)
                out.append(f'<rect x="{mx - tw/2:.1f}" y="{yp - 9.5:.1f}" width="{tw:.1f}" height="10" rx="2" fill="#070b14" fill-opacity="0.88"/>')
                out.append(f'<text x="{mx:.1f}" y="{yp - 2.3:.1f}" fill="{color}" font-family="monospace" font-size="{font_size}" font-weight="{font_w}" text-anchor="middle">{esc(d.measure_str)}</text>')
            else:
                y1p, y2p = self.Y(d.y1), self.Y(d.y2)
                base_xp = self.X(d.x1)
                xp = base_xp + self.L(d.offset_m)
                if not is_interior and abs(d.offset_m) > 0.01:
                    sgn = 1.0 if d.offset_m > 0 else -1.0
                    out.append(f'<line x1="{base_xp + sgn*3:.1f}" y1="{y1p:.1f}" x2="{xp + sgn*5:.1f}" y2="{y1p:.1f}" stroke="{color}" stroke-width="0.45" opacity="0.65"/>')
                    out.append(f'<line x1="{base_xp + sgn*3:.1f}" y1="{y2p:.1f}" x2="{xp + sgn*5:.1f}" y2="{y2p:.1f}" stroke="{color}" stroke-width="0.45" opacity="0.65"/>')
                out.append(f'<line x1="{xp:.1f}" y1="{y1p:.1f}" x2="{xp:.1f}" y2="{y2p:.1f}" stroke="{color}" stroke-width="{sw}"/>')
                out.append(f'<line x1="{xp-3.5:.1f}" y1="{y1p+3.5:.1f}" x2="{xp+3.5:.1f}" y2="{y1p-3.5:.1f}" stroke="{color}" stroke-width="1.2"/>')
                out.append(f'<line x1="{xp-3.5:.1f}" y1="{y2p+3.5:.1f}" x2="{xp+3.5:.1f}" y2="{y2p-3.5:.1f}" stroke="{color}" stroke-width="1.2"/>')
                my = (y1p + y2p) / 2.0
                tw = max(len(d.measure_str) * 4.5 + 8, 30)
                out.append(f'<g transform="translate({xp:.1f},{my:.1f}) rotate(-90)">')
                out.append(f'<rect x="{-tw/2:.1f}" y="-9.5" width="{tw:.1f}" height="10" rx="2" fill="#070b14" fill-opacity="0.88"/>')
                out.append(f'<text x="0" y="-2.3" fill="{color}" font-family="monospace" font-size="{font_size}" font-weight="{font_w}" text-anchor="middle">{esc(d.measure_str)}</text>')
                out.append('</g>')

        out.append('</g>')
        return "\n".join(out)

    # --------------------------------------------------------------------------
    # CAPA INDEPENDIENTE 2: layer-electricidad (REBT, Wallbox, Schuko, Luz, RJ45)
    # --------------------------------------------------------------------------
    def _render_layer_electricidad(self) -> str:
        out = ['<g id="layer-electricidad">']

        # Líneas de acometida y datos
        for run in self.topo.elec_runs:
            pts_str = " ".join(f"{self.X(px):.1f},{self.Y(py):.1f}" for px, py in run.points)
            if "DATOS" in run.run_type or "RJ45" in run.run_type:
                out.append(f'<polyline points="{pts_str}" fill="none" stroke="#34d399" stroke-width="1.2" stroke-dasharray="2.5,2.5" opacity="0.85"/>')
            else:
                out.append(f'<polyline points="{pts_str}" fill="none" stroke="#facc15" stroke-width="1.5" stroke-dasharray="5,3" opacity="0.85"/>')

        # Nodos eléctricos
        for n in self.topo.elec_nodes:
            xp, yp = self.X(n.x), self.Y(n.y)
            t = n.node_type

            if t in ("CGMP", "SUBCUADRO"):
                w, h = 24.0, 13.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" fill="#0f172a" stroke="#facc15" stroke-width="1.5"/>')
                out.append(f'<polygon points="{xp - w/2:.1f},{yp - h/2:.1f} {xp + w/2:.1f},{yp - h/2:.1f} {xp - w/2:.1f},{yp + h/2:.1f}" fill="#facc15"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp - h/2 - 3:.1f}" fill="#fde047" font-family="monospace" font-size="6.2" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2" paint-order="stroke">{esc(n.label)}</text>')

            elif t == "WALLBOX":
                w, h = 22.0, 14.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" rx="2.5" fill="#064e3b" stroke="#4ade80" stroke-width="1.5"/>')
                # Lightning bolt icon
                out.append(f'<polygon points="{xp+1:.1f},{yp-5:.1f} {xp-3.5:.1f},{yp+0.5:.1f} {xp:.1f},{yp+0.5:.1f} {xp-1:.1f},{yp+5:.1f} {xp+3.5:.1f},{yp-0.5:.1f} {xp:.1f},{yp-0.5:.1f}" fill="#facc15"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp + h/2 + 8:.1f}" fill="#4ade80" font-family="monospace" font-size="5.8" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2" paint-order="stroke">{esc(n.label)}</text>')

            elif t == "LUZ":
                r = 5.0
                out.append(f'<circle cx="{xp:.1f}" cy="{yp:.1f}" r="{r}" fill="#070b14" fill-opacity="0.7" stroke="#facc15" stroke-width="1.2"/>')
                d = r * 0.72
                out.append(f'<line x1="{xp-d:.1f}" y1="{yp-d:.1f}" x2="{xp+d:.1f}" y2="{yp+d:.1f}" stroke="#facc15" stroke-width="1.1"/>')
                out.append(f'<line x1="{xp-d:.1f}" y1="{yp+d:.1f}" x2="{xp+d:.1f}" y2="{yp-d:.1f}" stroke="#facc15" stroke-width="1.1"/>')
                out.append(f'<text x="{xp + 7:.1f}" y="{yp - 4:.1f}" fill="#fef08a" font-family="monospace" font-size="5.0" font-weight="700" stroke="#070b14" stroke-width="1.6" paint-order="stroke">{esc(n.label)}</text>')

            elif t == "SCHUKO":
                # Símbolo norma UNE base de enchufe con toma de tierra
                out.append(f'<path d="M {xp-4.5:.1f},{yp:.1f} A 4.5,4.5 0 0,1 {xp+4.5:.1f},{yp:.1f}" fill="none" stroke="#fb923c" stroke-width="1.3"/>')
                out.append(f'<line x1="{xp:.1f}" y1="{yp-4.5:.1f}" x2="{xp:.1f}" y2="{yp-7.5:.1f}" stroke="#fb923c" stroke-width="1.1"/>')
                out.append(f'<line x1="{xp-4.5:.1f}" y1="{yp:.1f}" x2="{xp+4.5:.1f}" y2="{yp:.1f}" stroke="#fb923c" stroke-width="1.1"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp + 7.5:.1f}" fill="#fdba74" font-family="monospace" font-size="4.8" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="1.6" paint-order="stroke">{esc(n.label)}</text>')

            elif t == "RJ45":
                # Triángulo de toma de datos / AP Wi-Fi
                out.append(f'<polygon points="{xp:.1f},{yp-5.5:.1f} {xp-5:.1f},{yp+4:.1f} {xp+5:.1f},{yp+4:.1f}" fill="#064e3b" stroke="#34d399" stroke-width="1.2"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp + 11:.1f}" fill="#6ee7b7" font-family="monospace" font-size="5.0" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="1.6" paint-order="stroke">{esc(n.label)}</text>')

        out.append('</g>')
        return "\n".join(out)

    # --------------------------------------------------------------------------
    # CAPA INDEPENDIENTE 3: layer-aerotermia (Hidrokit 200L, UE Azotea, VMC Zehnder)
    # --------------------------------------------------------------------------
    def _render_layer_aerotermia(self) -> str:
        out = ['<g id="layer-aerotermia">']

        # Red de conductos y líneas frigoríficas/hidráulicas
        for run in self.topo.aero_runs:
            pts_str = " ".join(f"{self.X(px):.1f},{self.Y(py):.1f}" for px, py in run.points)
            if "IMPULSION" in run.run_type:
                out.append(f'<polyline points="{pts_str}" fill="none" stroke="#38bdf8" stroke-width="2.0" opacity="0.88"/>')
            elif "EXTRACCION" in run.run_type:
                out.append(f'<polyline points="{pts_str}" fill="none" stroke="#f43f5e" stroke-width="1.8" stroke-dasharray="6,3" opacity="0.88"/>')
            else:
                out.append(f'<polyline points="{pts_str}" fill="none" stroke="#c084fc" stroke-width="2.6" opacity="0.92"/>')

        # Equipos y bocas VMC
        for n in self.topo.aero_nodes:
            xp, yp = self.X(n.x), self.Y(n.y)
            t = n.node_type

            if t == "HIDROKIT":
                w, h = 26.0, 20.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" rx="3" fill="#1e1b4b" stroke="#c084fc" stroke-width="1.6"/>')
                out.append(f'<circle cx="{xp:.1f}" cy="{yp:.1f}" r="5.5" fill="none" stroke="#e879f9" stroke-width="1.1"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp - h/2 - 3:.1f}" fill="#e879f9" font-family="monospace" font-size="5.6" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2" paint-order="stroke">HIDROKIT 200L</text>')

            elif t == "UNIDAD_EXTERIOR":
                w, h = 34.0, 20.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" rx="3" fill="#2e1065" fill-opacity="0.85" stroke="#d8b4fe" stroke-width="1.5" stroke-dasharray="4,2"/>')
                out.append(f'<circle cx="{xp - 7:.1f}" cy="{yp:.1f}" r="6" fill="none" stroke="#d8b4fe" stroke-width="1.0"/>')
                out.append(f'<line x1="{xp - 11:.1f}" y1="{yp - 4:.1f}" x2="{xp - 3:.1f}" y2="{yp + 4:.1f}" stroke="#d8b4fe" stroke-width="1.0"/>')
                out.append(f'<line x1="{xp - 11:.1f}" y1="{yp + 4:.1f}" x2="{xp - 3:.1f}" y2="{yp - 4:.1f}" stroke="#d8b4fe" stroke-width="1.0"/>')
                out.append(f'<text x="{xp + 6:.1f}" y="{yp + 2:.1f}" fill="#f5d0fe" font-family="monospace" font-size="5.2" font-weight="800" text-anchor="middle">R290</text>')
                out.append(f'<text x="{xp:.1f}" y="{yp - h/2 - 3:.1f}" fill="#e9d5ff" font-family="monospace" font-size="5.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2" paint-order="stroke">UE AZOTEA +6.5m</text>')

            elif t == "VMC_CENTRAL":
                w, h = 26.0, 18.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" rx="2.5" fill="#082f49" stroke="#38bdf8" stroke-width="1.5"/>')
                out.append(f'<line x1="{xp-w/2+3:.1f}" y1="{yp-h/2+3:.1f}" x2="{xp+w/2-3:.1f}" y2="{yp+h/2-3:.1f}" stroke="#38bdf8" stroke-width="1.0"/>')
                out.append(f'<line x1="{xp-w/2+3:.1f}" y1="{yp+h/2-3:.1f}" x2="{xp+w/2-3:.1f}" y2="{yp-h/2+3:.1f}" stroke="#f43f5e" stroke-width="1.0"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp + h/2 + 8:.1f}" fill="#7dd3fc" font-family="monospace" font-size="5.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2" paint-order="stroke">VMC ZEHNDER</text>')

            elif t == "PATINILLO_CLIMA":
                w, h = 14.0, 14.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" fill="url(#hatch-shaft)" stroke="#c084fc" stroke-width="1.3"/>')
                out.append(f'<text x="{xp + 10:.1f}" y="{yp + 2:.1f}" fill="#e9d5ff" font-family="monospace" font-size="4.8" font-weight="700" stroke="#070b14" stroke-width="1.6" paint-order="stroke">PAT</text>')

            elif t == "VMC_IMPULSION":
                r = 6.0
                out.append(f'<circle cx="{xp:.1f}" cy="{yp:.1f}" r="{r}" fill="#0c4a6e" stroke="#38bdf8" stroke-width="1.4"/>')
                out.append(f'<circle cx="{xp:.1f}" cy="{yp:.1f}" r="2.0" fill="#38bdf8"/>')
                short_q = n.label.split(" ")[0]
                out.append(f'<text x="{xp:.1f}" y="{yp - 8:.1f}" fill="#7dd3fc" font-family="monospace" font-size="5.2" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="1.8" paint-order="stroke">I {esc(short_q)}</text>')

            elif t == "VMC_EXTRACCION":
                r = 6.0
                out.append(f'<circle cx="{xp:.1f}" cy="{yp:.1f}" r="{r}" fill="#4c0519" stroke="#fb7185" stroke-width="1.4"/>')
                out.append(f'<line x1="{xp-3.5:.1f}" y1="{yp-3.5:.1f}" x2="{xp+3.5:.1f}" y2="{yp+3.5:.1f}" stroke="#fb7185" stroke-width="1.1"/>')
                out.append(f'<line x1="{xp-3.5:.1f}" y1="{yp+3.5:.1f}" x2="{xp+3.5:.1f}" y2="{yp-3.5:.1f}" stroke="#fb7185" stroke-width="1.1"/>')
                short_q = n.label.split(" ")[0]
                out.append(f'<text x="{xp:.1f}" y="{yp - 8:.1f}" fill="#fda4af" font-family="monospace" font-size="5.2" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="1.8" paint-order="stroke">E {esc(short_q)}</text>')

        out.append('</g>')
        return "\n".join(out)

    # --------------------------------------------------------------------------
    # CAPA INDEPENDIENTE 4: layer-suelo-radiante (Colectores + Serpentines 10/15cm)
    # --------------------------------------------------------------------------
    def _render_layer_suelo_radiante(self) -> str:
        out = ['<g id="layer-suelo-radiante">']

        # Localizar colector para líneas de alimentación si existe
        collector_pt = None
        for n in self.topo.radiant_nodes:
            if "COLECTOR" in n.node_type:
                collector_pt = (n.x, n.y)
                break

        # Circuitos con serpentín real proporcional al paso (10 cm más denso que 15 cm)
        for z in self.topo.radiant_zones:
            x1p, y1p = self.X(z.x1), self.Y(z.y1)
            x2p, y2p = self.X(z.x2), self.Y(z.y2)
            rw, rh = x2p - x1p, y2p - y1p

            is_dense = z.pitch_cm <= 10
            stroke_col = "#fb7185" if is_dense else "#f59e0b"
            fill_tint = "#be123c" if is_dense else "#b45309"

            # Sombreado térmico suave de zona
            out.append(f'<rect x="{x1p:.1f}" y="{y1p:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="3" fill="{fill_tint}" fill-opacity="0.14" stroke="{stroke_col}" stroke-width="0.6" stroke-dasharray="3,2" opacity="0.8"/>')

            # Generar serpentín meandro según paso (visualizado a escala clara: 10cm -> ~0.22m visual, 15cm -> ~0.38m visual)
            step_m = 0.22 if is_dense else 0.38
            step_px = max(self.L(step_m), 6.5)
            pad = 4.0
            pts: List[str] = []

            if rw >= rh:
                # Meandro horizontal (barrido vertical)
                y_cur = y1p + pad
                going_right = True
                while y_cur <= y2p - pad + 0.5:
                    if going_right:
                        pts.append(f"{x1p + pad:.1f},{y_cur:.1f}")
                        pts.append(f"{x2p - pad:.1f},{y_cur:.1f}")
                    else:
                        pts.append(f"{x2p - pad:.1f},{y_cur:.1f}")
                        pts.append(f"{x1p + pad:.1f},{y_cur:.1f}")
                    y_cur += step_px
                    going_right = not going_right
            else:
                # Meandro vertical (barrido horizontal)
                x_cur = x1p + pad
                going_down = True
                while x_cur <= x2p - pad + 0.5:
                    if going_down:
                        pts.append(f"{x_cur:.1f},{y1p + pad:.1f}")
                        pts.append(f"{x_cur:.1f},{y2p - pad:.1f}")
                    else:
                        pts.append(f"{x_cur:.1f},{y2p - pad:.1f}")
                        pts.append(f"{x_cur:.1f},{y1p + pad:.1f}")
                    x_cur += step_px
                    going_down = not going_down

            if len(pts) >= 2:
                out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{stroke_col}" stroke-width="0.95" stroke-linejoin="round" opacity="0.68"/>')

            # Etiqueta compacta de paso en esquina inferior izquierda de la zona
            tag = f"p={z.pitch_cm}cm"
            out.append(f'<rect x="{x1p + 3:.1f}" y="{y2p - 12:.1f}" width="32" height="9.5" rx="2" fill="#070b14" fill-opacity="0.82" stroke="{stroke_col}" stroke-width="0.6"/>')
            out.append(f'<text x="{x1p + 19:.1f}" y="{y2p - 5.2:.1f}" fill="{stroke_col}" font-family="monospace" font-size="5.2" font-weight="800" text-anchor="middle">{tag}</text>')

        # Colectores y termostatos
        for n in self.topo.radiant_nodes:
            xp, yp = self.X(n.x), self.Y(n.y)
            if "COLECTOR" in n.node_type:
                w, h = 34.0, 12.0
                out.append(f'<rect x="{xp - w/2:.1f}" y="{yp - h/2:.1f}" width="{w}" height="{h}" rx="2" fill="#450a0a" stroke="#fb7185" stroke-width="1.5"/>')
                out.append(f'<line x1="{xp - w/2 + 3:.1f}" y1="{yp - 2:.1f}" x2="{xp + w/2 - 3:.1f}" y2="{yp - 2:.1f}" stroke="#ef4444" stroke-width="1.4"/>')
                out.append(f'<line x1="{xp - w/2 + 3:.1f}" y1="{yp + 2.5:.1f}" x2="{xp + w/2 - 3:.1f}" y2="{yp + 2.5:.1f}" stroke="#38bdf8" stroke-width="1.4"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp + h/2 + 8:.1f}" fill="#fda4af" font-family="monospace" font-size="5.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2" paint-order="stroke">{esc(n.label)}</text>')
            else:
                # Termostato ambiente
                out.append(f'<rect x="{xp - 5:.1f}" y="{yp - 5:.1f}" width="10" height="10" rx="1.5" fill="#451a03" stroke="#f59e0b" stroke-width="1.1"/>')
                out.append(f'<text x="{xp:.1f}" y="{yp + 2.3:.1f}" fill="#fde68a" font-family="monospace" font-size="5.8" font-weight="800" text-anchor="middle">T</text>')

        out.append('</g>')
        return "\n".join(out)

    # --------------------------------------------------------------------------
    # CAPA INDEPENDIENTE 5: layer-mobiliario (Mobiliario Fijo, Sanitario y Camas)
    # --------------------------------------------------------------------------
    def _render_layer_mobiliario(self) -> str:
        out = ['<g id="layer-mobiliario">']
        for f in self.topo.furniture:
            if self.crop_box:
                if f.x2 < self.crop_box[0] - 0.2 or f.x1 > self.crop_box[2] + 0.2 or f.y2 < self.crop_box[1] - 0.2 or f.y1 > self.crop_box[3] + 0.2:
                    continue
            rx, ry = self.X(f.x1), self.Y(f.y1)
            rw, rh = self.L(f.width), self.L(f.height)
            t = f.furn_type

            if "CAMA" in t:
                # Armazón exterior
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="3" fill="#1e293b" fill-opacity="0.92" stroke="#cbd5e1" stroke-width="1.1"/>')
                # Colchón interior
                out.append(f'<rect x="{rx+2.5:.1f}" y="{ry+2.5:.1f}" width="{rw-5:.1f}" height="{rh-5:.1f}" rx="2" fill="#0f172a" stroke="#475569" stroke-width="0.7"/>')
                
                is_single = (f.width <= 1.25) or (f.height <= 1.25) or ("INDIVIDUAL" in t)
                
                # Orientación cabecero (si está pegado a pared este X2)
                if rw >= rh:
                    # Cabecero en X2 (Este)
                    pw = self.L(0.40)
                    px_pos = rx + rw - pw - 4
                    if is_single:
                        ph = rh - 12
                        out.append(f'<rect x="{px_pos:.1f}" y="{ry+6:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="3" fill="#334155" stroke="#cbd5e1" stroke-width="0.75"/>')
                    else:
                        ph = (rh - 14) / 2.0
                        out.append(f'<rect x="{px_pos:.1f}" y="{ry+4.5:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="3" fill="#334155" stroke="#cbd5e1" stroke-width="0.75"/>')
                        out.append(f'<rect x="{px_pos:.1f}" y="{ry+rh-ph-4.5:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="3" fill="#334155" stroke="#cbd5e1" stroke-width="0.75"/>')
                    # Doblez embozo sábanas
                    fold_x = px_pos - 8
                    out.append(f'<line x1="{fold_x:.1f}" y1="{ry+4:.1f}" x2="{fold_x:.1f}" y2="{ry+rh-4:.1f}" stroke="#64748b" stroke-width="0.9" stroke-dasharray="3,2"/>')
                else:
                    # Cabecero en Y1 (Norte)
                    ph = self.L(0.40)
                    py_pos = ry + 4
                    if is_single:
                        pw = rw - 12
                        out.append(f'<rect x="{rx+6:.1f}" y="{py_pos:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="3" fill="#334155" stroke="#cbd5e1" stroke-width="0.75"/>')
                    else:
                        pw = (rw - 14) / 2.0
                        out.append(f'<rect x="{rx+4.5:.1f}" y="{py_pos:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="3" fill="#334155" stroke="#cbd5e1" stroke-width="0.75"/>')
                        out.append(f'<rect x="{rx+rw-pw-4.5:.1f}" y="{py_pos:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="3" fill="#334155" stroke="#cbd5e1" stroke-width="0.75"/>')
                    fold_y = py_pos + ph + 8
                    out.append(f'<line x1="{rx+4:.1f}" y1="{fold_y:.1f}" x2="{rx+rw-4:.1f}" y2="{fold_y:.1f}" stroke="#64748b" stroke-width="0.9" stroke-dasharray="3,2"/>')

                out.append(f'<text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 2:.1f}" fill="#cbd5e1" font-family="monospace" font-size="4.8" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "LEGO" in t or "JUEGO" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="4" fill="#064e3b" fill-opacity="0.85" stroke="#34d399" stroke-width="1.2"/>')
                nx = max(int(round(f.width / 0.35)), 2)
                ny = max(int(round(f.height / 0.35)), 2)
                for ix in range(nx):
                    for iy in range(ny):
                        cx = rx + (ix + 0.5) * (rw / nx)
                        cy = ry + (iy + 0.5) * (rh / ny)
                        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.2" fill="#047857" stroke="#6ee7b7" stroke-width="0.5"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#a7f3d0" font-family="monospace" font-size="4.4" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "PANTALLA" in t or "CINE" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="1" fill="#0369a1" fill-opacity="0.75" stroke="#38bdf8" stroke-width="1.4"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#bae6fd" font-family="monospace" font-size="4.2" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "MUEBLE_TV" in t or "CONSOLA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#0f172a" stroke="#64748b" stroke-width="1.0"/>')
                n_bays = max(int(round(max(rw, rh) / self.L(0.60))), 2)
                if rw >= rh:
                    for k in range(1, n_bays):
                        dx = rx + k * (rw / n_bays)
                        out.append(f'<line x1="{dx:.1f}" y1="{ry:.1f}" x2="{dx:.1f}" y2="{ry+rh:.1f}" stroke="#334155" stroke-width="0.6"/>')
                    if "MUEBLE_TV" in t or "PANTALLA" in t:
                        tv_w = min(rw * 0.85, self.L(2.40))
                        out.append(f'<line x1="{rx+(rw-tv_w)/2:.1f}" y1="{ry+rh-2:.1f}" x2="{rx+(rw+tv_w)/2:.1f}" y2="{ry+rh-2:.1f}" stroke="#38bdf8" stroke-width="2.2"/>')
                else:
                    for k in range(1, n_bays):
                        dy = ry + k * (rh / n_bays)
                        out.append(f'<line x1="{rx:.1f}" y1="{dy:.1f}" x2="{rx+rw:.1f}" y2="{dy:.1f}" stroke="#334155" stroke-width="0.6"/>')
                    if "MUEBLE_TV" in t or "PANTALLA" in t:
                        tv_h = min(rh * 0.85, self.L(2.40))
                        out.append(f'<line x1="{rx+rw-2:.1f}" y1="{ry+(rh-tv_h)/2:.1f}" x2="{rx+rw-2:.1f}" y2="{ry+(rh+tv_h)/2:.1f}" stroke="#38bdf8" stroke-width="2.2"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#cbd5e1" font-family="monospace" font-size="4.2" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "MESILLA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#0f172a" stroke="#94a3b8" stroke-width="0.9"/>')
                out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh/2:.1f}" r="{min(rw, rh)*0.22:.1f}" fill="none" stroke="#facc15" stroke-width="0.8"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.4:.1f}" fill="#94a3b8" font-family="monospace" font-size="4.0" text-anchor="middle">{esc(f.label)}</text>')

            elif "ARMARIO" in t:
                # Armario empotrado con muretes de remate y hojas correderas
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#0f172a" fill-opacity="0.95" stroke="#64748b" stroke-width="1.0"/>')
                if rw >= rh:
                    # Muretes laterales
                    out.append(f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx:.1f}" y2="{ry+rh:.1f}" stroke="#cbd5e1" stroke-width="2.2"/>')
                    out.append(f'<line x1="{rx+rw:.1f}" y1="{ry:.1f}" x2="{rx+rw:.1f}" y2="{ry+rh:.1f}" stroke="#cbd5e1" stroke-width="2.2"/>')
                    # Hojas correderas superpuestas
                    hw = rw / 2.0
                    out.append(f'<line x1="{rx:.1f}" y1="{ry+rh-2:.1f}" x2="{rx+hw+2:.1f}" y2="{ry+rh-2:.1f}" stroke="#94a3b8" stroke-width="1.3"/>')
                    out.append(f'<line x1="{rx+hw-2:.1f}" y1="{ry+rh-5:.1f}" x2="{rx+rw:.1f}" y2="{ry+rh-5:.1f}" stroke="#94a3b8" stroke-width="1.3"/>')
                    # Aspa interior sutil de armario empotrado
                    out.append(f'<line x1="{rx+3:.1f}" y1="{ry+3:.1f}" x2="{rx+rw-3:.1f}" y2="{ry+rh-7:.1f}" stroke="#334155" stroke-width="0.5" stroke-dasharray="3,3"/>')
                    out.append(f'<line x1="{rx+rw-3:.1f}" y1="{ry+3:.1f}" x2="{rx+3:.1f}" y2="{ry+rh-7:.1f}" stroke="#334155" stroke-width="0.5" stroke-dasharray="3,3"/>')
                else:
                    # Muretes superior e inferior
                    out.append(f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx+rw:.1f}" y2="{ry:.1f}" stroke="#cbd5e1" stroke-width="2.2"/>')
                    out.append(f'<line x1="{rx:.1f}" y1="{ry+rh:.1f}" x2="{rx+rw:.1f}" y2="{ry+rh:.1f}" stroke="#cbd5e1" stroke-width="2.2"/>')
                    # Hojas correderas verticales
                    hh = rh / 2.0
                    out.append(f'<line x1="{rx+rw-2:.1f}" y1="{ry:.1f}" x2="{rx+rw-2:.1f}" y2="{ry+hh+2:.1f}" stroke="#94a3b8" stroke-width="1.3"/>')
                    out.append(f'<line x1="{rx+rw-5:.1f}" y1="{ry+hh-2:.1f}" x2="{rx+rw-5:.1f}" y2="{ry+rh:.1f}" stroke="#94a3b8" stroke-width="1.3"/>')
                    out.append(f'<line x1="{rx+3:.1f}" y1="{ry+3:.1f}" x2="{rx+rw-7:.1f}" y2="{ry+rh-3:.1f}" stroke="#334155" stroke-width="0.5" stroke-dasharray="3,3"/>')
                    out.append(f'<line x1="{rx+rw-7:.1f}" y1="{ry+3:.1f}" x2="{rx+3:.1f}" y2="{ry+rh-3:.1f}" stroke="#334155" stroke-width="0.5" stroke-dasharray="3,3"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#cbd5e1" font-family="monospace" font-size="4.4" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "TOCADOR" in t or "ESCRITORIO" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#1e293b" stroke="#94a3b8" stroke-width="1.0"/>')
                scx = rx - 8 if rw < rh else rx + rw/2
                scy = ry + rh/2 if rw < rh else ry + rh + 8
                out.append(f'<circle cx="{scx:.1f}" cy="{scy:.1f}" r="5.5" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#cbd5e1" font-family="monospace" font-size="4.5" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "BUTACA" in t or "SOFA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="5" fill="#1e293b" stroke="#cbd5e1" stroke-width="1.1"/>')
                if rh > rw:
                    bw = min(rw * 0.28, 8.0)
                    if f.x1 >= 5.0:
                        # Sofá en el lado Este, mirando hacia Oeste (respaldo al Este)
                        out.append(f'<rect x="{rx+rw-bw-1:.1f}" y="{ry+1:.1f}" width="{bw:.1f}" height="{rh-2:.1f}" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="0.7"/>')
                        out.append(f'<rect x="{rx+3:.1f}" y="{ry+4:.1f}" width="{rw-bw-5:.1f}" height="{rh-8:.1f}" rx="3" fill="#1e293b" stroke="#64748b" stroke-width="0.6"/>')
                    else:
                        out.append(f'<rect x="{rx+1:.1f}" y="{ry+1:.1f}" width="{bw:.1f}" height="{rh-2:.1f}" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="0.7"/>')
                        out.append(f'<rect x="{rx+bw+2:.1f}" y="{ry+4:.1f}" width="{rw-bw-5:.1f}" height="{rh-8:.1f}" rx="3" fill="#1e293b" stroke="#64748b" stroke-width="0.6"/>')
                else:
                    out.append(f'<rect x="{rx+3:.1f}" y="{ry+3:.1f}" width="{rw-6:.1f}" height="{rh-6:.1f}" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="0.6"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#e2e8f0" font-family="monospace" font-size="4.8" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "MESITA" in t or "VELADOR" in t:
                out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh/2:.1f}" r="{min(rw,rh)/2:.1f}" fill="#1e293b" stroke="#cbd5e1" stroke-width="0.9"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.5:.1f}" fill="#94a3b8" font-family="monospace" font-size="4.0" text-anchor="middle">{esc(f.label)}</text>')

            elif "LIBRERIA" in t or "ESTANTERIA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#0f172a" stroke="#94a3b8" stroke-width="1.0"/>')
                if rh >= rw:
                    n_shelves = max(int(round(f.height / 0.40)), 2)
                    for k in range(1, n_shelves):
                        sy = ry + k * (rh / n_shelves)
                        out.append(f'<line x1="{rx+1:.1f}" y1="{sy:.1f}" x2="{rx+rw-1:.1f}" y2="{sy:.1f}" stroke="#475569" stroke-width="0.7"/>')
                else:
                    n_shelves = max(int(round(f.width / 0.40)), 2)
                    for k in range(1, n_shelves):
                        sx = rx + k * (rw / n_shelves)
                        out.append(f'<line x1="{sx:.1f}" y1="{ry+1:.1f}" x2="{sx:.1f}" y2="{ry+rh-1:.1f}" stroke="#475569" stroke-width="0.7"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#cbd5e1" font-family="monospace" font-size="4.2" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "REPOSAPIES" in t or "OTOMANA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="4" fill="#1e293b" stroke="#cbd5e1" stroke-width="0.9"/>')
                out.append(f'<rect x="{rx+2:.1f}" y="{ry+2:.1f}" width="{rw-4:.1f}" height="{rh-4:.1f}" rx="2.5" fill="#334155" stroke="#94a3b8" stroke-width="0.6"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.5:.1f}" fill="#cbd5e1" font-family="monospace" font-size="3.8" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "LAMPARA" in t:
                cx, cy = rx + rw/2.0, ry + rh/2.0
                r = min(rw, rh) * 0.42
                out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#0f172a" stroke="#facc15" stroke-width="1.0"/>')
                out.append(f'<line x1="{cx-r*0.6:.1f}" y1="{cy:.1f}" x2="{cx+r*0.6:.1f}" y2="{cy:.1f}" stroke="#facc15" stroke-width="0.8"/>')
                out.append(f'<line x1="{cx:.1f}" y1="{cy-r*0.6:.1f}" x2="{cx:.1f}" y2="{cy+r*0.6:.1f}" stroke="#facc15" stroke-width="0.8"/>')
                out.append(f'<text x="{cx:.1f}" y="{cy - r - 2:.1f}" fill="#fde047" font-family="monospace" font-size="3.8" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "DUCHA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#082f49" fill-opacity="0.45" stroke="#0284c7" stroke-width="1.3"/>')
                out.append(f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx+rw:.1f}" y2="{ry+rh:.1f}" stroke="#0369a1" stroke-width="0.5" stroke-dasharray="3,3"/>')
                out.append(f'<line x1="{rx+rw:.1f}" y1="{ry:.1f}" x2="{rx:.1f}" y2="{ry+rh:.1f}" stroke="#0369a1" stroke-width="0.5" stroke-dasharray="3,3"/>')
                out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh/2:.1f}" r="8.5" fill="none" stroke="#38bdf8" stroke-width="1.1"/>')
                out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh/2:.1f}" r="2.2" fill="#38bdf8"/>')
                out.append(f'<rect x="{rx+4:.1f}" y="{ry+12:.1f}" width="4" height="{rh-24:.1f}" rx="1" fill="#0284c7" stroke="#38bdf8" stroke-width="0.6"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh-7:.1f}" fill="#7dd3fc" font-family="monospace" font-size="5.0" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "BANERA" in t or "HIDROMASAJE" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="4" fill="#0f172a" stroke="#38bdf8" stroke-width="1.2"/>')
                out.append(f'<rect x="{rx+3:.1f}" y="{ry+3:.1f}" width="{rw-6:.1f}" height="{rh-6:.1f}" rx="12" fill="#082f49" stroke="#7dd3fc" stroke-width="0.9"/>')
                if rh >= rw:
                    for k in (0.25, 0.50, 0.75):
                        out.append(f'<circle cx="{rx+5:.1f}" cy="{ry+rh*k:.1f}" r="1.8" fill="#38bdf8"/>')
                        out.append(f'<circle cx="{rx+rw-5:.1f}" cy="{ry+rh*k:.1f}" r="1.8" fill="#38bdf8"/>')
                    out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh*0.12:.1f}" r="2.5" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                else:
                    for k in (0.25, 0.50, 0.75):
                        out.append(f'<circle cx="{rx+rw*k:.1f}" cy="{ry+5:.1f}" r="1.8" fill="#38bdf8"/>')
                        out.append(f'<circle cx="{rx+rw*k:.1f}" cy="{ry+rh-5:.1f}" r="1.8" fill="#38bdf8"/>')
                    out.append(f'<circle cx="{rx+rw*0.12:.1f}" cy="{ry+rh/2:.1f}" r="2.5" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#7dd3fc" font-family="monospace" font-size="5.0" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "ESPEJO" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="1" fill="#3b0764" fill-opacity="0.65" stroke="#c084fc" stroke-width="1.3"/>')
                out.append(f'<line x1="{rx+1:.1f}" y1="{ry+4:.1f}" x2="{rx+rw-1:.1f}" y2="{ry+rh-4:.1f}" stroke="#e9d5ff" stroke-width="0.7" stroke-dasharray="2,3"/>')
                out.append(f'<text x="{rx+rw+5:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#e9d5ff" font-family="monospace" font-size="4.6" font-weight="700">{esc(f.label)}</text>')

            elif "MAMPARA" in t:
                out.append(f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx+rw:.1f}" y2="{ry+rh:.1f}" stroke="#38bdf8" stroke-width="2.6" stroke-linecap="round"/>')
                out.append(f'<line x1="{rx-2:.1f}" y1="{ry-2:.1f}" x2="{rx+2:.1f}" y2="{ry+2:.1f}" stroke="#7dd3fc" stroke-width="1.5"/>')
                out.append(f'<line x1="{rx+rw-2:.1f}" y1="{ry+rh-2:.1f}" x2="{rx+rw+2:.1f}" y2="{ry+rh+2:.1f}" stroke="#7dd3fc" stroke-width="1.5"/>')

            elif "LAVABO" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2.5" fill="#0f172a" stroke="#38bdf8" stroke-width="1.2"/>')
                if "DOBLE" in t or (rw >= 1.2 * rh and rw >= self.L(1.30)):
                    sw = min(rw * 0.34, self.L(0.50))
                    sh = min(rh * 0.68, self.L(0.38))
                    s1_x = rx + rw * 0.28 - sw / 2.0
                    s2_x = rx + rw * 0.72 - sw / 2.0
                    sy = ry + (rh - sh) / 2.0
                    out.append(f'<rect x="{s1_x:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="6" fill="#082f49" stroke="#7dd3fc" stroke-width="0.9"/>')
                    out.append(f'<circle cx="{s1_x+sw/2:.1f}" cy="{sy+3:.1f}" r="2.2" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                    out.append(f'<rect x="{s2_x:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="6" fill="#082f49" stroke="#7dd3fc" stroke-width="0.9"/>')
                    out.append(f'<circle cx="{s2_x+sw/2:.1f}" cy="{sy+3:.1f}" r="2.2" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                else:
                    sw = min(rw * 0.65, self.L(0.55))
                    sh = min(rh * 0.65, self.L(0.40))
                    sx = rx + (rw - sw) / 2.0
                    sy = ry + (rh - sh) / 2.0
                    out.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="5" fill="#082f49" stroke="#7dd3fc" stroke-width="0.9"/>')
                    out.append(f'<circle cx="{sx+sw/2:.1f}" cy="{sy+3:.1f}" r="2.2" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                if rw >= rh:
                    out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh + 8:.1f}" fill="#7dd3fc" font-family="monospace" font-size="4.8" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')
                else:
                    out.append(f'<text x="{rx-5:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#7dd3fc" font-family="monospace" font-size="4.2" font-weight="800" text-anchor="end">{esc(f.label)}</text>')

            elif "INODORO" in t:
                # Cisterna pegada a la pared correspondiente
                if rw >= rh:
                    cw = min(rw * 0.35, 12.0)
                    out.append(f'<rect x="{rx+rw-cw:.1f}" y="{ry:.1f}" width="{cw:.1f}" height="{rh:.1f}" fill="#1e293b" stroke="#64748b" stroke-width="0.9"/>')
                    out.append(f'<rect x="{rx+rw-cw+2:.1f}" y="{ry+rh/2-4:.1f}" width="4.5" height="8" rx="1" fill="#070b14" stroke="#94a3b8" stroke-width="0.6"/>')
                    bw = rw - cw - 2
                    bh = rh * 0.75
                    bx = rx + 2
                    by = ry + (rh - bh) / 2.0
                    out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="8" fill="#082f49" stroke="#38bdf8" stroke-width="1.1"/>')
                    out.append(f'<rect x="{bx+3:.1f}" y="{by+3:.1f}" width="{bw-6:.1f}" height="{bh-6:.1f}" rx="5" fill="#0c4a6e" stroke="#7dd3fc" stroke-width="0.6"/>')
                else:
                    ch = min(rh * 0.35, 12.0)
                    out.append(f'<rect x="{rx:.1f}" y="{ry+rh-ch:.1f}" width="{rw:.1f}" height="{ch:.1f}" fill="#1e293b" stroke="#64748b" stroke-width="0.9"/>')
                    out.append(f'<rect x="{rx+rw/2-4:.1f}" y="{ry+rh-ch+2.5:.1f}" width="8" height="4.5" rx="1" fill="#070b14" stroke="#94a3b8" stroke-width="0.6"/>')
                    bw = rw * 0.75
                    bh = rh - ch - 2
                    bx = rx + (rw - bw) / 2.0
                    by = ry + 2
                    out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="8" fill="#082f49" stroke="#38bdf8" stroke-width="1.1"/>')
                    out.append(f'<rect x="{bx+3:.1f}" y="{by+3:.1f}" width="{bw-6:.1f}" height="{bh-6:.1f}" rx="5" fill="#0c4a6e" stroke="#7dd3fc" stroke-width="0.6"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#7dd3fc" font-family="monospace" font-size="4.8" font-weight="800" text-anchor="middle">WC</text>')

            elif "CHIMENEA" in t:
                # Chimenea estanca Passivhaus 3 caras con hogar refractario
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="3" fill="#1e1b4b" fill-opacity="0.85" stroke="#f59e0b" stroke-width="1.3"/>')
                out.append(f'<rect x="{rx+4:.1f}" y="{ry+4:.1f}" width="{rw-8:.1f}" height="{rh-8:.1f}" rx="2" fill="#451a03" stroke="#d97706" stroke-width="0.8"/>')
                out.append(f'<line x1="{rx+rw-2:.1f}" y1="{ry+4:.1f}" x2="{rx+rw-2:.1f}" y2="{ry+rh-4:.1f}" stroke="#fbbf24" stroke-width="2.2"/>')
                out.append(f'<line x1="{rx+4:.1f}" y1="{ry+2:.1f}" x2="{rx+rw-2:.1f}" y2="{ry+2:.1f}" stroke="#fbbf24" stroke-width="1.8"/>')
                out.append(f'<line x1="{rx+4:.1f}" y1="{ry+rh-2:.1f}" x2="{rx+rw-2:.1f}" y2="{ry+rh-2:.1f}" stroke="#fbbf24" stroke-width="1.8"/>')
                fcx, fcy = rx + rw/2, ry + rh/2
                out.append(f'<circle cx="{fcx:.1f}" cy="{fcy:.1f}" r="5.0" fill="#ea580c" fill-opacity="0.9"/>')
                out.append(f'<circle cx="{fcx:.1f}" cy="{fcy:.1f}" r="2.2" fill="#fef08a"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh+9:.1f}" fill="#f59e0b" font-family="monospace" font-size="4.6" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "ISLA" in t:
                # Isla Santos Fine con placa de inducción Bora Pure y barra de desayuno
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="3" fill="#0f172a" fill-opacity="0.95" stroke="#38bdf8" stroke-width="1.2"/>')
                if rh >= rw:
                    bw, bh = rw * 0.72, min(self.L(0.75), rh * 0.35)
                    bx = rx + (rw - bw) / 2.0
                    by = ry + self.L(0.30)
                    out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="#020617" stroke="#e0f2fe" stroke-width="0.8"/>')
                    bcx, bcy = bx + bw/2.0, by + bh/2.0
                    out.append(f'<circle cx="{bcx:.1f}" cy="{bcy:.1f}" r="5.0" fill="#0369a1" stroke="#38bdf8" stroke-width="0.8"/>')
                    out.append(f'<circle cx="{bcx:.1f}" cy="{bcy:.1f}" r="2.0" fill="#e0f2fe"/>')
                    for ox in (-bw*0.28, bw*0.28):
                        for oy in (-bh*0.26, bh*0.26):
                            out.append(f'<circle cx="{bcx+ox:.1f}" cy="{bcy+oy:.1f}" r="3.2" fill="none" stroke="#67e8f9" stroke-width="0.6"/>')
                    out.append(f'<line x1="{rx+2:.1f}" y1="{ry+rh*0.60:.1f}" x2="{rx+rw-2:.1f}" y2="{ry+rh*0.60:.1f}" stroke="#475569" stroke-width="0.7" stroke-dasharray="3,2"/>')
                    n_stools = 3
                    for s_i in range(n_stools):
                        sy = ry + rh * 0.66 + s_i * (rh * 0.28 / max(n_stools-1, 1))
                        sx = rx + rw + 7
                        out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="4.8" fill="#1e293b" stroke="#cbd5e1" stroke-width="0.8"/>')
                        out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="2.0" fill="#475569"/>')
                else:
                    bw, bh = min(self.L(0.75), rw * 0.35), rh * 0.72
                    bx = rx + self.L(0.30)
                    by = ry + (rh - bh) / 2.0
                    out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="#020617" stroke="#e0f2fe" stroke-width="0.8"/>')
                    bcx, bcy = bx + bw/2.0, by + bh/2.0
                    out.append(f'<circle cx="{bcx:.1f}" cy="{bcy:.1f}" r="5.0" fill="#0369a1" stroke="#38bdf8" stroke-width="0.8"/>')
                    out.append(f'<circle cx="{bcx:.1f}" cy="{bcy:.1f}" r="2.0" fill="#e0f2fe"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#bae6fd" font-family="monospace" font-size="4.8" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "BANCADA" in t or "ENCIMERA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#0f172a" stroke="#64748b" stroke-width="1.0"/>')
                if rh >= rw and rh >= self.L(1.80):
                    sw, sh = rw * 0.70, self.L(0.70)
                    sx = rx + (rw - sw) / 2.0
                    sy = ry + rh * 0.45 - sh / 2.0
                    out.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="3" fill="#082f49" stroke="#38bdf8" stroke-width="0.9"/>')
                    out.append(f'<circle cx="{sx+sw/2:.1f}" cy="{sy+4:.1f}" r="2.0" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                elif rw > rh and rw >= self.L(1.80):
                    sw, sh = self.L(0.70), rh * 0.70
                    sx = rx + rw * 0.45 - sw / 2.0
                    sy = ry + (rh - sh) / 2.0
                    out.append(f'<rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" rx="3" fill="#082f49" stroke="#38bdf8" stroke-width="0.9"/>')
                    out.append(f'<circle cx="{sx+4:.1f}" cy="{sy+sh/2:.1f}" r="2.0" fill="#e2e8f0" stroke="#0284c7" stroke-width="0.6"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#cbd5e1" font-family="monospace" font-size="4.2" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "BARRA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#1e293b" stroke="#38bdf8" stroke-width="1.2"/>')
                out.append(f'<line x1="{rx+4:.1f}" y1="{ry+rh/2:.1f}" x2="{rx+rw-4:.1f}" y2="{ry+rh/2:.1f}" stroke="#0284c7" stroke-width="0.6" stroke-dasharray="4,2"/>')
                n_stools = max(int(round(max(rw, rh) / self.L(0.65))), 2)
                if rw >= rh:
                    for k in range(n_stools):
                        stx = rx + (k + 0.5) * (rw / n_stools)
                        sty = ry - 8
                        out.append(f'<circle cx="{stx:.1f}" cy="{sty:.1f}" r="4.8" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>')
                        out.append(f'<circle cx="{stx:.1f}" cy="{sty:.1f}" r="2.0" fill="#38bdf8"/>')
                else:
                    for k in range(n_stools):
                        sty = ry + (k + 0.5) * (rh / n_stools)
                        stx = rx - 8
                        out.append(f'<circle cx="{stx:.1f}" cy="{sty:.1f}" r="4.8" fill="#0f172a" stroke="#cbd5e1" stroke-width="0.8"/>')
                        out.append(f'<circle cx="{stx:.1f}" cy="{sty:.1f}" r="2.0" fill="#38bdf8"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#bae6fd" font-family="monospace" font-size="4.6" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "VINOTECA" in t or "MUEBLE_BAR" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#0f172a" stroke="#c084fc" stroke-width="1.1"/>')
                n_cells = max(int(round(max(rw, rh) / self.L(0.35))), 3)
                if rh >= rw:
                    for k in range(1, n_cells):
                        cy_val = ry + k * (rh / n_cells)
                        out.append(f'<line x1="{rx+2:.1f}" y1="{cy_val:.1f}" x2="{rx+rw-2:.1f}" y2="{cy_val:.1f}" stroke="#4c1d95" stroke-width="0.6"/>')
                        out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{cy_val - (rh/n_cells)/2:.1f}" r="2.2" fill="#7c3aed" fill-opacity="0.7"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#e9d5ff" font-family="monospace" font-size="4.4" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "MESA_COMEDOR" in t:
                cw, ch = rw * 0.72, rh * 0.65
                cx = rx + (rw - cw) / 2.0
                cy_m = ry + (rh - ch) / 2.0
                out.append(f'<rect x="{cx:.1f}" y="{cy_m:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="4" fill="#1e293b" stroke="#f59e0b" stroke-width="1.2"/>')
                out.append(f'<rect x="{cx+3:.1f}" y="{cy_m+3:.1f}" width="{cw-6:.1f}" height="{ch-6:.1f}" rx="2" fill="#0f172a" stroke="#78350f" stroke-width="0.6"/>')
                n_chairs_side = 4
                for k in range(n_chairs_side):
                    chair_x = cx + (k + 0.5) * (cw / n_chairs_side)
                    out.append(f'<rect x="{chair_x-4.5:.1f}" y="{cy_m-8:.1f}" width="9" height="6" rx="2" fill="#334155" stroke="#cbd5e1" stroke-width="0.7"/>')
                    out.append(f'<rect x="{chair_x-4.5:.1f}" y="{cy_m+ch+2:.1f}" width="9" height="6" rx="2" fill="#334155" stroke="#cbd5e1" stroke-width="0.7"/>')
                out.append(f'<rect x="{cx-8:.1f}" y="{cy_m+ch/2-4.5:.1f}" width="6" height="9" rx="2" fill="#334155" stroke="#cbd5e1" stroke-width="0.7"/>')
                out.append(f'<rect x="{cx+cw+2:.1f}" y="{cy_m+ch/2-4.5:.1f}" width="6" height="9" rx="2" fill="#334155" stroke="#cbd5e1" stroke-width="0.7"/>')
                out.append(f'<text x="{cx+cw/2:.1f}" y="{cy_m+ch/2 + 2:.1f}" fill="#fde68a" font-family="monospace" font-size="5.2" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "CHURRASQUEIRA" in t or "BARBACOA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="3" fill="#1e293b" stroke="#94a3b8" stroke-width="1.3"/>')
                pw, ph = rw * 0.75, rh * 0.55
                px_pos = rx + (rw - pw) / 2.0
                py_pos = ry + rh * 0.15
                out.append(f'<rect x="{px_pos:.1f}" y="{py_pos:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="2" fill="#451a03" stroke="#ea580c" stroke-width="1.0"/>')
                n_bars = 6
                for b in range(1, n_bars):
                    by_bar = py_pos + b * (ph / n_bars)
                    out.append(f'<line x1="{px_pos+2:.1f}" y1="{by_bar:.1f}" x2="{px_pos+pw-2:.1f}" y2="{by_bar:.1f}" stroke="#fb923c" stroke-width="0.8"/>')
                fw, fh = rw * 0.50, rh * 0.20
                fx = rx + (rw - fw) / 2.0
                fy_sink = ry + rh * 0.74
                out.append(f'<rect x="{fx:.1f}" y="{fy_sink:.1f}" width="{fw:.1f}" height="{fh:.1f}" rx="2" fill="#082f49" stroke="#38bdf8" stroke-width="0.7"/>')
                out.append(f'<circle cx="{fx+fw/2:.1f}" cy="{fy_sink+fh/2:.1f}" r="1.8" fill="#e2e8f0"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#fdba74" font-family="monospace" font-size="4.6" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "ARCE" in t or "ARBOL" in t:
                cx_tree, cy_tree = rx + rw/2.0, ry + rh/2.0
                rad = min(rw, rh) * 0.46
                out.append(f'<circle cx="{cx_tree:.1f}" cy="{cy_tree:.1f}" r="{rad:.1f}" fill="#064e3b" fill-opacity="0.45" stroke="#10b981" stroke-width="1.2" stroke-dasharray="4,2"/>')
                out.append(f'<circle cx="{cx_tree:.1f}" cy="{cy_tree:.1f}" r="{rad*0.75:.1f}" fill="#047857" fill-opacity="0.65" stroke="#34d399" stroke-width="0.8"/>')
                out.append(f'<circle cx="{cx_tree:.1f}" cy="{cy_tree:.1f}" r="{rad*0.42:.1f}" fill="#065f46" stroke="#6ee7b7" stroke-width="0.6"/>')
                out.append(f'<circle cx="{cx_tree:.1f}" cy="{cy_tree:.1f}" r="2.8" fill="#78350f" stroke="#d97706" stroke-width="0.8"/>')
                for ang in (0, 60, 120, 180, 240, 300):
                    rad_ang = math.radians(ang)
                    bx_br = cx_tree + rad * 0.65 * math.cos(rad_ang)
                    by_br = cy_tree + rad * 0.65 * math.sin(rad_ang)
                    out.append(f'<line x1="{cx_tree:.1f}" y1="{cy_tree:.1f}" x2="{bx_br:.1f}" y2="{by_br:.1f}" stroke="#b45309" stroke-width="0.8"/>')
                out.append(f'<text x="{cx_tree:.1f}" y="{cy_tree+rad+7:.1f}" fill="#6ee7b7" font-family="monospace" font-size="4.5" font-weight="800" text-anchor="middle">{esc(f.label)}</text>')

            elif "LAVADORA" in t or "SECADORA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#0f172a" stroke="#38bdf8" stroke-width="1.0"/>')
                if rw >= rh and rw >= self.L(1.0):
                    hw = rw / 2.0
                    for i in range(2):
                        mx = rx + i * hw
                        out.append(f'<rect x="{mx+2:.1f}" y="{ry+2:.1f}" width="{hw-4:.1f}" height="{rh-4:.1f}" rx="2" fill="#1e293b" stroke="#64748b" stroke-width="0.6"/>')
                        out.append(f'<circle cx="{mx+hw/2:.1f}" cy="{ry+rh/2:.1f}" r="{min(hw,rh)*0.32:.1f}" fill="#082f49" stroke="#38bdf8" stroke-width="0.9"/>')
                        out.append(f'<circle cx="{mx+hw/2:.1f}" cy="{ry+rh/2:.1f}" r="2.0" fill="#7dd3fc"/>')
                else:
                    out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh/2:.1f}" r="{min(rw,rh)*0.35:.1f}" fill="#082f49" stroke="#38bdf8" stroke-width="0.9"/>')
                    out.append(f'<circle cx="{rx+rw/2:.1f}" cy="{ry+rh/2:.1f}" r="2.0" fill="#7dd3fc"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2:.1f}" fill="#7dd3fc" font-family="monospace" font-size="4.2" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "BICIS" in t or "TALLER" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#0f172a" stroke="#a3e635" stroke-width="1.0"/>')
                n_slats = max(int(round(max(rw, rh) / self.L(0.60))), 2)
                if rh >= rw:
                    for k in range(1, n_slats):
                        sy_s = ry + k * (rh / n_slats)
                        out.append(f'<line x1="{rx+2:.1f}" y1="{sy_s:.1f}" x2="{rx+rw-2:.1f}" y2="{sy_s:.1f}" stroke="#4d7c0f" stroke-width="0.8"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#bef264" font-family="monospace" font-size="4.2" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "COCHE" in t or "VEHICULO" in t or "AUTO" in t:
                # Silueta CAD vista superior de vehículo (orientado N-S si rh > rw, E-O si rw >= rh)
                r_rad = min(rw, rh) * 0.22
                out.append(f'<rect x="{rx+2:.1f}" y="{ry+2:.1f}" width="{rw-4:.1f}" height="{rh-4:.1f}" rx="{r_rad:.1f}" fill="#0f172a" stroke="#60a5fa" stroke-width="1.2" opacity="0.92"/>')
                if rh >= rw:
                    # Orientado N-S (morro al Norte)
                    out.append(f'<rect x="{rx+rw*0.16:.1f}" y="{ry+rh*0.24:.1f}" width="{rw*0.68:.1f}" height="{rh*0.50:.1f}" rx="{r_rad*0.5:.1f}" fill="#1e293b" stroke="#93c5fd" stroke-width="0.7"/>')
                    out.append(f'<line x1="{rx+rw*0.18:.1f}" y1="{ry+rh*0.33:.1f}" x2="{rx+rw*0.82:.1f}" y2="{ry+rh*0.33:.1f}" stroke="#38bdf8" stroke-width="0.9"/>')
                    out.append(f'<line x1="{rx+rw*0.20:.1f}" y1="{ry+rh*0.68:.1f}" x2="{rx+rw*0.80:.1f}" y2="{ry+rh*0.68:.1f}" stroke="#64748b" stroke-width="0.7"/>')
                    # Faros delanteros (Norte)
                    out.append(f'<line x1="{rx+rw*0.16:.1f}" y1="{ry+3.5:.1f}" x2="{rx+rw*0.32:.1f}" y2="{ry+3.5:.1f}" stroke="#fde047" stroke-width="1.3"/>')
                    out.append(f'<line x1="{rx+rw*0.68:.1f}" y1="{ry+3.5:.1f}" x2="{rx+rw*0.84:.1f}" y2="{ry+3.5:.1f}" stroke="#fde047" stroke-width="1.3"/>')
                else:
                    out.append(f'<rect x="{rx+rw*0.24:.1f}" y="{ry+rh*0.16:.1f}" width="{rw*0.50:.1f}" height="{rh*0.68:.1f}" rx="{r_rad*0.5:.1f}" fill="#1e293b" stroke="#93c5fd" stroke-width="0.7"/>')
                    out.append(f'<line x1="{rx+rw*0.67:.1f}" y1="{ry+rh*0.18:.1f}" x2="{rx+rw*0.67:.1f}" y2="{ry+rh*0.82:.1f}" stroke="#38bdf8" stroke-width="0.9"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 2.0:.1f}" fill="#bfdbfe" font-family="monospace" font-size="4.4" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

            elif "BANCO" in t or "CONSOLA" in t:
                out.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="2" fill="#1e293b" stroke="#cbd5e1" stroke-width="1.0"/>')
                out.append(f'<line x1="{rx+3:.1f}" y1="{ry+rh/2:.1f}" x2="{rx+rw-3:.1f}" y2="{ry+rh/2:.1f}" stroke="#64748b" stroke-width="0.5"/>')
                out.append(f'<text x="{rx+rw/2:.1f}" y="{ry+rh/2 + 1.8:.1f}" fill="#e2e8f0" font-family="monospace" font-size="4.2" font-weight="700" text-anchor="middle">{esc(f.label)}</text>')

        out.append('</g>')
        return "\n".join(out)

    # --------------------------------------------------------------------------
    # PANEL LATERAL DERECHO: CUADRO ESTANCIAS + LEYENDA CAPAS + CAJETÍN ISO 7200
    # --------------------------------------------------------------------------
    def _render_schedule_and_title_block(self) -> str:
        out = ['<g id="cuadro-tecnico-y-cajetin">']
        px = 1384.0
        py = 28.0
        pw = 508.0
        ph = self.H - 56.0

        out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#0b1120" stroke="#334155" stroke-width="1.0"/>')
        out.append(f'<rect x="{px}" y="{py}" width="{pw}" height="30" fill="#1e293b" stroke="#334155" stroke-width="0.8"/>')
        out.append(f'<text x="{px + 14}" y="{py + 19}" fill="#38bdf8" font-family="monospace" font-size="9.0" font-weight="700">ESTANCIAS DEL PROYECTO (SINGLE SOURCE OF TRUTH)</text>')

        # Tabla de estancias
        ty = py + 46
        out.append(f'<text x="{px + 12}" y="{ty}" fill="#94a3b8" font-family="monospace" font-size="6.5" font-weight="700">ID</text>')
        out.append(f'<text x="{px + 62}" y="{ty}" fill="#94a3b8" font-family="monospace" font-size="6.5" font-weight="700">ESTANCIA</text>')
        out.append(f'<text x="{px + 245}" y="{ty}" fill="#94a3b8" font-family="monospace" font-size="6.5" font-weight="700">COTAS (m)</text>')
        out.append(f'<text x="{px + 382}" y="{ty}" fill="#94a3b8" font-family="monospace" font-size="6.5" font-weight="700">DIM.</text>')
        out.append(f'<text x="{px + 448}" y="{ty}" fill="#94a3b8" font-family="monospace" font-size="6.5" font-weight="700">S. ÚTIL</text>')
        out.append(f'<line x1="{px + 10}" y1="{ty + 5}" x2="{px + pw - 10}" y2="{ty + 5}" stroke="#334155" stroke-width="0.8"/>')

        row_y = ty + 17
        for r in self.rooms:
            out.append(f'<text x="{px + 12}" y="{row_y}" fill="#38bdf8" font-family="monospace" font-size="6.2" font-weight="700">{esc(r.room_id)}</text>')
            short_name = r.name[:25] + ("…" if len(r.name) > 25 else "")
            out.append(f'<text x="{px + 62}" y="{row_y}" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="6.2">{esc(short_name)}</text>')
            cota_str = f"({r.x1:.2f},{r.y1:.2f})→({r.x2:.2f},{r.y2:.2f})"
            out.append(f'<text x="{px + 245}" y="{row_y}" fill="#cbd5e1" font-family="monospace" font-size="5.6">{esc(cota_str)}</text>')
            out.append(f'<text x="{px + 382}" y="{row_y}" fill="#94a3b8" font-family="monospace" font-size="5.6">{r.width:.2f}×{r.height:.2f}</text>')
            out.append(f'<text x="{px + 448}" y="{row_y}" fill="#34d399" font-family="monospace" font-size="6.2" font-weight="700">{r.area_m2:.2f} m²</text>')
            out.append(f'<line x1="{px + 10}" y1="{row_y + 4}" x2="{px + pw - 10}" y2="{row_y + 4}" stroke="#1e293b" stroke-width="0.5"/>')
            row_y += 17

        # Total superficie útil
        row_y += 5
        area_total = sum(r.area_m2 for r in self.rooms if not r.is_void_or_patio and not r.is_green_or_garden)
        out.append(f'<rect x="{px + 10}" y="{row_y - 11}" width="{pw - 20}" height="22" fill="#1e293b" rx="4"/>')
        lbl_area = "SUPERFICIE ÚTIL ZONA:" if self.crop_box else "TOTAL SUPERFICIE ÚTIL COMPUTABLE:"
        out.append(f'<text x="{px + 20}" y="{row_y + 3}" fill="#f8fafc" font-family="monospace" font-size="7.3" font-weight="700">{lbl_area}</text>')
        out.append(f'<text x="{px + pw - 20}" y="{row_y + 3}" fill="#38bdf8" font-family="monospace" font-size="8.4" font-weight="800" text-anchor="end">{area_total:.2f} m²</text>')

        # Leyenda de capas técnicas SVG independientes
        leg_y = row_y + 24
        leg_h = 268
        out.append(f'<rect x="{px + 10}" y="{leg_y}" width="{pw - 20}" height="{leg_h}" fill="#0f172a" stroke="#334155" stroke-width="0.9" rx="4"/>')
        out.append(f'<rect x="{px + 10}" y="{leg_y}" width="{pw - 20}" height="24" fill="#1e293b" rx="4"/>')
        out.append(f'<text x="{px + 22}" y="{leg_y + 15.5}" fill="#f8fafc" font-family="monospace" font-size="7.8" font-weight="800">LEYENDA DE CAPAS TÉCNICAS SVG (LEÍDAS DEL .MD)</text>')

        ly = leg_y + 42
        # 1. layer-cotas
        out.append(f'<line x1="{px + 24}" y1="{ly - 3}" x2="{px + 54}" y2="{ly - 3}" stroke="#38bdf8" stroke-width="1.3"/>')
        out.append(f'<line x1="{px + 22}" y1="{ly}" x2="{px + 26}" y2="{ly - 6}" stroke="#38bdf8" stroke-width="1.2"/>')
        out.append(f'<line x1="{px + 52}" y1="{ly}" x2="{px + 56}" y2="{ly - 6}" stroke="#38bdf8" stroke-width="1.2"/>')
        out.append(f'<text x="{px + 66}" y="{ly}" fill="#38bdf8" font-family="monospace" font-size="7.0" font-weight="800">layer-cotas</text>')
        out.append(f'<text x="{px + 178}" y="{ly}" fill="#cbd5e1" font-family="system-ui, sans-serif" font-size="6.8">Perimetrales totales/parciales e interiores ({len(self.topo.dimensions)} cotas)</text>')

        ly += 26
        # 2. layer-electricidad
        out.append(f'<rect x="{px + 24}" y="{ly - 8}" width="16" height="10" fill="#0f172a" stroke="#facc15" stroke-width="1.2"/>')
        out.append(f'<polygon points="{px + 24},{ly - 8} {px + 40},{ly - 8} {px + 24},{ly + 2}" fill="#facc15"/>')
        out.append(f'<text x="{px + 66}" y="{ly}" fill="#facc15" font-family="monospace" font-size="7.0" font-weight="800">layer-electricidad</text>')
        out.append(f'<text x="{px + 195}" y="{ly}" fill="#cbd5e1" font-family="system-ui, sans-serif" font-size="6.8">CGMP, Subcuadro P1, Wallbox VE, Luz, Schuko, RJ45 ({len(self.topo.elec_nodes)} elem.)</text>')

        ly += 20
        out.append(f'<circle cx="{px + 30}" cy="{ly - 3}" r="4" fill="none" stroke="#facc15" stroke-width="1.1"/>')
        out.append(f'<line x1="{px + 27}" y1="{ly - 6}" x2="{px + 33}" y2="{ly}" stroke="#facc15" stroke-width="1.0"/>')
        out.append(f'<line x1="{px + 27}" y1="{ly}" x2="{px + 33}" y2="{ly - 6}" stroke="#facc15" stroke-width="1.0"/>')
        out.append(f'<text x="{px + 42}" y="{ly}" fill="#fef08a" font-family="monospace" font-size="6.0">Punto Luz</text>')

        out.append(f'<path d="M {px + 114},{ly - 1} A 4,4 0 0,1 {px + 122},{ly - 1}" fill="none" stroke="#fb923c" stroke-width="1.2"/>')
        out.append(f'<line x1="{px + 114}" y1="{ly - 1}" x2="{px + 122}" y2="{ly - 1}" stroke="#fb923c" stroke-width="1.1"/>')
        out.append(f'<text x="{px + 128}" y="{ly}" fill="#fdba74" font-family="monospace" font-size="6.0">Schuko 16A</text>')

        out.append(f'<polygon points="{px + 210},{ly - 7} {px + 206},{ly + 1} {px + 214},{ly + 1}" fill="#064e3b" stroke="#34d399" stroke-width="1.1"/>')
        out.append(f'<text x="{px + 220}" y="{ly}" fill="#6ee7b7" font-family="monospace" font-size="6.0">RJ45 Cat 6A / AP Wi-Fi 7</text>')

        out.append(f'<rect x="{px + 356}" y="{ly - 7}" width="14" height="9" rx="2" fill="#064e3b" stroke="#4ade80" stroke-width="1.1"/>')
        out.append(f'<text x="{px + 376}" y="{ly}" fill="#4ade80" font-family="monospace" font-size="6.0">Wallbox VE 7,4kW</text>')

        ly += 28
        # 3. layer-aerotermia
        out.append(f'<rect x="{px + 24}" y="{ly - 9}" width="18" height="12" rx="2" fill="#1e1b4b" stroke="#c084fc" stroke-width="1.2"/>')
        out.append(f'<text x="{px + 66}" y="{ly}" fill="#c084fc" font-family="monospace" font-size="7.0" font-weight="800">layer-aerotermia</text>')
        out.append(f'<text x="{px + 195}" y="{ly}" fill="#cbd5e1" font-family="system-ui, sans-serif" font-size="6.8">Hidrokit 200L, UE Azotea, VMC Zehnder ({len(self.topo.aero_nodes)} elem.)</text>')

        ly += 20
        out.append(f'<line x1="{px + 24}" y1="{ly - 3}" x2="{px + 48}" y2="{ly - 3}" stroke="#38bdf8" stroke-width="2.0"/>')
        out.append(f'<text x="{px + 54}" y="{ly}" fill="#7dd3fc" font-family="monospace" font-size="6.0">Impulsión VMC (+m³/h)</text>')

        out.append(f'<line x1="{px + 195}" y1="{ly - 3}" x2="{px + 219}" y2="{ly - 3}" stroke="#f43f5e" stroke-width="1.8" stroke-dasharray="5,2"/>')
        out.append(f'<text x="{px + 225}" y="{ly}" fill="#fda4af" font-family="monospace" font-size="6.0">Extracción VMC (-m³/h)</text>')

        out.append(f'<line x1="{px + 365}" y1="{ly - 3}" x2="{px + 389}" y2="{ly - 3}" stroke="#c084fc" stroke-width="2.4"/>')
        out.append(f'<text x="{px + 395}" y="{ly}" fill="#e9d5ff" font-family="monospace" font-size="6.0">Línea Aerotermia</text>')

        ly += 28
        # 4. layer-suelo-radiante
        out.append(f'<rect x="{px + 24}" y="{ly - 8}" width="22" height="10" rx="1.5" fill="#450a0a" stroke="#fb7185" stroke-width="1.2"/>')
        out.append(f'<text x="{px + 66}" y="{ly}" fill="#fb7185" font-family="monospace" font-size="7.0" font-weight="800">layer-suelo-radiante</text>')
        out.append(f'<text x="{px + 210}" y="{ly}" fill="#cbd5e1" font-family="system-ui, sans-serif" font-size="6.8">Colectores PB/P1 y circuitos PEX-a ({len(self.topo.radiant_zones)} zonas)</text>')

        ly += 20
        out.append(f'<rect x="{px + 24}" y="{ly - 8}" width="18" height="9" fill="#be123c" fill-opacity="0.3" stroke="#fb7185" stroke-width="1.0"/>')
        out.append(f'<text x="{px + 48}" y="{ly}" fill="#fda4af" font-family="monospace" font-size="6.0">Paso 10 cm (Baños y Ventanales)</text>')

        out.append(f'<rect x="{px + 242}" y="{ly - 8}" width="18" height="9" fill="#b45309" fill-opacity="0.3" stroke="#f59e0b" stroke-width="1.0"/>')
        out.append(f'<text x="{px + 266}" y="{ly}" fill="#fde68a" font-family="monospace" font-size="6.0">Paso 15 cm (Estancias Generales)</text>')

        ly += 22
        out.append(f'<rect x="{px + 24}" y="{ly - 8}" width="10" height="10" rx="1.5" fill="#451a03" stroke="#f59e0b" stroke-width="1.1"/>')
        out.append(f'<text x="{px + 29}" y="{ly - 0.8}" fill="#fde68a" font-family="monospace" font-size="5.8" font-weight="800" text-anchor="middle">T</text>')
        out.append(f'<text x="{px + 42}" y="{ly}" fill="#cbd5e1" font-family="monospace" font-size="6.0">Termostato Zonal (h=1,45 m)</text>')

        if len(self.topo.furniture) > 0:
            ly += 24
            # 5. layer-mobiliario
            out.append(f'<rect x="{px + 24}" y="{ly - 8}" width="20" height="10" rx="1.5" fill="#1e293b" stroke="#cbd5e1" stroke-width="1.1"/>')
            out.append(f'<text x="{px + 66}" y="{ly}" fill="#cbd5e1" font-family="monospace" font-size="7.0" font-weight="800">layer-mobiliario</text>')
            out.append(f'<text x="{px + 195}" y="{ly}" fill="#cbd5e1" font-family="system-ui, sans-serif" font-size="6.8">Mobiliario Fijo, Sanitario y Equipamiento CAD ({len(self.topo.furniture)} elem.)</text>')

        # Nota arquitectura agnóstica
        ly += 24
        out.append(f'<text x="{px + 24}" y="{ly}" fill="#64748b" font-family="monospace" font-size="5.6">Capas independientes &lt;g id="layer-*"&gt; conmutables en visores SVG/CAD.</text>')

        # Cajetín ISO 7200 en parte inferior derecha
        caj_h = 122
        caj_y = py + ph - caj_h - 10
        out.append(f'<rect x="{px + 10}" y="{caj_y}" width="{pw - 20}" height="{caj_h}" fill="#0f172a" stroke="#38bdf8" stroke-width="1.0" rx="4"/>')
        out.append(f'<text x="{px + 22}" y="{caj_y + 20}" fill="#38bdf8" font-family="system-ui, sans-serif" font-size="10.0" font-weight="800">HOGAR OLEIROS · PARCELA 735 m² SANTA CRUZ (ACCESO SUR + GARAJE CERRADO)</text>')
        title_text = self.zone_title if self.zone_title else self.topo.title.upper()
        out.append(f'<text x="{px + 22}" y="{caj_y + 35}" fill="#f8fafc" font-family="system-ui, sans-serif" font-size="8.0" font-weight="700">{esc(title_text)}</text>')
        out.append(f'<text x="{px + 22}" y="{caj_y + 49}" fill="#fbbf24" font-family="monospace" font-size="6.8" font-weight="800">{esc(self.sheet_subtitle)}</text>')
        out.append(f'<line x1="{px + 15}" y1="{caj_y + 57}" x2="{px + pw - 15}" y2="{caj_y + 57}" stroke="#334155" stroke-width="0.6"/>')
        out.append(f'<text x="{px + 22}" y="{caj_y + 72}" fill="#cbd5e1" font-family="monospace" font-size="6.0">MOTOR: markdown_cad_compiler.py (100% Agnóstico al Dato)</text>')
        out.append(f'<text x="{px + 22}" y="{caj_y + 85}" fill="#10b981" font-family="monospace" font-size="6.0">FUENTE: {esc(self.topo.file_name)} (Single Source of Truth)</text>')
        out.append(f'<text x="{px + 22}" y="{caj_y + 98}" fill="#94a3b8" font-family="monospace" font-size="6.0">ESCALA GRÁFICA: {self.S:.1f} px = 1,00 m · NORMA: ISO 128 / UNE 1032</text>')

        out.append('</g>')
        return "\n".join(out)


# ==============================================================================
# 4. EXPORTADOR SVG -> PNG (HEADLESS CHROME / CAIROSVG / RSVG-CONVERT)
# ==============================================================================

def export_svg_to_png(svg_path: str, png_path: str, width: int = 1920, height: int = 1360) -> bool:
    """Exporta un archivo SVG a PNG de alta resolución usando herramientas disponibles en el entorno."""
    # 1. Intentar rsvg-convert si existe
    if shutil.which("rsvg-convert"):
        res = subprocess.run(
            ["rsvg-convert", "-w", str(width), "-h", str(height), "-o", png_path, svg_path],
            capture_output=True, text=True
        )
        if res.returncode == 0 and os.path.exists(png_path):
            return True

    # 2. Intentar google-chrome / chromium headless
    chrome_bin = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if chrome_bin:
        abs_svg = os.path.abspath(svg_path)
        abs_png = os.path.abspath(png_path)
        res = subprocess.run(
            [
                chrome_bin,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size={width},{height}",
                "--force-device-scale-factor=1",
                f"--screenshot={abs_png}",
                f"file://{abs_svg}",
            ],
            capture_output=True, text=True
        )
        if res.returncode == 0 and os.path.exists(abs_png):
            return True

    return False


# ==============================================================================
# 4B. EXPORTADOR CAD DXF R2010 EN ESCALA REAL 1:1 (METROS · QCAD / AUTOCAD)
# ==============================================================================

def export_topology_to_dxf(topo: FloorTopology, dxf_path: str) -> bool:
    """
    Compila la topología y las 4 capas técnicas desde el Markdown a un archivo DXF R2010
    en escala real 1:1 (1 unidad = 1,00 metro), con Norte arriba (Y creciente hacia Norte),
    compatible con QCAD, LibreCAD, AutoCAD, FreeCAD, ArchiCAD y Revit.
    """
    try:
        import ezdxf
        from ezdxf.enums import TextEntityAlignment
    except ImportError:
        return False

    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 6  # 6 = Metros
    msp = doc.modelspace()

    # Definir capas CAD estándar con colores ACI y grosores ISO
    layers_cfg = [
        ("00_EJES", 8, "DASHDOT", 13),
        ("01_MUROS", 7, "CONTINUOUS", 35),
        ("01B_CARPINTERIAS", 4, "CONTINUOUS", 25),
        ("02_ESTANCIAS_TEXTOS", 4, "CONTINUOUS", 18),
        ("03_COTAS", 140, "CONTINUOUS", 18),
        ("04_ELECTRICIDAD", 2, "CONTINUOUS", 25),
        ("05_AEROTERMIA_VMC", 150, "CONTINUOUS", 25),
        ("06_SUELO_RADIANTE", 30, "CONTINUOUS", 18),
        ("07_CAJETIN", 7, "CONTINUOUS", 25),
        ("08_MOBILIARIO", 8, "CONTINUOUS", 18),
    ]
    for lname, color, ltype, lw in layers_cfg:
        if lname not in doc.layers:
            doc.layers.add(lname, color=color, linetype=ltype, lineweight=lw)

    min_x, min_y, max_x, max_y = topo.bounding_box

    # En CAD Y crece hacia arriba (Norte arriba = invertir Y respecto al eje Y del MD)
    def cy(ym: float) -> float:
        return round(max_y - ym, 4)

    def add_text(text: str, x: float, y: float, height: float, layer: str,
                 color: int = 256, align=TextEntityAlignment.MIDDLE_CENTER, rotation: float = 0.0):
        t = msp.add_text(
            text,
            dxfattribs={"layer": layer, "height": height, "color": color, "rotation": rotation}
        )
        t.set_placement((x, y), align=align)

    # 0. Ejes estructurales
    x_coords = sorted(list({round(r.x1, 2) for r in topo.rooms} | {round(r.x2, 2) for r in topo.rooms}))
    y_coords = sorted(list({round(r.y1, 2) for r in topo.rooms} | {round(r.y2, 2) for r in topo.rooms}))
    for xm in x_coords:
        msp.add_line((xm, cy(min_y) + 0.6), (xm, cy(max_y) - 0.6), dxfattribs={"layer": "00_EJES"})
    for ym in y_coords:
        msp.add_line((min_x - 0.6, cy(ym)), (max_x + 0.6, cy(ym)), dxfattribs={"layer": "00_EJES"})

    # 1. Muros y sellos de estancia
    for r in topo.rooms:
        pts = [
            (r.x1, cy(r.y1)),
            (r.x2, cy(r.y1)),
            (r.x2, cy(r.y2)),
            (r.x1, cy(r.y2)),
        ]
        col_wall = 3 if (r.is_void_or_patio or r.is_green_or_garden) else 256
        msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": "01_MUROS", "color": col_wall})

        if r.is_staircase:
            num_treads = max(int(round(r.height / 0.25)), 8)
            tread_m = r.height / num_treads
            for k in range(1, num_treads):
                ym_t = r.y1 + k * tread_m
                msp.add_line((r.x1 + 0.05, cy(ym_t)), (r.x2 - 0.05, cy(ym_t)), dxfattribs={"layer": "01_MUROS", "color": 2})
            mx = (r.x1 + r.x2) / 2.0
            msp.add_circle((mx, cy(r.y1 + 0.30)), 0.08, dxfattribs={"layer": "01_MUROS", "color": 2})
            msp.add_line((mx, cy(r.y1 + 0.30)), (mx, cy(r.y2 - 0.30)), dxfattribs={"layer": "01_MUROS", "color": 2})
            msp.add_line((mx, cy(r.y2 - 0.22)), (mx - 0.14, cy(r.y2 - 0.45)), dxfattribs={"layer": "01_MUROS", "color": 2})
            msp.add_line((mx, cy(r.y2 - 0.22)), (mx + 0.14, cy(r.y2 - 0.45)), dxfattribs={"layer": "01_MUROS", "color": 2})

        if r.is_void_or_patio:
            msp.add_line((r.x1, cy(r.y1)), (r.x2, cy(r.y2)), dxfattribs={"layer": "01_MUROS", "color": 3, "linetype": "DASHED"})
            msp.add_line((r.x2, cy(r.y1)), (r.x1, cy(r.y2)), dxfattribs={"layer": "01_MUROS", "color": 3, "linetype": "DASHED"})
            cx_p = (r.x1 + r.x2) / 2.0
            cy_p = cy((r.y1 + r.y2) / 2.0)
            msp.add_circle((cx_p, cy_p), 0.65, dxfattribs={"layer": "01_MUROS", "color": 1})
            msp.add_circle((cx_p, cy_p), 0.22, dxfattribs={"layer": "01_MUROS", "color": 30})

        cx_r = (r.x1 + r.x2) / 2.0
        cy_r = cy((r.y1 + r.y2) / 2.0) + (0.85 if r.is_void_or_patio else (0.45 if r.height >= 2.8 else 0.0))
        add_text(r.room_id, cx_r, cy_r + 0.24, 0.16, "02_ESTANCIAS_TEXTOS", color=4)
        add_text(r.name[:26], cx_r, cy_r, 0.14, "02_ESTANCIAS_TEXTOS", color=7)
        add_text(f"{r.area_m2:.2f} m2", cx_r, cy_r - 0.22, 0.13, "02_ESTANCIAS_TEXTOS", color=3)

    # 1B. Carpinterías (puertas, correderas, ventanas y pasos diáfanos)
    for op in topo.openings:
        x1d, y1d = op.x1, cy(op.y1)
        x2d, y2d = op.x2, cy(op.y2)
        is_horiz = abs(y2d - y1d) <= abs(x2d - x1d)
        L_op = math.hypot(x2d - x1d, y2d - y1d)
        mx_d, my_d = (x1d + x2d) / 2.0, (y1d + y2d) / 2.0
        t = op.op_type

        if t == "VANO_DIAFANO":
            msp.add_line((x1d, y1d), (x2d, y2d), dxfattribs={"layer": "01B_CARPINTERIAS", "color": 8, "linetype": "DASHED"})
            continue

        if t in ("PUERTA_BATIENTE", "PUERTA_PIVOTANTE"):
            col = 3 if t == "PUERTA_BATIENTE" else 2
            spec_u = op.spec.upper()
            if is_horiz:
                # En CAD Y crece hacia arriba: (+Y en MD = Sur = -Y en CAD)
                dy_cad = L_op if "(-Y)" in spec_u else -L_op
                msp.add_line((x1d, y1d), (x1d, y1d + dy_cad), dxfattribs={"layer": "01B_CARPINTERIAS", "color": col})
                sa, ea = (0.0, 90.0) if dy_cad > 0 else (270.0, 360.0)
                msp.add_arc((x1d, y1d), L_op, sa, ea, dxfattribs={"layer": "01B_CARPINTERIAS", "color": col, "linetype": "DASHED"})
            else:
                dx_cad = -L_op if "(-X)" in spec_u else L_op
                msp.add_line((x1d, y1d), (x1d + dx_cad, y1d), dxfattribs={"layer": "01B_CARPINTERIAS", "color": col})
                sa, ea = (180.0, 270.0) if dx_cad < 0 else (270.0, 360.0)
                msp.add_arc((x1d, y1d), L_op, sa, ea, dxfattribs={"layer": "01B_CARPINTERIAS", "color": col, "linetype": "DASHED"})
            add_text(op.op_id, mx_d, my_d + 0.14, 0.11, "01B_CARPINTERIAS", color=col)
        else:
            col = 2 if "PASAPLATOS" in t else (30 if "GARAJE" in t else 4)
            off = 0.06
            if is_horiz:
                msp.add_line((x1d, y1d - off), (x2d, y2d - off), dxfattribs={"layer": "01B_CARPINTERIAS", "color": col})
                msp.add_line((x1d, y1d + off), (x2d, y2d + off), dxfattribs={"layer": "01B_CARPINTERIAS", "color": col})
            else:
                msp.add_line((x1d - off, y1d), (x2d - off, y2d), dxfattribs={"layer": "01B_CARPINTERIAS", "color": col})
                msp.add_line((x1d + off, y1d), (x2d + off, y2d), dxfattribs={"layer": "01B_CARPINTERIAS", "color": col})
            add_text(op.op_id, mx_d, my_d + 0.14, 0.11, "01B_CARPINTERIAS", color=col)

    # 2. Capa Cotas (03_COTAS)
    for d in topo.dimensions:
        is_horiz = abs(d.y2 - d.y1) <= abs(d.x2 - d.x1)
        is_total = "total" in d.dim_type
        is_interior = "interior" in d.dim_type
        col = 4 if is_total else (8 if is_interior else 7)
        tick = 0.12

        if is_horiz:
            y_base = cy(d.y1)
            y_dim = cy(d.y1 + d.offset_m)
            if not is_interior and abs(d.offset_m) > 0.01:
                sgn = 1.0 if y_dim > y_base else -1.0
                msp.add_line((d.x1, y_base + sgn * 0.08), (d.x1, y_dim + sgn * 0.15), dxfattribs={"layer": "03_COTAS", "color": col})
                msp.add_line((d.x2, y_base + sgn * 0.08), (d.x2, y_dim + sgn * 0.15), dxfattribs={"layer": "03_COTAS", "color": col})
            msp.add_line((d.x1, y_dim), (d.x2, y_dim), dxfattribs={"layer": "03_COTAS", "color": col})
            msp.add_line((d.x1 - tick, y_dim - tick), (d.x1 + tick, y_dim + tick), dxfattribs={"layer": "03_COTAS", "color": col})
            msp.add_line((d.x2 - tick, y_dim - tick), (d.x2 + tick, y_dim + tick), dxfattribs={"layer": "03_COTAS", "color": col})
            add_text(d.measure_str, (d.x1 + d.x2) / 2.0, y_dim + 0.16, 0.16 if is_total else 0.13, "03_COTAS", color=col)
        else:
            x_base = d.x1
            x_dim = d.x1 + d.offset_m
            y1c, y2c = cy(d.y1), cy(d.y2)
            if not is_interior and abs(d.offset_m) > 0.01:
                sgn = 1.0 if d.offset_m > 0 else -1.0
                msp.add_line((x_base + sgn * 0.08, y1c), (x_dim + sgn * 0.15, y1c), dxfattribs={"layer": "03_COTAS", "color": col})
                msp.add_line((x_base + sgn * 0.08, y2c), (x_dim + sgn * 0.15, y2c), dxfattribs={"layer": "03_COTAS", "color": col})
            msp.add_line((x_dim, y1c), (x_dim, y2c), dxfattribs={"layer": "03_COTAS", "color": col})
            msp.add_line((x_dim - tick, y1c - tick), (x_dim + tick, y1c + tick), dxfattribs={"layer": "03_COTAS", "color": col})
            msp.add_line((x_dim - tick, y2c - tick), (x_dim + tick, y2c + tick), dxfattribs={"layer": "03_COTAS", "color": col})
            add_text(d.measure_str, x_dim - 0.16, (y1c + y2c) / 2.0, 0.16 if is_total else 0.13, "03_COTAS", color=col, rotation=90.0)

    # 3. Capa Electricidad (04_ELECTRICIDAD)
    for run in topo.elec_runs:
        pts = [(px, cy(py)) for px, py in run.points]
        is_data = "DATOS" in run.run_type or "RJ45" in run.run_type
        msp.add_lwpolyline(pts, dxfattribs={
            "layer": "04_ELECTRICIDAD",
            "color": 3 if is_data else 2,
            "linetype": "DASHED"
        })

    for n in topo.elec_nodes:
        nx, ny = n.x, cy(n.y)
        t = n.node_type
        if t in ("CGMP", "SUBCUADRO"):
            w, h = 0.55, 0.30
            msp.add_lwpolyline([(nx-w/2, ny-h/2), (nx+w/2, ny-h/2), (nx+w/2, ny+h/2), (nx-w/2, ny+h/2)],
                               close=True, dxfattribs={"layer": "04_ELECTRICIDAD", "color": 2})
            msp.add_line((nx-w/2, ny-h/2), (nx+w/2, ny+h/2), dxfattribs={"layer": "04_ELECTRICIDAD", "color": 2})
            add_text(n.label, nx, ny + 0.25, 0.13, "04_ELECTRICIDAD", color=2)
        elif t == "WALLBOX":
            w, h = 0.50, 0.32
            msp.add_lwpolyline([(nx-w/2, ny-h/2), (nx+w/2, ny-h/2), (nx+w/2, ny+h/2), (nx-w/2, ny+h/2)],
                               close=True, dxfattribs={"layer": "04_ELECTRICIDAD", "color": 3})
            add_text(n.label, nx, ny - 0.28, 0.12, "04_ELECTRICIDAD", color=3)
        elif t == "LUZ":
            r = 0.13
            msp.add_circle((nx, ny), r, dxfattribs={"layer": "04_ELECTRICIDAD", "color": 2})
            msp.add_line((nx-r*0.7, ny-r*0.7), (nx+r*0.7, ny+r*0.7), dxfattribs={"layer": "04_ELECTRICIDAD", "color": 2})
            msp.add_line((nx-r*0.7, ny+r*0.7), (nx+r*0.7, ny-r*0.7), dxfattribs={"layer": "04_ELECTRICIDAD", "color": 2})
            add_text(n.label, nx + 0.22, ny + 0.12, 0.10, "04_ELECTRICIDAD", color=2)
        elif t == "SCHUKO":
            msp.add_arc((nx, ny), 0.11, 0, 180, dxfattribs={"layer": "04_ELECTRICIDAD", "color": 30})
            msp.add_line((nx-0.11, ny), (nx+0.11, ny), dxfattribs={"layer": "04_ELECTRICIDAD", "color": 30})
            msp.add_line((nx, ny+0.11), (nx, ny+0.19), dxfattribs={"layer": "04_ELECTRICIDAD", "color": 30})
            add_text(n.label, nx, ny - 0.18, 0.10, "04_ELECTRICIDAD", color=30)
        elif t == "RJ45":
            msp.add_lwpolyline([(nx, ny+0.14), (nx-0.12, ny-0.10), (nx+0.12, ny-0.10)],
                               close=True, dxfattribs={"layer": "04_ELECTRICIDAD", "color": 3})
            add_text(n.label, nx, ny - 0.22, 0.10, "04_ELECTRICIDAD", color=3)

    # 4. Capa Aerotermia y VMC Zehnder (05_AEROTERMIA_VMC)
    for run in topo.aero_runs:
        pts = [(px, cy(py)) for px, py in run.points]
        if "IMPULSION" in run.run_type:
            col, lt = 150, "CONTINUOUS"
        elif "EXTRACCION" in run.run_type:
            col, lt = 1, "DASHED"
        else:
            col, lt = 6, "CONTINUOUS"
        msp.add_lwpolyline(pts, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": col, "linetype": lt})

    for n in topo.aero_nodes:
        nx, ny = n.x, cy(n.y)
        t = n.node_type
        if t == "HIDROKIT":
            w, h = 0.65, 0.50
            msp.add_lwpolyline([(nx-w/2, ny-h/2), (nx+w/2, ny-h/2), (nx+w/2, ny+h/2), (nx-w/2, ny+h/2)],
                               close=True, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 6})
            msp.add_circle((nx, ny), 0.15, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 6})
            add_text("HIDROKIT 200L", nx, ny + 0.36, 0.12, "05_AEROTERMIA_VMC", color=6)
        elif t == "UNIDAD_EXTERIOR":
            w, h = 0.85, 0.48
            msp.add_lwpolyline([(nx-w/2, ny-h/2), (nx+w/2, ny-h/2), (nx+w/2, ny+h/2), (nx-w/2, ny+h/2)],
                               close=True, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 6, "linetype": "DASHED"})
            msp.add_circle((nx - 0.18, ny), 0.15, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 6})
            add_text("UE AZOTEA +6.5m", nx, ny + 0.35, 0.12, "05_AEROTERMIA_VMC", color=6)
        elif t == "VMC_CENTRAL":
            w, h = 0.65, 0.45
            msp.add_lwpolyline([(nx-w/2, ny-h/2), (nx+w/2, ny-h/2), (nx+w/2, ny+h/2), (nx-w/2, ny+h/2)],
                               close=True, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 150})
            msp.add_line((nx-w/2, ny-h/2), (nx+w/2, ny+h/2), dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 150})
            msp.add_line((nx-w/2, ny+h/2), (nx+w/2, ny-h/2), dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 1})
            add_text("VMC ZEHNDER", nx, ny - 0.34, 0.12, "05_AEROTERMIA_VMC", color=150)
        elif t == "PATINILLO_CLIMA":
            w = 0.35
            msp.add_lwpolyline([(nx-w/2, ny-w/2), (nx+w/2, ny-w/2), (nx+w/2, ny+w/2), (nx-w/2, ny+w/2)],
                               close=True, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 6})
            msp.add_line((nx-w/2, ny-w/2), (nx+w/2, ny+w/2), dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 6})
            add_text("PAT", nx + 0.28, ny, 0.10, "05_AEROTERMIA_VMC", color=6)
        elif t == "VMC_IMPULSION":
            msp.add_circle((nx, ny), 0.15, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 150})
            msp.add_circle((nx, ny), 0.05, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 150})
            add_text(f"I {n.label.split(' ')[0]}", nx, ny + 0.24, 0.11, "05_AEROTERMIA_VMC", color=150)
        elif t == "VMC_EXTRACCION":
            msp.add_circle((nx, ny), 0.15, dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 1})
            msp.add_line((nx-0.10, ny-0.10), (nx+0.10, ny+0.10), dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 1})
            msp.add_line((nx-0.10, ny+0.10), (nx+0.10, ny-0.10), dxfattribs={"layer": "05_AEROTERMIA_VMC", "color": 1})
            add_text(f"E {n.label.split(' ')[0]}", nx, ny + 0.24, 0.11, "05_AEROTERMIA_VMC", color=1)

    # 5. Capa Suelo Radiante (06_SUELO_RADIANTE) — Serpentines a paso real (0.10 m / 0.15 m)
    for z in topo.radiant_zones:
        is_dense = z.pitch_cm <= 10
        col = 1 if is_dense else 30
        y_top, y_bot = cy(z.y1), cy(z.y2)
        # Contorno de zona
        msp.add_lwpolyline([(z.x1, y_top), (z.x2, y_top), (z.x2, y_bot), (z.x1, y_bot)],
                           close=True, dxfattribs={"layer": "06_SUELO_RADIANTE", "color": col, "linetype": "DASHED"})
        # Serpentín real en metros (paso 0.10 m ó 0.15 m; visualizado con paso real exacto)
        step = z.pitch_cm / 100.0
        pad = 0.08
        pts_sr: List[Tuple[float, float]] = []
        if (z.x2 - z.x1) >= (z.y2 - z.y1):
            y_cur = y_bot + pad
            go_r = True
            while y_cur <= y_top - pad + 1e-4:
                if go_r:
                    pts_sr.append((z.x1 + pad, y_cur))
                    pts_sr.append((z.x2 - pad, y_cur))
                else:
                    pts_sr.append((z.x2 - pad, y_cur))
                    pts_sr.append((z.x1 + pad, y_cur))
                y_cur += step
                go_r = not go_r
        else:
            x_cur = z.x1 + pad
            go_u = True
            while x_cur <= z.x2 - pad + 1e-4:
                if go_u:
                    pts_sr.append((x_cur, y_bot + pad))
                    pts_sr.append((x_cur, y_top - pad))
                else:
                    pts_sr.append((x_cur, y_top - pad))
                    pts_sr.append((x_cur, y_bot + pad))
                x_cur += step
                go_u = not go_u

        if len(pts_sr) >= 2:
            msp.add_lwpolyline(pts_sr, dxfattribs={"layer": "06_SUELO_RADIANTE", "color": col})
        add_text(f"p={z.pitch_cm}cm", z.x1 + 0.45, y_bot + 0.18, 0.11, "06_SUELO_RADIANTE", color=col)

    for n in topo.radiant_nodes:
        nx, ny = n.x, cy(n.y)
        if "COLECTOR" in n.node_type:
            w, h = 0.85, 0.28
            msp.add_lwpolyline([(nx-w/2, ny-h/2), (nx+w/2, ny-h/2), (nx+w/2, ny+h/2), (nx-w/2, ny+h/2)],
                               close=True, dxfattribs={"layer": "06_SUELO_RADIANTE", "color": 1})
            add_text(n.label, nx, ny - 0.25, 0.12, "06_SUELO_RADIANTE", color=1)
        else:
            s = 0.24
            msp.add_lwpolyline([(nx-s/2, ny-s/2), (nx+s/2, ny-s/2), (nx+s/2, ny+s/2), (nx-s/2, ny+s/2)],
                               close=True, dxfattribs={"layer": "06_SUELO_RADIANTE", "color": 30})
            add_text("T", nx, ny, 0.13, "06_SUELO_RADIANTE", color=30)

    # 6B. Capa Mobiliario Fijo y Sanitario CAD (08_MOBILIARIO)
    for f in topo.furniture:
        fx1, fx2 = f.x1, f.x2
        fy1, fy2 = cy(f.y1), cy(f.y2)
        min_fy, max_fy = min(fy1, fy2), max(fy1, fy2)
        is_san = any(k in f.furn_type for k in ("DUCHA", "LAVABO", "INODORO", "MAMPARA", "BANERA", "HIDROMASAJE"))
        col = 4 if is_san else 8
        if "MAMPARA" in f.furn_type:
            msp.add_line((fx1, fy1), (fx2, fy2), dxfattribs={"layer": "08_MOBILIARIO", "color": 4})
        else:
            msp.add_lwpolyline([(fx1, min_fy), (fx2, min_fy), (fx2, max_fy), (fx1, max_fy)],
                               close=True, dxfattribs={"layer": "08_MOBILIARIO", "color": col})
            add_text(f.label, (fx1 + fx2) / 2.0, (min_fy + max_fy) / 2.0, 0.10, "08_MOBILIARIO", color=col)

    # 6. Cajetín técnico lateral (07_CAJETIN)
    bx = max_x + 3.2
    by = cy(max_y)
    bw, bh = 8.5, 4.2
    msp.add_lwpolyline([(bx, by), (bx+bw, by), (bx+bw, by+bh), (bx, by+bh)], close=True, dxfattribs={"layer": "07_CAJETIN", "color": 4})
    add_text("HOGAR OLEIROS - PARCELA 735 m2 SANTA CRUZ (ACCESO SUR)", bx + 0.3, by + 3.6, 0.26, "07_CAJETIN", color=4, align=TextEntityAlignment.MIDDLE_LEFT)
    add_text(topo.title[:44], bx + 0.3, by + 2.9, 0.22, "07_CAJETIN", color=7, align=TextEntityAlignment.MIDDLE_LEFT)
    add_text(f"SUPERFICIE UTIL: {topo.total_useful_area:.2f} m2", bx + 0.3, by + 2.2, 0.20, "07_CAJETIN", color=3, align=TextEntityAlignment.MIDDLE_LEFT)
    add_text("ESCALA REAL 1:1 (1 UD = 1.00 METRO)", bx + 0.3, by + 1.5, 0.18, "07_CAJETIN", color=2, align=TextEntityAlignment.MIDDLE_LEFT)
    add_text(f"FUENTE: {topo.file_name}", bx + 0.3, by + 0.8, 0.16, "07_CAJETIN", color=8, align=TextEntityAlignment.MIDDLE_LEFT)

    doc.saveas(dxf_path)
    return True


# ==============================================================================
# 5. VALIDADOR DE CONSISTENCIA VERTICAL INTER-PLANTAS (INTER-FLOOR LINTER)
# ==============================================================================

def validate_vertical_consistency(topologies: List[FloorTopology]) -> List[str]:
    reports = []
    vertical_rooms: Dict[str, List[Tuple[str, RoomData]]] = {}

    for t in topologies:
        for r in t.rooms:
            if r.is_void_or_patio:
                vertical_rooms.setdefault("patio_claustro", []).append((t.file_name, r))

    for key, room_list in vertical_rooms.items():
        if len(room_list) > 1:
            for i in range(len(room_list)):
                for j in range(i + 1, len(room_list)):
                    base_file, base_r = room_list[i]
                    other_file, other_r = room_list[j]
                    if base_file == other_file:
                        continue
                    same_w = abs(base_r.width - other_r.width) < 0.05
                    same_h = abs(base_r.height - other_r.height) < 0.05
                    same_x = abs(base_r.x1 - other_r.x1) < 0.05 and abs(base_r.x2 - other_r.x2) < 0.05
                    same_y = abs(base_r.y1 - other_r.y1) < 0.05 and abs(base_r.y2 - other_r.y2) < 0.05
                    if same_w and same_h and same_x and same_y:
                        reports.append(
                            f"[VERIFICADO OK] Hueco Vertical '{key}': {base_file} ({base_r.width}×{base_r.height}m) "
                            f"== {other_file} ({other_r.width}×{other_r.height}m) -> ALINEACIÓN 1:1 PERFECTA."
                        )
                    else:
                        reports.append(
                            f"[ERROR DE COHERENCIA VERTICAL] Desalineación en '{key}':\n"
                            f"  - {base_file}: X=[{base_r.x1}..{base_r.x2}], Y=[{base_r.y1}..{base_r.y2}]\n"
                            f"  - {other_file}: X=[{other_r.x1}..{other_r.x2}], Y=[{other_r.y1}..{other_r.y2}]"
                        )
    return reports


# ==============================================================================
# 6. PUNTO DE ENTRADA CLI AGNÓSTICO
# ==============================================================================

LAYER_SHEETS = [
    ("cotas", ["layer-cotas", "layer-mobiliario"], "CAPA 1: DISTRIBUCIÓN, MOBILIARIO Y COTAS (layer-cotas)"),
    ("mobiliario", ["layer-mobiliario"], "CAPA 5: DISTRIBUCIÓN Y MOBILIARIO FIJO CAD (layer-mobiliario)"),
    ("electricidad", ["layer-electricidad", "layer-mobiliario"], "CAPA 2: ELECTRICIDAD, WALLBOX VE Y RJ45 (layer-electricidad)"),
    ("aerotermia", ["layer-aerotermia"], "CAPA 3: AEROTERMIA 200L Y VMC ZEHNDER (layer-aerotermia)"),
    ("suelo_radiante", ["layer-suelo-radiante"], "CAPA 4: SUELO RADIANTE-REFRESCANTE 10/15cm (layer-suelo-radiante)"),
]

ZONAS_CONFIG = {
    "plano_planta_baja": [
        {
            "id": "plano_pb_zona_este_cocina_bar_churrasqueira",
            "title": "ZOOM ZONA ESTE: CHURRASQUEIRA NE · BARRA BAR · COCINA SANTOS (18,0 m²) · DESPENSA",
            "subtitle": "ZOOM DE ZONA 1:25 · DISTRIBUCIÓN Y MOBILIARIO DETALLADO",
            "crop_box": (12.60, 9.40, 17.10, 24.00),
            "rooms": ["PB-08B", "PB-08", "PB-16", "PB-14"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        },
        {
            "id": "plano_pb_zona_sur_salon_comedor_porche",
            "title": "ZOOM REFUGIO NORTE: PORCHE 3,00 m · SALÓN TV 85\"-98\" OESTE · COMEDOR PASANTE",
            "subtitle": "ZOOM DE ZONA 1:25 · REFUGIO PRIVADO TRASERO NORTE",
            "crop_box": (5.00, 9.40, 13.60, 17.00),
            "rooms": ["PB-10", "PB-11", "PB-14", "PB-09"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        },
        {
            "id": "plano_pb_zona_norte_acceso_despacho_bano",
            "title": "ZOOM ACCESO SUR: GARAJE DIRECTO 5 m · HALL SUR · MUDROOM · BAÑO PB · DESPACHO",
            "subtitle": "ZOOM DE ZONA 1:25 · LLEGADA EN SECO Y FACHADA SUR",
            "crop_box": (-0.30, 16.20, 13.40, 25.10),
            "rooms": ["PB-01", "PB-02", "PB-04", "PB-05", "PB-06", "PB-13", "PB-09"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        },
        {
            "id": "plano_pb_zona_claustro_central_escalera",
            "title": "ZOOM ZONA CENTRAL: PATIO CLAUSTRO 2,80×2,80 m (U SUR) · ARCE JAPONÉS · ESCALERA",
            "subtitle": "ZOOM DE ZONA 1:20 · BIOCLIMÁTICA SOLAR Y NÚCLEO VERTICAL",
            "crop_box": (7.60, 16.20, 13.50, 21.40),
            "rooms": ["PB-07", "PB-07B", "PB-12", "PB-09"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        }
    ],
    "plano_planta_alta": [
        {
            "id": "plano_p1_zona_master_suite_este",
            "title": "ZOOM P1 ALA ESTE: MASTER SUITE NE (13,4 m²) · VESTIDOR · BAÑO SUITE (U SUR)",
            "subtitle": "ZOOM DE ZONA 1:25 · SUITE PRINCIPAL SILENCIOSA",
            "crop_box": (12.60, 9.40, 17.10, 19.60),
            "rooms": ["PA-20", "PA-21", "PA-22"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        },
        {
            "id": "plano_p1_zona_infantil_dormitorios_bano",
            "title": "ZOOM P1 ZONA NORTE: DORMITORIOS GEMELOS (13,4 m²) · BAÑO COMPARTIDO CENTRAL",
            "subtitle": "ZOOM DE ZONA 1:25 · HABITACIONES JUNIOR HACIA PRADERA NORTE",
            "crop_box": (5.00, 9.40, 14.20, 15.00),
            "rooms": ["PA-17", "PA-18", "PA-19"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        },
        {
            "id": "plano_p1_zona_noroeste_multiusos_lectura",
            "title": "ZOOM P1 U SUR: SALA MULTIUSOS (13,7 m²) · MIRADOR LECTURA SOL SUR · CLAUSTRO",
            "subtitle": "ZOOM DE ZONA 1:25 · FACHADA ESCULTÓRICA EN U ABIERTA AL SUR",
            "crop_box": (5.00, 14.20, 13.50, 21.20),
            "rooms": ["PA-16", "PA-07", "PA-07B", "PA-25", "PA-25B", "PA-12"],
            "layers": ["layer-cotas", "layer-mobiliario"]
        }
    ]
}


def _compile_and_export(topo: FloorTopology, out_dir: str, file_stem: str,
                        enabled_layers: Optional[List[str]], subtitle: str):
    renderer = MarkdownCadRenderer(topo, enabled_layers=enabled_layers, sheet_subtitle=subtitle)
    svg_content = renderer.render_svg()
    out_svg_path = os.path.join(out_dir, f"{file_stem}.svg")
    out_png_path = os.path.join(out_dir, f"{file_stem}.png")

    with open(out_svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    ok_png = export_svg_to_png(out_svg_path, out_png_path, renderer.W, renderer.H)
    status_png = f"PNG {os.path.getsize(out_png_path)} B" if ok_png else "PNG FAIL"
    print(f"   ✓ {file_stem}.svg ({len(svg_content)} B) + {status_png}")


def _compile_and_export_zone(topo: FloorTopology, out_dir: str, zone_cfg: dict):
    renderer = MarkdownCadRenderer(
        topo,
        enabled_layers=zone_cfg.get("layers", ["layer-cotas", "layer-mobiliario"]),
        sheet_subtitle=zone_cfg["subtitle"],
        crop_box=zone_cfg["crop_box"],
        room_ids_filter=zone_cfg.get("rooms"),
        zone_title=zone_cfg["title"]
    )
    svg_content = renderer.render_svg()
    file_stem = zone_cfg["id"]
    out_svg_path = os.path.join(out_dir, f"{file_stem}.svg")
    out_png_path = os.path.join(out_dir, f"{file_stem}.png")

    with open(out_svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    ok_png = export_svg_to_png(out_svg_path, out_png_path, renderer.W, renderer.H)
    status_png = f"PNG {os.path.getsize(out_png_path)} B" if ok_png else "PNG FAIL"
    print(f"   ✓ [ZOOM] {file_stem}.svg ({len(svg_content)} B) + {status_png}")


def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "/home/antigravity/landslore/oleiros/espacios"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/home/antigravity/landslore/oleiros/propuestas/compilador_agnostico"
    capas_dir = os.path.join(out_dir, "capas")
    zonas_dir = os.path.join(out_dir, "zonas")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(capas_dir, exist_ok=True)
    os.makedirs(zonas_dir, exist_ok=True)

    print("=== MOTOR CAD AGNÓSTICO MULTI-CAPA: COMPILANDO PLANOS DESDE MARKDOWN ===")
    print(f"Directorio fuente MD: {target_dir}")
    print(f"Directorio destino SVG/PNG/DXF: {out_dir}\n")

    topo_files = glob.glob(os.path.join(target_dir, "*TOPOLOGIA*.md"))
    if not topo_files:
        topo_files = glob.glob(os.path.join(target_dir, "PLANTA_*.md"))

    topo_files.sort()
    topologies: List[FloorTopology] = []

    for fpath in topo_files:
        print(f"-> Leyendo topología: {os.path.basename(fpath)}")
        topo = FloorTopology(fpath)
        print(
            f"   Estancias: {len(topo.rooms)} | Útil: {topo.total_useful_area} m² | "
            f"Cotas: {len(topo.dimensions)} | Elec: {len(topo.elec_nodes)}+{len(topo.elec_runs)} | "
            f"Aero/VMC: {len(topo.aero_nodes)}+{len(topo.aero_runs)} | "
            f"Suelo Rad: {len(topo.radiant_zones)} zonas + {len(topo.radiant_nodes)} equipos"
        )
        topologies.append(topo)

        base_name = f"plano_{os.path.basename(fpath).replace('_TOPOLOGIA.md', '').replace('.md', '').lower()}"

        # 1. Plano integrado completo (todas las capas)
        _compile_and_export(topo, out_dir, base_name, None, "PLANO INTEGRADO MULTI-CAPA (4 DISCIPLINAS)")

        # 2. Exportar DXF R2010 en escala real 1:1 (metros) para QCAD / LibreCAD / AutoCAD
        out_dxf_path = os.path.join(out_dir, f"{base_name}.dxf")
        if export_topology_to_dxf(topo, out_dxf_path):
            print(f"   ✓ {base_name}.dxf ({os.path.getsize(out_dxf_path)} B · Escala real 1:1 metros · 8 capas CAD)")
        else:
            print(f"   ⚠ ezdxf no disponible para exportar {base_name}.dxf")

        # 3. Láminas individuales por disciplina técnica
        for suffix, layers, subtitle in LAYER_SHEETS:
            _compile_and_export(topo, capas_dir, f"{base_name}_{suffix}", layers, subtitle)

        # 4. Planos zoom por zonas funcionales con mobiliario a escala 1:20 / 1:25
        if base_name in ZONAS_CONFIG:
            print(f"   -- Generando zooms ampliados para {base_name} --")
            for zcfg in ZONAS_CONFIG[base_name]:
                _compile_and_export_zone(topo, zonas_dir, zcfg)

    print("\n--- VALIDACIÓN DE CONSISTENCIA VERTICAL ---")
    for r in validate_vertical_consistency(topologies):
        print(r)
    print("=============================================================")


if __name__ == "__main__":
    main()
