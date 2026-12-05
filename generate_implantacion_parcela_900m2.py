#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_implantacion_parcela_900m2.py
======================================
Genera el plano vectorial CAD de Implantación y Segregación de Parcela
(1.300 m² matriz -> 400 m² segregada NO + 900 m² parcela principal)
con acceso Oeste, demoliciones, retranqueos, vivienda B+1 + Garaje Cerrado,
piscina y pantalla vegetal Sur.
"""

import os
import math
import shutil
import subprocess
from typing import List, Tuple


def vec(length: float, az_deg: float) -> Tuple[float, float]:
    r = math.radians(az_deg)
    return (length * math.sin(r), length * math.cos(r))


def poly_area(poly: List[Tuple[float, float]]) -> float:
    return 0.5 * abs(sum(
        poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
        for i in range(len(poly))
    ))


from markdown_cad_compiler import export_svg_to_png


def build_site_plan():
    # 1. Polígono calibrado exacto ~1.301 m² con las 5 cotas reales de la parcela
    #    Norte hacia arriba (+Y en coordenadas mundo; se invierte en SVG)
    az_w, az_nw, az_ne = 5.0, 40.0, 110.0
    x1, y1 = vec(25.21, az_w)
    x2, y2 = vec(16.48, az_nw)
    x3, y3 = vec(46.97, az_ne)
    dx, dy = -(x1 + x2 + x3), -(y1 + y2 + y3)
    d = math.hypot(dx, dy)
    a, b = 32.40, 30.62
    cos_alpha = (d * d + a * a - b * b) / (2.0 * d * a)
    alpha = math.acos(cos_alpha)
    base_angle = math.atan2(dx, dy)
    az_se = math.degrees(base_angle - alpha) % 360.0
    x4, y4 = vec(a, az_se)

    P0 = (0.0, 0.0)                                # SW esquina calle
    P1 = (x1, y1)                                  # NW esquina calle (25,21 m)
    P2 = (x1 + x2, y1 + y2)                        # Vértice Norte (16,48 m)
    P3 = (x1 + x2 + x3, y1 + y2 + y3)              # Vértice Este (46,97 m)
    P4 = (x1 + x2 + x3 + x4, y1 + y2 + y3 + y4)    # Vértice Sur (32,40 m)
    parcel = [P0, P1, P2, P3, P4]
    total_area = poly_area(parcel)

    # Sistema local alineado a linde NE (P2 -> P3 = eje +U, hacia dentro = -V)
    ang = math.radians(az_ne - 90.0)  # +20° respecto a Este-Oeste puro

    def world_to_uv(p: Tuple[float, float]) -> Tuple[float, float]:
        rx = p[0] - P2[0]
        ry = p[1] - P2[1]
        u = rx * math.cos(ang) - ry * math.sin(ang)
        v = rx * math.sin(ang) + ry * math.cos(ang)
        return (u, v)

    def uv_to_world(u: float, v: float) -> Tuple[float, float]:
        rx = u * math.cos(ang) + v * math.sin(ang)
        ry = -u * math.sin(ang) + v * math.cos(ang)
        return (P2[0] + rx, P2[1] + ry)

    # Punto de división S en calle Oeste: 12,00 m desde P1 hacia P0 (deja 13,21 m para nuestra parcela)
    t_s = (25.21 - 12.00) / 25.21
    S = (P0[0] + t_s * (P1[0] - P0[0]), P0[1] + t_s * (P1[1] - P0[1]))
    S_uv = world_to_uv(S)

    # Segregación compacta NW de exactamente 400 m²:
    # Desde S hacia el Este (paralelo a linde NE) hasta U = 11.42 m, y sube perpendicular a la linde NE (V=0)
    u_seg = 11.42
    M_seg = uv_to_world(u_seg, S_uv[1])
    Q_seg = uv_to_world(u_seg, 0.0)
    seg_poly = [S, P1, P2, Q_seg, M_seg]
    main_poly = [P0, S, M_seg, Q_seg, P3, P4]
    seg_area = poly_area(seg_poly)
    main_area = poly_area(main_poly)

    # Implantación de nuestra vivienda (en sistema UV, donde U = X_casa + 14.42, V = -Y_casa):
    # Retranqueo 3,00 m a linde segregada (11.42 + 3.00 = 14.42 m) y 3,00 m a linde NE (V = -3.00 m)
    u0 = u_seg + 3.00  # 14.42 m

    def house_rect(x1_h, y1_h, x2_h, y2_h):
        return [
            uv_to_world(u0 + x1_h, -y1_h),
            uv_to_world(u0 + x2_h, -y1_h),
            uv_to_world(u0 + x2_h, -y2_h),
            uv_to_world(u0 + x1_h, -y2_h),
        ]

    # Volúmenes principales (1:1 con PLANTA_BAJA_TOPOLOGIA.md)
    garage_poly = house_rect(0.00, 3.00, 5.80, 8.60)          # PB-01 Garaje Cerrado
    porche_o_poly = house_rect(3.80, 8.60, 5.80, 10.40)       # PB-02 Porche Oeste
    house_poly = house_rect(5.80, 3.00, 17.80, 14.40)         # Vivienda PB cerrada
    claustro_poly = house_rect(11.00, 6.00, 14.20, 9.20)      # PB-07 Claustro 3,20x3,20
    porche_s_poly = house_rect(5.80, 14.40, 17.80, 17.60)     # PB-14 Porche Sur 3,20 m
    p1_poly = house_rect(5.80, 8.00, 17.80, 17.60)            # Contorno P1 (+3,15 m)
    pool_poly = house_rect(6.80, 19.60, 14.30, 23.10)         # Piscina 7,50 x 3,50 m (soleada Sur, centrada)

    # Bloques preexistentes a demoler (según capturas 3D)
    demo1 = [
        uv_to_world(-2.5, -2.0), uv_to_world(5.0, -2.0),
        uv_to_world(5.0, -5.5), uv_to_world(-2.5, -5.5),
    ]
    demo2 = [
        uv_to_world(31.5, -2.0), uv_to_world(42.5, -2.0),
        uv_to_world(42.5, -10.5), uv_to_world(31.5, -10.5),
    ]

    # Posible huella orientativa vivienda pequeña en segregada 400 m² (8 x 10 m = 80 m² PB)
    seg_house_hint = [
        uv_to_world(1.8, -5.5), uv_to_world(8.6, -5.5),
        uv_to_world(8.6, -17.0), uv_to_world(1.8, -17.0),
    ]

    # Carril rodado desde calle Oeste (borde Norte de la entrada de 13,21 m -> plazoleta garaje)
    driveway_pts = [
        (S[0] + 0.2, S[1] - 0.5),
        (M_seg[0] + 0.5, M_seg[1] - 0.5),
        uv_to_world(u0 + 0.2, -8.6),
        uv_to_world(u0 + 5.6, -8.6),
        uv_to_world(u0 + 5.6, -12.0),
        (M_seg[0] + 2.5, M_seg[1] - 4.3),
        (S[0] - 0.2, S[1] - 4.3),
    ]

    # Camino peatonal ajardinado desde entrada Oeste hasta Porche Peatonal PB-02
    ped_path = [
        (S[0] - 0.3, S[1] - 6.8),
        (M_seg[0] + 3.2, M_seg[1] - 6.5),
        uv_to_world(u0 + 4.8, -11.6),
        uv_to_world(u0 + 4.8, -9.5),
    ]

    # Transformación Mundo -> SVG (1920 x 1180)
    W, H = 1920, 1180
    panel_x = 1384.0
    xs = [p[0] for p in parcel]
    ys = [p[1] for p in parcel]
    min_x, max_x = min(xs) - 9.0, max(xs) + 5.0
    min_y, max_y = min(ys) - 10.0, max(ys) + 8.0
    draw_w = panel_x - 80.0
    draw_h = H - 110.0
    scale = min(draw_w / (max_x - min_x), draw_h / (max_y - min_y))
    ox = 44.0 + (draw_w - (max_x - min_x) * scale) / 2.0 - min_x * scale
    oy = 64.0 + (draw_h - (max_y - min_y) * scale) / 2.0 + max_y * scale

    def sx(x: float) -> float:
        return ox + x * scale

    def sy(y: float) -> float:
        return oy - y * scale

    def pts_str(pts: List[Tuple[float, float]]) -> str:
        return " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)

    def mid(a: Tuple[float, float], b: Tuple[float, float]) -> Tuple[float, float]:
        return ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        '<defs>',
        '  <pattern id="grid-site" width="32" height="32" patternUnits="userSpaceOnUse">',
        '    <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1e293b" stroke-width="0.5" opacity="0.5"/>',
        '  </pattern>',
        '  <pattern id="hatch-demo" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">',
        '    <line x1="0" y1="0" x2="0" y2="8" stroke="#ef4444" stroke-width="1.2" opacity="0.75"/>',
        '  </pattern>',
        '  <pattern id="hatch-seg" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">',
        '    <line x1="0" y1="0" x2="0" y2="12" stroke="#f59e0b" stroke-width="0.8" opacity="0.25"/>',
        '  </pattern>',
        '</defs>',
        f'<rect width="{W}" height="{H}" fill="#070b14"/>',
        f'<rect x="24" y="24" width="{panel_x - 36:.0f}" height="{H - 48}" fill="url(#grid-site)" stroke="#334155" stroke-width="1.2"/>',
    ]

    # Calle Oeste (banda asfaltada)
    road_poly = [
        (P0[0] - 8.0, P0[1] - 7.0),
        (P1[0] - 8.0, P1[1] + 5.0),
        (P1[0] - 0.5, P1[1] + 5.0),
        (P0[0] - 0.5, P0[1] - 7.0),
    ]
    svg.append(f'<polygon points="{pts_str(road_poly)}" fill="#111827" stroke="#475569" stroke-width="1.2"/>')
    road_c1 = (P0[0] - 5.2, P0[1] - 5.0)
    road_c2 = (P1[0] - 5.2, P1[1] + 4.0)
    svg.append(f'<line x1="{sx(road_c1[0]):.1f}" y1="{sy(road_c1[1]):.1f}" x2="{sx(road_c2[0]):.1f}" y2="{sy(road_c2[1]):.1f}" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="10,8"/>')
    rm = mid(road_c1, road_c2)
    svg.append(f'<text x="{sx(rm[0]-0.6):.1f}" y="{sy(rm[1]):.1f}" fill="#cbd5e1" font-family="monospace" font-size="12.5" font-weight="800" text-anchor="middle" transform="rotate(-85 {sx(rm[0]-0.6):.1f} {sy(rm[1]):.1f})">VIAL PÚBLICO OESTE (25,21 m)</text>')

    # Bloque residencial vecino al Sur (referencia contextual de privacidad/sombras)
    south_block = [
        (10.0, -9.5), (27.0, -8.5), (27.5, -3.5), (10.5, -4.5)
    ]
    svg.append(f'<polygon points="{pts_str(south_block)}" fill="#1e293b" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5,4" opacity="0.7"/>')
    svg.append(f'<text x="{sx(18.8):.1f}" y="{sy(-6.5):.1f}" fill="#94a3b8" font-family="monospace" font-size="11" font-weight="700" text-anchor="middle">EDIFICIO VECINO EN ALTURA (SUR)</text>')

    # Relleno Parcela Principal (~900 m²) y Parcela Segregada (400 m²)
    svg.append(f'<polygon points="{pts_str(main_poly)}" fill="#064e3b" fill-opacity="0.28" stroke="#10b981" stroke-width="2.4"/>')
    svg.append(f'<polygon points="{pts_str(seg_poly)}" fill="url(#hatch-seg)" stroke="#f59e0b" stroke-width="2.4" stroke-dasharray="8,4"/>')
    svg.append(f'<polygon points="{pts_str(seg_poly)}" fill="#f59e0b" fill-opacity="0.09" stroke="none"/>')

    # Contorno general de parcela matriz (naranja fino)
    svg.append(f'<polygon points="{pts_str(parcel)}" fill="none" stroke="#f97316" stroke-width="1.4" opacity="0.75"/>')

    # Pantalla vegetal de privacidad en linde SO (30,62 m)
    svg.append(f'<line x1="{sx(P0[0]+1.0):.1f}" y1="{sy(P0[1]+0.6):.1f}" x2="{sx(P4[0]-0.8):.1f}" y2="{sy(P4[1]+0.6):.1f}" stroke="#22c55e" stroke-width="5.5" stroke-dasharray="3,6" stroke-linecap="round" opacity="0.8"/>')
    sm_sw = mid(P0, P4)
    svg.append(f'<text x="{sx(sm_sw[0]+4.5):.1f}" y="{sy(sm_sw[1]+2.2):.1f}" fill="#4ade80" font-family="monospace" font-size="10" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">SETO ALTO PRIVACIDAD (h = 2,5–3,0 m)</text>')

    # Construcciones existentes a demoler
    for idx, dpoly in enumerate([demo1, demo2], start=1):
        svg.append(f'<polygon points="{pts_str(dpoly)}" fill="url(#hatch-demo)" stroke="#ef4444" stroke-width="1.6" stroke-dasharray="5,3"/>')
        cx = sum(p[0] for p in dpoly) / 4.0
        cy = sum(p[1] for p in dpoly) / 4.0
        svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy):.1f}" fill="#fca5a5" font-family="monospace" font-size="10" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">DERRIBO {idx}</text>')

    # Huella orientativa casa pequeña en parcela segregada 400 m²
    svg.append(f'<polygon points="{pts_str(seg_house_hint)}" fill="#f59e0b" fill-opacity="0.14" stroke="#fbbf24" stroke-width="1.4" stroke-dasharray="6,4"/>')
    scx = sum(p[0] for p in seg_house_hint) / 4.0
    scy = sum(p[1] for p in seg_house_hint) / 4.0
    svg.append(f'<text x="{sx(scx):.1f}" y="{sy(scy + 1.2):.1f}" fill="#fcd34d" font-family="monospace" font-size="12" font-weight="800" text-anchor="middle">SEGREGADA NO</text>')
    svg.append(f'<text x="{sx(scx):.1f}" y="{sy(scy - 0.8):.1f}" fill="#fde68a" font-family="monospace" font-size="11" font-weight="700" text-anchor="middle">{seg_area:.0f} m² (frente 12,00 m)</text>')
    svg.append(f'<text x="{sx(scx):.1f}" y="{sy(scy - 2.6):.1f}" fill="#fbbf24" font-family="monospace" font-size="9.5" text-anchor="middle">Venta o alquiler (~80 m² PB)</text>')

    # Carril rodado y camino peatonal en nuestra parcela
    svg.append(f'<polygon points="{pts_str(driveway_pts)}" fill="#334155" fill-opacity="0.55" stroke="#94a3b8" stroke-width="1.1"/>')
    ped_d = " ".join(("M" if i == 0 else "L") + f" {sx(p[0]):.1f},{sy(p[1]):.1f}" for i, p in enumerate(ped_path))
    svg.append(f'<path d="{ped_d}" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-dasharray="6,4"/>')

    # Etiquetas de acceso en nuestra parcela
    arr_mid = mid(S, M_seg)
    svg.append(f'<text x="{sx(arr_mid[0]):.1f}" y="{sy(arr_mid[1] - 2.2):.1f}" fill="#e2e8f0" font-family="monospace" font-size="10" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">CARRIL COCHES (3,5 m) ──►</text>')
    svg.append(f'<text x="{sx(arr_mid[0] - 1.2):.1f}" y="{sy(arr_mid[1] - 8.5):.1f}" fill="#7dd3fc" font-family="monospace" font-size="9.5" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">ACCESO PEATONAL</text>')

    # Volúmenes de NUESTRA VIVIENDA (Garaje Cerrado + Vivienda B+1 + Claustro + Porche Sur + Piscina)
    svg.append(f'<polygon points="{pts_str(garage_poly)}" fill="#1e293b" stroke="#fb923c" stroke-width="2.2"/>')
    svg.append(f'<polygon points="{pts_str(porche_o_poly)}" fill="#78350f" fill-opacity="0.65" stroke="#fbbf24" stroke-width="1.5"/>')
    svg.append(f'<polygon points="{pts_str(house_poly)}" fill="#0f172a" stroke="#38bdf8" stroke-width="2.4"/>')
    svg.append(f'<polygon points="{pts_str(porche_s_poly)}" fill="#78350f" fill-opacity="0.55" stroke="#f59e0b" stroke-width="1.8"/>')
    svg.append(f'<polygon points="{pts_str(p1_poly)}" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-dasharray="7,4"/>')
    svg.append(f'<polygon points="{pts_str(claustro_poly)}" fill="#14532d" stroke="#4ade80" stroke-width="1.8"/>')
    svg.append(f'<polygon points="{pts_str(pool_poly)}" fill="#0284c7" fill-opacity="0.55" stroke="#38bdf8" stroke-width="2.0"/>')

    # Etiquetas interiores de nuestros volúmenes
    def label_poly(poly, line1, line2="", col1="#f8fafc", col2="#94a3b8", fs1=10.5, dy_px=0.0):
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy) + dy_px - (4 if line2 else -3):.1f}" fill="{col1}" font-family="monospace" font-size="{fs1}" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">{line1}</text>')
        if line2:
            svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy) + dy_px + 10:.1f}" fill="{col2}" font-family="monospace" font-size="9.0" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">{line2}</text>')

    label_poly(garage_poly, "GARAJE CERRADO", "2 coches · 32,5 m²", "#fdba74", "#fed7aa", 10.0)
    label_poly(house_poly, "VIVIENDA B+1", "PB 126,6 m² · P1 111,4 m²", "#e0f2fe", "#7dd3fc", 11.0, dy_px=34.0)
    label_poly(claustro_poly, "CLAUSTRO", "3,2×3,2 m", "#bbf7d0", "#86efac", 8.5)
    label_poly(porche_s_poly, "PORCHE SUR 3,20 m (38,4 m²)", "", "#fde68a", "", 9.5)
    label_poly(pool_poly, "PISCINA 7,5×3,5 m", "Sol Sur-Suroeste", "#e0f2fe", "#bae6fd", 9.5)

    # Cotas de los 5 linderos + división del frente Oeste
    edges = [
        (P1, P2, "16,48 m (NO)", (-1.8, 1.5)),
        (P2, P3, "46,97 m (NE · Referencia paralela)", (1.2, 2.2)),
        (P3, P4, "32,40 m (SE)", (3.2, -1.2)),
        (P4, P0, "30,62 m (SO)", (0.0, -2.0)),
    ]
    for a_pt, b_pt, txt, off in edges:
        m = mid(a_pt, b_pt)
        svg.append(f'<text x="{sx(m[0]+off[0]):.1f}" y="{sy(m[1]+off[1]):.1f}" fill="#fb923c" font-family="monospace" font-size="11.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">{txt}</text>')

    # Cotas frente Oeste divididas (12,00 m + 13,21 m) separadas del eje de vial
    m_seg_w = mid(S, P1)
    m_main_w = mid(P0, S)
    svg.append(f'<text x="{sx(m_seg_w[0]-0.8):.1f}" y="{sy(m_seg_w[1]):.1f}" fill="#fbbf24" font-family="monospace" font-size="10.5" font-weight="800" text-anchor="end" stroke="#070b14" stroke-width="3" paint-order="stroke">12,00 m</text>')
    svg.append(f'<text x="{sx(m_main_w[0]-0.8):.1f}" y="{sy(m_main_w[1]):.1f}" fill="#34d399" font-family="monospace" font-size="10.5" font-weight="800" text-anchor="end" stroke="#070b14" stroke-width="3" paint-order="stroke">13,21 m</text>')

    # Punto de división S en la calle
    svg.append(f'<circle cx="{sx(S[0]):.1f}" cy="{sy(S[1]):.1f}" r="5.5" fill="#fbbf24" stroke="#070b14" stroke-width="1.5"/>')

    # Rosa de los vientos (Norte arriba) + flecha solar Sur-Suroeste
    nx, ny = 1280.0, 108.0
    svg.append(f'<circle cx="{nx}" cy="{ny}" r="36" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>')
    svg.append(f'<polygon points="{nx},{ny-28} {nx-9},{ny+6} {nx},{ny-2} {nx+9},{ny+6}" fill="#f97316"/>')
    svg.append(f'<text x="{nx}" y="{ny-38}" fill="#f97316" font-family="monospace" font-size="14" font-weight="900" text-anchor="middle">N</text>')
    svg.append(f'<text x="{nx}" y="{ny+24}" fill="#94a3b8" font-family="monospace" font-size="10" font-weight="700" text-anchor="middle">S</text>')

    # Título en cabecera del lienzo
    svg.append('<text x="44" y="50" fill="#f8fafc" font-family="monospace" font-size="16" font-weight="800">PLANO DE IMPLANTACIÓN Y SEGREGACIÓN — PARCELA 1.300 m² (400 m² NO + 900 m² VIVIENDA)</text>')
    svg.append('<text x="44" y="68" fill="#94a3b8" font-family="monospace" font-size="11">TERRENO LLANO (±0,00 m) · ACCESO CALLE OESTE · VIVIENDA B+1 + GARAJE CERRADO · ALINEACIÓN PARALELA A LINDE NE</text>')

    # Panel técnico derecho (estética coherente con markdown_cad_compiler.py)
    px, py, pw, ph = 1384.0, 24.0, 512.0, H - 48.0
    svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#0b1120" stroke="#334155" stroke-width="1.2"/>')
    svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="34" fill="#1e293b" stroke="#334155" stroke-width="1"/>')
    svg.append(f'<text x="{px+16}" y="{py+22}" fill="#38bdf8" font-family="monospace" font-size="11" font-weight="800">CUADRO URBANÍSTICO Y SEGREGACIÓN (OLEIROS)</text>')

    rows = [
        ("PARCELA MATRIZ TOTAL", f"~{total_area:.0f} m² (llana ±0,00 m)", "#f8fafc"),
        ("Frente Vial Oeste Total", "25,21 m (12,00 + 13,21 m)", "#cbd5e1"),
        ("SEGREGADA NOROESTE", f"{seg_area:.0f} m² (frente 12,00 m)", "#fbbf24"),
        ("  · Destino / Edificab.", "Venta o alquiler (~80 m² PB / 140 B+1)", "#fde68a"),
        ("  · Demolición asignada", "Derribo 1 (bloque NO 16,48 m)", "#fca5a5"),
        ("PARCELA PRINCIPAL", f"{main_area:.0f} m² (frente 13,21 m)", "#34d399"),
        ("  · Ocupación Máx. (20%)", "180,00 m² legales en PB", "#94a3b8"),
        ("  · PB Vivienda Cerrada", "126,56 m² (12,0×11,4 - claustro)", "#e0f2fe"),
        ("  · PB Garaje Cerrado", "32,48 m² (5,80×5,60 m · 2 coches)", "#fdba74"),
        ("  · TOTAL OCUPACIÓN PB", "159,04 m² (17,67 % ≤ 20 %) OK", "#4ade80"),
        ("  · Planta Alta P1", "111,36 m² (4 piezas Sur 3,00 m)", "#d8b4fe"),
        ("  · TOTAL CONSTRUIDO B+1", "270,40 m² (0,300 ≤ 0,350) OK", "#38bdf8"),
        ("  · Porche Sur Techado", "38,40 m² (12,00 × 3,20 m)", "#fde68a"),
        ("  · Patio Claustro 1:1", "10,24 m² (3,20 × 3,20 m abierto)", "#86efac"),
        ("  · Retranqueos", "≥ 3,00 m lindes · ≥ 5,00 m vial OK", "#4ade80"),
        ("  · Demolición asignada", "Derribo 2 (bloque E/NE 2 cuerpos)", "#fca5a5"),
    ]
    cy_row = py + 62
    for k, v, col in rows:
        svg.append(f'<text x="{px+16}" y="{cy_row}" fill="#94a3b8" font-family="monospace" font-size="10.5" font-weight="700">{k}</text>')
        svg.append(f'<text x="{px+pw-16}" y="{cy_row}" fill="{col}" font-family="monospace" font-size="10.5" font-weight="800" text-anchor="end">{v}</text>')
        svg.append(f'<line x1="{px+14}" y1="{cy_row+9}" x2="{px+pw-14}" y2="{cy_row+9}" stroke="#1e293b" stroke-width="0.8"/>')
        cy_row += 28

    # Leyenda de colores
    ly = cy_row + 24
    svg.append(f'<text x="{px+16}" y="{ly}" fill="#38bdf8" font-family="monospace" font-size="11" font-weight="800">LEYENDA DE IMPLANTACIÓN</text>')
    legend = [
        ("#10b981", "#064e3b", "Parcela Principal (~900 m²) — Frente Oeste 13,21 m"),
        ("#f59e0b", "#78350f", "Parcela Segregada NO (400 m²) — Frente Oeste 12,00 m"),
        ("#ef4444", "#450a0a", "Construcciones preexistentes a demoler (Derribos 1 y 2)"),
        ("#fb923c", "#1e293b", "Garaje Cerrado PB-01 (escudo Oeste frente a segregada)"),
        ("#38bdf8", "#0f172a", "Vivienda PB (126,56 m²) + Claustro central 3,20×3,20 m"),
        ("#a855f7", "none",    "Proyección Planta Alta P1 (+3,15 m, vuela 1:1 Porche Sur)"),
        ("#22c55e", "#14532d", "Seto alto privacidad Sur (bloque vecino) + Jardín llano"),
    ]
    ly += 24
    for sc, fc, txt in legend:
        svg.append(f'<rect x="{px+16}" y="{ly-10}" width="18" height="12" fill="{fc}" stroke="{sc}" stroke-width="1.6"/>')
        svg.append(f'<text x="{px+44}" y="{ly}" fill="#cbd5e1" font-family="monospace" font-size="10">{txt}</text>')
        ly += 26

    # Notas estratégicas
    ny_t = ly + 22
    svg.append(f'<rect x="{px+14}" y="{ny_t}" width="{pw-28}" height="150" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>')
    svg.append(f'<text x="{px+26}" y="{ny_t+22}" fill="#38bdf8" font-family="monospace" font-size="10.5" font-weight="800">CLAVES ARQUITECTÓNICAS DE ESTA IMPLANTACIÓN</text>')
    notes = [
        "1. Cero sombras: la segregada queda al NO/Oeste, nunca al Sur.",
        "2. Privacidad total: muro ciego de Garaje + Salón TV hacia Oeste.",
        "3. Acceso rodado limpio (3,5 m) sin cruzar el jardín ni la piscina.",
        "4. Orientación Sur-Suroeste (~200°): máximo sol y abrigo del Nordés.",
        "5. Alejada del bloque vecino Sur: 12–16 m de pradera + seto alto.",
    ]
    for i, nt in enumerate(notes):
        svg.append(f'<text x="{px+26}" y="{ny_t+46+i*20}" fill="#e2e8f0" font-family="monospace" font-size="9.6">{nt}</text>')

    # Cajetín inferior
    cy_b = H - 110
    svg.append(f'<rect x="{px+14}" y="{cy_b}" width="{pw-28}" height="74" fill="#0f172a" stroke="#38bdf8" stroke-width="1.2"/>')
    svg.append(f'<text x="{px+26}" y="{cy_b+24}" fill="#f8fafc" font-family="monospace" font-size="12" font-weight="900">HOGAR OLEIROS — IMPLANTACIÓN PARCELA 900 m²</text>')
    svg.append(f'<text x="{px+26}" y="{cy_b+44}" fill="#94a3b8" font-family="monospace" font-size="10">Rama: feature/ajuste-parcela-acceso-oeste · B+1 + Garaje Cerrado</text>')
    svg.append(f'<text x="{px+26}" y="{cy_b+62}" fill="#34d399" font-family="monospace" font-size="10" font-weight="700">SSOT: espacios/IMPLANTACION_PARCELA_900M2.md</text>')

    svg.append('</svg>')

    out_dir = "/home/antigravity/landslore/oleiros/propuestas/compilador_agnostico"
    os.makedirs(out_dir, exist_ok=True)
    svg_path = os.path.join(out_dir, "plano_implantacion_parcela_900m2.svg")
    png_path = os.path.join(out_dir, "plano_implantacion_parcela_900m2.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    ok = export_svg_to_png(svg_path, png_path, W, H)
    print(f"Total={total_area:.1f} m2 | Segregada NO={seg_area:.1f} m2 | Principal={main_area:.1f} m2")
    print(f"✓ {svg_path} ({os.path.getsize(svg_path)} B) | PNG={'OK ' + str(os.path.getsize(png_path)) + ' B' if ok else 'FAIL'}")


if __name__ == "__main__":
    build_site_plan()
