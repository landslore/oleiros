# Presupuesto Realista — Parcela 900 m² (+ 400 m² Segregada NO) · Acceso Oeste
## Vivienda Principal B+1 (237,92 m²) + Garaje Cerrado (32,48 m²) + Porches (42,00 m²) + Demoliciones + Segregación

> **Rama:** `feature/ajuste-parcela-acceso-oeste`  
> **Ubicación:** Concello de Oleiros (A Coruña) · Terreno llano (`±0,00 m`)  
> **Fuentes SSOT:** [`PLANTA_BAJA_TOPOLOGIA.md`](../espacios/PLANTA_BAJA_TOPOLOGIA.md), [`PLANTA_ALTA_TOPOLOGIA.md`](../espacios/PLANTA_ALTA_TOPOLOGIA.md), [`IMPLANTACION_PARCELA_900M2.md`](../espacios/IMPLANTACION_PARCELA_900M2.md)  
> **Script y CSV:** [`generar_presupuesto_900m2_y_alquiler.py`](../generar_presupuesto_900m2_y_alquiler.py) · [`presupuesto_vivienda_900m2.csv`](../presupuesto_vivienda_900m2.csv)  
> **Plan Financiero Real (`200k €` suelo · `450k €` liquidez · 2 Fases):** [`ESTRATEGIA_FINANCIERA_2_FASES_OLEIROS.md`](./ESTRATEGIA_FINANCIERA_2_FASES_OLEIROS.md)

---

## 1. Medición y Superficie Equivalente de Contrata

| Concepto | Superficie Real | Coeficiente Contrata | Superficie Equivalente |
| :--- | :---: | :---: | :---: |
| **Vivienda Climatizada Cerrada PB + P1** (`126,56 + 111,36 m²`) | `237,92 m²` | `100 %` | `237,92 m²` |
| **Garaje Cerrado 2 Coches + Surf/Bicis (`PB-01`)** | `32,48 m²` | `65 %` | `21,11 m²` |
| **Exteriores Cubiertos (`PB-14` Porche Sur `38,40` + `PB-02` Porche Oeste `3,60`)** | `42,00 m²` | `50 %` | `21,00 m²` |
| **TOTAL SUPERFICIE EQUIVALENTE DE CONTRATA** | **`312,40 m²`** | — | **`280,03 m² equiv.`** |

*(Patio Claustro `10,24 m²` abierto al cielo y tarima Iroko/churrasqueira integrados en las partidas de edificación y urbanización).*

---

## 2. Presupuesto Integral Llave en Mano (SIN COMPRA DE SUELO)

> **Nota sobre el terreno:** Al estar todavía pendiente de fijar el precio de compra exacto de la finca matriz de `1.300 m²`, se presenta primero la inversión **sin adquisición de suelo** (incluyendo demoliciones y segregación completa), y en la Sección 3 el impacto neto al comprar el suelo y monetizar los `400 m²` segregados.

