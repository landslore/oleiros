# Planta Sótano: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Compacta Legal 600 m² (Ord. 2B Oleiros) — Garaje 2 Coches + Colada + Técnica + Cine 20 m²

Este documento actúa como el **Master Plan Semántico de Planta Sótano (-2,80 m)** (Single Source of Truth) en la versión compacta `PB-A + P1-A + Sótano` encajada legalmente en parcela de **600 m² (PXOM Oleiros Ord. 2B)**.

* **Cota de Nivel General:** `-2,80 m` (Solera drenada + lámina anti-radón CTE DB-HS6 Zona II).
* **Superficie Útil Interior Sótano:** `74,52 m²` (`~84 m²` construidos bajo rasante, sin excavar bajo el Patio Claustro).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (Sótano Compacto)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S-00** | Rampa Acceso Garaje Oeste | `(1.00, 5.00) -> (3.85, 14.50)` | 2,85 × 9,50 m | 27,08 m² | Oeste / Exterior | Pendiente 16%, hormigón cepillado antideslizante y canaleta drenaje |
| **S-13** | Sala Técnica Passivhaus + Surf | `(3.85, 8.20) -> (5.85, 11.80)` | 2,00 × 3,60 m | 7,20 m² | Bajo Baño PB | CGMP, Hidrokit 200L, VMC Zehnder Q350, Colector Sótano, Rack 19" y surf |
| **S-13B** | Lavandería, Colada y Plancha | `(5.85, 8.20) -> (7.85, 11.80)` | 2,00 × 3,60 m | 7,20 m² | Interior | Lavadora, secadora, pila lavado y encimera plegado |
| **S-12** | Escalera Acceso PB/P1 | `(7.85, 8.20) -> (8.95, 11.80)` | 1,10 × 3,60 m | 3,96 m² | Núcleo Vertical | Alineada 1:1 con PB-12 y PA-12; desembarco directo entre Garaje y Cine |
| **S-01** | Garaje 2 Coches + Wallbox VE | `(3.85, 11.80) -> (9.35, 17.00)` | 5,50 × 5,20 m | 28,60 m² | Oeste / Bajo Salón | 2 plazas en paralelo + Wallbox VE 7,4 kW + zona bicis |
| **S-19B** | Sala Cine / Gaming Insonorizada | `(9.35, 11.80) -> (13.15, 17.00)` | 3,80 × 5,20 m | 19,76 m² | Bajo Comedor | Acústica Rw ≥ 55 dB, pantalla 98", sofá en L, cero reflejos |
| **S-14** | Trastero / Bodega / Despensa | `(13.15, 11.80) -> (14.65, 17.00)` | 1,50 × 5,20 m | 7,80 m² | Bajo Barra Bar | Almacenaje general, bodega y preinstalación piscina Fase 2 |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-S-N0** | `perimetral_total` | Ancho Ala Norte Sótano | `(3.85, 8.20) -> (8.95, 8.20)` | 5.10 m | -1.40 |
| **C-S-N1** | `perimetral_parcial` | Sala Técnica S-13 | `(3.85, 8.20) -> (5.85, 8.20)` | 2.00 m | -0.65 |
| **C-S-N2** | `perimetral_parcial` | Lavandería S-13B | `(5.85, 8.20) -> (7.85, 8.20)` | 2.00 m | -0.65 |
| **C-S-N3** | `perimetral_parcial` | Escalera S-12 | `(7.85, 8.20) -> (8.95, 8.20)` | 1.10 m | -0.65 |
| **C-S-S0** | `perimetral_total` | Ancho Total Sótano Sur | `(3.85, 17.00) -> (14.65, 17.00)` | 10.80 m | 1.50 |
| **C-S-S1** | `perimetral_parcial` | Garaje S-01 | `(3.85, 17.00) -> (9.35, 17.00)` | 5.50 m | 0.75 |
| **C-S-S2** | `perimetral_parcial` | Sala Cine S-19B | `(9.35, 17.00) -> (13.15, 17.00)` | 3.80 m | 0.75 |
| **C-S-S3** | `perimetral_parcial` | Trastero S-14 | `(13.15, 17.00) -> (14.65, 17.00)` | 1.50 m | 0.75 |
| **C-S-O0** | `perimetral_total` | Fondo Total Rampa + Garaje | `(1.00, 5.00) -> (1.00, 17.00)` | 12.00 m | -1.30 |
| **C-S-E0** | `perimetral_total` | Fondo Sótano Sur | `(14.65, 11.80) -> (14.65, 17.00)` | 5.20 m | 1.10 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 CGMP, Wallbox VE, Rack 19", Tomas Schuko, Puntos de Luz y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | S-13 | `(4.25, 8.80)` | Cuadro General de Mando y Protección (9,2 kW, IGA 40A, SPD Tipo 2) | CGMP |
| **EL-RK1** | `RJ45` | S-13 | `(4.25, 10.00)` | Rack mural 19" 9U + Switch PoE 16p Cat 6A | RACK 19" |
| **EL-WB1** | `WALLBOX` | S-01 | `(4.25, 14.50)` | Circuito C13 (32A, 6 mm²) Wallbox VE 7,4 kW modulación solar | WB VE 7.4kW |
| **EL-LS1** | `LUZ` | S-01 | `(6.60, 14.40)` | C1 Pantallas LED IP65 4000K + sensor presencia | L-S1 |
| **EL-LS2** | `LUZ` | S-13B | `(6.85, 10.20)` | C1 Luminaria lineal LED 4000K lavandería | L-S2 |
| **EL-LS3** | `LUZ` | S-19B | `(11.25, 14.40)` | C1 Foso perimetral regulable DALI 2700K cine | L-S3 |
| **EL-LS4** | `LUZ` | S-14 | `(13.90, 14.40)` | C1 Pantalla LED estanca IP65 trastero | L-S4 |
| **EL-SS1** | `SCHUKO` | S-13B | `(7.45, 9.40)` | C4.1/C4.2 Tomas independientes 16A lavadora y secadora | S-S1 |
| **EL-SS2** | `SCHUKO` | S-19B | `(11.25, 16.50)` | C2 Bloque 6 Schuko 16A proyector / AV | S-S2 |
| **EL-RS1** | `RJ45` | S-19B | `(11.95, 16.50)` | Toma doble RJ45 Cat 6A + AP Wi-Fi 7 Sótano | RJ45-CINE |

