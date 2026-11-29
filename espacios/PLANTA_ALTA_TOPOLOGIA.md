# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Definitiva Simétrica y Sin Pasillos · Liáns / Montrove (P1-A Optimizada · 600 m² Ord. 2B)

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth) en la versión **sin sótano**, resolviendo la simetría Norte y eliminando todos los metros cuadrados muertos de distribuidores:
* **Cota de Nivel General:** `+3,15 m` (Tarima de roble europeo natural y porcelánico C3 en baños).
* **Simetría Volumétrica Norte:** Tanto el ala Oeste (`PA-25` Dormitorio 4) como el ala Este (`PA-22` Baño Suite) arrancan exactamente en **`Y = 9.80 m`**, dejando una fachada Norte de P1 perfectamente simétrica en forma de "U" de `9,00 m` de fondo (`9.80` a `18.80 m`).
* **Cero Metros Desperdiciados (Cero Distribuidores y Pasillo Mínimo de 1,20 m):**
  * Se elimina por completo el distribuidor previo `PA-19B`.
  * La galería distribuidora `PA-16` pasa de `2,00 m` a solo **`1,20 m`** de fondo (`Y = 12.60` a `13.80 m`), exactamente lo necesario para transitar cómodamente frente al claustro.
* **El Baño de Hijos (`PA-19`) gana amplitud:**
  * Pasa de `2,80 × 2,60 m` a unos generosos **`2,80 × 5,00 m` = `14,00 m²`** (baño completo tipo spa para los niños/invitados con doble lavabo, bañera exenta, ducha 150×90 cm y ventana exterior oeste) o divisible con lavandería/armarios.
* **Frente Sur Coincidente 1:1 con el Porche Sur (`Y = 18.80 m`):**
  * `PA-19` Baño Hijos SO: `2,80 × 5,00 m` = `14,00 m²`
  * `PA-17` Dormitorio Niña: `2,65 × 5,00 m` = `13,25 m²`
  * `PA-18` Dormitorio Niño: `2,65 × 5,00 m` = `13,25 m²`
  * `PA-20` Master Suite: `2,70 × 5,00 m` = `13,50 m²` (+ Vestidor `6,20 m²` + Baño Suite `6,20 m²` = `25,90 m²`)
