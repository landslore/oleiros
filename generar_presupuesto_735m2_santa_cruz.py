#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_presupuesto_735m2_santa_cruz.py
=======================================
Presupuesto integral llave en mano y análisis de financiación para:
- Parcela urbana limpia 735 m² en Santa Cruz (Ctra. Santa Cruz - As Pedreiras, Oleiros)
- Precio solar: 210.000 € (+ ITP 8% particular + gastos = 229.300 €) · 0 € derribos · 0 € segregación
- Vivienda B+1 (215,04 m² cerrados) + Garaje Cerrado (30,24 m²) + Porches (35,70 m²) = 252,55 m² equiv.
- Simulación hipoteca autopromotor con 450.000 € iniciales en banco + 145k €/año + 1.800 €/mes Madrid
"""

import csv


def pmt(principal: float, annual_rate: float = 0.0285, years: int = 30) -> float:
    r = annual_rate / 12.0
    n = years * 12
    return principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)


def fmt_eur(v: float) -> str:
    return f"{v:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def calc_budget():
    # Superficies exactas desde espacios/PLANTA_BAJA_TOPOLOGIA.md y PLANTA_ALTA_TOPOLOGIA.md
    sup_vivienda = 113.12 + 101.92  # 215.04 m² climatizados (100 %)
    sup_garaje = 30.24              # 30.24 m² garaje PB-01 (65 % = 19.656 m² eq.)
    sup_porches = 33.60 + 2.10      # 35.70 m² porches cubiertos (50 % = 17.85 m² eq.)
    sup_equiv = sup_vivienda + sup_garaje * 0.65 + sup_porches * 0.50  # 252.546 m² equiv.

    # Compra solar (particular ITP Galicia 8 % + notaría/registro/gestoría 2.500 €)
    precio_solar = 210000.0
    itp_8 = precio_solar * 0.08
    gastos_compra = 2500.0
    total_solar = precio_solar + itp_8 + gastos_compra  # 229.300 €

    scenarios = {
        "Estandar": {
            "nombre": "1. Estándar / Funcional (1.500 €/m²)",
            "coste_m2": 1500.0,
            "cierres_urb": 17500.0,   # Cierre frontal granito 27,25m + cancela + carril SO + jardinería base
            "cocina": 16000.0,
            "piscina": 0.0,
            "hon_pct": 0.10,
            "imp_pct": 0.05,
        },
        "Media_Alta": {
            "nombre": "2. Calidad Media-Alta (1.800 €/m²)",
            "coste_m2": 1800.0,
            "cierres_urb": 22500.0,   # Cierre frontal granito 0,6m + lamas RAL 9005 + seto privacidad + carril SO
            "cocina": 22000.0,        # Cocina Santos Fine 18 m² + isla 2,70 m + Bora Pure
            "piscina": 22000.0,       # Piscina salina 7,5 x 3,5 m + solárium porcelánico C3
            "hon_pct": 0.11,
            "imp_pct": 0.07,
        },
        "Passivhaus_Premium": {
            "nombre": "3. Passivhaus Premium (2.100 €/m²)",
            "coste_m2": 2100.0,
            "cierres_urb": 26500.0,
            "cocina": 28000.0,
            "piscina": 26500.0,
            "hon_pct": 0.115,
            "imp_pct": 0.08,
        },
    }

    res = {}
    for k, s in scenarios.items():
        contrata_edif = sup_equiv * s["coste_m2"]
        pem = contrata_edif / 1.19
        gg_bi = contrata_edif - pem

        estudios = (750.0 + (1600.0 if k == "Passivhaus_Premium" else 1300.0)) * 1.21
        base_obra = contrata_edif + s["cierres_urb"] + s["cocina"] + s["piscina"]
        iva_10 = base_obra * 0.10

        hon_neto = pem * s["hon_pct"] + 3400.0
        total_hon = hon_neto * 1.21

        tasas_oleiros = pem * 0.053
        acometidas = 4800.0 * 1.21
        juridico_obra = 3000.0 + base_obra * 0.015 + 1800.0
        contingencias = base_obra * s["imp_pct"]

        total_sin_suelo = (
            estudios + base_obra + iva_10 + total_hon +
            tasas_oleiros + acometidas + juridico_obra + contingencias
        )
        ahorro_piscina = s["piscina"] * (1.10 + 0.015 + s["imp_pct"])
        total_sin_suelo_sin_piscina = total_sin_suelo - ahorro_piscina

        total_con_suelo = total_solar + total_sin_suelo
        total_con_suelo_sin_piscina = total_solar + total_sin_suelo_sin_piscina

        # Financiación con 450.000 € iniciales + ~103.200 € ahorrados durante 24 meses de proyecto y obra
        # (conservador: 4.300 €/mes con 145k brutos + 1.800 € Madrid - 1.350 € alquiler actual - 3.500 € gastos vida)
        # Dejando 50.000 € de colchón en cuenta al terminar obra:
        caja_24m = 450000.0 + 4300.0 * 24  # 553.200 €
        aportacion_con_colchon = caja_24m - 50000.0  # 503.200 €
        hipoteca_final = max(0.0, total_con_suelo - aportacion_con_colchon)
        hipoteca_sin_piscina = max(0.0, total_con_suelo_sin_piscina - aportacion_con_colchon)
        # También hipoteca considerando SOLO los 450k iniciales (sin contar ahorro durante 24m, dejando 40k colchón = 410k)
        hipoteca_solo_450k = max(0.0, total_con_suelo - 410000.0)

        res[k] = {
            "nombre": s["nombre"],
            "sup_equiv": round(sup_equiv, 2),
            "pem": pem,
            "gg_bi": gg_bi,
            "contrata_edif": contrata_edif,
            "cierres_urb": s["cierres_urb"],
            "cocina": s["cocina"],
            "piscina": s["piscina"],
            "base_obra": base_obra,
            "iva_10": iva_10,
            "estudios": estudios,
            "total_hon": total_hon,
            "tasas_oleiros": tasas_oleiros,
            "acometidas": acometidas,
            "juridico_obra": juridico_obra,
            "contingencias": contingencias,
            "TOTAL_SIN_SUELO": total_sin_suelo,
            "TOTAL_SIN_SUELO_SIN_PISCINA": total_sin_suelo_sin_piscina,
            "TOTAL_SOLAR": total_solar,
            "TOTAL_CON_SUELO": total_con_suelo,
            "TOTAL_CON_SUELO_SIN_PISCINA": total_con_suelo_sin_piscina,
            "HIPOTECA_CON_AHORRO_24M": hipoteca_final,
            "CUOTA_CON_AHORRO_24M": pmt(hipoteca_final),
            "HIPOTECA_SIN_PISC_24M": hipoteca_sin_piscina,
            "CUOTA_SIN_PISC_24M": pmt(hipoteca_sin_piscina),
            "HIPOTECA_SOLO_450K": hipoteca_solo_450k,
            "CUOTA_SOLO_450K": pmt(hipoteca_solo_450k),
        }

    # Exportar CSV
    csv_path = "/home/antigravity/landslore/oleiros/presupuesto_vivienda_735m2_santa_cruz.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Partida", "Estándar (1.500 €/m²)", "Media-Alta (1.800 €/m²)", "Passivhaus Premium (2.100 €/m²)"])
        keys = [
            ("Compra Solar 735 m² (210k + ITP 8% + gastos)", "TOTAL_SOLAR"),
            ("Estudios Previos (Topográfico + Geotécnico, IVA 21%)", "estudios"),
            ("PEM Edificación (252,55 m² equiv.)", "pem"),
            ("Gastos Generales + Beneficio Industrial (19%)", "gg_bi"),
            ("Cierres Frontales Granito/Seto + Carril SO + Jardín", "cierres_urb"),
            ("Cocina Santos Fine + Electrodomésticos", "cocina"),
            ("Piscina Salina 7,5×3,5 m + Solárium", "piscina"),
            ("IVA Reducido Autopromotor (10%)", "iva_10"),
            ("Honorarios Facultativos + Ensayos (IVA 21%)", "total_hon"),
            ("Licencias y Tasas Concello Oleiros (5,3% PEM)", "tasas_oleiros"),
            ("Acometidas Definitivas (IVA 21%)", "acometidas"),
            ("Notaría, Registro y AJD Obra Nueva (1,5%)", "juridico_obra"),
            ("Colchón de Contingencias (5% / 7% / 8%)", "contingencias"),
            ("TOTAL CONSTRUCCIÓN SIN SUELO (con piscina)", "TOTAL_SIN_SUELO"),
            ("TOTAL CONSTRUCCIÓN SIN SUELO (sin piscina)", "TOTAL_SIN_SUELO_SIN_PISCINA"),
            ("TOTAL LLAVE EN MANO CON SOLAR 210k (con piscina)", "TOTAL_CON_SUELO"),
            ("TOTAL LLAVE EN MANO CON SOLAR 210k (sin piscina)", "TOTAL_CON_SUELO_SIN_PISCINA"),
            ("Hipoteca estimada (450k + ahorro 24m, dejando 50k colchón)", "HIPOTECA_CON_AHORRO_24M"),
            ("Cuota mensual 30a al 2,85% (con ahorro 24m)", "CUOTA_CON_AHORRO_24M"),
        ]
        for label, field in keys:
            w.writerow([label, f"{res['Estandar'][field]:.2f}", f"{res['Media_Alta'][field]:.2f}", f"{res['Passivhaus_Premium'][field]:.2f}"])

    print(f"Sup equiv: {sup_equiv:.2f} m2 | Solar con ITP 8%: {fmt_eur(total_solar)}")
    for k, d in res.items():
        print(f"\n[{d['nombre']}]")
        print(f"  Obra sin suelo:   {fmt_eur(d['TOTAL_SIN_SUELO'])} (sin piscina: {fmt_eur(d['TOTAL_SIN_SUELO_SIN_PISCINA'])})")
        print(f"  TOTAL CON SOLAR:  {fmt_eur(d['TOTAL_CON_SUELO'])} (sin piscina: {fmt_eur(d['TOTAL_CON_SUELO_SIN_PISCINA'])})")
        print(f"  Hipoteca (450k + ahorro 24m, 50k colchón): {fmt_eur(d['HIPOTECA_CON_AHORRO_24M'])} -> {fmt_eur(d['CUOTA_CON_AHORRO_24M'])}/mes")
        print(f"  Hipoteca (solo 450k hoy, 40k colchón):     {fmt_eur(d['HIPOTECA_SOLO_450K'])} -> {fmt_eur(d['CUOTA_SOLO_450K'])}/mes")
        print(f"  Contrata máx. sin IVA (base_obra):         {fmt_eur(d['base_obra'])}")


if __name__ == "__main__":
    calc_budget()
