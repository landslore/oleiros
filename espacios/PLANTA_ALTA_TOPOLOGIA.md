# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Iteración P1-A (Opción 3 en "U"): 3 Dormitorios Amplísimos al Sur + Dorm. 4 Oeste + 2 Baños + Vestidor

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth) en la iteración `PB-A + P1-A`. Al bajar la sala de cine al sótano, el **Dormitorio 4 (`PA-25`)** ocupa el brazo Oeste con mirador al atardecer y la fachada Sur queda despejada para **3 dormitorios amplísimos (~19,5 m² cada uno)**.

* **Cota de Nivel General:** `+3,15 m` (Tarima de roble europeo natural y porcelánico C3 en baños).
* **Superficie Útil Interior P1:** `168,26 m²`.
* **Programa 100 % Descanso:** 4 Dormitorios completos (`PA-25`, `PA-17`, `PA-18`, `PA-20`), 2 Baños completos (`PA-19`, `PA-22`), Gran Vestidor en U (`PA-21`) y Galerías Claustro con rincón de estudio (`PA-09`, `PA-16`).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1-A)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(10.00, 8.50) -> (13.20, 11.70)` | 3,20 × 3,20 m | 10,24 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B** | Galería Paso Sur Claustro | `(10.00, 11.70) -> (13.20, 12.50)` | 3,20 × 0,80 m | 2,56 m² | Claustro / Distribuidor | Paso vidriado sur entre galería oeste y ala suite |
| **PA-09** | Galería Norte / Rincón Lectura | `(7.15, 8.50) -> (8.65, 12.50)` | 1,50 × 4,00 m | 6,00 m² | Norte / Acceso | Acceso directo al Dormitorio 4 / Invitados y rincón luminoso al Norte |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(8.65, 8.50) -> (10.00, 12.50)` | 1,35 × 4,00 m | 5,40 m² | Junto a Claustro | Alineación 1:1 con S-12 y PB-12 pegada al cristal del arce japonés |
| **PA-25** | Dormitorio 4 / Invitados (Noroeste) | `(3.85, 8.50) -> (7.15, 13.00)` | 3,30 × 4,50 m | 14,85 m² | Norte y Oeste | **A pie de escalera** para máxima privacidad de invitados; doble ventana Norte + Oeste |
| **PA-19** | Baño Compartido Hijos / Invitados | `(3.85, 13.00) -> (7.15, 17.00)` | 3,30 × 4,00 m | 13,20 m² | Oeste / Fachada | **A 2 pasos de los dormitorios infantiles (PA-17/18)** y pegado a PA-25; doble seno y ducha XL |
| **PA-16** | Galería Distribuidora y Rincón Estudio | `(7.15, 12.50) -> (13.20, 17.00)` | 6,05 × 4,50 m | 27,23 m² | Centro / Claustro | Cristalera panorámica C-15 mirando al arce japonés + zona de estudio |
| **PA-17** | Dormitorio Infantil Niña (Suroeste) | `(3.85, 17.00) -> (8.25, 21.45)` | 4,40 × 4,45 m | 19,58 m² | Sur y Oeste | **Habitación muy amplia (4,40 m fachada Sur)** pegada al Baño Hijos PA-19 |
| **PA-18** | Dormitorio Infantil Niño (Sur Centro) | `(8.25, 17.00) -> (12.60, 21.45)` | 4,35 × 4,45 m | 19,36 m² | Sur / Jardín | **Habitación muy amplia (4,35 m fachada Sur)** a 2 pasos del Baño Hijos PA-19 |
| **PA-20** | Master Suite Matrimonio (Sureste) | `(12.60, 17.00) -> (17.00, 21.45)` | 4,40 × 4,45 m | 19,58 m² | Sur / Sureste | **Gran dormitorio principal (4,40 m fachada Sur)** conectado a Vestidor y Baño |
| **PA-21** | Gran Vestidor Suite en U | `(13.20, 12.50) -> (17.00, 17.00)` | 3,80 × 4,50 m | 17,10 m² | Este / Claustro | Armarios continuos en U, isla/tocador y paso privado a baño suite |
| **PA-22** | Baño Privado Suite | `(13.20, 8.50) -> (17.00, 12.50)` | 3,80 × 4,00 m | 15,20 m² | Norte y Este | Doble seno, bañera exenta y ducha 160×90 cm; alineado sobre Cocina PB-08 |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Planta Primera (Norte) | `(3.85, 8.50) -> (17.00, 8.50)` | 13.15 m | -2.10 |
| **C-PA-N1** | `perimetral_parcial` | Dormitorio 4 PA-25 | `(3.85, 8.50) -> (7.15, 8.50)` | 3.30 m | -1.00 |
| **C-PA-N2** | `perimetral_parcial` | Galería Norte PA-09 | `(7.15, 8.50) -> (8.65, 8.50)` | 1.50 m | -1.00 |
| **C-PA-N3** | `perimetral_parcial` | Hueco Escalera PA-12 | `(8.65, 8.50) -> (10.00, 8.50)` | 1.35 m | -1.00 |
| **C-PA-N4** | `perimetral_parcial` | Claustro Abierto PA-07 | `(10.00, 8.50) -> (13.20, 8.50)` | 3.20 m | -1.00 |
| **C-PA-N5** | `perimetral_parcial` | Baño Suite PA-22 | `(13.20, 8.50) -> (17.00, 8.50)` | 3.80 m | -1.00 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur (3 Dormitorios) | `(3.85, 21.45) -> (17.00, 21.45)` | 13.15 m | 1.85 |
| **C-PA-S1** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(3.85, 21.45) -> (8.25, 21.45)` | 4.40 m | 0.90 |
| **C-PA-S2** | `perimetral_parcial` | Dormitorio Niño PA-18 | `(8.25, 21.45) -> (12.60, 21.45)` | 4.35 m | 0.90 |
| **C-PA-S3** | `perimetral_parcial` | Master Suite PA-20 | `(12.60, 21.45) -> (17.00, 21.45)` | 4.40 m | 0.90 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(3.85, 8.50) -> (3.85, 21.45)` | 12.95 m | -1.80 |
| **C-PA-O1** | `perimetral_parcial` | Dormitorio 4 PA-25 | `(3.85, 8.50) -> (3.85, 13.00)` | 4.50 m | -0.85 |
| **C-PA-O2** | `perimetral_parcial` | Baño Hijos PA-19 | `(3.85, 13.00) -> (3.85, 17.00)` | 4.00 m | -0.85 |
| **C-PA-O3** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(3.85, 17.00) -> (3.85, 21.45)` | 4.45 m | -0.85 |
| **C-PA-E0** | `perimetral_total` | Fondo Total Fachada Este P1 | `(17.00, 8.50) -> (17.00, 21.45)` | 12.95 m | 1.80 |
| **C-PA-E1** | `perimetral_parcial` | Baño Suite PA-22 | `(17.00, 8.50) -> (17.00, 12.50)` | 4.00 m | 0.85 |
| **C-PA-E2** | `perimetral_parcial` | Vestidor Suite PA-21 | `(17.00, 12.50) -> (17.00, 17.00)` | 4.50 m | 0.85 |
| **C-PA-E3** | `perimetral_parcial` | Master Suite PA-20 | `(17.00, 17.00) -> (17.00, 21.45)` | 4.45 m | 0.85 |
| **C-PA-I1** | `interior_x` | Ancho Interior Claustro PA-07 | `(10.00, 8.95) -> (13.20, 8.95)` | 3.20 m | 0.00 |
| **C-PA-I2** | `interior_y` | Fondo Interior Claustro PA-07 | `(10.45, 8.50) -> (10.45, 11.70)` | 3.20 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro P1, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-P1** | `SUBCUADRO` | PA-16 | `(7.75, 12.85)` | Subcuadro Secundario P1 (alimentado 3x10 mm² desde CGMP Sótano) | SUB-P1 |
| **EL-L21** | `LUZ` | PA-25 | `(5.50, 10.90)` | C1-P1 Punto central + apliques cabecero Dorm. 4 | L-21 |
| **EL-L22** | `LUZ` | PA-22 | `(15.10, 10.90)` | C1-P1 Downlights IP44 + luz indirecta bañera | L-22 |
| **EL-L23** | `LUZ` | PA-19 | `(5.50, 15.15)` | C1-P1 Downlights IP44 + espejo LED anti-vaho Baño Hijos | L-23 |
| **EL-L24** | `LUZ` | PA-16 | `(10.35, 15.15)` | C1-P1 Foso perimetral + luz estudio claustro | L-24 |
| **EL-L25** | `LUZ` | PA-21 | `(15.10, 15.15)` | C1-P1 Carril lineal vestidor + LED interior armarios | L-25 |
| **EL-L26** | `LUZ` | PA-17 | `(6.05, 19.60)` | C1-P1 Punto central + lectura Dorm. Niña | L-26 |
| **EL-L27** | `LUZ` | PA-18 | `(10.40, 19.60)` | C1-P1 Punto central + lectura Dorm. Niño | L-27 |
| **EL-L28** | `LUZ` | PA-20 | `(14.80, 19.60)` | C1-P1 Foso cabecero + colgantes mesillas Suite | L-28 |
| **EL-S21** | `SCHUKO` | PA-25 | `(4.20, 11.20)` | C2-P1 Tomas cabecero + escritorio Dorm. 4 | S-21 |
| **EL-S22** | `SCHUKO` | PA-22 | `(16.60, 11.40)` | C5-P1 Base doble IP44 lavabo Suite | S-22 |
| **EL-S23** | `SCHUKO` | PA-19 | `(4.20, 15.20)` | C5-P1 Base doble IP44 lavabo doble Baño Hijos | S-23 |
| **EL-S24** | `SCHUKO` | PA-16 | `(10.35, 12.90)` | C2-P1 Bloque 4 Schuko mesa estudio | S-24 |
| **EL-S25** | `SCHUKO` | PA-17 | `(4.25, 18.20)` | C2-P1 Tomas cabecero + escritorio Dorm. Niña | S-25 |
| **EL-S26** | `SCHUKO` | PA-18 | `(8.65, 18.20)` | C2-P1 Tomas cabecero + escritorio Dorm. Niño | S-26 |
| **EL-S27** | `SCHUKO` | PA-20 | `(16.60, 18.60)` | C2-P1 Tomas mesillas + USB-C Master Suite | S-27 |
| **EL-R21** | `RJ45` | PA-25 | `(4.20, 12.10)` | Toma doble RJ45 Cat 6A Dorm. 4 | RJ45-21 |
| **EL-R22** | `RJ45` | PA-16 | `(10.35, 13.70)` | Punto de acceso Wi-Fi 7 PoE Galería P1 | AP-P1 |
| **EL-R23** | `RJ45` | PA-17 | `(4.25, 19.60)` | Toma doble RJ45 Cat 6A Dorm. Niña | RJ45-23 |
| **EL-R24** | `RJ45` | PA-18 | `(8.65, 19.60)` | Toma doble RJ45 Cat 6A Dorm. Niño | RJ45-24 |
| **EL-R25** | `RJ45` | PA-20 | `(13.10, 19.60)` | Toma doble RJ45 Cat 6A Master Suite | RJ45-25 |

### 3.2 Líneas Principales Eléctricas P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR21** | `LINEA_POTENCIA` | Montante Patinillo -> Subcuadro P1 | `(5.95, 10.20); (5.95, 12.20); (7.75, 12.20); (7.75, 12.85)` | Derivación 3x10 mm² |
| **EL-TR22** | `LINEA_POTENCIA` | Subcuadro P1 -> Troncales Dormitorios Sur | `(7.75, 12.85); (7.75, 16.65); (14.80, 16.65)` | Troncales alumbrado y fuerza P1 |
| **EL-TR23** | `LINEA_DATOS` | Montante Rack -> AP-P1 y Dorm. 4 | `(5.95, 10.20); (5.95, 13.70); (10.35, 13.70)` | Troncal S/FTP Cat 6A PoE |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Unidad Exterior en Azotea, Patinillo y Bocas VMC P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-25 | `(4.95, 9.35)` | 8 kW R290 (Azotea +6,50m) | Unidad Exterior Aerotermia en azotea sobre bancada antivibratoria |
| **CL-PAT-P1** | `PATINILLO_CLIMA` | PA-25 | `(5.95, 10.20)` | Montante Sótano ↔ PB ↔ P1 ↔ Azotea | Patinillo vertical refrigerante + plenums VMC Zehnder |
| **VMC-I21** | `VMC_IMPULSION` | PA-25 | `(5.50, 12.10)` | +30 m³/h | Boca impulsión Dormitorio 4 Noroeste |
| **VMC-I22** | `VMC_IMPULSION` | PA-17 | `(6.05, 17.95)` | +35 m³/h | Boca impulsión Dormitorio Niña |
| **VMC-I23** | `VMC_IMPULSION` | PA-18 | `(10.40, 17.95)` | +35 m³/h | Boca impulsión Dormitorio Niño |
| **VMC-I24** | `VMC_IMPULSION` | PA-20 | `(14.80, 17.95)` | +40 m³/h | Boca impulsión Master Suite |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(5.50, 14.10)` | -40 m³/h | Boca extracción Baño Hijos (junto a dormitorios) |
| **VMC-E22** | `VMC_EXTRACCION` | PA-21 | `(15.10, 13.40)` | -25 m³/h | Boca extracción Vestidor Suite |
| **VMC-E23** | `VMC_EXTRACCION` | PA-22 | `(15.10, 11.75)` | -40 m³/h | Boca extracción Baño Suite |