* **Superficie Construida Cerrada P1:** `85,84 m²`.
* **Total Construido Cerrado PB + Trastero + P1:** `114,20 + 5,70 + 85,84 = 205,74 m²` (**100 % legal en parcela de 600 m² · Ord. 2B Oleiros ≤ 210,00 m²**).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1-A Simétrica 1:1 Porche Sur)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(8.95, 8.20) -> (11.55, 10.80)` | 2,60 × 2,60 m | 6,76 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B** | Galería Paso Sur Claustro | `(8.95, 10.80) -> (11.55, 12.60)` | 2,60 × 1,80 m | 4,68 m² | Claustro / Distribuidor | Paso vidriado frente al arce japonés |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(7.75, 9.80) -> (8.95, 12.60)` | 1,20 × 2,80 m | 3,36 m² | Junto a Claustro | Alineación con subida de escalera volada de roble |
| **PA-25** | Dormitorio 4 / Invitados (Noroeste) | `(3.85, 9.80) -> (6.65, 13.80)` | 2,80 × 4,00 m | 11,20 m² | Norte y Oeste | **Alineado en Norte a Y=9.80 m con Baño Suite**; doble ventana N y O (cumple NHG) |
| **PA-16** | Galería Distribuidora Mínima | `(6.65, 12.60) -> (11.55, 13.80)` | 4,90 × 1,20 m | 5,88 m² | Centro / Claustro | **Mínimo necesario:** 1,20 m de paso limpio y directo frente al claustro |
| **PA-19** | Baño Compartido Hijos (Suroeste) | `(3.85, 13.80) -> (6.65, 18.80)` | 2,80 × 5,00 m | 14,00 m² | Suroeste / Fachada | Gran baño doble seno + bañera + ducha; ventana exterior oeste y puerta directa a galería |
| **PA-17** | Dormitorio Infantil Niña (Sur Oeste) | `(6.65, 13.80) -> (9.30, 18.80)` | 2,65 × 5,00 m | 13,25 m² | Sur / Porche | Vuela 1:1 sobre Porche Sur; ventanal suelo a techo, zona cama y estudio |
| **PA-18** | Dormitorio Infantil Niño (Sur Centro) | `(9.30, 13.80) -> (11.95, 18.80)` | 2,65 × 5,00 m | 13,25 m² | Sur / Porche | Vuela 1:1 sobre Porche Sur; ventanal suelo a techo, zona cama y estudio |
| **PA-20** | Master Suite Matrimonio (Sureste) | `(11.95, 13.80) -> (14.65, 18.80)` | 2,70 × 5,00 m | 13,50 m² | Sur / Sureste | Vuela 1:1 sobre Barra/Porche; ventanal sur, conectada a vestidor y baño |
| **PA-21** | Vestidor Suite Optimizado | `(11.55, 11.80) -> (14.65, 13.80)` | 3,10 × 2,00 m | 6,20 m² | Este / Claustro | Armarios dobles en paralelo (4,8 m lineales) y luz natural |
| **PA-22** | Baño Privado Suite Optimizado | `(11.55, 9.80) -> (14.65, 11.80)` | 3,10 × 2,00 m | 6,20 m² | Norte y Este | **Alineado en Norte a Y=9.80 m con Dormitorio 4**; doble seno, ducha y ventana Este |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Fachada Norte P1 (Simétrica) | `(3.85, 9.80) -> (14.65, 9.80)` | 10.80 m | -1.80 |
| **C-PA-N1** | `perimetral_parcial` | Dormitorio 4 PA-25 (Ala Oeste) | `(3.85, 9.80) -> (6.65, 9.80)` | 2.80 m | -0.80 |
| **C-PA-N2** | `perimetral_parcial` | Hueco Central Claustro / Escalera | `(6.65, 9.80) -> (11.55, 9.80)` | 4.90 m | -0.80 |
| **C-PA-N3** | `perimetral_parcial` | Baño Suite PA-22 (Ala Este) | `(11.55, 9.80) -> (14.65, 9.80)` | 3.10 m | -0.80 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur (Coincidente con Porche) | `(3.85, 18.80) -> (14.65, 18.80)` | 10.80 m | 1.85 |
| **C-PA-S1** | `perimetral_parcial` | Baño Hijos PA-19 | `(3.85, 18.80) -> (6.65, 18.80)` | 2.80 m | 0.90 |
| **C-PA-S2** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(6.65, 18.80) -> (9.30, 18.80)` | 2.65 m | 0.90 |
| **C-PA-S3** | `perimetral_parcial` | Dormitorio Niño PA-18 | `(9.30, 18.80) -> (11.95, 18.80)` | 2.65 m | 0.90 |
| **C-PA-S4** | `perimetral_parcial` | Master Suite PA-20 | `(11.95, 18.80) -> (14.65, 18.80)` | 2.70 m | 0.90 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(3.85, 9.80) -> (3.85, 18.80)` | 9.00 m | -1.75 |
| **C-PA-O1** | `perimetral_parcial` | Dormitorio 4 PA-25 | `(3.85, 9.80) -> (3.85, 13.80)` | 4.00 m | -0.80 |
| **C-PA-O2** | `perimetral_parcial` | Baño Hijos PA-19 | `(3.85, 13.80) -> (3.85, 18.80)` | 5.00 m | -0.80 |
| **C-PA-E0** | `perimetral_total` | Fondo Total Fachada Este P1 | `(14.65, 9.80) -> (14.65, 18.80)` | 9.00 m | 1.75 |
| **C-PA-E1** | `perimetral_parcial` | Baño Suite PA-22 | `(14.65, 9.80) -> (14.65, 11.80)` | 2.00 m | 0.85 |
| **C-PA-E2** | `perimetral_parcial` | Vestidor Suite PA-21 | `(14.65, 11.80) -> (14.65, 13.80)` | 2.00 m | 0.85 |
| **C-PA-E3** | `perimetral_parcial` | Master Suite PA-20 | `(14.65, 13.80) -> (14.65, 18.80)` | 5.00 m | 0.85 |
| **C-PA-I1** | `interior_x` | Ancho Interior Claustro PA-07 | `(8.95, 8.60) -> (11.55, 8.60)` | 2.60 m | 0.00 |
| **C-PA-I2** | `interior_y` | Fondo Interior Claustro PA-07 | `(9.35, 8.20) -> (9.35, 10.80)` | 2.60 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro P1, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-P1** | `SUBCUADRO` | PA-16 | `(11.00, 12.80)` | Subcuadro Secundario P1 (alimentado 3x10 mm² desde CGMP PB-13) | SUB-P1 |
| **EL-L21** | `LUZ` | PA-25 | `(5.25, 11.80)` | C1-P1 Downlights 3000K + lectura Dormitorio 4 | L-21 |
| **EL-L22** | `LUZ` | PA-22 | `(13.10, 10.80)` | C1-P1 Downlights IP44 + espejo LED Baño Suite | L-22 |
| **EL-L23** | `LUZ` | PA-19 | `(5.25, 16.30)` | C1-P1 Downlights IP44 + espejo doble LED Baño Hijos | L-23 |
| **EL-L24** | `LUZ` | PA-16 | `(9.10, 13.20)` | C1-P1 Foso perimetral galería claustro | L-24 |
| **EL-L25** | `LUZ` | PA-21 | `(13.10, 12.80)` | C1-P1 Carril lineal vestidor | L-25 |
| **EL-L26** | `LUZ` | PA-17 | `(7.95, 16.30)` | C1-P1 Punto central + lectura Dorm. Niña | L-26 |
| **EL-L27** | `LUZ` | PA-18 | `(10.60, 16.30)` | C1-P1 Punto central + lectura Dorm. Niño | L-27 |
| **EL-L28** | `LUZ` | PA-20 | `(13.30, 16.30)` | C1-P1 Foso cabecero + mesillas Suite | L-28 |
| **EL-S21** | `SCHUKO` | PA-25 | `(4.20, 11.80)` | C2-P1 Tomas cabecero + escritorio Dorm. 4 | S-21 |
| **EL-S22** | `SCHUKO` | PA-22 | `(14.25, 10.80)` | C5-P1 Base doble IP44 lavabo Suite | S-22 |
| **EL-S23** | `SCHUKO` | PA-19 | `(4.20, 16.30)` | C5-P1 Base doble IP44 lavabo Baño Hijos | S-23 |
| **EL-S24** | `SCHUKO` | PA-17 | `(7.00, 15.00)` | C2-P1 Tomas cabecero + escritorio Niña | S-24 |
| **EL-S25** | `SCHUKO` | PA-18 | `(9.70, 15.00)` | C2-P1 Tomas cabecero + escritorio Niño | S-25 |
| **EL-S26** | `SCHUKO` | PA-20 | `(14.25, 15.00)` | C2-P1 Tomas mesillas + USB-C Suite | S-26 |
| **EL-R21** | `RJ45` | PA-25 | `(4.20, 12.60)` | Toma doble RJ45 Cat 6A Dorm. 4 / Trabajo | RJ45-21 |
| **EL-R22** | `RJ45` | PA-16 | `(9.10, 12.80)` | Punto de acceso Wi-Fi 7 PoE Galería P1 | AP-P1 |
| **EL-R23** | `RJ45` | PA-17 | `(7.00, 17.50)` | Toma doble RJ45 Cat 6A Dorm. Niña | RJ45-23 |
| **EL-R24** | `RJ45` | PA-18 | `(9.70, 17.50)` | Toma doble RJ45 Cat 6A Dorm. Niño | RJ45-24 |
| **EL-R25** | `RJ45` | PA-20 | `(12.30, 17.50)` | Toma doble RJ45 Cat 6A Master Suite | RJ45-25 |

