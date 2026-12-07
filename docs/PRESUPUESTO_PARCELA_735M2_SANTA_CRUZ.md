# Presupuesto y Financiación — Parcela 735 m² Santa Cruz (Ctra. a las Pedreiras · Oleiros)
## Solar Limpio `210.000 €` (`0 €` Derribos · `0 €` Segregación) · Vivienda B+1 (`215,04 m²`) + Garaje Cerrado (`30,24 m²`)

> **Rama:** `feature/parcela-santa-cruz-pedreiras-735m2`  
> **Fuentes SSOT:** [`IMPLANTACION_PARCELA_735M2_SANTA_CRUZ.md`](../espacios/IMPLANTACION_PARCELA_735M2_SANTA_CRUZ.md), [`PLANTA_BAJA_TOPOLOGIA.md`](../espacios/PLANTA_BAJA_TOPOLOGIA.md), [`PLANTA_ALTA_TOPOLOGIA.md`](../espacios/PLANTA_ALTA_TOPOLOGIA.md)  
> **Script y CSV:** [`generar_presupuesto_735m2_santa_cruz.py`](../generar_presupuesto_735m2_santa_cruz.py) · [`presupuesto_vivienda_735m2_santa_cruz.csv`](../presupuesto_vivienda_735m2_santa_cruz.csv)

---

## 1. Superficie Equivalente de Contrata (`735 m²` · Ord. 2B)

| Concepto | Superficie Real | Coeficiente Contrata | Superficie Equivalente |
| :--- | :---: | :---: | :---: |
| **Vivienda Climatizada Cerrada PB + P1** (`113,12 + 101,92 m²`) | `215,04 m²` | `100 %` | `215,04 m²` |
| **Garaje Cerrado 2 Coches + Surf/Bicis (`PB-01`)** | `30,24 m²` | `65 %` | `19,66 m²` |
| **Exteriores Cubiertos (`PB-14` Porche Sur `33,60` + `PB-02` Vuelo `2,10`)** | `35,70 m²` | `50 %` | `17,85 m²` |
| **TOTAL SUPERFICIE EQUIVALENTE DE CONTRATA** | **`280,98 m²`** | — | **`252,55 m² equiv.`** |

---

## 2. Presupuesto Integral Llave en Mano (CON Compra del Solar `210.000 €`)

| Capítulo / Partida | 1. Estándar / Funcional (`1.500 €/m²`) | 2. Calidad Media-Alta (`1.800 €/m²`) | 3. Passivhaus Premium (`2.100 €/m²`) | Observaciones |
| :--- | :---: | :---: | :---: | :--- |
| **0. Compra Solar `735 m²` (Particular · ITP 8 %)** | **`229.300,00 €`** | **`229.300,00 €`** | **`229.300,00 €`** | `210k` + `16,8k` ITP Galicia + `2,5k` gastos *(si empresa: `+30,5k €`)* |
| **Demoliciones y Segregación** | **`0,00 €`** | **`0,00 €`** | **`0,00 €`** | **Solar limpio (ahorra `~36.350 €` y `6 meses` vs. finca `1.300 m²`)** |
| **Estudios Previos (Topográfico + Geotécnico, IVA 21 %)** | `2.480,50 €` | `2.480,50 €` | `2.843,50 €` | Sondeo granito Santa Cruz |
| **Ejecución Obra (Contrata + Cierres + Cocina + Piscina + IVA 10 %)** | **`453.550,90 €`** | **`573.191,08 €`** | **`672.481,26 €`** | Base contrata sin IVA: `412k` / `521k` / `611k €` |
| · *Contrata Edificación (`252,55 m² equiv.`)* | *378.819,00 €* | *454.582,80 €* | *530.346,60 €* | *Casa B+1 + Garaje cerrado + Porche Sur + Claustro* |
| · *Cierres Frontales Granito/Seto + Carril SO + Jardín* | *17.500,00 €* | *22.500,00 €* | *26.500,00 €* | *Privacidad frontal frente a Ctra. Santa Cruz - Pedreiras* |
| · *Cocina Santos Fine + Electrodomésticos* | *16.000,00 €* | *22.000,00 €* | *28.000,00 €* | *Isla 2,70 m + Dekton + Bora Pure* |
| · *Piscina Salina (`7,5 × 3,5 m`) + Solárium* | *0,00 €* | *22.000,00 €* | *26.500,00 €* | *Soleada al Sur tras seto perimetral* |
| **Honorarios Facultativos y Ensayos (IVA 21 %)** | `42.633,07 €` | `54.960,57 €` | `66.120,03 €` | Arquitecto + Aparejador + CSS + Blower Door |
| **Licencias y Tasas Concello Oleiros (`5,3 %` PEM)** | `16.871,77 €` | `20.246,12 €` | `23.620,48 €` | ICIO 4,0 % + Tasa 1,3 % *(+3.500 € fianza RCD devolvible)* |
| **Acometidas Definitivas (IVA 21 %)** | `5.808,00 €` | `5.808,00 €` | `5.808,00 €` | Luz, agua, saneamiento (`registro` SE) y fibra |
| **Notaría, Registro y AJD Obra Nueva (`1,5 %`)** | `10.984,79 €` | `12.616,24 €` | `13.970,20 €` | Escritura Obra Nueva, Fin de Obra y tasaciones |
| **Colchón de Contingencias (`5 % / 7 % / 8 %`)** | `20.615,95 €` | `36.475,80 €` | `48.907,73 €` | Margen imprevistos de obra |
| **SUBTOTAL CONSTRUCCIÓN SIN SUELO (con piscina)** | **`552.944,48 €`** | **`705.776,26 €`** | **`833.760,06 €`** | **`~104.000 €` menos de obra que en parcela `900 m²`** |
| **TOTAL LLAVE EN MANO CON SOLAR `210k €` (con piscina)** | **`782.244,48 €`** | **`935.076,26 €`** | **`1.063.060,06 €`** | **Operación cerrada completa** |
| **TOTAL LLAVE EN MANO CON SOLAR `210k €` (sin piscina Fase 1)** | **`782.244,48 €`** | **`909.006,26 €`** | **`1.031.392,56 €`** | *Preinstalación lista para Fase 2* |

