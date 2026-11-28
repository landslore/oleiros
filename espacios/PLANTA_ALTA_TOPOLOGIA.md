# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Definitiva Sin Sótano · Liáns / Montrove (P1-A Optimizada · 600 m² Ord. 2B)

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth) en la versión **sin sótano** optimizada para **Liáns / Montrove**:
* **Cota de Nivel General:** `+3,15 m` (Tarima de roble europeo natural y porcelánico C3 en baños).
* **Recorte Inteligente en Ala Este (Vestidor + Baño Suite):** `PA-21` Vestidor (`6,20 m²`) y `PA-22` Baño Suite (`6,20 m²`) pasan de `17,36 m²` a **`12,40 m²`** (`-4,96 m²` directos), ahorrando obra, dejando entrar más luz de mañana al Patio Claustro y cediendo esos m² de edificabilidad al Almacén de Jardinería `PB-13T` en Planta Baja.
* **Huella Cerrada P1 (sin patio abierto):** **`85,48 m²`**.
* **Total Construido Cerrado PB + Trastero + P1:** `114,20 + 5,70 + 85,48 = 205,38 m²` (**≤ 210,00 m² · 100 % legal en parcela de 600 m² · Ord. 2B Oleiros**).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1-A Optimizada 600 m²)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(8.95, 8.20) -> (11.55, 10.80)` | 2,60 × 2,60 m | 6,76 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B** | Galería Paso Sur Claustro | `(8.95, 10.80) -> (11.55, 11.80)` | 2,60 × 1,00 m | 2,60 m² | Claustro / Distribuidor | Paso vidriado frente al arce japonés |
| **PA-09** | Galería Norte / Acceso Dorm. 4 | `(6.65, 8.20) -> (7.85, 11.80)` | 1,20 × 3,60 m | 4,32 m² | Norte / Acceso | Acceso limpio de 1,20 m al Dormitorio 4 / Invitados |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(7.85, 8.20) -> (8.95, 11.80)` | 1,10 × 3,60 m | 3,96 m² | Junto a Claustro | Alineación 1:1 con PB-12 pegada al cristal del claustro |
| **PA-25** | Dormitorio 4 / Invitados (Noroeste) | `(3.85, 8.20) -> (6.65, 11.60)` | 2,80 × 3,40 m | 9,52 m² | Norte y Oeste | A pie de escalera con doble ventana Norte + Oeste (cumple NHG) |
| **PA-19** | Baño Compartido Hijos / Invitados | `(3.85, 11.60) -> (6.65, 13.80)` | 2,80 × 2,20 m | 6,16 m² | Oeste / Fachada | **A 2 pasos de Niña/Niño (PA-17/18)** y pegado a PA-25; doble seno y ducha |
| **PA-16** | Galería Distribuidora Claustro | `(6.65, 11.80) -> (11.55, 13.80)` | 4,90 × 2,00 m | 9,80 m² | Centro / Claustro | **Cero m² desperdiciados:** 2,00 m de ancho luminoso mirando al claustro |
| **PA-17** | Dormitorio Infantil Niña (Suroeste) | `(3.85, 13.80) -> (7.55, 17.20)` | 3,70 × 3,40 m | 12,58 m² | Sur y Oeste | Dormitorio amplio Sur + Oeste pegado al Baño Hijos PA-19 |
| **PA-18** | Dormitorio Infantil Niño (Sur Centro) | `(7.55, 13.80) -> (10.65, 17.20)` | 3,10 × 3,40 m | 10,54 m² | Sur / Jardín | Dormitorio Sur a 2 pasos del Baño Hijos PA-19 (cumple NHG > 10 m²) |
| **PA-20** | Master Suite Matrimonio (Sureste) | `(10.65, 13.80) -> (14.65, 17.20)` | 4,00 × 3,40 m | 13,60 m² | Sur / Sureste | Dormitorio principal conectado a Vestidor y Baño Suite (`26,00 m²` totales) |
| **PA-21** | Vestidor Suite Optimizado | `(11.55, 11.80) -> (14.65, 13.80)` | 3,10 × 2,00 m | 6,20 m² | Este / Claustro | Armarios en paralelo / L (`~4,8 m` lineales) y luz natural Este |
| **PA-22** | Baño Privado Suite Optimizado | `(11.55, 9.80) -> (14.65, 11.80)` | 3,10 × 2,00 m | 6,20 m² | Norte y Este | Doble seno, ducha 150×90 y ventana Este; libera cubierta Noreste para UE Aerotermia |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Planta Primera | `(3.85, 8.20) -> (14.65, 8.20)` | 10.80 m | -2.00 |
| **C-PA-N1** | `perimetral_parcial` | Dormitorio 4 PA-25 | `(3.85, 8.20) -> (6.65, 8.20)` | 2.80 m | -0.90 |
| **C-PA-N2** | `perimetral_parcial` | Galería Norte PA-09 | `(6.65, 8.20) -> (7.85, 8.20)` | 1.20 m | -0.90 |
| **C-PA-N3** | `perimetral_parcial` | Escalera PA-12 | `(7.85, 8.20) -> (8.95, 8.20)` | 1.10 m | -0.90 |
| **C-PA-N4** | `perimetral_parcial` | Claustro Abierto PA-07 | `(8.95, 8.20) -> (11.55, 8.20)` | 2.60 m | -0.90 |
| **C-PA-N5** | `perimetral_parcial` | Ala Este Suite (Retranqueada) | `(11.55, 9.80) -> (14.65, 9.80)` | 3.10 m | -0.80 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur (3 Dormitorios) | `(3.85, 17.20) -> (14.65, 17.20)` | 10.80 m | 1.75 |
| **C-PA-S1** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(3.85, 17.20) -> (7.55, 17.20)` | 3.70 m | 0.85 |
| **C-PA-S2** | `perimetral_parcial` | Dormitorio Niño PA-18 | `(7.55, 17.20) -> (10.65, 17.20)` | 3.10 m | 0.85 |
| **C-PA-S3** | `perimetral_parcial` | Master Suite PA-20 | `(10.65, 17.20) -> (14.65, 17.20)` | 4.00 m | 0.85 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(3.85, 8.20) -> (3.85, 17.20)` | 9.00 m | -1.65 |
| **C-PA-O1** | `perimetral_parcial` | Dormitorio 4 PA-25 | `(3.85, 8.20) -> (3.85, 11.60)` | 3.40 m | -0.80 |
| **C-PA-O2** | `perimetral_parcial` | Baño Hijos PA-19 | `(3.85, 11.60) -> (3.85, 13.80)` | 2.20 m | -0.80 |
| **C-PA-O3** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(3.85, 13.80) -> (3.85, 17.20)` | 3.40 m | -0.80 |
| **C-PA-E0** | `perimetral_total` | Fondo Total Ala Este P1 (Recortada) | `(14.65, 9.80) -> (14.65, 17.20)` | 7.40 m | 1.65 |
| **C-PA-E1** | `perimetral_parcial` | Baño Suite PA-22 | `(14.65, 9.80) -> (14.65, 11.80)` | 2.00 m | 0.80 |
| **C-PA-E2** | `perimetral_parcial` | Vestidor Suite PA-21 | `(14.65, 11.80) -> (14.65, 13.80)` | 2.00 m | 0.80 |
| **C-PA-E3** | `perimetral_parcial` | Master Suite PA-20 | `(14.65, 13.80) -> (14.65, 17.20)` | 3.40 m | 0.80 |
| **C-PA-I1** | `interior_x` | Ancho Interior Claustro PA-07 | `(8.95, 8.60) -> (11.55, 8.60)` | 2.60 m | 0.00 |
| **C-PA-I2** | `interior_y` | Fondo Interior Claustro PA-07 | `(9.35, 8.20) -> (9.35, 10.80)` | 2.60 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro P1, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-P1** | `SUBCUADRO` | PA-16 | `(11.00, 12.15)` | Subcuadro Secundario P1 (alimentado 3x10 mm² desde CGMP PB-13) | SUB-P1 |
| **EL-L21** | `LUZ` | PA-25 | `(5.25, 10.00)` | C1-P1 Punto central + apliques Dorm. 4 | L-21 |
| **EL-L22** | `LUZ` | PA-22 | `(13.10, 10.80)` | C1-P1 Downlights IP44 + espejo LED Baño Suite | L-22 |
| **EL-L23** | `LUZ` | PA-19 | `(5.25, 12.70)` | C1-P1 Downlights IP44 + espejo LED Baño Hijos | L-23 |
| **EL-L24** | `LUZ` | PA-16 | `(9.10, 12.80)` | C1-P1 Foso perimetral galería claustro | L-24 |
| **EL-L25** | `LUZ` | PA-21 | `(13.10, 12.80)` | C1-P1 Carril lineal vestidor | L-25 |
| **EL-L26** | `LUZ` | PA-17 | `(5.70, 15.60)` | C1-P1 Punto central + lectura Dorm. Niña | L-26 |
| **EL-L27** | `LUZ` | PA-18 | `(9.10, 15.60)` | C1-P1 Punto central + lectura Dorm. Niño | L-27 |
| **EL-L28** | `LUZ` | PA-20 | `(12.65, 15.60)` | C1-P1 Foso cabecero + mesillas Suite | L-28 |
| **EL-S21** | `SCHUKO` | PA-25 | `(4.20, 10.30)` | C2-P1 Tomas cabecero + escritorio Dorm. 4 | S-21 |
| **EL-S22** | `SCHUKO` | PA-22 | `(14.25, 10.80)` | C5-P1 Base doble IP44 lavabo Suite | S-22 |
| **EL-S23** | `SCHUKO` | PA-19 | `(4.20, 13.00)` | C5-P1 Base doble IP44 lavabo Baño Hijos | S-23 |
| **EL-S24** | `SCHUKO` | PA-17 | `(4.20, 14.80)` | C2-P1 Tomas cabecero + escritorio Niña | S-24 |
| **EL-S25** | `SCHUKO` | PA-18 | `(7.90, 14.80)` | C2-P1 Tomas cabecero + escritorio Niño | S-25 |
| **EL-S26** | `SCHUKO` | PA-20 | `(14.25, 15.00)` | C2-P1 Tomas mesillas + USB-C Suite | S-26 |
| **EL-R21** | `RJ45` | PA-25 | `(4.20, 11.10)` | Toma doble RJ45 Cat 6A Dorm. 4 | RJ45-21 |
| **EL-R22** | `RJ45` | PA-16 | `(9.10, 12.15)` | Punto de acceso Wi-Fi 7 PoE Galería P1 | AP-P1 |
| **EL-R23** | `RJ45` | PA-17 | `(4.20, 16.00)` | Toma doble RJ45 Cat 6A Dorm. Niña | RJ45-23 |
| **EL-R24** | `RJ45` | PA-18 | `(7.90, 16.00)` | Toma doble RJ45 Cat 6A Dorm. Niño | RJ45-24 |
| **EL-R25** | `RJ45` | PA-20 | `(11.05, 16.00)` | Toma doble RJ45 Cat 6A Master Suite | RJ45-25 |

### 3.2 Líneas Principales Eléctricas P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR21** | `LINEA_POTENCIA` | Montante Patinillo -> Subcuadro P1 | `(12.10, 10.20); (12.10, 12.15); (11.00, 12.15)` | Derivación 3x10 mm² |
| **EL-TR22** | `LINEA_POTENCIA` | Subcuadro P1 -> Troncales Dormitorios | `(11.00, 12.15); (11.00, 13.50); (5.70, 13.50)` | Troncales P1 |
| **EL-TR23** | `LINEA_DATOS` | Montante Rack -> AP-P1 | `(12.10, 10.20); (11.00, 12.15); (9.10, 12.15)` | Troncal S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Unidad Exterior en Cubierta Noreste (sobre PB-13), Patinillo y Bocas VMC P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-22 | `(13.20, 8.80)` | 8 kW R290 (Cubierta PB-13 +3,15m) | Unidad Exterior oculta sobre cubierta plana de Lavandería PB-13 |
| **CL-PAT-P1** | `PATINILLO_CLIMA` | PA-22 | `(12.10, 10.20)` | Montante PB ↔ P1 | Patinillo vertical VMC + Eléctrico |
| **VMC-I21** | `VMC_IMPULSION` | PA-25 | `(5.25, 11.00)` | +30 m³/h | Boca impulsión Dorm. 4 |
| **VMC-I22** | `VMC_IMPULSION` | PA-17 | `(5.70, 14.50)` | +30 m³/h | Boca impulsión Dorm. Niña |
| **VMC-I23** | `VMC_IMPULSION` | PA-18 | `(9.10, 14.50)` | +30 m³/h | Boca impulsión Dorm. Niño |
| **VMC-I24** | `VMC_IMPULSION` | PA-20 | `(12.65, 14.50)` | +40 m³/h | Boca impulsión Master Suite |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(5.25, 12.20)` | -40 m³/h | Boca extracción Baño Hijos |
| **VMC-E22** | `VMC_EXTRACCION` | PA-21 | `(13.10, 12.30)` | -25 m³/h | Boca extracción Vestidor Suite |
| **VMC-E23** | `VMC_EXTRACCION` | PA-22 | `(13.10, 10.40)` | -40 m³/h | Boca extracción Baño Suite |