### 3.2 Líneas Principales Sótano

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TRS1** | `LINEA_POTENCIA` | CGMP -> Wallbox VE Garaje | `(4.25, 8.80); (4.25, 14.50)` | Línea C13 3x6 mm² RZ1-K |
| **EL-TRS2** | `LINEA_POTENCIA` | CGMP -> Montante Patinillo | `(4.25, 8.80); (5.60, 8.80); (5.60, 9.80)` | Derivación 3x10 mm² a PB y P1 |
| **EL-TRS3** | `LINEA_DATOS` | Rack 19" -> Sala Cine RJ45 | `(4.25, 10.00); (5.60, 10.00); (5.60, 12.20); (11.95, 12.20); (11.95, 16.50)` | Enlace S/FTP Cat 6A 10 Gbps |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Equipos Centrales (Hidrokit 200L + Zehnder Q350) y Bocas Sótano

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HK1** | `HIDROKIT` | S-13 | `(5.10, 9.00)` | 8 kW · ACS 200 L | Hidrokit Aerotermia bibloc con depósito ACS 200L inox |
| **CL-VMC** | `VMC_CENTRAL` | S-13 | `(5.10, 10.80)` | 350 m³/h (η>90%) | Unidad VMC Doble Flujo Zehnder ComfoAir Q350 |
| **CL-PAT-S** | `PATINILLO_CLIMA` | S-13 | `(5.60, 9.80)` | Subida PB + P1 + Azotea | Patinillo vertical aerotermia y conductos VMC |
| **VMC-IS1** | `VMC_IMPULSION` | S-19B | `(11.25, 13.00)` | +40 m³/h | Boca impulsión aire nuevo Sala Cine |
| **VMC-ES1** | `VMC_EXTRACCION` | S-13B | `(6.85, 9.20)` | -35 m³/h | Boca extracción Lavandería |
| **VMC-ES2** | `VMC_EXTRACCION` | S-14 | `(13.90, 13.00)` | -25 m³/h | Boca extracción Trastero/Bodega |