### 4.2 Trazado de Conductos VMC y Línea Aerotermia P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D21** | `LINEA_AEROTERMIA` | Patinillo -> Unidad Exterior Azotea | `(5.95, 10.20); (5.95, 9.35); (4.95, 9.35)` | Línea frigorífica/hidráulica aislada a cubierta +6,50 m |
| **CL-D22** | `DUCTO_IMPULSION` | Patinillo -> Dorm. 4 y Dorm. Niña | `(5.95, 10.20); (5.95, 12.10); (5.50, 12.10); (5.50, 16.05); (6.05, 16.05); (6.05, 17.95)` | ComfoTube Ø90 mm (+30/+35 m³/h) |
| **CL-D23T** | `DUCTO_IMPULSION` | Troncal Galería -> Master Suite | `(5.95, 10.20); (6.45, 10.20); (6.45, 16.05); (14.80, 16.05); (14.80, 17.95)` | Troncal ComfoTube Ø90 mm falso techo |
| **CL-D23A** | `DUCTO_IMPULSION` | Derivación Dorm. Niño PA-18 | `(10.40, 16.05); (10.40, 17.95)` | ComfoTube Ø90 mm +35 m³/h |
| **CL-D24** | `DUCTO_EXTRACCION` | Baño Hijos PA-19 -> Patinillo | `(5.50, 14.10); (5.95, 14.10); (5.95, 10.20)` | ComfoTube Ø90 mm -40 m³/h |
| **CL-D25** | `DUCTO_EXTRACCION` | Baño Suite y Vestidor -> Patinillo | `(15.10, 13.40); (15.10, 11.75); (13.40, 11.75); (13.40, 12.10); (5.95, 12.10); (5.95, 10.20)` | ComfoTube Ø90 mm (-40/-25 m³/h) |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector P1 y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(8.50, 12.85)` | Colector P1 acero inox 8 circuitos empotrado en galería | COL-P1 (8V) |
| **SR-TH21** | `TERMOSTATO` | PA-25 | `(6.80, 12.50)` | Termostato Dormitorio 4 PA-25 | T-21 |
| **SR-TH22** | `TERMOSTATO` | PA-19 | `(6.80, 16.50)` | Termostato Baño Hijos PA-19 | T-22 |
| **SR-TH23** | `TERMOSTATO` | PA-17 | `(7.80, 17.40)` | Termostato Dormitorio Niña PA-17 | T-23 |
| **SR-TH24** | `TERMOSTATO` | PA-18 | `(8.60, 17.40)` | Termostato Dormitorio Niño PA-18 | T-24 |
| **SR-TH25** | `TERMOSTATO` | PA-20 | `(13.00, 17.40)` | Termostato Master Suite PA-20 | T-25 |
| **SR-TH26** | `TERMOSTATO` | PA-22 | `(13.60, 12.10)` | Termostato Baño Suite PA-22 | T-26 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PA-01** | PA-25 | `(4.05, 8.70) -> (6.95, 12.80)` | 15 | `general` | 72 m |
| **SR-PA-02** | PA-22 | `(13.40, 8.70) -> (16.80, 12.30)` | 10 | `bano` | 96 m |
| **SR-PA-03** | PA-19 | `(4.05, 13.20) -> (6.95, 16.80)` | 10 | `bano` | 94 m |
| **SR-PA-04** | PA-16 | `(7.35, 12.70) -> (13.00, 16.80)` | 15 | `general` | 96 m |
| **SR-PA-05** | PA-21 | `(13.40, 12.70) -> (16.80, 16.80)` | 15 | `general` | 84 m |
| **SR-PA-06** | PA-17 | `(4.05, 17.20) -> (8.05, 20.35)` | 15 | `general` | 82 m |
| **SR-PA-07** | PA-18 | `(8.45, 17.20) -> (12.40, 20.35)` | 15 | `general` | 80 m |
| **SR-PA-08** | PA-20 | `(12.80, 17.20) -> (16.80, 20.35)` | 15 | `general` | 82 m |
| **SR-PA-09V** | PA-SUR | `(4.05, 20.45) -> (16.80, 21.25)` | 10 | `ventanal` | 98 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-P1** | `VANO_DIAFANO` | Galería Norte PA-09 ↔ Galería Estudio PA-16 | `(7.15, 12.50) -> (8.65, 12.50)` | Paso abierto recto 1,50 m hacia Dorm. 4 |
| **VD-P2** | `VANO_DIAFANO` | Galería Paso Sur Claustro PA-07B ↔ PA-16 | `(10.00, 12.50) -> (13.20, 12.50)` | Galería abierta con cristalera al claustro |
| **P-11** | `PUERTA_BATIENTE` | Galería PA-16 -> Baño Hijos PA-19 (a 2 pasos de Niña/Niño) | `(7.15, 15.60) -> (7.15, 16.45)` | Batiente fonoaislante 0,85 m (-X) |
| **P-12** | `PUERTA_BATIENTE` | Galería PA-09 -> Dormitorio 4 / Invitados PA-25 | `(7.15, 11.40) -> (7.15, 12.30)` | Batiente acústica 0,90 m (-X) |
| **P-13** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niña PA-17 | `(7.25, 17.00) -> (8.10, 17.00)` | Batiente acústica 0,85 m (+Y) |
| **P-14** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niño PA-18 | `(9.60, 17.00) -> (10.45, 17.00)` | Batiente acústica 0,85 m (+Y) |
| **P-15** | `PUERTA_BATIENTE` | Galería PA-16 -> Master Suite PA-20 | `(12.65, 17.00) -> (13.15, 17.00)` | Acceso noble Suite 0,90 m (+Y) |
| **P-16** | `PUERTA_CORREDERA` | Master Suite PA-20 -> Vestidor PA-21 | `(14.50, 17.00) -> (15.50, 17.00)` | Corredera embutida 1,00 m |
| **P-17** | `PUERTA_CORREDERA` | Vestidor PA-21 -> Baño Suite PA-22 | `(14.50, 12.50) -> (15.50, 12.50)` | Corredera vidrio/roble 1,00 m |
| **C-11** | `VENTANA` | Ventana Oeste Dormitorio 4 PA-25 | `(3.85, 9.60) -> (3.85, 11.80)` | Ventana tarde 2,20 m |
| **C-11N** | `VENTANA` | Ventana Norte Dormitorio 4 PA-25 | `(4.60, 8.50) -> (6.40, 8.50)` | Ventana norte luz difusa 1,80 m |
| **C-12** | `VENTANA` | Ventana Oeste Baño Hijos PA-19 (Translúcida) | `(3.85, 14.20) -> (3.85, 15.80)` | Oscilobatiente mate 1,60 m |
| **C-13** | `VENTANA` | Ventana Oeste Dormitorio Niña PA-17 | `(3.85, 18.20) -> (3.85, 19.80)` | Ventana tarde 1,60 m |
| **C-14** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niña PA-17 | `(4.65, 21.45) -> (7.45, 21.45)` | Suelo a techo 2,80 m |
| **C-15** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niño PA-18 | `(9.00, 21.45) -> (11.80, 21.45)` | Suelo a techo 2,80 m |
| **C-16** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(13.40, 21.45) -> (16.20, 21.45)` | Suelo a techo 2,80 m |
| **C-17** | `VENTANA` | Ventana Este Vestidor PA-21 | `(17.00, 13.80) -> (17.00, 15.60)` | Ventana natural vestidor 1,80 m |
| **C-18** | `VENTANA` | Ventana Este Baño Suite PA-22 | `(17.00, 9.60) -> (17.00, 11.20)` | Ventana baño suite 1,60 m |
| **C-19** | `VENTANAL_CORREDERA` | Cristalera Galería Sur Claustro PA-07B | `(10.10, 11.70) -> (13.10, 11.70)` | Cristalera panorámica al arce 3,00 m |

