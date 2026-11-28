# Planta Sótano: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Opción 3 (PB-A + P1-A + Sótano): Garaje 2 Coches + Lavandería + Sala Técnica + Cine Insonorizado

Este documento actúa como el **Master Plan Semántico de Planta Sótano (-2,80 m)** (Single Source of Truth) en la iteración `PB-A + P1-A`. Excavación optimizada bajo la vivienda sin excavar bajo el Patio Claustro.

* **Cota de Nivel General:** `-2,80 m` (Solera de hormigón armado sobre encachado drenante y lámina anti-radón CTE DB-HS6 Zona II).
* **Superficie Útil Interior Sótano:** `102,84 m²`.
* **Acceso de Vehículos:** Rampa lateral exterior en linde Oeste (`S-00`, `2,85 × 10,50 m`) con canaleta de drenaje y portón motorizado aislado.

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (Sótano Opción 3)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S-00** | Rampa Acceso Garaje Oeste | `(1.00, 5.00) -> (3.85, 15.50)` | 2,85 × 10,50 m | 29,93 m² | Oeste / Exterior | Pendiente 16%, pavimento hormigón cepillado antideslizante y drenaje |
| **S-13** | Sala Técnica Passivhaus + Surf | `(3.85, 8.50) -> (6.15, 12.50)` | 2,30 × 4,00 m | 9,20 m² | Bajo Baño PB | CGMP, Hidrokit 200L, VMC Zehnder Q350, Colector Sótano, Rack 19" y racks surf |
| **S-13B** | Lavandería, Colada y Plancha | `(6.15, 8.50) -> (8.65, 12.50)` | 2,50 × 4,00 m | 10,00 m² | Interior | Lavadora, secadora, pila lavado, encimera plegado y bajante ropa sucia |
| **S-12** | Escalera Acceso PB/P1 | `(8.65, 8.50) -> (10.00, 12.50)` | 1,35 × 4,00 m | 5,40 m² | Núcleo Vertical | Alineada 1:1 con PB-12 y PA-12; desembarco directo entre Garaje S-01 y Sala Cine S-19B |
| **S-01** | Garaje 2 Coches + Wallbox VE | `(3.85, 12.50) -> (10.00, 18.45)` | 6,15 × 5,95 m | 36,59 m² | Oeste / Bajo Salón | 2 plazas amplias en paralelo + Wallbox VE 7,4 kW + zona bicis |
| **S-19B** | Sala Cine / Gaming Insonorizada | `(10.00, 12.50) -> (15.00, 18.45)` | 5,00 × 5,95 m | 29,75 m² | Bajo Comedor | Aislamiento acústico Rw ≥ 55 dB, pantalla 100", sofá en L, cero reflejos |
| **S-14** | Trastero / Bodega / Despensa | `(15.00, 12.50) -> (17.00, 18.45)` | 2,00 × 5,95 m | 11,90 m² | Bajo Barra Bar | Almacenaje general, bodega climatizada y maquinaria piscina Fase 2 |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-S-N0** | `perimetral_total` | Ancho Ala Norte Sótano (Técnica + Lav. + Esc.) | `(3.85, 8.50) -> (10.00, 8.50)` | 6.15 m | -1.40 |
| **C-S-N1** | `perimetral_parcial` | Sala Técnica S-13 | `(3.85, 8.50) -> (6.15, 8.50)` | 2.30 m | -0.65 |
| **C-S-N2** | `perimetral_parcial` | Lavandería S-13B | `(6.15, 8.50) -> (8.65, 8.50)` | 2.50 m | -0.65 |
| **C-S-N3** | `perimetral_parcial` | Escalera S-12 | `(8.65, 8.50) -> (10.00, 8.50)` | 1.35 m | -0.65 |
| **C-S-S0** | `perimetral_total` | Ancho Total Sótano Sur | `(3.85, 18.45) -> (17.00, 18.45)` | 13.15 m | 1.50 |
| **C-S-S1** | `perimetral_parcial` | Ancho Garaje S-01 | `(3.85, 18.45) -> (10.00, 18.45)` | 6.15 m | 0.75 |
| **C-S-S2** | `perimetral_parcial` | Ancho Sala Cine S-19B | `(10.00, 18.45) -> (15.00, 18.45)` | 5.00 m | 0.75 |
| **C-S-S3** | `perimetral_parcial` | Ancho Trastero/Bodega S-14 | `(15.00, 18.45) -> (17.00, 18.45)` | 2.00 m | 0.75 |
| **C-S-O0** | `perimetral_total` | Fondo Total Rampa + Garaje (Oeste) | `(1.00, 5.00) -> (1.00, 18.45)` | 13.45 m | -1.30 |
| **C-S-E0** | `perimetral_total` | Fondo Sótano Sur (Este) | `(17.00, 12.50) -> (17.00, 18.45)` | 5.95 m | 1.10 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 CGMP, Wallbox VE, Rack 19", Tomas Schuko, Puntos de Luz y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | S-13 | `(4.25, 9.10)` | Cuadro General de Mando y Protección (9,2 kW, IGA 40A, SPD Tipo 2) | CGMP |
| **EL-RK1** | `RJ45` | S-13 | `(4.25, 10.30)` | Rack mural 19" 9U + Switch PoE 16p Cat 6A | RACK 19" |
| **EL-WB1** | `WALLBOX` | S-01 | `(4.25, 15.20)` | Circuito C13 (32A, 6 mm²) Wallbox VE 7,4 kW modulación solar | WB VE 7.4kW |
| **EL-LS1** | `LUZ` | S-01 | `(6.90, 15.60)` | C1 Pantallas estancas LED IP65 4000K + sensor presencia | L-S1 |
| **EL-LS2** | `LUZ` | S-13B | `(7.40, 10.70)` | C1 Luminaria lineal LED 4000K zona plancha | L-S2 |
| **EL-LS3** | `LUZ` | S-19B | `(12.50, 15.60)` | C1 Foso perimetral regulable DALI 2700K escena cine | L-S3 |
| **EL-LS4** | `LUZ` | S-14 | `(16.00, 15.60)` | C1 Pantalla LED estanca IP65 trastero/bodega | L-S4 |
| **EL-SS1** | `SCHUKO` | S-13B | `(8.20, 9.80)` | C4.1/C4.2 Tomas independientes 16A lavadora y secadora | S-S1 |
| **EL-SS2** | `SCHUKO` | S-19B | `(12.50, 17.90)` | C2 Bloque 6 Schuko 16A proyector / AV / consolas | S-S2 |
| **EL-RS1** | `RJ45` | S-19B | `(13.20, 17.90)` | Toma doble RJ45 Cat 6A (10 Gbps) + AP Wi-Fi 7 Sótano | RJ45-CINE |