---

## 3. Encaje Financiero con vuestros `450k €` + `145k €/año` + `1.800 €/mes` Madrid

Con **`450.000 €` iniciales** y ahorrando `~4.300 €/mes` de forma conservadora durante los **24 meses** de licencia + obra (`+103.200 €` = `553.200 €` acumulados, dejando **`50.000 €` libres de colchón** en el banco):

| Calidad Elegida | Aportación Propia *(dejando `50k €` libres)* | **Hipoteca Final** | Cuota 30 años *(2,85 %)* | Ratio DTI *(sobre `9.150 €` netos)* | Encaje Bancario (`≤ 100 %` Contrata) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Estándar / Funcional (`782,2k €`)** | `503.200 €` | **`279.044 €`** | **`1.154 €/mes`** | **`12,6 %`** | 🟢 **Sobradísima** *(cuota menor que vuestro alquiler actual de `1.350 €`)* |
| **2. Calidad Media-Alta CON piscina (`935,1k €`)** | `503.200 €` | **`431.876 €`** | **`1.786 €/mes`** | **`19,5 %`** | 🟢 **Óptima** *(tope contrata `521k €`)* |
| **2B. Calidad Media-Alta SIN piscina (`909,0k €`)** | `503.200 €` | **`405.806 €`** | **`1.678 €/mes`** | **`18,3 %`** | 🟢 **Óptima** |
| **3. Passivhaus Premium CON piscina (`1.063,1k €`)** | `503.200 €` | **`559.860 €`** | **`2.315 €/mes`** | **`25,3 %`** | 🟢 **Viable** *(tope contrata `611k €`)* |

---

## 4. Comparativa Rápida: Santa Cruz `735 m²` (`210k €`) vs. Finca `1.300 m²` (`200k €`)

| Criterio | Parcela Santa Cruz – Pedreiras (`735 m²` · `210k €`) | Finca `1.300 m²` (`200k €` · 2 Fases) |
| :--- | :--- | :--- |
| **Ubicación / Entorno** | **Santa Cruz (a minutos de playa y núcleo urbano)**, vistas abiertas al valle Sur | Menos céntrica, bloque en altura al Sur |
| **Plazo hasta mudarse a la Casa Grande** | **~24–26 meses** (1 sola licencia y 1 sola obra; sin derribos ni segregación) | **~54–63 meses** (2 obras encadenadas + derribos + segregación) |
| **Coste de Obra Media-Alta + Piscina + Solar** | **`935.076 €`** → Hipoteca **`~432k €`** (`1.786 €/mes`, DTI `19,5 %`) | **`1,38 M€`** ambas casas → Deuda `~705k €`, pero **genera `~2.000 €/mes` de alquiler extra** |
| **Potencial Patrimonial / Alquiler** | 1 vivienda espectacular + piso Madrid (`1.800 €/mes`) | 2 viviendas en Oleiros (`~1,5 M€`) + piso Madrid (`3.800 €/mes` rentas pasivas) |
| **Simplicidad / Cero Dolores de Cabeza** | 🏆 **Ganadora absoluta** (solar limpio, 1 obra, entrada directa a vuestra casa definitiva) | Más gestión (derribos, segregación, 2 licencias, 2 obras) |