### 4.2 Trazado de Conductos VMC y Línea Aerotermia P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D21** | `LINEA_AEROTERMIA` | Cubierta UE -> Bajante directa PB-13 | `(13.20, 8.80); (13.20, 9.80)` | Línea frigorífica corta directa a Hidrokit PB-13 |
| **CL-D22** | `DUCTO_IMPULSION` | Patinillo -> Troncal Galería -> Dorm. Niña y 4 | `(12.10, 10.20); (12.10, 13.30); (5.70, 13.30); (5.70, 14.50)` | ComfoTube Ø90 mm |
| **CL-D23A** | `DUCTO_IMPULSION` | Derivación Dorm. Niño y Suite | `(9.10, 13.30); (9.10, 14.50)` | ComfoTube Ø90 mm |
| **CL-D23B** | `DUCTO_IMPULSION` | Derivación Master Suite | `(12.10, 13.30); (12.65, 13.30); (12.65, 14.50)` | ComfoTube Ø90 mm |
| **CL-D23C** | `DUCTO_IMPULSION` | Derivación Dorm. 4 | `(5.70, 13.30); (5.70, 11.00); (5.25, 11.00)` | ComfoTube Ø90 mm |
| **CL-D24** | `DUCTO_EXTRACCION` | Baño Hijos -> Patinillo | `(5.25, 12.20); (12.10, 12.20); (12.10, 10.20)` | ComfoTube Ø90 mm |
| **CL-D25** | `DUCTO_EXTRACCION` | Baño Suite y Vestidor -> Patinillo | `(13.10, 12.30); (13.10, 10.40); (12.10, 10.20)` | ComfoTube Ø90 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector P1 y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(10.20, 12.15)` | Colector P1 acero inox 8 circuitos | COL-P1 (8V) |
| **SR-TH21** | `TERMOSTATO` | PA-25 | `(6.30, 11.20)` | Termostato Dorm. 4 | T-21 |
| **SR-TH22** | `TERMOSTATO` | PA-19 | `(6.30, 13.40)` | Termostato Baño Hijos | T-22 |
| **SR-TH23** | `TERMOSTATO` | PA-17 | `(7.15, 14.15)` | Termostato Dorm. Niña | T-23 |
| **SR-TH24** | `TERMOSTATO` | PA-18 | `(7.90, 14.15)` | Termostato Dorm. Niño | T-24 |
| **SR-TH25** | `TERMOSTATO` | PA-20 | `(11.00, 14.15)` | Termostato Master Suite | T-25 |
| **SR-TH26** | `TERMOSTATO` | PA-22 | `(11.90, 11.40)` | Termostato Baño Suite | T-26 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PA-01** | PA-25 | `(4.05, 8.40) -> (6.45, 11.40)` | 15 | `general` | 52 m |
| **SR-PA-02** | PA-22 | `(11.75, 10.00) -> (14.45, 11.60)` | 10 | `bano` | 48 m |
| **SR-PA-03** | PA-19 | `(4.05, 11.80) -> (6.45, 13.60)` | 10 | `bano` | 50 m |
| **SR-PA-04** | PA-16 | `(6.85, 12.00) -> (11.35, 13.60)` | 15 | `general` | 48 m |
| **SR-PA-05** | PA-21 | `(11.75, 12.00) -> (14.45, 13.60)` | 15 | `general` | 36 m |
| **SR-PA-06** | PA-17 | `(4.05, 14.00) -> (7.35, 16.20)` | 15 | `general` | 56 m |
| **SR-PA-07** | PA-18 | `(7.75, 14.00) -> (10.45, 16.20)` | 15 | `general` | 46 m |
| **SR-PA-08** | PA-20 | `(10.85, 14.00) -> (14.45, 16.20)` | 15 | `general` | 60 m |
| **SR-PA-09V** | PA-SUR | `(4.05, 16.30) -> (14.45, 17.05)` | 10 | `ventanal` | 82 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-P1** | `VANO_DIAFANO` | Galería Norte PA-09 ↔ Galería PA-16 | `(6.65, 11.80) -> (7.85, 11.80)` | Paso abierto recto 1,20 m |
| **VD-P2** | `VANO_DIAFANO` | Galería Paso Sur Claustro PA-07B ↔ PA-16 | `(8.95, 11.80) -> (11.55, 11.80)` | Galería abierta al claustro |
| **P-11** | `PUERTA_BATIENTE` | Galería PA-16 -> Baño Hijos PA-19 (a 2 pasos de Niña/Niño) | `(6.65, 12.60) -> (6.65, 13.45)` | Batiente fonoaislante 0,85 m (-X) |
| **P-12** | `PUERTA_BATIENTE` | Galería PA-09 -> Dormitorio 4 / Invitados PA-25 | `(6.65, 10.45) -> (6.65, 11.30)` | Batiente acústica 0,85 m (-X) |
| **P-13** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niña PA-17 | `(6.68, 13.80) -> (7.53, 13.80)` | Batiente acústica 0,85 m (+Y) |
| **P-14** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niño PA-18 | `(8.65, 13.80) -> (9.50, 13.80)` | Batiente acústica 0,85 m (+Y) |
| **P-15** | `PUERTA_BATIENTE` | Galería PA-16 -> Master Suite PA-20 | `(10.68, 13.80) -> (11.53, 13.80)` | Acceso noble Suite 0,85 m (+Y) |
| **P-16** | `PUERTA_CORREDERA` | Master Suite PA-20 -> Vestidor PA-21 | `(12.60, 13.80) -> (13.60, 13.80)` | Corredera embutida 1,00 m |
| **P-17** | `PUERTA_CORREDERA` | Vestidor PA-21 -> Baño Suite PA-22 | `(12.60, 11.80) -> (13.60, 11.80)` | Corredera vidrio/roble 1,00 m |
| **C-11** | `VENTANA` | Ventana Oeste Dormitorio 4 PA-25 | `(3.85, 9.00) -> (3.85, 10.80)` | Ventana tarde 1,80 m |
| **C-11N** | `VENTANA` | Ventana Norte Dormitorio 4 PA-25 | `(4.45, 8.20) -> (6.05, 8.20)` | Ventana norte 1,60 m |
| **C-12** | `VENTANA` | Ventana Oeste Baño Hijos PA-19 | `(3.85, 12.10) -> (3.85, 13.30)` | Oscilobatiente mate 1,20 m |
| **C-13** | `VENTANA` | Ventana Oeste Dormitorio Niña PA-17 | `(3.85, 14.80) -> (3.85, 16.20)` | Ventana tarde 1,40 m |
| **C-14** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niña PA-17 | `(4.50, 17.20) -> (6.90, 17.20)` | Suelo a techo 2,40 m |
| **C-15** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niño PA-18 | `(8.00, 17.20) -> (10.20, 17.20)` | Suelo a techo 2,20 m |
| **C-16** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(11.45, 17.20) -> (13.85, 17.20)` | Suelo a techo 2,40 m |
| **C-17** | `VENTANA` | Ventana Este Vestidor PA-21 | `(14.65, 12.25) -> (14.65, 13.35)` | Ventana vestidor 1,10 m |
| **C-18** | `VENTANA` | Ventana Este Baño Suite PA-22 | `(14.65, 10.25) -> (14.65, 11.35)` | Ventana baño suite 1,10 m |
| **C-19** | `VENTANAL_CORREDERA` | Cristalera Galería Sur Claustro PA-07B | `(9.05, 10.80) -> (11.45, 10.80)` | Cristalera panorámica al arce 2,40 m |