### 4.2 Conductos VMC y Línea Aerotermia Sótano

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-DS1** | `LINEA_AEROTERMIA` | Hidrokit 200L -> Patinillo | `(5.10, 9.00); (5.60, 9.00); (5.60, 9.80)` | Línea aislada hacia Unidad Exterior Azotea |
| **CL-DS2** | `DUCTO_IMPULSION` | Zehnder -> Sala Cine S-19B | `(5.10, 10.80); (5.60, 10.80); (5.60, 13.00); (11.25, 13.00)` | ComfoTube Ø90 mm +40 m³/h |
| **CL-DS3** | `DUCTO_EXTRACCION` | Lavandería -> Zehnder | `(6.85, 9.20); (6.85, 10.80); (5.10, 10.80)` | ComfoTube Ø90 mm -35 m³/h |
| **CL-DS4** | `DUCTO_EXTRACCION` | Trastero -> Zehnder | `(13.90, 13.00); (13.90, 11.60); (5.35, 11.60); (5.35, 10.80); (5.10, 10.80)` | ComfoTube Ø90 mm -25 m³/h |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector Sótano y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-S** | `COLECTOR_SR` | S-13 | `(5.30, 11.50)` | Colector Sótano 3 vías (Cine + Lavandería) | COL-S (3V) |
| **SR-THS1** | `TERMOSTATO` | S-19B | `(9.75, 12.20)` | Termostato Sala Cine | T-S1 |

### 5.2 Circuitos Sótano (Paso 15 cm)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-S-01** | S-13B | `(6.05, 8.40) -> (7.65, 11.60)` | 15 | `general` | 38 m |
| **SR-S-02** | S-19B | `(9.55, 12.00) -> (12.95, 16.80)` | 15 | `general` | 96 m |

---

## 6. Carpinterías, Puertas y Pasos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **P-S01** | `PUERTA_GARAJE` | Acceso Vehículos Garaje (Oeste) | `(3.85, 12.30) -> (3.85, 16.50)` | Portón seccional motorizado 4,20 m |
| **P-S02** | `PUERTA_BATIENTE` | Sala Técnica S-13 -> Lavandería S-13B | `(5.85, 10.70) -> (5.85, 11.55)` | Cortafuegos EI2-30 0,85 m (+X) |
| **P-S03** | `PUERTA_BATIENTE` | Garaje S-01 -> Escalera S-12 | `(8.00, 11.80) -> (8.85, 11.80)` | Cortafuegos EI2-60 estanca 0,85 m (-Y) |
| **P-S04** | `PUERTA_BATIENTE` | Lavandería S-13B -> Escalera S-12 | `(7.85, 10.70) -> (7.85, 11.55)` | Batiente 0,85 m (+X) |
| **P-S05** | `PUERTA_BATIENTE` | Garaje/Escalera -> Sala Cine S-19B | `(9.35, 12.00) -> (9.35, 12.90)` | Acústica Rw ≥ 55 dB 0,90 m (+X) |
| **P-S06** | `PUERTA_BATIENTE` | Sala Cine -> Trastero / Bodega S-14 | `(13.15, 12.10) -> (13.15, 12.95)` | Batiente 0,85 m (+X) |