### 3.2 Líneas Principales Sótano

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TRS1** | `LINEA_POTENCIA` | CGMP -> Wallbox VE Garaje | `(4.25, 9.10); (4.25, 15.20)` | Línea C13 3x6 mm² RZ1-K |
| **EL-TRS2** | `LINEA_POTENCIA` | CGMP -> Montante Subcuadro PB/P1 | `(4.25, 9.10); (5.95, 9.10); (5.95, 10.20)` | Subida por patinillo vertical a PB y P1 |
| **EL-TRS3** | `LINEA_DATOS` | Rack 19" -> Sala Cine RJ45 | `(4.25, 10.30); (5.95, 10.30); (5.95, 13.00); (13.20, 13.00); (13.20, 17.90)` | Enlace S/FTP Cat 6A 10 Gbps |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Equipos Centrales (Hidrokit 200L + Zehnder Q350) y Bocas Sótano

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HK1** | `HIDROKIT` | S-13 | `(5.35, 9.30)` | 8 kW · ACS 200 L | Hidrokit Aerotermia bibloc con depósito ACS 200L inox |
| **CL-VMC** | `VMC_CENTRAL` | S-13 | `(5.35, 11.20)` | 350 m³/h (η>90%) | Unidad VMC Doble Flujo Zehnder ComfoAir Q350 + filtros F7/G4 |
| **CL-PAT-S** | `PATINILLO_CLIMA` | S-13 | `(5.95, 10.20)` | Subida PB + P1 + Azotea | Patinillo vertical refrigerante a unidad exterior azotea + conductos VMC |
| **VMC-IS1** | `VMC_IMPULSION` | S-19B | `(12.50, 14.00)` | +45 m³/h | Boca impulsión aire nuevo Sala Cine/Gaming |
| **VMC-ES1** | `VMC_EXTRACCION` | S-13B | `(7.40, 9.60)` | -35 m³/h | Boca extracción Lavandería/Colada |
| **VMC-ES2** | `VMC_EXTRACCION` | S-14 | `(16.00, 14.00)` | -25 m³/h | Boca extracción Trastero/Bodega |

