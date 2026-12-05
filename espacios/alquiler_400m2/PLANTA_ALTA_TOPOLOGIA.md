# Casa Alquiler 400 m² — Planta Alta (+3,10 m)
## Parcela Segregada NO (400 m²) · 59,20 m² Cerrados · 3 Dormitorios + 2 Baños · Fachada Este Ciega

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,10 m)** de la **Casa Compacta Atlántica de Alquiler (`133,20 m²` B+1 totales)**:
* **Superficie Cerrada P1:** **`59,20 m²`** (`7,40 × 8,00 m`), sumando **`133,20 m²`** cerrados con PB (`≤ 140,00 m²` legal en `400 m²`).
* **Programa Óptimo Alquiler Larga Estancia (Oleiros):** **Master Suite con baño privado (`17,48 m²`) + 2 dormitorios dobles (`11,40 m²` y `10,88 m²`) + Baño compartido amplio (`7,50 m²`)**. Sumado al Dormitorio/Despacho + Baño de PB ofrece **4 dormitorios / 3 baños completos**.
* **Privacidad Absoluta con Vivienda Principal:** Toda la fachada Este (`X = 12.40`) es **100 % ciega** (alberga la escalera y el testero del Dormitorio 3, que ilumina y ventila al **Sur**).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (ALQ-P1 · 59,20 m² Cerrados)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ALQ-PA-17** | Dormitorio 2 Doble (NO) | `(5.00, 5.00) -> (8.80, 8.00)` | 3,80 × 3,00 m | 11,40 m² | Norte y Oeste | Ventana Norte + Oeste sobre cubierta pérgola, armario 1,80 m |
| **ALQ-PA-22** | Baño Compartido P1 | `(8.80, 5.00) -> (11.30, 8.00)` | 2,50 × 3,00 m | 7,50 m² | Norte | Doble lavabo 1,40 m, ducha walk-in 1,50 m, WC y ventana Norte |
| **ALQ-PA-06** | Hueco Escalera (Muro Ciego E) | `(11.30, 5.00) -> (12.40, 8.80)` | 1,10 × 3,80 m | 4,18 m² | Este (Ciego) | Alineada 1:1 con escalera PB en muro ciego Este |
| **ALQ-PA-21** | Baño Privado Master Suite | `(5.00, 8.00) -> (7.60, 9.80)` | 2,60 × 1,80 m | 4,68 m² | Oeste | Ducha walk-in 1,30 m, lavabo suspendido, WC y ventana Oeste mate |
| **ALQ-PA-16** | Distribuidor Compacto P1 | `(7.60, 8.00) -> (11.30, 9.80)` | 3,70 × 1,80 m | 6,66 m² | Centro | Reparte de forma frontal e independiente a las 4 piezas |
| **ALQ-PA-16B** | Desembarco P1 | `(11.30, 8.80) -> (12.40, 9.80)` | 1,10 × 1,00 m | 1,10 m² | Centro | subzona sin_sello · Llegada directa a distribuidor P1 |
| **ALQ-PA-20** | Master Suite Matrimonio (SO) | `(5.00, 9.80) -> (9.00, 13.00)` | 4,00 × 3,20 m | 12,80 m² | Sur y Oeste | Gran ventanal Sur, cama 1,60×2,00 m, armario 2,20 m y acceso directo a baño privado |
| **ALQ-PA-18** | Dormitorio 3 Doble (SE) | `(9.00, 9.80) -> (12.40, 13.00)` | 3,40 × 3,20 m | 10,88 m² | Sur (Este Ciego) | Ventanal Sur a su jardín privado; muro Este ciego para privacidad con casa principal |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-APA-N0** | `perimetral_total` | Ancho Total Planta Alta (Norte) | `(5.00, 5.00) -> (12.40, 5.00)` | 7.40 m | -1.80 |
| **C-APA-N1** | `perimetral_parcial` | Dormitorio 2 NO | `(5.00, 5.00) -> (8.80, 5.00)` | 3.80 m | -0.85 |
| **C-APA-N2** | `perimetral_parcial` | Baño Compartido P1 | `(8.80, 5.00) -> (11.30, 5.00)` | 2.50 m | -0.85 |
| **C-APA-N3** | `perimetral_parcial` | Hueco Escalera | `(11.30, 5.00) -> (12.40, 5.00)` | 1.10 m | -0.85 |
| **C-APA-S0** | `perimetral_total` | Ancho Total Fachada Sur P1 | `(5.00, 13.00) -> (12.40, 13.00)` | 7.40 m | 1.75 |
| **C-APA-S1** | `perimetral_parcial` | Master Suite SO | `(5.00, 13.00) -> (9.00, 13.00)` | 4.00 m | 0.85 |
| **C-APA-S2** | `perimetral_parcial` | Dormitorio 3 SE | `(9.00, 13.00) -> (12.40, 13.00)` | 3.40 m | 0.85 |
| **C-APA-O0** | `perimetral_total` | Fondo Total P1 (Oeste) | `(5.00, 5.00) -> (5.00, 13.00)` | 8.00 m | -1.65 |
| **C-APA-O1** | `perimetral_parcial` | Dormitorio 2 | `(5.00, 5.00) -> (5.00, 8.00)` | 3.00 m | -0.80 |
| **C-APA-O2** | `perimetral_parcial` | Baño Suite | `(5.00, 8.00) -> (5.00, 9.80)` | 1.80 m | -0.80 |
| **C-APA-O3** | `perimetral_parcial` | Master Suite | `(5.00, 9.80) -> (5.00, 13.00)` | 3.20 m | -0.80 |
| **C-APA-E0** | `perimetral_total` | Fachada Este 100 % Ciega P1 | `(12.40, 5.00) -> (12.40, 13.00)` | 8.00 m | 1.45 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro, Puntos de Luz y Red

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB** | `SUBCUADRO` | ALQ-PA-16 | `(10.80, 8.40)` | Subcuadro P1 Casa Alquiler | SUB-P1 |
| **EL-L21** | `LUZ` | ALQ-PA-17 | `(6.90, 6.50)` | C1-P1 Punto central + lectura Dorm. 2 | L-21 |
| **EL-L22** | `LUZ` | ALQ-PA-22 | `(10.05, 6.50)` | C1-P1 Downlights IP44 Baño P1 | L-22 |
| **EL-L23** | `LUZ` | ALQ-PA-21 | `(6.30, 8.90)` | C1-P1 Downlights IP44 Baño Suite | L-23 |
| **EL-L24** | `LUZ` | ALQ-PA-20 | `(7.00, 11.40)` | C1-P1 Foso cabecero + mesillas Suite | L-24 |
| **EL-L25** | `LUZ` | ALQ-PA-18 | `(10.70, 11.40)` | C1-P1 Punto central + lectura Dorm. 3 | L-25 |
| **EL-R21** | `RJ45` | ALQ-PA-16 | `(9.40, 8.90)` | Punto acceso Wi-Fi 7 PoE techo P1 | AP-P1 |