| Capítulo / Partida | 1. Estándar / Funcional (`1.500 €/m²`) | 2. Calidad Media-Alta (`1.800 €/m²`) | 3. Passivhaus Premium (`2.100 €/m²`) | Observaciones / Fiscalidad |
| :--- | :---: | :---: | :---: | :--- |
| **A. Demoliciones de Preexistencias (2 Bloques)** | **25.090,76 €** | **28.854,37 €** | **31.363,45 €** | Proyecto derribo, picado, RCD, tasa Oleiros e IVA 21 % |
| **B. Segregación Urbanística (`1.300 → 400 + 900 m²`)** | **7.000,00 €** | **7.500,00 €** | **7.500,00 €** | Topográfico GML, proyecto parcelación, tasa, notaría/reg/AJD |
| **C. Estudios Previos (Topográfico + Geotécnico)** | **2.480,50 €** | **2.480,50 €** | **2.843,50 €** | Sondeo roca granítica Oleiros + IVA 21 % |
| **D. Ejecución de Obra (Contrata + Equipamientos)** | **499.452,80 €** | **629.263,36 €** | **737.623,92 €** | Base imponible obras + IVA reducido 10 % |
| · PEM Edificación (`280,03 m² equiv.`) | *352.981,51 €* | *423.577,82 €* | *494.174,12 €* | Coste directo materiales + mano de obra |
| · Gastos Generales (13 %) + Beneficio Industrial (6 %) | *67.066,49 €* | *80.479,78 €* | *93.893,08 €* | Margen constructora (19 %) |
| · *Subtotal Contrata Edificación* | *(420.048,00 €)* | *(504.057,60 €)* | *(588.067,20 €)* | *Casa B+1 + Garaje cerrado + Porches + Claustro* |
| · Cierres 900 m², valla divisoria, carril 3,5 m y seto Sur | *18.000,00 €* | *24.000,00 €* | *28.000,00 €* | Incluye cancela motorizada y ajardinamiento base |
| · Cocina Santos Fine (`18,7 m²`) + Electrodomésticos | *16.000,00 €* | *22.000,00 €* | *28.000,00 €* | Isla 3,00 m, Dekton, Bora Pure, Serie 8 |
| · Piscina Salina (`7,5 × 3,5 m`) + Solárium | *0,00 €* | *22.000,00 €* | *26.500,00 €* | Gunitada, porcelánico C3, clorador salino |
| · IVA Reducido Autopromoción (10 %) | *45.404,80 €* | *57.205,76 €* | *67.056,72 €* | Art. 91 LIVA vivienda habitual autopromotor |
| **E. Honorarios Facultativos y Ensayos (IVA 21 %)** | **46.824,76 €** | **60.492,21 €** | **72.878,33 €** | Arquitecto + Aparejador + CSS + Blower Door |
| **F. Licencias y Tasas Concello de Oleiros (5,3 %)** | **18.708,02 €** | **22.449,62 €** | **26.191,23 €** | ICIO 4,0 % + Tasa 1,3 % s/ PEM *(+4.000 € fianza RCD devolvible)* |
| **G. Acometidas Definitivas (IVA 21 %)** | **5.445,00 €** | **5.445,00 €** | **5.445,00 €** | Electricidad UFD, agua/saneamiento Oleiros, fibra |
| **H. Notaría, Registro y AJD Obra Nueva (1,5 %)** | **11.610,72 €** | **13.380,86 €** | **14.858,51 €** | Declaración Obra Nueva, Fin de Obra, tasaciones banco |
| **I. Colchón de Contingencias (5 % / 7 % / 8 %)** | **22.702,40 €** | **40.044,03 €** | **53.645,38 €** | Margen frente a imprevistos / roca / precios |
| **TOTAL SIN COMPRA DE SUELO (con piscina)** | **639.314,96 €** | **809.909,96 €** | **952.349,31 €** | **Coste real llave en mano de construcción y trámites** |
| **TOTAL SIN COMPRA DE SUELO (sin piscina Fase 1)** | **639.314,96 €** | **783.839,96 €** | **920.681,81 €** | *Preinstalación piscina dejada lista para Fase 2* |

---

## 3. Efecto Financiero de la Segregación de 400 m² y Palancas de Optimización

1. **Impacto del salto de 600 m² a 900 m² + Garaje Cerrado:**
   * Pasar de `241,75 m² equiv.` (sin garaje cerrado) a `280,03 m² equiv.` (+ garaje cerrado `32,48 m²`, claustro `3,20 m`, P1 de `3,00 m` y porche `3,20 m`) más `~38.900 €` de demoliciones + segregación añade aproximadamente **`+140.000 – 156.000 €`** de coste de obra frente a la versión de 600 m².
2. **Compensación directa mediante los `400 m²` segregados:**
   * **Si vendéis la parcela segregada de `400 m²`** (valor mercado Oleiros: **`115.000 – 150.000 €`**): recuperáis prácticamente el **100 % del sobrecoste** de ampliar la casa, cerrar el garaje y demoler las construcciones existentes, disfrutando de una finca de `900 m²` al coste neto de una de `600 m²`.
   * **Si construís la vivienda de alquiler en los `400 m²`:** ver estudio completo de inversión y rentabilidad en [`PROYECTO_CASA_ALQUILER_400M2_OLEIROS.md`](./PROYECTO_CASA_ALQUILER_400M2_OLEIROS.md).
3. **Palanca de eficiencia presupuestaria sin perder diseño:**
   * Optar por **Calidad Media-Alta (`1.800 €/m²` → `809.910 €`, o `783.840 €` sin piscina)** mantiene la estética 100 % idéntica (SATE 10–12 cm, granito, Cortizo RPT, aerotermia con suelo radiante, VMC y cocina Santos), ahorrando **`~142.400 €`** frente al estándar Passivhaus certificado (`2.100 €/m²`).

---

## 4. Cronograma Estimado en Concello de Oleiros (30–32 Meses con Segregación + Derribo)

1. **Meses 1–3:** Compra finca matriz (`1.300 m²`) + Topográfico GML + Solicitud simultánea de **Licencia de Segregación** y **Licencia de Demolición** en Concello de Oleiros.
2. **Meses 4–6:** Ejecución de demoliciones (Bloques 1 y 2) + Estudio Geotécnico sobre solar limpio + Inscripción registral de las dos parcelas independientes (`400 m²` y `900 m²`).
3. **Meses 6–13:** Redacción Proyecto Básico/Ejecución y tramitación de **Licencia de Obra Mayor** en Concello de Oleiros (plazo habitual garantista 6–8 meses).
4. **Meses 14–29:** Ejecución de obra en parcela llana (sin excavación de sótano → **14–16 meses de obra**).
5. **Meses 30–32:** Ensayos finales, Fin de Obra, Comunicación Previa de Primera Ocupación y mudanza.
