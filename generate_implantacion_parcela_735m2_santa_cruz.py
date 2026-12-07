#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_implantacion_parcela_735m2_santa_cruz.py
=================================================
Genera el plano vectorial CAD de Implantación de Parcela (735 m² en Santa Cruz,
Carretera de Santa Cruz a las Pedreiras · Oleiros) con:
- Polígono real calibrado: Sur 27,25 m · Oeste 27,45 m · Este 28,25 m · Norte 25,65 m
- Paso de cebra existente en esquina Sureste + Vado motorizado en esquina Suroeste
- Acceso rodado 100 % recto al Garaje Cerrado 2 coches (puerta orientada al Sur)
- Vivienda B+1 retranqueada al Norte (143,36 m² PB · 101,92 m² P1 · 245,28 m² total)
- Jardín privado Sur (10–11,2 m fondo) + Piscina 7,5×3,5 m + Cierre reglamentario Oleiros
"""

import os
import math
from typing import List, Tuple
from markdown_cad_compiler import export_svg_to_png


def poly_area(poly: List[Tuple[float, float]]) -> float:
    return 0.5 * abs(sum(
        poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1]
        for i in range(len(poly))
    ))


def build_site_plan():
    # Coordenadas reales en metros (X derecha = Este, Y abajo = Sur — coincide 1:1 con topográfico y ortofoto)
    alpha = math.radians(6.0)
    NW = (0.50, 0.00)
    SW = (0.00, 27.445)
    SE = (SW[0] + 27.25 * math.cos(alpha), SW[1] + 27.25 * math.sin(alpha))

    # Intersección exacta de círculos (NW, 25.65) y (SE, 28.25) para NE
    x1, y1, r1 = NW[0], NW[1], 25.65
    x2, y2, r2 = SE[0], SE[1], 28.25
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    a = (r1**2 - r2**2 + d**2) / (2.0 * d)
    h = math.sqrt(max(0.0, r1**2 - a**2))
    xm, ym = x1 + a * dx / d, y1 + a * dy / d
    c1 = (xm + h * dy / d, ym - h * dx / d)
    c2 = (xm - h * dy / d, ym + h * dx / d)
    NE = c1 if c1[1] < c2[1] else c2

    parcel = [NW, NE, SE, SW]
    area = poly_area(parcel)

    # Desplazamiento de los planos locales (espacios/PLANTA_BAJA_TOPOLOGIA.md: X=0..16.60, Y=3.00..16.80)
    # hacia la parcela: X_parcela = X_local + 3.50 (retranqueo Oeste >= 3,15 m, Este ~6,3 m),
    # Y_parcela = Y_local + 1.80 (fachada Norte en Y=4,80 -> retranqueo Norte >= 3,20 m incluso en NE)
    OX_H = 3.50
    OY_H = 1.80

    def rect(x1_l, y1_l, x2_l, y2_l):
        return [
            (OX_H + x1_l, OY_H + y1_l),
            (OX_H + x2_l, OY_H + y1_l),
            (OX_H + x2_l, OY_H + y2_l),
            (OX_H + x1_l, OY_H + y2_l),
        ]

    garage_poly = rect(0.00, 3.00, 5.40, 8.60)       # PB-01 Garaje Cerrado (30,24 m²)
    porche_o_poly = rect(3.90, 8.60, 5.40, 10.00)    # PB-02 Vuelo Acceso Peatonal
    house_poly = rect(5.40, 3.00, 16.60, 13.80)      # Vivienda PB cerrada (113,12 m²)
    claustro_poly = rect(10.20, 5.80, 13.00, 8.60)   # PB-07 Claustro 2,80x2,80
    porche_s_poly = rect(5.40, 13.80, 16.60, 16.80)  # PB-14 Porche Sur 3,00 m (33,60 m²)
    p1_poly = rect(5.40, 7.40, 16.60, 16.80)         # Proyección P1 (+3,15 m)
    pool_poly = rect(9.60, 19.30, 17.10, 22.80)      # Piscina 7,50 x 3,50 m (soleada Sur/SE)

    # Acceso rodado 100 % recto desde vado Suroeste (X=3.50..8.90) hasta puerta seccional Sur Garaje (Y=10.40)
    def y_road(x_val):
        t = (x_val - SW[0]) / (SE[0] - SW[0])
        return SW[1] + t * (SE[1] - SW[1])

    driveway_poly = [
        (3.50, 10.40),
        (8.90, 10.40),
        (8.90, y_road(8.90)),
        (3.50, y_road(3.50)),
    ]

    # Sendero peatonal limpio junto al lateral Este del acceso rodado hasta el porche de entrada
    ped_path = [
        (8.35, y_road(8.35) - 0.1),
        (8.35, 11.40),
        (8.85, 11.10),
    ]

    # Transformación Parcela -> SVG (1920 x 1180)
    W, H = 1920, 1180
    panel_x = 1384.0
    min_x, max_x = -6.0, 33.5
    min_y, max_y = -4.0, 36.5
    draw_w = panel_x - 80.0
    draw_h = H - 110.0
    scale = min(draw_w / (max_x - min_x), draw_h / (max_y - min_y))
    ox = 44.0 + (draw_w - (max_x - min_x) * scale) / 2.0 - min_x * scale
    oy = 76.0 + (draw_h - (max_y - min_y) * scale) / 2.0 - min_y * scale

    def sx(x: float) -> float:
        return ox + x * scale

    def sy(y: float) -> float:
        return oy + y * scale

    def pts_str(pts: List[Tuple[float, float]]) -> str:
        return " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)

    def mid(a_pt, b_pt):
        return ((a_pt[0] + b_pt[0]) / 2.0, (a_pt[1] + b_pt[1]) / 2.0)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        '<defs>',
        '  <pattern id="grid-site" width="32" height="32" patternUnits="userSpaceOnUse">',
        '    <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#1e293b" stroke-width="0.5" opacity="0.5"/>',
        '  </pattern>',
        '</defs>',
        f'<rect width="{W}" height="{H}" fill="#070b14"/>',
        f'<rect x="24" y="24" width="{panel_x - 36:.0f}" height="{H - 48}" fill="url(#grid-site)" stroke="#334155" stroke-width="1.2"/>',
    ]

    # Carretera de Santa Cruz a las Pedreiras (Sur)
    road_poly = [
        (-5.0, y_road(-5.0) + 0.3),
        (33.0, y_road(33.0) + 0.3),
        (33.0, y_road(33.0) + 6.4),
        (-5.0, y_road(-5.0) + 6.4),
    ]
    svg.append(f'<polygon points="{pts_str(road_poly)}" fill="#111827" stroke="#475569" stroke-width="1.3"/>')
    svg.append(f'<line x1="{sx(-4.5):.1f}" y1="{sy(y_road(-4.5)+3.35):.1f}" x2="{sx(32.5):.1f}" y2="{sy(y_road(32.5)+3.35):.1f}" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="10,8"/>')

    # Paso de cebra existente en esquina Sureste (según ortofoto aérea!)
    zx0 = SE[0] - 0.8
    for i in range(6):
        zoff = 0.7 + i * 0.90
        p_a = (zx0 - 1.5, y_road(zx0 - 1.5) + zoff)
        p_b = (zx0 + 1.5, y_road(zx0 + 1.5) + zoff)
        svg.append(f'<line x1="{sx(p_a[0]):.1f}" y1="{sy(p_a[1]):.1f}" x2="{sx(p_b[0]):.1f}" y2="{sy(p_b[1]):.1f}" stroke="#e2e8f0" stroke-width="4.2" opacity="0.85"/>')
    svg.append(f'<text x="{sx(zx0 - 4.0):.1f}" y="{sy(y_road(zx0)+5.5):.1f}" fill="#fca5a5" font-family="monospace" font-size="9.5" font-weight="800" text-anchor="end" stroke="#070b14" stroke-width="2.5" paint-order="stroke">PASO DE CEBRA EXISTENTE (SE) ──►</text>')

    rm = mid(SW, SE)
    svg.append(f'<text x="{sx(rm[0]-2.0):.1f}" y="{sy(rm[1]+2.8):.1f}" fill="#cbd5e1" font-family="monospace" font-size="11.5" font-weight="800" text-anchor="middle" transform="rotate(6 {sx(rm[0]-2.0):.1f} {sy(rm[1]+2.8):.1f})">CARRETERA DE SANTA CRUZ A LAS PEDREIRAS (27,25 m)</text>')

    # Contexto vecinos (Oeste galpones bajos, Este chalet moderno)
    vec_o = [(-5.0, 9.0), (-0.8, 9.0), (-0.8, 25.0), (-5.0, 25.0)]
    svg.append(f'<polygon points="{pts_str(vec_o)}" fill="#1e293b" stroke="#64748b" stroke-width="1" stroke-dasharray="4,4" opacity="0.6"/>')
    svg.append(f'<text x="{sx(-2.9):.1f}" y="{sy(17.0):.1f}" fill="#94a3b8" font-family="monospace" font-size="9" font-weight="700" text-anchor="middle" transform="rotate(-90 {sx(-2.9):.1f} {sy(17.0):.1f})">EDIF. ANTIGUAS VECINO OESTE</text>')

    vec_e = [(29.0, 14.0), (33.2, 14.0), (33.2, 23.0), (29.0, 23.0)]
    svg.append(f'<polygon points="{pts_str(vec_e)}" fill="#1e293b" stroke="#64748b" stroke-width="1" stroke-dasharray="4,4" opacity="0.6"/>')
    svg.append(f'<text x="{sx(31.1):.1f}" y="{sy(18.5):.1f}" fill="#94a3b8" font-family="monospace" font-size="9" font-weight="700" text-anchor="middle" transform="rotate(90 {sx(31.1):.1f} {sy(18.5):.1f})">CHALET MODERNO VECINO ESTE</text>')

    # Parcela 735 m²
    svg.append(f'<polygon points="{pts_str(parcel)}" fill="#064e3b" fill-opacity="0.30" stroke="#10b981" stroke-width="2.5"/>')

    # Zona de retranqueo legal 5 m a carretera Sur (discontinua amarilla)
    ret_s1 = (0.1, y_road(0.1) - 5.0)
    ret_s2 = (26.9, y_road(26.9) - 5.0)
    svg.append(f'<line x1="{sx(ret_s1[0]):.1f}" y1="{sy(ret_s1[1]):.1f}" x2="{sx(ret_s2[0]):.1f}" y2="{sy(ret_s2[1]):.1f}" stroke="#f59e0b" stroke-width="1.2" stroke-dasharray="6,5" opacity="0.75"/>')
    svg.append(f'<text x="{sx(19.5):.1f}" y="{sy(y_road(19.5)-5.4):.1f}" fill="#fbbf24" font-family="monospace" font-size="9" font-weight="700" text-anchor="middle">Línea retranqueo frontal 5,00 m (Casa a 10–14 m)</text>')

    # Cierre frontal reglamentario + seto privacidad Sur (entre X=9.0 y SE)
    svg.append(f'<line x1="{sx(9.1):.1f}" y1="{sy(y_road(9.1)-0.4):.1f}" x2="{sx(SE[0]-0.3):.1f}" y2="{sy(y_road(SE[0]-0.3)-0.4):.1f}" stroke="#22c55e" stroke-width="5.5" stroke-dasharray="3,6" stroke-linecap="round" opacity="0.9"/>')
    svg.append(f'<text x="{sx(18.0):.1f}" y="{sy(y_road(18.0)-1.3):.1f}" fill="#4ade80" font-family="monospace" font-size="9.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">CIERRE GRANITO 0,6 m + SETO ALTO PRIVACIDAD (h = 1,9 m)</text>')

    # Carril rodado recto + sendero peatonal
    svg.append(f'<polygon points="{pts_str(driveway_poly)}" fill="#334155" fill-opacity="0.60" stroke="#94a3b8" stroke-width="1.2"/>')
    ped_d = " ".join(("M" if i == 0 else "L") + f" {sx(p[0]):.1f},{sy(p[1]):.1f}" for i, p in enumerate(ped_path))
    svg.append(f'<path d="{ped_d}" fill="none" stroke="#38bdf8" stroke-width="2.4" stroke-dasharray="6,4"/>')
    svg.append(f'<text x="{sx(6.1):.1f}" y="{sy(19.0):.1f}" fill="#e2e8f0" font-family="monospace" font-size="10" font-weight="800" text-anchor="middle" transform="rotate(-90 {sx(6.1):.1f} {sy(19.0):.1f})" stroke="#070b14" stroke-width="2.5" paint-order="stroke">ACCESO RECTO COCHES (5,4 m) ──►</text>')
    svg.append(f'<text x="{sx(6.2):.1f}" y="{sy(y_road(6.2)+1.4):.1f}" fill="#38bdf8" font-family="monospace" font-size="9.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">VADO MOTORIZADO SO (lejos paso cebra)</text>')

    # Volúmenes de la vivienda
    svg.append(f'<polygon points="{pts_str(garage_poly)}" fill="#1e293b" stroke="#fb923c" stroke-width="2.2"/>')
    svg.append(f'<polygon points="{pts_str(porche_o_poly)}" fill="#78350f" fill-opacity="0.65" stroke="#fbbf24" stroke-width="1.5"/>')
    svg.append(f'<polygon points="{pts_str(house_poly)}" fill="#0f172a" stroke="#38bdf8" stroke-width="2.4"/>')
    svg.append(f'<polygon points="{pts_str(porche_s_poly)}" fill="#78350f" fill-opacity="0.55" stroke="#f59e0b" stroke-width="1.8"/>')
    svg.append(f'<polygon points="{pts_str(p1_poly)}" fill="none" stroke="#a855f7" stroke-width="1.7" stroke-dasharray="7,4"/>')
    svg.append(f'<polygon points="{pts_str(claustro_poly)}" fill="#14532d" stroke="#4ade80" stroke-width="1.8"/>')
    svg.append(f'<polygon points="{pts_str(pool_poly)}" fill="#0284c7" fill-opacity="0.60" stroke="#38bdf8" stroke-width="2.0"/>')

    # Etiquetas interiores
    def label_poly(poly, line1, line2="", col1="#f8fafc", col2="#94a3b8", fs1=10.5, dy_px=0.0):
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy) + dy_px - (4 if line2 else -3):.1f}" fill="{col1}" font-family="monospace" font-size="{fs1}" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">{line1}</text>')
        if line2:
            svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy) + dy_px + 10:.1f}" fill="{col2}" font-family="monospace" font-size="9.0" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">{line2}</text>')

    label_poly(garage_poly, "GARAJE CERRADO", "2 coches · 30,2 m²", "#fdba74", "#fed7aa", 10.0)
    label_poly(house_poly, "VIVIENDA B+1", "PB 113,1 m² · P1 101,9 m²", "#e0f2fe", "#7dd3fc", 11.0, dy_px=34.0)
    label_poly(claustro_poly, "CLAUSTRO", "2,8×2,8 m", "#bbf7d0", "#86efac", 8.5)
    label_poly(porche_s_poly, "PORCHE SUR 3,00 m (33,6 m²)", "", "#fde68a", "", 9.8)
    label_poly(pool_poly, "PISCINA 7,5×3,5 m", "Sol Sur privado", "#e0f2fe", "#bae6fd", 9.5)

    # Etiquetas de retranqueos clave
    svg.append(f'<text x="{sx(14.5):.1f}" y="{sy(3.1):.1f}" fill="#86efac" font-family="monospace" font-size="9.5" font-weight="700" text-anchor="middle">Retranqueo Norte: 3,20 – 4,55 m (≥ 3,00 m OK)</text>')
    svg.append(f'<text x="{sx(23.4):.1f}" y="{sy(11.5):.1f}" fill="#86efac" font-family="monospace" font-size="9.5" font-weight="700" text-anchor="middle" transform="rotate(90 {sx(23.4):.1f} {sy(11.5):.1f})">JARDÍN ESTE ~6,30 m</text>')

    # Cotas de los 4 linderos topográficos
    edges = [
        (NW, NE, "25,65 m (Norte)", (0.0, -1.2)),
        (NE, SE, "28,25 m (Este)", (2.2, 0.0)),
        (SW, NW, "27,45 m (Oeste)", (-2.2, 0.0)),
    ]
    for a_pt, b_pt, txt, off in edges:
        m = mid(a_pt, b_pt)
        svg.append(f'<text x="{sx(m[0]+off[0]):.1f}" y="{sy(m[1]+off[1]):.1f}" fill="#fb923c" font-family="monospace" font-size="11.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">{txt}</text>')

    # Mojones (4 vértices)
    for pt in parcel:
        svg.append(f'<circle cx="{sx(pt[0]):.1f}" cy="{sy(pt[1]):.1f}" r="4.5" fill="#fb923c" stroke="#070b14" stroke-width="1.4"/>')

    # Rosa de los vientos (Norte arriba)
    nx, ny = 1280.0, 108.0
    svg.append(f'<circle cx="{nx}" cy="{ny}" r="36" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>')
    svg.append(f'<polygon points="{nx},{ny-28} {nx-9},{ny+6} {nx},{ny-2} {nx+9},{ny+6}" fill="#f97316"/>')
    svg.append(f'<text x="{nx}" y="{ny-38}" fill="#f97316" font-family="monospace" font-size="14" font-weight="900" text-anchor="middle">N</text>')
    svg.append(f'<text x="{nx}" y="{ny+24}" fill="#94a3b8" font-family="monospace" font-size="10" font-weight="700" text-anchor="middle">S</text>')

    # Título en cabecera
    svg.append('<text x="44" y="48" fill="#f8fafc" font-family="monospace" font-size="15.5" font-weight="800">PLANO DE IMPLANTACIÓN — PARCELA 735 m² SANTA CRUZ (CARRETERA A LAS PEDREIRAS · OLEIROS)</text>')
    svg.append('<text x="44" y="66" fill="#94a3b8" font-family="monospace" font-size="11">SOLAR LIMPIO (210k €) · ACCESO SUR RECTO A GARAJE NO · JARDÍN PRIVADO SUR (10–11,2 m) + PISCINA</text>')

    # Panel técnico derecho
    px, py, pw, ph = 1384.0, 24.0, 512.0, H - 48.0
    svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#0b1120" stroke="#334155" stroke-width="1.2"/>')
    svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="34" fill="#1e293b" stroke="#334155" stroke-width="1"/>')
    svg.append(f'<text x="{px+16}" y="{py+22}" fill="#38bdf8" font-family="monospace" font-size="11" font-weight="800">CUADRO URBANÍSTICO — SANTA CRUZ 735 m² (ORD. 2B)</text>')

    rows = [
        ("PARCELA URBANA LIMPIA", f"735,00 m² (polígono {area:.1f} m²)", "#f8fafc"),
        ("Precio Solar / Demoliciones", "210.000 € · 0 € derribos", "#4ade80"),
        ("Frente Vial Sur (Carretera)", "27,25 m (Paso cebra en SE)", "#cbd5e1"),
        ("Linderos (O / E / N)", "27,45 m / 28,25 m / 25,65 m", "#cbd5e1"),
        ("Ocupación Máx. PB (20%)", "147,00 m² legales en PB", "#94a3b8"),
        ("  · PB Vivienda Cerrada", "113,12 m² (11,2×10,8 - claustro)", "#e0f2fe"),
        ("  · PB Garaje Cerrado", "30,24 m² (5,40×5,60 m · 2 coches)", "#fdba74"),
        ("  · TOTAL OCUPACIÓN PB", "143,36 m² (19,50 % ≤ 20 %) OK", "#4ade80"),
        ("Edificabilidad Máx. (0,35)", "257,25 m² legales B+1", "#94a3b8"),
        ("  · Planta Alta P1", "101,92 m² (4 piezas Sur 2,80 m)", "#d8b4fe"),
        ("  · TOTAL CONSTRUIDO B+1", "245,28 m² (0,334 ≤ 0,350) OK", "#38bdf8"),
        ("Porche Sur Techado", "33,60 m² (11,20 × 3,00 m)", "#fde68a"),
        ("Patio Claustro 1:1", "7,84 m² (2,80 × 2,80 m abierto)", "#86efac"),
        ("Jardín Privado Sur + Este", "~310 m² continuos + Piscina", "#4ade80"),
        ("Retranqueo Frontal Sur", "10,0 – 14,2 m (≥ 5,00 m OK)", "#4ade80"),
        ("Retranqueos (N / O / E)", "≥ 3,20 m / ≥ 3,15 m / ~6,30 m OK", "#4ade80"),
    ]
    cy_row = py + 62
    for k, v, col in rows:
        svg.append(f'<text x="{px+16}" y="{cy_row}" fill="#94a3b8" font-family="monospace" font-size="10.5" font-weight="700">{k}</text>')
        svg.append(f'<text x="{px+pw-16}" y="{cy_row}" fill="{col}" font-family="monospace" font-size="10.5" font-weight="800" text-anchor="end">{v}</text>')
        svg.append(f'<line x1="{px+14}" y1="{cy_row+9}" x2="{px+pw-14}" y2="{cy_row+9}" stroke="#1e293b" stroke-width="0.8"/>')
        cy_row += 28

    # Leyenda
    ly = cy_row + 22
    svg.append(f'<text x="{px+16}" y="{ly}" fill="#38bdf8" font-family="monospace" font-size="11" font-weight="800">LEYENDA DE IMPLANTACIÓN</text>')
    legend = [
        ("#10b981", "#064e3b", "Parcela 735 m² Santa Cruz — Orientación Sur franca"),
        ("#fb923c", "#1e293b", "Garaje Cerrado PB-01 (entrada 100 % recta desde vado SO)"),
        ("#38bdf8", "#0f172a", "Vivienda PB (113,12 m²) + Claustro 2,80×2,80 m"),
        ("#a855f7", "none",    "Proyección Planta Alta P1 (+3,15 m · vuela 1:1 Porche Sur)"),
        ("#f59e0b", "#78350f", "Porche Sur 3,00 m (33,6 m²) + Churrasqueira SE"),
        ("#38bdf8", "#0284c7", "Piscina Salina 7,5×3,5 m soleada al Sur"),
        ("#22c55e", "#14532d", "Cierre granito 0,6 m + seto alto privacidad a carretera Sur"),
    ]
    ly += 24
    for sc, fc, txt in legend:
        svg.append(f'<rect x="{px+16}" y="{ly-10}" width="18" height="12" fill="{fc}" stroke="{sc}" stroke-width="1.6"/>')
        svg.append(f'<text x="{px+44}" y="{ly}" fill="#cbd5e1" font-family="monospace" font-size="10">{txt}</text>')
        ly += 26

    # Notas estratégicas
    ny_t = ly + 18
    svg.append(f'<rect x="{px+14}" y="{ny_t}" width="{pw-28}" height="150" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>')
    svg.append(f'<text x="{px+26}" y="{ny_t+22}" fill="#38bdf8" font-family="monospace" font-size="10.5" font-weight="800">CLAVES ARQUITECTÓNICAS (CALLE AL SUR)</text>')
    notes = [
        "1. Casa retranqueada al Norte: 10–11,2 m de jardín Sur privado.",
        "2. Vado en esquina SO lejos del paso de cebra existente en SE.",
        "3. Entrada 100 % recta a Garaje Cerrado sin cruzar el jardín.",
        "4. Garaje + Salón ciego Oeste escudan los galpones vecinos.",
        "5. Solar limpio (0 € derribo/segregación) + vistas valle Sur.",
    ]
    for i, nt in enumerate(notes):
        svg.append(f'<text x="{px+26}" y="{ny_t+46+i*20}" fill="#e2e8f0" font-family="monospace" font-size="9.6">{nt}</text>')

    # Cajetín inferior
    cy_b = H - 110
    svg.append(f'<rect x="{px+14}" y="{cy_b}" width="{pw-28}" height="74" fill="#0f172a" stroke="#38bdf8" stroke-width="1.2"/>')
    svg.append(f'<text x="{px+26}" y="{cy_b+24}" fill="#f8fafc" font-family="monospace" font-size="11.5" font-weight="900">HOGAR OLEIROS — SANTA CRUZ 735 m² (PEDREIRAS)</text>')
    svg.append(f'<text x="{px+26}" y="{cy_b+44}" fill="#94a3b8" font-family="monospace" font-size="9.8">Rama: feature/parcela-santa-cruz-pedreiras-735m2 · B+1 + Garaje</text>')
    svg.append(f'<text x="{px+26}" y="{cy_b+62}" fill="#34d399" font-family="monospace" font-size="9.8" font-weight="700">SSOT: espacios/IMPLANTACION_PARCELA_735M2_SANTA_CRUZ.md</text>')

    svg.append('</svg>')

    out_dir = "/home/antigravity/landslore/oleiros/propuestas/compilador_agnostico"
    os.makedirs(out_dir, exist_ok=True)
    svg_path = os.path.join(out_dir, "plano_implantacion_parcela_735m2_santa_cruz.svg")
    png_path = os.path.join(out_dir, "plano_implantacion_parcela_735m2_santa_cruz.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    ok = export_svg_to_png(svg_path, png_path, W, H)
    print(f"Parcela Santa Cruz={area:.2f} m2 | SVG={os.path.getsize(svg_path)} B | PNG={'OK ' + str(os.path.getsize(png_path)) + ' B' if ok else 'FAIL'}")


if __name__ == "__main__":
    build_site_plan()