---

## 4. Aerotermia y Ventilación (`layer-aerotermia`)

### 4.1 Equipos y Bocas P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | ALQ-PA-22 | `(10.00, 4.10)` | 6 kW R290 (Cubierta baja PB-04) | Unidad exterior sobre cubierta baja lavandería |
| **VMC-I21** | `VMC_IMPULSION` | ALQ-PA-17 | `(6.90, 7.20)` | +30 m³/h | Impulsión Dormitorio 2 |
| **VMC-I22** | `VMC_IMPULSION` | ALQ-PA-20 | `(7.00, 10.60)` | +35 m³/h | Impulsión Master Suite |
| **VMC-I23** | `VMC_IMPULSION` | ALQ-PA-18 | `(10.70, 10.60)` | +30 m³/h | Impulsión Dormitorio 3 |
| **VMC-E21** | `VMC_EXTRACCION` | ALQ-PA-22 | `(10.05, 5.80)` | -40 m³/h | Extracción Baño Compartido |
| **VMC-E22** | `VMC_EXTRACCION` | ALQ-PA-21 | `(6.30, 8.40)` | -35 m³/h | Extracción Baño Suite |

---

## 5. Suelo Radiante (`layer-suelo-radiante`)

### 5.1 Colector y Circuitos P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | ALQ-PA-16 | `(9.40, 8.35)` | Colector P1 5 circuitos | COL-P1 |

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-P1-01** | ALQ-PA-17 | `(5.20, 5.20) -> (8.60, 7.80)` | 15 | `general` | 58 m |
| **SR-P1-02** | ALQ-PA-22 | `(9.00, 5.20) -> (11.10, 7.80)` | 10 | `bano` | 50 m |
| **SR-P1-03** | ALQ-PA-21 | `(5.20, 8.20) -> (7.40, 9.60)` | 10 | `bano` | 32 m |
| **SR-P1-04** | ALQ-PA-20 | `(5.20, 10.00) -> (8.80, 12.80)` | 15 | `general` | 66 m |
| **SR-P1-05** | ALQ-PA-18 | `(9.20, 10.00) -> (12.20, 12.80)` | 15 | `general` | 56 m |

---

