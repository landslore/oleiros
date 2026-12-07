#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_implantacion_parcela_735m2_santa_cruz.py
=================================================
Genera el plano vectorial CAD de Implantación de Parcela (735 m² en Santa Cruz,
Carretera de Santa Cruz a las Pedreiras · Oleiros) — OPCIÓN 2 DEFINITIVA:
- Casa pasante en tercio Sur haciendo de escudo acústico/visual frente a la carretera
- Planta Alta P1 en "U" ABIERTA AL SUR (cero mazacote, sol de invierno al Claustro)
- Gran Jardín-Refugio Privado Trasero NORTE (~320 m² N+E) + Porche 3,00 m + Piscina 7,5×3,5 m
- Acceso rodado directo de solo 5 m en esquina Suroeste (lejos del paso de cebra SE)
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
    # Coordenadas reales en metros (X derecha = Este, Y abajo = Sur — 1:1 con topográfico y ortofoto)
    alpha = math.radians(6.0)
    NW = (0.50, 0.00)
    SW = (0.00, 27.445)
    SE = (SW[0] + 27.25 * math.cos(alpha), SW[1] + 27.25 * math.sin(alpha))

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

    def y_road(x_val):
        t = (x_val - SW[0]) / (SE[0] - SW[0])
        return SW[1] + t * (SE[1] - SW[1])

    # Coordenadas locales Opción 2 (PLANTA_BAJA_TOPOLOGIA.md):
    # X_local = 0..16.60 -> X_parcela = X_local + 3.50 (retranqueo O >= 3,15 m, Este ~6,30 m)
    # Y_local: Porche Norte 9.80..12.80, Casa 12.80..23.60 -> Y_parcela = Y_local - 0.80
    #   => Fachada Sur PB en Y_parcela = 22.80 (a 5,0..6,5 m de la carretera Sur >= 5,00 m OK!)
    #   => Porche Norte termina en Y_parcela = 9.00 -> 9,00..10,20 m libres hasta linde Norte!
    OX_H = 3.50
    OY_H = -0.80

    def rect(x1_l, y1_l, x2_l, y2_l):
        return [
            (OX_H + x1_l, OY_H + y1_l),
            (OX_H + x2_l, OY_H + y1_l),
            (OX_H + x2_l, OY_H + y2_l),
            (OX_H + x1_l, OY_H + y2_l),
        ]

    garage_poly = rect(0.00, 18.00, 5.40, 23.60)      # PB-01 Garaje Cerrado SO (30,24 m²)
    porche_s_poly = rect(5.40, 23.60, 8.40, 24.80)    # PB-02 Porche Entrada Sur
    house_poly = rect(5.40, 12.80, 16.60, 23.60)      # Vivienda PB cerrada (113,12 m²)
    claustro_poly = rect(10.20, 18.00, 13.00, 20.80)  # PB-07 Claustro 2,80x2,80 (bajo U Sur)
    porche_n_poly = rect(5.40, 9.80, 16.60, 12.80)    # PB-14 Porche-Refugio Norte 3,00 m (33,60 m²)
    # P1 en U ABIERTA AL SUR (polígono real en U!)
    p1_u_poly = [
        (OX_H + 5.40, OY_H + 9.80),
        (OX_H + 16.60, OY_H + 9.80),
        (OX_H + 16.60, OY_H + 19.20),
        (OX_H + 13.00, OY_H + 19.20),
        (OX_H + 13.00, OY_H + 18.00),
        (OX_H + 10.20, OY_H + 18.00),
        (OX_H + 10.20, OY_H + 19.20),
        (OX_H + 5.40, OY_H + 19.20),
    ]
    pool_poly = rect(7.50, 3.80, 15.00, 7.30)         # Piscina 7,50 x 3,50 m en Refugio Norte

    # Acceso rodado directo de SOLO 5 m desde vado SO hasta puerta seccional Sur del Garaje
    driveway_poly = [
        (3.50, OY_H + 23.60),
        (8.90, OY_H + 23.60),
        (8.90, y_road(8.90)),
        (3.50, y_road(3.50)),
    ]

    # Sendero peatonal desde entrada Sur hasta Porche Entrada PB-02
    ped_path = [
        (10.30, y_road(10.30) - 0.1),
        (10.30, OY_H + 24.40),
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

    # Paso de cebra existente SE
    zx0 = SE[0] - 0.8
    for i in range(6):
        zoff = 0.7 + i * 0.90
        p_a = (zx0 - 1.5, y_road(zx0 - 1.5) + zoff)
        p_b = (zx0 + 1.5, y_road(zx0 + 1.5) + zoff)
        svg.append(f'<line x1="{sx(p_a[0]):.1f}" y1="{sy(p_a[1]):.1f}" x2="{sx(p_b[0]):.1f}" y2="{sy(p_b[1]):.1f}" stroke="#e2e8f0" stroke-width="4.2" opacity="0.85"/>')
    svg.append(f'<text x="{sx(zx0 - 4.0):.1f}" y="{sy(y_road(zx0)+5.5):.1f}" fill="#fca5a5" font-family="monospace" font-size="9.5" font-weight="800" text-anchor="end" stroke="#070b14" stroke-width="2.5" paint-order="stroke">PASO DE CEBRA EXISTENTE (SE) ──►</text>')

    rm = mid(SW, SE)
    svg.append(f'<text x="{sx(rm[0]-2.0):.1f}" y="{sy(rm[1]+2.8):.1f}" fill="#cbd5e1" font-family="monospace" font-size="11.5" font-weight="800" text-anchor="middle" transform="rotate(6 {sx(rm[0]-2.0):.1f} {sy(rm[1]+2.8):.1f})">CARRETERA DE SANTA CRUZ A LAS PEDREIRAS (27,25 m)</text>')

    # Contexto vecinos + Pradera abierta Norte
    svg.append(f'<text x="{sx(13.5):.1f}" y="{sy(-2.3):.1f}" fill="#4ade80" font-family="monospace" font-size="10.5" font-weight="800" text-anchor="middle">▲ PRADERA VERDE ABIERTA AL NORTE (VISTAS DESPEJADAS SIN EDIFICIOS) ▲</text>')
    vec_o = [(-5.0, 9.0), (-0.8, 9.0), (-0.8, 25.0), (-5.0, 25.0)]
    svg.append(f'<polygon points="{pts_str(vec_o)}" fill="#1e293b" stroke="#64748b" stroke-width="1" stroke-dasharray="4,4" opacity="0.6"/>')
    svg.append(f'<text x="{sx(-2.9):.1f}" y="{sy(17.0):.1f}" fill="#94a3b8" font-family="monospace" font-size="9" font-weight="700" text-anchor="middle" transform="rotate(-90 {sx(-2.9):.1f} {sy(17.0):.1f})">EDIF. ANTIGUAS VECINO OESTE</text>')

    vec_e = [(29.0, 14.0), (33.2, 14.0), (33.2, 23.0), (29.0, 23.0)]
    svg.append(f'<polygon points="{pts_str(vec_e)}" fill="#1e293b" stroke="#64748b" stroke-width="1" stroke-dasharray="4,4" opacity="0.6"/>')
    svg.append(f'<text x="{sx(31.1):.1f}" y="{sy(18.5):.1f}" fill="#94a3b8" font-family="monospace" font-size="9" font-weight="700" text-anchor="middle" transform="rotate(90 {sx(31.1):.1f} {sy(18.5):.1f})">CHALET MODERNO VECINO ESTE</text>')

    # Parcela 735 m²
    svg.append(f'<polygon points="{pts_str(parcel)}" fill="#064e3b" fill-opacity="0.30" stroke="#10b981" stroke-width="2.5"/>')

    # Línea de retranqueo frontal 5 m a carretera Sur
    ret_s1 = (0.1, y_road(0.1) - 5.0)
    ret_s2 = (26.9, y_road(26.9) - 5.0)
    svg.append(f'<line x1="{sx(ret_s1[0]):.1f}" y1="{sy(ret_s1[1]):.1f}" x2="{sx(ret_s2[0]):.1f}" y2="{sy(ret_s2[1]):.1f}" stroke="#f59e0b" stroke-width="1.2" stroke-dasharray="6,5" opacity="0.75"/>')
    svg.append(f'<text x="{sx(18.5):.1f}" y="{sy(y_road(18.5)-2.5):.1f}" fill="#86efac" font-family="monospace" font-size="9.5" font-weight="700" text-anchor="middle">JARDÍN FILTRO FRONTAL (5–6,3 m · SIN VIDA PRIVADA AQUÍ)</text>')

    # Acceso rodado directo de solo 5 m + sendero peatonal Sur
    svg.append(f'<polygon points="{pts_str(driveway_poly)}" fill="#334155" fill-opacity="0.65" stroke="#94a3b8" stroke-width="1.2"/>')
    ped_d = " ".join(("M" if i == 0 else "L") + f" {sx(p[0]):.1f},{sy(p[1]):.1f}" for i, p in enumerate(ped_path))
    svg.append(f'<path d="{ped_d}" fill="none" stroke="#38bdf8" stroke-width="2.6" stroke-dasharray="6,4"/>')
    svg.append(f'<text x="{sx(6.2):.1f}" y="{sy(25.5):.1f}" fill="#e2e8f0" font-family="monospace" font-size="9.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">ACCESO 5 m</text>')
    svg.append(f'<text x="{sx(6.2):.1f}" y="{sy(y_road(6.2)+1.4):.1f}" fill="#38bdf8" font-family="monospace" font-size="9.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">VADO SO (lejos paso cebra)</text>')

    # Volúmenes Opción 2 (Refugio Trasero Norte + Casa Pasante + P1 en U abierta al Sur!)
    svg.append(f'<polygon points="{pts_str(pool_poly)}" fill="#0284c7" fill-opacity="0.60" stroke="#38bdf8" stroke-width="2.0"/>')
    svg.append(f'<polygon points="{pts_str(porche_n_poly)}" fill="#78350f" fill-opacity="0.58" stroke="#f59e0b" stroke-width="1.8"/>')
    svg.append(f'<polygon points="{pts_str(garage_poly)}" fill="#1e293b" stroke="#fb923c" stroke-width="2.2"/>')
    svg.append(f'<polygon points="{pts_str(porche_s_poly)}" fill="#78350f" fill-opacity="0.65" stroke="#fbbf24" stroke-width="1.5"/>')
    svg.append(f'<polygon points="{pts_str(house_poly)}" fill="#0f172a" stroke="#38bdf8" stroke-width="2.4"/>')
    svg.append(f'<polygon points="{pts_str(p1_u_poly)}" fill="none" stroke="#a855f7" stroke-width="2.0" stroke-dasharray="7,4"/>')
    svg.append(f'<polygon points="{pts_str(claustro_poly)}" fill="#14532d" stroke="#4ade80" stroke-width="1.9"/>')

    def label_poly(poly, line1, line2="", col1="#f8fafc", col2="#94a3b8", fs1=10.5, dy_px=0.0):
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy) + dy_px - (4 if line2 else -3):.1f}" fill="{col1}" font-family="monospace" font-size="{fs1}" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">{line1}</text>')
        if line2:
            svg.append(f'<text x="{sx(cx):.1f}" y="{sy(cy) + dy_px + 10:.1f}" fill="{col2}" font-family="monospace" font-size="9.0" font-weight="700" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">{line2}</text>')

    label_poly(pool_poly, "PISCINA 7,5×3,5 m", "100 % secreta · Sol verano 70°", "#e0f2fe", "#bae6fd", 9.5)
    label_poly(porche_n_poly, "PORCHE-REFUGIO NORTE 3,00 m (33,6 m²)", "", "#fde68a", "", 9.5)
    label_poly(garage_poly, "GARAJE CERRADO", "2 coches · 30,2 m²", "#fdba74", "#fed7aa", 10.0)
    label_poly(house_poly, "VIVIENDA PASANTE B+1", "P1 EN \"U\" ABIERTA AL SUR", "#e0f2fe", "#d8b4fe", 10.5, dy_px=-30.0)
    label_poly(claustro_poly, "CLAUSTRO", "2,8×2,8 m", "#bbf7d0", "#86efac", 8.5)

    # Etiquetas de jardines
    svg.append(f'<text x="{sx(14.5):.1f}" y="{sy(2.0):.1f}" fill="#4ade80" font-family="monospace" font-size="10.0" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="2.5" paint-order="stroke">REFUGIO PRIVADO TRASERO NORTE (9–10 m fondo · 0 % VISIBLE DESDE CALLE)</text>')
    svg.append(f'<text x="{sx(23.4):.1f}" y="{sy(14.0):.1f}" fill="#86efac" font-family="monospace" font-size="9.5" font-weight="700" text-anchor="middle" transform="rotate(90 {sx(23.4):.1f} {sy(14.0):.1f})">JARDÍN ESTE ~6,30 m</text>')

    # Cotas de los 4 linderos topográficos
    edges = [
        (NW, NE, "25,65 m (Norte)", (0.0, -0.9)),
        (NE, SE, "28,25 m (Este)", (2.2, 0.0)),
        (SW, NW, "27,45 m (Oeste)", (-2.2, 0.0)),
    ]
    for a_pt, b_pt, txt, off in edges:
        m = mid(a_pt, b_pt)
        svg.append(f'<text x="{sx(m[0]+off[0]):.1f}" y="{sy(m[1]+off[1]):.1f}" fill="#fb923c" font-family="monospace" font-size="11.5" font-weight="800" text-anchor="middle" stroke="#070b14" stroke-width="3" paint-order="stroke">{txt}</text>')

    for pt in parcel:
        svg.append(f'<circle cx="{sx(pt[0]):.1f}" cy="{sy(pt[1]):.1f}" r="4.5" fill="#fb923c" stroke="#070b14" stroke-width="1.4"/>')

    # Rosa de los vientos
    nx, ny = 1280.0, 108.0
    svg.append(f'<circle cx="{nx}" cy="{ny}" r="36" fill="#0f172a" stroke="#38bdf8" stroke-width="1.4"/>')
    svg.append(f'<polygon points="{nx},{ny-28} {nx-9},{ny+6} {nx},{ny-2} {nx+9},{ny+6}" fill="#f97316"/>')
    svg.append(f'<text x="{nx}" y="{ny-38}" fill="#f97316" font-family="monospace" font-size="14" font-weight="900" text-anchor="middle">N</text>')
    svg.append(f'<text x="{nx}" y="{ny+24}" fill="#94a3b8" font-family="monospace" font-size="10" font-weight="700" text-anchor="middle">S</text>')

    # Cabecera
    svg.append('<text x="44" y="48" fill="#f8fafc" font-family="monospace" font-size="15.5" font-weight="800">IMPLANTACIÓN OPCIÓN 2 — PARCELA 735 m² SANTA CRUZ (CASA PASANTE + REFUGIO NORTE)</text>')
    svg.append('<text x="44" y="66" fill="#94a3b8" font-family="monospace" font-size="11">P1 EN "U" ABIERTA AL SUR (CERO MAZACOTE) · PORCHE Y PISCINA 100 % SECRETOS AL NORTE · ACCESO 5 m</text>')

    # Panel técnico derecho
    px, py, pw, ph = 1384.0, 24.0, 512.0, H - 48.0
    svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#0b1120" stroke="#334155" stroke-width="1.2"/>')
    svg.append(f'<rect x="{px}" y="{py}" width="{pw}" height="34" fill="#1e293b" stroke="#334155" stroke-width="1"/>')
    svg.append(f'<text x="{px+16}" y="{py+22}" fill="#38bdf8" font-family="monospace" font-size="11" font-weight="800">CUADRO URBANÍSTICO — OPCIÓN 2 SANTA CRUZ 735 m²</text>')

    rows = [
        ("PARCELA URBANA LIMPIA", f"735,00 m² (polígono {area:.1f} m²)", "#f8fafc"),
        ("Precio Solar / Demoliciones", "210.000 € · 0 € derribos", "#4ade80"),
        ("Frente Vial Sur (Carretera)", "27,25 m (Paso cebra en SE)", "#cbd5e1"),
        ("Linderos (O / E / N)", "27,45 m / 28,25 m / 25,65 m", "#cbd5e1"),
        ("Ocupación Máx. PB (20%)", "147,00 m² legales en PB", "#94a3b8"),
        ("  · PB Vivienda Cerrada", "113,12 m² (11,2×10,8 - claustro)", "#e0f2fe"),
        ("  · PB Garaje Cerrado (SO)", "30,24 m² (acceso directo 5 m)", "#fdba74"),
        ("  · TOTAL OCUPACIÓN PB", "143,36 m² (19,50 % ≤ 20 %) OK", "#4ade80"),
        ("Edificabilidad Máx. (0,35)", "257,25 m² legales B+1", "#94a3b8"),
        ("  · Planta Alta P1 (U Sur)", "101,92 m² (4 piezas Norte 2,80 m)", "#d8b4fe"),
        ("  · TOTAL CONSTRUIDO B+1", "245,28 m² (0,334 ≤ 0,350) OK", "#38bdf8"),
        ("Porche-Refugio Norte", "33,60 m² (100 % oculto tras casa)", "#fde68a"),
        ("Patio Claustro 1:1 (U Sur)", "7,84 m² (2,80 × 2,80 m sol Sur)", "#86efac"),
        ("Jardín-Refugio Norte + Este", "~320 m² privados + Piscina", "#4ade80"),
        ("Retranqueo Frontal Sur", "5,00 – 6,30 m (≥ 5,00 m OK)", "#4ade80"),
        ("Retranqueos (N / O / E)", "9–10 m / ≥ 3,15 m / ~6,30 m OK", "#4ade80"),
    ]
    cy_row = py + 62
    for k, v, col in rows:
        svg.append(f'<text x="{px+16}" y="{cy_row}" fill="#94a3b8" font-family="monospace" font-size="10.5" font-weight="700">{k}</text>')
        svg.append(f'<text x="{px+pw-16}" y="{cy_row}" fill="{col}" font-family="monospace" font-size="10.5" font-weight="800" text-anchor="end">{v}</text>')
        svg.append(f'<line x1="{px+14}" y1="{cy_row+9}" x2="{px+pw-14}" y2="{cy_row+9}" stroke="#1e293b" stroke-width="0.8"/>')
        cy_row += 28

    ly = cy_row + 22
    svg.append(f'<text x="{px+16}" y="{ly}" fill="#38bdf8" font-family="monospace" font-size="11" font-weight="800">LEYENDA DE IMPLANTACIÓN (OPCIÓN 2)</text>')
    legend = [
        ("#10b981", "#064e3b", "Parcela 735 m² Santa Cruz — Refugio Trasero Norte"),
        ("#fb923c", "#1e293b", "Garaje Cerrado PB-01 (acceso recto de solo 5 m en SO)"),
        ("#38bdf8", "#0f172a", "Vivienda PB Pasante (escudo total frente a carretera)"),
        ("#a855f7", "none",    "Planta Alta P1 en \"U\" ABIERTA AL SUR (cero mazacote)"),
        ("#4ade80", "#14532d", "Claustro Solar 2,80×2,80 m (mete sol de invierno al Salón)"),
        ("#f59e0b", "#78350f", "Porche-Refugio Norte 3,00 m + Churrasqueira NE (secreto)"),
        ("#38bdf8", "#0284c7", "Piscina Salina 7,5×3,5 m tras la casa (sol pleno verano)"),
    ]
    ly += 24
    for sc, fc, txt in legend:
        svg.append(f'<rect x="{px+16}" y="{ly-10}" width="18" height="12" fill="{fc}" stroke="{sc}" stroke-width="1.6"/>')
        svg.append(f'<text x="{px+44}" y="{ly}" fill="#cbd5e1" font-family="monospace" font-size="10">{txt}</text>')
        ly += 26

    ny_t = ly + 18
    svg.append(f'<rect x="{px+14}" y="{ny_t}" width="{pw-28}" height="150" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>')
    svg.append(f'<text x="{px+26}" y="{ny_t+22}" fill="#38bdf8" font-family="monospace" font-size="10.5" font-weight="800">CLAVES OPCIÓN 2 (CALLE SUR -> REFUGIO NORTE)</text>')
    notes = [
        "1. Silencio y privacidad 100 %: la casa bloquea la carretera.",
        "2. Fachada Sur escalonada en U (cero mazacote a pie de calle).",
        "3. Sol de invierno entra por Claustro Sur al Salón pasante.",
        "4. En verano (70°) el jardín Norte y piscina tienen sol pleno.",
        "5. Solo 5 m de acceso rodado en SO (ahorra ~70 m² de jardín).",
    ]
    for i, nt in enumerate(notes):
        svg.append(f'<text x="{px+26}" y="{ny_t+46+i*20}" fill="#e2e8f0" font-family="monospace" font-size="9.6">{nt}</text>')

    cy_b = H - 110
    svg.append(f'<rect x="{px+14}" y="{cy_b}" width="{pw-28}" height="74" fill="#0f172a" stroke="#38bdf8" stroke-width="1.2"/>')
    svg.append(f'<text x="{px+26}" y="{cy_b+24}" fill="#f8fafc" font-family="monospace" font-size="11.5" font-weight="900">HOGAR OLEIROS — SANTA CRUZ 735 m² (OPCIÓN 2)</text>')
    svg.append(f'<text x="{px+26}" y="{cy_b+44}" fill="#94a3b8" font-family="monospace" font-size="9.8">Rama: feature/parcela-santa-cruz-pedreiras-735m2 · Casa Pasante</text>')
    svg.append(f'<text x="{px+26}" y="{cy_b+62}" fill="#34d399" font-family="monospace" font-size="9.8" font-weight="700">SSOT: espacios/IMPLANTACION_PARCELA_735M2_SANTA_CRUZ.md</text>')

    svg.append('</svg>')

    out_dir = "/home/antigravity/landslore/oleiros/propuestas/compilador_agnostico"
    os.makedirs(out_dir, exist_ok=True)
    svg_path = os.path.join(out_dir, "plano_implantacion_parcela_735m2_santa_cruz.svg")
    png_path = os.path.join(out_dir, "plano_implantacion_parcela_735m2_santa_cruz.png")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    ok = export_svg_to_png(svg_path, png_path, W, H)
    print(f"Parcela Santa Cruz Opción 2={area:.2f} m2 | SVG={os.path.getsize(svg_path)} B | PNG={'OK ' + str(os.path.getsize(png_path)) + ' B' if ok else 'FAIL'}")


if __name__ == "__main__":
    build_site_plan()
