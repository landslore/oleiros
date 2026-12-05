#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_presupuesto_900m2_y_alquiler.py
=======================================
Calcula con precisión:
1) Presupuesto integral llave en mano (sin suelo y con simulación de suelo) de la
   Vivienda Principal B+1 + Garaje Cerrado en parcela llana de 900 m² (acceso Oeste),
   incluyendo demoliciones y segregación de 400 m² NO.
2) Presupuesto de construcción y análisis financiero/ROI de la Casa Compacta de Alquiler
   (132 m² B+1 · 3D + Despacho) en la parcela segregada de 400 m² (Oleiros).
"""

import csv
import json


def fmt_eur(v: float) -> str:
    return f"{v:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def calc_main_house():
    # Superficies exactas desde espacios/PLANTA_BAJA_TOPOLOGIA.md y PLANTA_ALTA_TOPOLOGIA.md
    sup_vivienda_cerrada = 126.56 + 111.36   # 237.92 m² climatizados (100%)
    sup_garaje_cerrado = 32.48               # 32.48 m² garaje PB-01 (ratio 65% = 21.11 m² eq.)
    sup_porches = 38.40 + 3.60               # 42.00 m² porches cubiertos (ratio 50% = 21.00 m² eq.)
    sup_equiv = sup_vivienda_cerrada + sup_garaje_cerrado * 0.65 + sup_porches * 0.50  # 280.032 m²

    scenarios = {
        "Estandar": {
            "nombre": "1. Estándar / Funcional",
            "coste_m2": 1500.0,
            "cierres_urb": 18000.0,
            "cocina": 16000.0,
            "piscina": 0.0,
            "demolicion_neto": 20000.0,
            "segregacion_total": 7000.0,
            "hon_pct": 0.10,
            "imp_pct": 0.05,
        },
        "Media_Alta": {
            "nombre": "2. Calidad Media-Alta",
            "coste_m2": 1800.0,
            "cierres_urb": 24000.0,
            "cocina": 22000.0,
            "piscina": 22000.0,
            "demolicion_neto": 23000.0,
            "segregacion_total": 7500.0,
            "hon_pct": 0.11,
            "imp_pct": 0.07,
        },
        "Passivhaus_Premium": {
            "nombre": "3. Passivhaus Premium (Especificación Proyecto)",
            "coste_m2": 2100.0,
            "cierres_urb": 28000.0,   # Parcela 900m², valla divisoria 400m², carril 3,5m, seto Sur, cancela auto
            "cocina": 28000.0,        # Santos Fine 18,7 m² + isla 3m Dekton + Bora Pure + Serie 8
            "piscina": 26500.0,       # 7,5 x 3,5 m salina gunitada + porcelánico C3
            "demolicion_neto": 25000.0,  # 2 bloques a derribar + gestión RCD + proyecto derribo
            "segregacion_total": 7500.0, # Topográfico GML, proyecto parcelación, tasa Concello, notaría/reg/AJD
            "hon_pct": 0.115,
            "imp_pct": 0.08,
        },
    }

    out = {}
    for k, s in scenarios.items():
        contrata_edif = sup_equiv * s["coste_m2"]
        pem = contrata_edif / 1.19
        gg_bi = contrata_edif - pem

        # Demoliciones (conservador al 21% IVA por obra previa independiente + licencia derribo ~5.3% sobre PEM derribo)
        demo_neto = s["demolicion_neto"]
        demo_iva21 = demo_neto * 0.21
        demo_tasa = (demo_neto / 1.19) * 0.053
        total_demo = demo_neto + demo_iva21 + demo_tasa

        # Segregación (topografía GML, licencia parcelación Oleiros, notaría, registro, AJD)
        total_seg = s["segregacion_total"]

        # Estudios previos (topográfico + geotécnico)
        estudios = (750.0 + (1600.0 if k == "Passivhaus_Premium" else 1300.0)) * 1.21

        # Base contrata obra nueva (vivienda + garaje + porches + cierres + cocina + piscina)
        base_obra = contrata_edif + s["cierres_urb"] + s["cocina"] + s["piscina"]
        iva_obra_10 = base_obra * 0.10

        # Honorarios técnicos (Arquitecto + Aparejador + Blower Door/Ensayos + IVA 21%)
        hon_neto = pem * s["hon_pct"] + 3400.0
        hon_iva21 = hon_neto * 0.21
        total_hon = hon_neto + hon_iva21

        # Licencias y tasas Concello de Oleiros (ICIO 4% + Tasa 1,3% = 5,3% sobre PEM)
        tasas_oleiros = pem * 0.053

        # Acometidas definitivas (luz, agua, saneamiento, fibra + IVA 21%; menor desvío por preexistencia)
        acometidas = 4500.0 * 1.21

        # Notaría, Registro y AJD Obra Nueva (1,5% Galicia sobre base obra)
        juridico_obra = 3000.0 + base_obra * 0.015 + 1800.0

        # Contingencias (sobre base obra; en parcela llana menor riesgo excavación, mantenemos colchón prudente)
        contingencias = base_obra * s["imp_pct"]

        total_sin_suelo = (
            total_demo + total_seg + estudios +
            base_obra + iva_obra_10 +
            total_hon + tasas_oleiros + acometidas + juridico_obra + contingencias
        )

        # Opción sin piscina inicial (Fase 2)
        ahorro_piscina = s["piscina"] * (1.10 + 0.015 + s["imp_pct"])

        out[k] = {
            "nombre": s["nombre"],
            "sup_equiv": round(sup_equiv, 2),
            "pem": pem,
            "gg_bi": gg_bi,
            "contrata_edif": contrata_edif,
            "cierres_urb": s["cierres_urb"],
            "cocina": s["cocina"],
            "piscina": s["piscina"],
            "base_obra": base_obra,
            "iva_obra_10": iva_obra_10,
            "total_demo": total_demo,
            "total_seg": total_seg,
            "estudios": estudios,
            "total_hon": total_hon,
            "tasas_oleiros": tasas_oleiros,
            "acometidas": acometidas,
            "juridico_obra": juridico_obra,
            "contingencias": contingencias,
            "TOTAL_SIN_SUELO": total_sin_suelo,
            "TOTAL_SIN_SUELO_SIN_PISCINA": total_sin_suelo - ahorro_piscina,
        }
    return out


def calc_rental_house():
    # Casa Compacta Alquiler en Parcela Segregada 400 m² NO (Ord. 2B: max 80 m² PB / 140 m² B+1)
    # Diseño: PB 74,00 m² + P1 58,00 m² = 132,00 m² construidos cerrados + 14,00 m² porche Sur + pérgola ligera
    sup_cerrada = 132.00
    sup_porche = 14.00
    sup_equiv = sup_cerrada + sup_porche * 0.50  # 139.00 m² equiv.

    scenarios = {
        "Funcional_Inversion": {
            "nombre": "1. Funcional Inversión (Óptima Alquiler)",
            "coste_m2": 1500.0,     # Obra nueva A+, SATE 10cm, Aerotermia suelo radiante, Cortizo doble vidrio
            "cierres_jardin": 11000.0,
            "cocina_muebles": 18000.0,  # Cocina equipada + armarios + mobiliario alquiler listo para entrar
            "hon_pct": 0.10,
            "imp_pct": 0.05,
        },
        "Media_Alta_Boutique": {
            "nombre": "2. Media-Alta Boutique (Alineada estética vivienda principal)",
            "coste_m2": 1700.0,     # Mismos acabados exteriores NCS/granito/Iroko + interiores roble/porcelánico
            "cierres_jardin": 13500.0,
            "cocina_muebles": 24000.0,
            "hon_pct": 0.105,
            "imp_pct": 0.06,
        },
    }

    out = {}
    for k, s in scenarios.items():
        contrata_edif = sup_equiv * s["coste_m2"]
        pem = contrata_edif / 1.19
        base_obra = contrata_edif + s["cierres_jardin"] + s["cocina_muebles"]
        # IVA: 10% en ejecución de obra de edificación vivienda para promotor (art. 91.Uno.3 LIVA)
        # (Nota: mobiliario suelto al 21%, simplificado aquí con 6.000€ muebles al 21% y resto al 10%)
        iva_obra = (base_obra - 8000.0) * 0.10 + 8000.0 * 0.21
        estudios = (600.0 + 1100.0) * 1.21
        hon = (pem * s["hon_pct"] + 2200.0) * 1.21
        tasas = pem * 0.053
        acometidas = 4000.0 * 1.21
        juridico = 2500.0 + base_obra * 0.015 + 1400.0
        contingencias = base_obra * s["imp_pct"]

        total_independiente = base_obra + iva_obra + estudios + hon + tasas + acometidas + juridico + contingencias
        # Ahorro estimado por ejecución simultánea con la vivienda principal (~9% en contrata/técnicos/medios auxiliares)
        ahorro_simultanea = (contrata_edif * 0.08 + hon * 0.15)
        total_simultanea = total_independiente - ahorro_simultanea

        # Rentabilidad Alquiler Larga Estancia Oleiros (LAU vivienda habitual — 100% legal en Oleiros)
        renta_mensual_conserv = 1850.0 if k == "Funcional_Inversion" else 2000.0
        renta_mensual_optim = 2050.0 if k == "Funcional_Inversion" else 2250.0
        bruto_anual = renta_mensual_conserv * 12
        gastos_anuales = bruto_anual * 0.12  # IBI (~650€), seguro hogar+impago (~900€), mantenimiento/vacío
        neto_anual = bruto_anual - gastos_anuales

        yield_bruto_obra = (bruto_anual / total_simultanea) * 100
        yield_neto_obra = (neto_anual / total_simultanea) * 100
        # Incluyendo coste de oportunidad del suelo (130.000 € de venta perdida de la parcela de 400 m²)
        capital_total_con_suelo = total_simultanea + 130000.0
        yield_bruto_total = (bruto_anual / capital_total_con_suelo) * 100
        yield_neto_total = (neto_anual / capital_total_con_suelo) * 100

        out[k] = {
            "nombre": s["nombre"],
            "sup_equiv": sup_equiv,
            "pem": pem,
            "contrata_edif": contrata_edif,
            "base_obra": base_obra,
            "iva_obra": iva_obra,
            "hon": hon,
            "tasas": tasas,
            "acometidas": acometidas,
            "juridico": juridico,
            "contingencias": contingencias,
            "TOTAL_INDEPENDIENTE": total_independiente,
            "TOTAL_SIMULTANEA": total_simultanea,
            "renta_mensual_rango": f"{renta_mensual_conserv:.0f}–{renta_mensual_optim:.0f} €/mes",
            "bruto_anual": bruto_anual,
            "neto_anual": neto_anual,
            "yield_bruto_obra": yield_bruto_obra,
            "yield_neto_obra": yield_neto_obra,
            "yield_bruto_total": yield_bruto_total,
            "yield_neto_total": yield_neto_total,
        }
    return out


if __name__ == "__main__":
    main_res = calc_main_house()
    rent_res = calc_rental_house()

    print("=== 1. PRESUPUESTO VIVIENDA PRINCIPAL 900 m² (SIN COMPRA DE SUELO) ===")
    for k, v in main_res.items():
        print(f"\n[{v['nombre']}] (Sup. equiv: {v['sup_equiv']} m²)")
        print(f"  Demoliciones (2 bloques + IVA/tasas): {fmt_eur(v['total_demo'])}")
        print(f"  Segregación 400+900 m² (all-in):      {fmt_eur(v['total_seg'])}")
        print(f"  Estudios previos (IVA incl.):         {fmt_eur(v['estudios'])}")
        print(f"  PEM base vivienda+garaje+porches:     {fmt_eur(v['pem'])}")
        print(f"  Contrata edificación (PEM+19%):       {fmt_eur(v['contrata_edif'])}")
        print(f"  Cierres/Urb + Cocina + Piscina:       {fmt_eur(v['cierres_urb'] + v['cocina'] + v['piscina'])}")
        print(f"  IVA Obra Nueva (10%):                 {fmt_eur(v['iva_obra_10'])}")
        print(f"  Honorarios técnicos (IVA 21% incl.):  {fmt_eur(v['total_hon'])}")
        print(f"  Tasas/ICIO Concello Oleiros (5,3%):   {fmt_eur(v['tasas_oleiros'])}")
        print(f"  Acometidas (IVA 21% incl.):           {fmt_eur(v['acometidas'])}")
        print(f"  Notaría, Registro y AJD (1,5%):       {fmt_eur(v['juridico_obra'])}")
        print(f"  Colchón contingencias:                {fmt_eur(v['contingencias'])}")
        print(f"  >>> TOTAL SIN SUELO (con piscina):    {fmt_eur(v['TOTAL_SIN_SUELO'])}")
        print(f"  >>> TOTAL SIN SUELO (sin piscina):    {fmt_eur(v['TOTAL_SIN_SUELO_SIN_PISCINA'])}")

    print("\n=== 2. PRESUPUESTO Y ROI CASA ALQUILER 400 m² (132 m² B+1) ===")
    for k, v in rent_res.items():
        print(f"\n[{v['nombre']}] (Sup. equiv: {v['sup_equiv']} m²)")
        print(f"  PEM base:                             {fmt_eur(v['pem'])}")
        print(f"  Base obra (edif+jardin+cocina/mueb):  {fmt_eur(v['base_obra'])}")
        print(f"  TOTAL OBRA INDEPENDIENTE (IVA incl.): {fmt_eur(v['TOTAL_INDEPENDIENTE'])}")
        print(f"  TOTAL OBRA SIMULTÁNEA (-8%/-15%):     {fmt_eur(v['TOTAL_SIMULTANEA'])}")
        print(f"  Renta Larga Estancia Oleiros:         {v['renta_mensual_rango']} ({fmt_eur(v['bruto_anual'])}/año bruto)")
        print(f"  Flujo neto pre-IRPF (~12% gastos):    {fmt_eur(v['neto_anual'])}/año (con 50% reducción IRPF LAU)")
        print(f"  Rentabilidad s/ coste obra simult.:   {v['yield_bruto_obra']:.2f}% bruta | {v['yield_neto_obra']:.2f}% neta")
        print(f"  Rentabilidad s/ total (+130k suelo):  {v['yield_bruto_total']:.2f}% bruta | {v['yield_neto_total']:.2f}% neta")

    # Exportar CSV vivienda principal 900m²
    with open("presupuesto_vivienda_900m2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["PARTIDA (PARCELA 900 m² · SIN COMPRA DE SUELO)", "1. ESTÁNDAR", "2. MEDIA-ALTA", "3. PASSIVHAUS PREMIUM"])
        keys_map = [
            ("Demolición 2 construcciones + RCD + licencia (IVA incl.)", "total_demo"),
            ("Segregación 1.300 -> 400 + 900 m² (topog., tasas, notaría/reg)", "total_seg"),
            ("Estudios previos (Topográfico + Geotécnico, IVA 21%)", "estudios"),
            ("PEM base (237,92 m² viv. + 32,48 m² garaje + 42 m² porches)", "pem"),
            ("Gastos Generales (13%) + Beneficio Industrial (6%)", "gg_bi"),
            ("Contrata Edificación (280,03 m² equiv.)", "contrata_edif"),
            ("Cierres parcela 900 m², valla divisoria, carril y seto Sur", "cierres_urb"),
            ("Cocina equipada Santos Fine + electrodomésticos", "cocina"),
            ("Piscina salina 7,5×3,5 m + solárium", "piscina"),
            ("IVA Reducido Autopromoción (10% obras)", "iva_obra_10"),
            ("Honorarios Técnicos (Arq. + Apar. + Blower Door + IVA 21%)", "total_hon"),
            ("Licencias y Tasas Concello Oleiros (ICIO 4% + Tasa 1,3%)", "tasas_oleiros"),
            ("Acometidas definitivas (Luz, Agua, Fibra + IVA 21%)", "acometidas"),
            ("Notaría, Registro y AJD Obra Nueva (1,5%)", "juridico_obra"),
            ("Colchón de Contingencias e Imprevistos (5%–8%)", "contingencias"),
            ("TOTAL INVERSIÓN SIN COMPRA DE SUELO (con piscina)", "TOTAL_SIN_SUELO"),
            ("TOTAL INVERSIÓN SIN COMPRA DE SUELO (sin piscina Fase 1)", "TOTAL_SIN_SUELO_SIN_PISCINA"),
        ]
        for label, field in keys_map:
            w.writerow([label, fmt_eur(main_res["Estandar"][field]), fmt_eur(main_res["Media_Alta"][field]), fmt_eur(main_res["Passivhaus_Premium"][field])])

    with open("presupuesto_casa_alquiler_400m2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["PARTIDA CASA ALQUILER (PARCELA SEGREGADA 400 m² · 132 m² B+1)", "1. FUNCIONAL INVERSIÓN", "2. MEDIA-ALTA BOUTIQUE"])
        for label, field in [
            ("PEM base (132 m² cerrados + 14 m² porche = 139 m² equiv.)", "pem"),
            ("Contrata Edificación (1.500 / 1.700 €/m²)", "contrata_edif"),
            ("Base Obra Total (Edif. + cierres/jardín + cocina/muebles)", "base_obra"),
            ("IVA Obras y Equipamiento", "iva_obra"),
            ("Honorarios Técnicos + Ensayos (IVA 21%)", "hon"),
            ("Tasas e ICIO Concello de Oleiros (5,3%)", "tasas"),
            ("Acometidas independientes (IVA 21%)", "acometidas"),
            ("Notaría, Registro y AJD Obra Nueva (1,5%)", "juridico"),
            ("Contingencias (5%–6%)", "contingencias"),
            ("TOTAL OBRA INDEPENDIENTE (sin suelo)", "TOTAL_INDEPENDIENTE"),
            ("TOTAL OBRA SIMULTÁNEA CON CASA PRINCIPAL (sin suelo)", "TOTAL_SIMULTANEA"),
            ("Ingresos Brutos Anuales Alquiler Larga Estancia (Oleiros)", "bruto_anual"),
            ("Flujo Neto Anual pre-IRPF (-12% gastos)", "neto_anual"),
        ]:
            w.writerow([label, fmt_eur(rent_res["Funcional_Inversion"][field]), fmt_eur(rent_res["Media_Alta_Boutique"][field])])

    print("\nCSVs exportados correctamente.")