## 6. Carpinterías, Puertas y Ventanas (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-P1** | `VANO_DIAFANO` | Desembarco PA-16B ↔ Distribuidor PA-16 | `(11.30, 8.80) -> (11.30, 9.80)` | Paso abierto desembarco |
| **P-11** | `PUERTA_BATIENTE` | Distribuidor PA-16 -> Dormitorio 2 PA-17 | `(7.75, 8.00) -> (8.60, 8.00)` | Batiente 0,85 m (-Y) |
| **P-12** | `PUERTA_BATIENTE` | Distribuidor PA-16 -> Baño Compartido PA-22 | `(9.00, 8.00) -> (9.80, 8.00)` | Batiente 0,80 m (-Y) |
| **P-13** | `PUERTA_BATIENTE` | Distribuidor PA-16 -> Master Suite PA-20 | `(8.85, 9.80) -> (8.00, 9.80)` | Batiente 0,85 m (+Y) |
| **P-14** | `PUERTA_CORREDERA` | Master Suite PA-20 -> Baño Suite PA-21 | `(6.00, 9.80) -> (6.80, 9.80)` | Corredera embutida 0,80 m |
| **P-15** | `PUERTA_BATIENTE` | Distribuidor PA-16 -> Dormitorio 3 PA-18 | `(9.15, 9.80) -> (10.00, 9.80)` | Batiente 0,85 m (+Y) |
| **C-11** | `VENTANA` | Ventana Norte Dormitorio 2 PA-17 | `(6.00, 5.00) -> (7.80, 5.00)` | Cortizo RPT 1,80 m |
| **C-12** | `VENTANA` | Ventana Norte Baño P1 PA-22 | `(9.50, 5.00) -> (10.60, 5.00)` | Oscilobatiente mate 1,10 m |
| **C-13** | `VENTANA` | Ventana Oeste Baño Suite PA-21 | `(5.00, 8.50) -> (5.00, 9.30)` | Oscilobatiente mate 0,80 m |
| **C-14** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(5.80, 13.00) -> (8.20, 13.00)` | Suelo a techo 2,40 m |
| **C-15** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio 3 PA-18 | `(9.60, 13.00) -> (11.80, 13.00)` | Suelo a techo 2,20 m |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Bounding Box (X1, Y1) a (X2, Y2) | Etiqueta | Acabado / Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-CAMA-20** | `CAMA_MATRIMONIO` | ALQ-PA-20 | `(5.05, 10.60) -> (7.05, 12.20)` | Cama 1,60×2,00 | Cabecero a pared Oeste, vistas al Sur |
| **MOB-ARM-20** | `ARMARIO` | ALQ-PA-20 | `(8.40, 10.40) -> (9.00, 12.60)` | Armario 2,20m | Armario empotrado en medianera interior |
| **MOB-DUC-21** | `DUCHA_WALK_IN` | ALQ-PA-21 | `(5.00, 8.00) -> (6.30, 8.85)` | Ducha 1,30m | Plato enrasado porcelánico C3 |
| **MOB-MAM-21** | `MAMPARA` | ALQ-PA-21 | `(6.30, 8.00) -> (6.30, 8.85)` | Mampara | Vidrio fijo 8 mm |
| **MOB-LAV-21** | `LAVABO` | ALQ-PA-21 | `(6.60, 8.00) -> (7.55, 8.50)` | Lavabo 0,95m | Mueble suspendido roble |
| **MOB-INO-21** | `INODORO_SUSPENDIDO` | ALQ-PA-21 | `(5.00, 9.10) -> (5.70, 9.75)` | WC | Geberit suspendido |
| **MOB-CAMA-17** | `CAMA_MATRIMONIO` | ALQ-PA-17 | `(5.05, 5.75) -> (7.05, 7.25)` | Cama 1,50×2,00 | Dormitorio doble completo |
| **MOB-ARM-17** | `ARMARIO` | ALQ-PA-17 | `(8.20, 5.10) -> (8.80, 7.10)` | Armario 2,00m | Armario empotrado |
| **MOB-CAMA-18** | `CAMA_MATRIMONIO` | ALQ-PA-18 | `(10.35, 10.60) -> (12.35, 12.10)` | Cama 1,50×2,00 | Cabecero apoyado en muro ciego Este |
| **MOB-ARM-18** | `ARMARIO` | ALQ-PA-18 | `(9.00, 10.40) -> (9.60, 12.40)` | Armario 2,00m | Armario empotrado en medianera |
| **MOB-DUC-22** | `DUCHA_WALK_IN` | ALQ-PA-22 | `(8.80, 5.00) -> (10.30, 5.95)` | Ducha 1,50m | Walk-in amplia |
| **MOB-MAM-22** | `MAMPARA` | ALQ-PA-22 | `(10.30, 5.00) -> (10.30, 5.95)` | Mampara | Vidrio templado |
| **MOB-LAV-22** | `LAVABO_DOBLE` | ALQ-PA-22 | `(10.75, 5.80) -> (11.30, 7.40)` | Doble Lavabo 1,60m | Mueble doble seno |
| **MOB-INO-22** | `INODORO_SUSPENDIDO` | ALQ-PA-22 | `(8.80, 6.40) -> (9.50, 7.10)` | WC | Geberit suspendido |