### 3.2 Líneas Principales Eléctricas P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR21** | `LINEA_POTENCIA` | Montante Patinillo -> Subcuadro P1 | `(12.10, 10.20); (12.10, 12.80); (11.00, 12.80)` | Derivación 3x10 mm² |
| **EL-TR22** | `LINEA_POTENCIA` | Subcuadro P1 -> Troncales Dormitorios | `(11.00, 12.80); (11.00, 13.50); (5.25, 13.50)` | Troncales P1 |
| **EL-TR23** | `LINEA_DATOS` | Montante Rack -> AP-P1 | `(12.10, 10.20); (11.00, 12.80); (9.10, 12.80)` | Troncal S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Unidad Exterior en Cubierta Noreste, Patinillo y Bocas VMC P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-22 | `(13.20, 8.80)` | 8 kW R290 (Cubierta PB-13 +3,15m) | Unidad Exterior oculta sobre cubierta plana de Lavandería PB-13 |
| **CL-PAT-P1** | `PATINILLO_CLIMA` | PA-22 | `(12.10, 10.20)` | Montante PB ↔ P1 | Patinillo vertical VMC + Eléctrico |
| **VMC-I21** | `VMC_IMPULSION` | PA-25 | `(5.25, 11.50)` | +30 m³/h | Boca impulsión Dormitorio 4 |
| **VMC-I22** | `VMC_IMPULSION` | PA-17 | `(7.95, 14.50)` | +30 m³/h | Boca impulsión Dorm. Niña |
| **VMC-I23** | `VMC_IMPULSION` | PA-18 | `(10.60, 14.50)` | +30 m³/h | Boca impulsión Dorm. Niño |
| **VMC-I24** | `VMC_IMPULSION` | PA-20 | `(13.30, 14.50)` | +40 m³/h | Boca impulsión Master Suite |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(5.25, 16.30)` | -45 m³/h | Boca extracción Baño Hijos |
| **VMC-E22** | `VMC_EXTRACCION` | PA-21 | `(13.10, 12.30)` | -25 m³/h | Boca extracción Vestidor Suite |
| **VMC-E23** | `VMC_EXTRACCION` | PA-22 | `(13.10, 10.40)` | -40 m³/h | Boca extracción Baño Suite |

### 4.2 Trazado de Conductos VMC y Línea Aerotermia P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D21** | `LINEA_AEROTERMIA` | Cubierta UE -> Bajante directa PB-13 | `(13.20, 8.80); (13.20, 9.80)` | Línea frigorífica corta directa a Hidrokit PB-13 |
| **CL-D22** | `DUCTO_IMPULSION` | Patinillo -> Troncal Galería -> Dorm. Niña y Dorm. 4 | `(12.10, 10.20); (12.10, 13.20); (5.25, 13.20); (5.25, 11.50)` | ComfoTube Ø90 mm |
| **CL-D23A** | `DUCTO_IMPULSION` | Derivación Dorm. Niño y Niña | `(10.60, 13.20); (10.60, 14.50)` | ComfoTube Ø90 mm |
| **CL-D23B** | `DUCTO_IMPULSION` | Derivación Master Suite | `(12.10, 13.20); (13.30, 13.20); (13.30, 14.50)` | ComfoTube Ø90 mm |
| **CL-D24** | `DUCTO_EXTRACCION` | Baño Hijos -> Patinillo | `(5.25, 16.30); (5.25, 13.20); (12.10, 13.20); (12.10, 10.20)` | ComfoTube Ø90 mm |
| **CL-D25** | `DUCTO_EXTRACCION` | Baño Suite y Vestidor -> Patinillo | `(13.10, 12.30); (13.10, 10.40); (12.10, 10.20)` | ComfoTube Ø90 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector P1 y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(10.20, 12.80)` | Colector P1 acero inox 8 circuitos | COL-P1 (8V) |
| **SR-TH21** | `TERMOSTATO` | PA-25 | `(6.30, 11.20)` | Termostato Dormitorio 4 | T-21 |
| **SR-TH22** | `TERMOSTATO` | PA-19 | `(6.30, 15.00)` | Termostato Baño Hijos | T-22 |
| **SR-TH23** | `TERMOSTATO` | PA-17 | `(7.00, 14.15)` | Termostato Dorm. Niña | T-23 |
| **SR-TH24** | `TERMOSTATO` | PA-18 | `(9.70, 14.15)` | Termostato Dorm. Niño | T-24 |
| **SR-TH25** | `TERMOSTATO` | PA-20 | `(12.30, 14.15)` | Termostato Master Suite | T-25 |
| **SR-TH26** | `TERMOSTATO` | PA-22 | `(11.90, 11.40)` | Termostato Baño Suite | T-26 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PA-01** | PA-25 | `(4.05, 10.00) -> (6.45, 13.60)` | 15 | `general` | 56 m |
| **SR-PA-02** | PA-22 | `(11.75, 10.00) -> (14.45, 11.60)` | 10 | `bano` | 48 m |
| **SR-PA-03** | PA-19 | `(4.05, 14.00) -> (6.45, 18.60)` | 10 | `bano` | 78 m |
| **SR-PA-04** | PA-16 | `(6.85, 12.80) -> (11.35, 13.60)` | 15 | `general` | 32 m |
| **SR-PA-05** | PA-21 | `(11.75, 12.00) -> (14.45, 13.60)` | 15 | `general` | 36 m |
| **SR-PA-06** | PA-17 | `(6.85, 14.00) -> (9.10, 17.80)` | 15 | `general` | 64 m |
| **SR-PA-07** | PA-18 | `(9.50, 14.00) -> (11.75, 17.80)` | 15 | `general` | 64 m |
| **SR-PA-08** | PA-20 | `(12.15, 14.00) -> (14.45, 17.80)` | 15 | `general` | 64 m |
| **SR-PA-09V** | PA-SUR | `(4.05, 17.90) -> (14.45, 18.65)` | 10 | `ventanal` | 84 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-P1** | `VANO_DIAFANO` | Galería Paso Sur Claustro PA-07B ↔ PA-16 | `(8.95, 12.60) -> (11.55, 12.60)` | Galería abierta al claustro |
| **P-11** | `PUERTA_BATIENTE` | Galería PA-16 -> Baño Hijos PA-19 | `(6.65, 14.00) -> (6.65, 14.85)` | Batiente fonoaislante 0,85 m (-X) |
| **P-12** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio 4 PA-25 | `(6.65, 12.80) -> (6.65, 13.65)` | Batiente acústica 0,85 m (-X) |
| **P-13** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niña PA-17 | `(6.80, 13.80) -> (7.65, 13.80)` | Batiente acústica 0,85 m (+Y) |
| **P-14** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niño PA-18 | `(9.50, 13.80) -> (10.35, 13.80)` | Batiente acústica 0,85 m (+Y) |
| **P-15** | `PUERTA_BATIENTE` | Galería PA-16 -> Master Suite PA-20 | `(12.10, 13.80) -> (12.95, 13.80)` | Acceso noble Suite 0,85 m (+Y) |
| **P-16** | `PUERTA_CORREDERA` | Master Suite PA-20 -> Vestidor PA-21 | `(12.60, 13.80) -> (13.60, 13.80)` | Corredera embutida 1,00 m |
| **P-17** | `PUERTA_CORREDERA` | Vestidor PA-21 -> Baño Suite PA-22 | `(12.60, 11.80) -> (13.60, 11.80)` | Corredera vidrio/roble 1,00 m |
| **C-11** | `VENTANA` | Ventana Oeste Dormitorio 4 PA-25 | `(3.85, 10.60) -> (3.85, 12.40)` | Ventana tarde 1,80 m |
| **C-11N** | `VENTANA` | Ventana Norte Dormitorio 4 PA-25 | `(4.45, 9.80) -> (6.05, 9.80)` | Ventana norte simétrica 1,60 m |
| **C-12** | `VENTANA` | Ventana Oeste Baño Hijos PA-19 | `(3.85, 15.40) -> (3.85, 17.20)` | Oscilobatiente mate 1,80 m |
| **C-14** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niña PA-17 | `(7.10, 18.80) -> (8.90, 18.80)` | Suelo a techo 1,80 m sobre Porche Sur |
| **C-15** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niño PA-18 | `(9.70, 18.80) -> (11.50, 18.80)` | Suelo a techo 1,80 m sobre Porche Sur |
| **C-16** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(12.40, 18.80) -> (14.20, 18.80)` | Suelo a techo 1,80 m sobre Porche Sur |
| **C-17** | `VENTANA` | Ventana Este Vestidor PA-21 | `(14.65, 12.25) -> (14.65, 13.35)` | Ventana vestidor 1,10 m |
| **C-18** | `VENTANA` | Ventana Este Baño Suite PA-22 | `(14.65, 10.25) -> (14.65, 11.35)` | Ventana baño suite 1,10 m |
| **C-19** | `VENTANAL_CORREDERA` | Cristalera Galería Sur Claustro PA-07B | `(9.05, 10.80) -> (11.45, 10.80)` | Cristalera panorámica al arce 2,40 m |