### 4.2 Conductos VMC y Línea Aerotermia Sótano

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-DS1** | `LINEA_AEROTERMIA` | Hidrokit 200L -> Patinillo Vertical | `(5.35, 9.30); (5.95, 9.30); (5.95, 10.20)` | Línea frigorífica/hidráulica aislada hacia Azotea +6,50 m |
| **CL-DS2** | `DUCTO_IMPULSION` | Zehnder -> Sala Cine S-19B | `(5.35, 11.20); (5.95, 11.20); (5.95, 14.00); (12.50, 14.00)` | ComfoTube Ø90 mm +45 m³/h |
| **CL-DS3** | `DUCTO_EXTRACCION` | Lavandería -> Zehnder | `(7.40, 9.60); (7.40, 11.20); (5.35, 11.20)` | ComfoTube Ø90 mm -35 m³/h |
| **CL-DS4** | `DUCTO_EXTRACCION` | Trastero -> Zehnder | `(16.00, 14.00); (16.00, 12.20); (5.65, 12.20); (5.65, 11.20); (5.35, 11.20)` | ComfoTube Ø90 mm -25 m³/h |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector Sótano y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-S** | `COLECTOR_SR` | S-13 | `(5.65, 12.10)` | Colector Sótano 3 vías (Sala Cine + Lavandería) | COL-S (3V) |
| **SR-THS1** | `TERMOSTATO` | S-19B | `(10.40, 13.00)` | Termostato zonal Sala Cine / Gaming | T-S1 |

### 5.2 Circuitos Sótano (Paso 15 cm en Cine y Lavandería)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-S-01** | S-13B | `(6.35, 8.70) -> (8.45, 12.30)` | 15 | `general` | 52 m |
| **SR-S-02A** | S-19B | `(10.20, 12.70) -> (12.50, 18.25)` | 15 | `general` | 78 m |
| **SR-S-02B** | S-19B | `(12.60, 12.70) -> (14.80, 18.25)` | 15 | `general` | 76 m |

---

## 6. Carpinterías, Puertas y Pasos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **P-S01** | `PUERTA_GARAJE` | Acceso Vehículos Garaje (Oeste) | `(3.85, 13.00) -> (3.85, 17.80)` | Portón seccional motorizado aislado 4,80 m |
| **P-S02** | `PUERTA_BATIENTE` | Sala Técnica S-13 -> Lavandería S-13B | `(6.15, 11.40) -> (6.15, 12.25)` | Cortafuegos EI2-30 0,85 m (+X) |
| **P-S03** | `PUERTA_BATIENTE` | Garaje S-01 -> Escalera S-12 (Vestíbulo) | `(8.80, 12.50) -> (9.70, 12.50)` | Cortafuegos EI2-60 estanca 0,90 m (-Y) |
| **P-S04** | `PUERTA_BATIENTE` | Lavandería S-13B -> Escalera S-12 | `(8.65, 11.40) -> (8.65, 12.25)` | Batiente 0,85 m (+X) |
| **P-S05** | `PUERTA_BATIENTE` | Escalera/Garaje -> Sala Cine S-19B | `(10.00, 12.70) -> (10.00, 13.60)` | Acústica Rw ≥ 55 dB 0,90 m (+X) |
| **P-S06** | `PUERTA_BATIENTE` | Sala Cine -> Trastero / Bodega S-14 | `(15.00, 12.80) -> (15.00, 13.65)` | Batiente 0,85 m (+X) |

