# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Parcela ~900 m² (+ 400 m² Segregada NO) · 4 Piezas Sur de 3,00 m Exactos · Claustro 3,20×3,20 m

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth) adaptado a la vivienda sobre parcela llana de **`~900 m²`**, manteniendo el 100 % de las decisiones perfeccionadas en P1 y descomprimiendo los anchos gracias al margen urbanístico ampliado:
1. **Volumen compacto sobre el cuerpo principal (`X = 5.80 -> 17.80`, `12,00 m` exactos):** El **Garaje Cerrado `PB-01`** (`X = 0.00 -> 5.80`) queda en una sola planta con cubierta plana ajardinada/grava a `+3,15 m`, reduciendo el impacto volumétrico hacia la parcela segregada de `400 m²` y aportando vistas despejadas al atardecer desde la Sala Multiusos (`PA-25`).
2. **4 Piezas Sur exactamente de `3,00 × 4,80 m = 14,40 m²` (volando 1:1 sobre el Porche Sur de `3,20 m`):**
   * **Habitaciones infantiles 100 % gemelas:** `PA-17` (Niña, SO) y `PA-18` (Niño, Sur Centro-Este) ganan `+30 cm` de anchura libre (`3,00 × 4,80 m = 14,40 m²`), facilitando camas, escritorios/zona Lego y armarios empotrados en testero con gran comodidad.
   * **Baño Compartido Hijos (`PA-19`):** `3,00 × 4,80 m = 14,40 m²` situado en posición central entre ambos dormitorios infantiles, con bañera infantil, ducha walk-in 1,60 m, mueble doble lavabo de 1,60 m e inodoro en hornacina Sur.
   * **Master Suite Matrimonio (`PA-20` + `PA-21` + `PA-22` = `31,68 m²` en esquina Sureste privada):** Dormitorio `PA-20` (`14,40 m²`) unido mediante vano diáfano suelo a techo de `1,80 m` (`VD-16`) al Vestidor `PA-21` (`8,64 m²`, `23,04 m²` fluidos continuos) y Baño Privado `PA-22` (`8,64 m²` con bañera hidromasaje, ducha y ventana Este al jardín).
3. **Alineación Vertical 1:1 Perfecta:** El hueco cenital del Patio Claustro `PA-07` (`(11.00, 6.00) -> (14.20, 9.20)`, `3,20 × 3,20 m`) coincide al milímetro con `PB-07`, flanqueado al Sur por el **Rincón de Lectura Mirador (`PA-07B`, `7,04 m²`)** y al Oeste por la **Sala Multiusos / Cine / Dormitorio 4 (`PA-25` + `PA-25B`, `15,56 m²`)**.
4. **Superficie Construida Cerrada P1:** **`111,36 m²`** (Total B+1 cerrado con PB + Garaje: **`270,40 m²`** ≤ `315,00 m²` legal).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1 · Parcela 900 m² Acceso Oeste)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(11.00, 6.00) -> (14.20, 9.20)` | 3,20 × 3,20 m | 10,24 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B** | Galería Mirador Lectura Claustro | `(11.00, 9.20) -> (14.20, 11.40)` | 3,20 × 2,20 m | 7,04 m² | Claustro / Distribuidor | Rincón lectura panorámico con butaca, reposapiés y librería frente al arce japonés |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(9.80, 8.00) -> (11.00, 11.40)` | 1,20 × 3,40 m | 4,08 m² | Junto a Claustro | Desembarco limpio en cota +3,15 m directo a Galería PA-16 |
| **PA-25** | Habitación Multiusos / Cine / Dorm. 4 | `(5.80, 8.00) -> (9.80, 11.40)` | 4,00 × 3,40 m / L | 13,60 m² | Norte y Oeste | **15,56 m² totales con vestíbulo**; sofá-cama, sillón-cama, escritorio NO y cine 100" |
| **PA-25B** | Vestíbulo Acceso Multiusos | `(5.80, 11.40) -> (7.20, 12.80)` | 1,40 × 1,40 m | 1,96 m² | Interior / Galería | subzona sin_sello · Acceso diáfano sur conectado con PA-25 |
| **PA-16** | Galería Distribuidora Continua | `(7.20, 11.40) -> (14.20, 12.80)` | 7,00 × 1,40 m | 9,80 m² | Centro / Claustro | **Paso continuo amplio de 1,40 m** con entradas frontales independientes |
| **PA-17** | Dormitorio Infantil Niña (Esquina SO) | `(5.80, 12.80) -> (8.80, 17.60)` | 3,00 × 4,80 m | 14,40 m² | Sur y Oeste | **Gemela 1:1 (14,40 m²)**; +30 cm más ancha, puerta pegada a tabique este |
| **PA-19** | Baño Compartido Hijos (Central Sur) | `(8.80, 12.80) -> (11.80, 17.60)` | 3,00 × 4,80 m | 14,40 m² | Sur / Fachada | **Entre ambos dormitorios infantiles**; doble lavabo, bañera, ducha 1,60 m y WC Sur |
| **PA-18** | Dormitorio Infantil Niño (Sur C-E) | `(11.80, 12.80) -> (14.80, 17.60)` | 3,00 × 4,80 m | 14,40 m² | Sur / Porche | **Gemela 1:1 (14,40 m²)**; mesa Lego 2,00 m + vitrina, puerta pegada a tabique oeste |
| **PA-20** | Master Suite Matrimonio (Esquina SE) | `(14.80, 12.80) -> (17.80, 17.60)` | 3,00 × 4,80 m | 14,40 m² | Sur / Sureste | Esquina privada hacia jardín Este/Sur; vano diáfano 1,80 m al Vestidor |
| **PA-21** | Vestidor Suite Optimizado | `(14.20, 10.40) -> (17.80, 12.80)` | 3,60 × 2,40 m | 8,64 m² | Este / Claustro | Acceso noble P-15 desde galería; 23,04 m² fluidos con dormitorio PA-20 |
| **PA-22** | Baño Privado Suite Optimizado | `(14.20, 8.00) -> (17.80, 10.40)` | 3,60 × 2,40 m | 8,64 m² | Norte y Este | Simétrico en Norte (Y=8.00) con PA-25; bañera hidromasaje, ducha y ventana Este |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Fachada Norte P1 (Simétrica) | `(5.80, 8.00) -> (17.80, 8.00)` | 12.00 m | -3.10 |
| **C-PA-N1** | `perimetral_parcial` | Habitación Multiusos PA-25 (Ala NO) | `(5.80, 8.00) -> (9.80, 8.00)` | 4.00 m | -2.40 |
| **C-PA-N2** | `perimetral_parcial` | Hueco Escalera + Claustro (Centro) | `(9.80, 8.00) -> (14.20, 8.00)` | 4.40 m | -2.40 |
| **C-PA-N3** | `perimetral_parcial` | Baño Suite PA-22 (Ala NE) | `(14.20, 8.00) -> (17.80, 8.00)` | 3.60 m | -2.40 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur (Voladizo 1:1 Porche) | `(5.80, 17.60) -> (17.80, 17.60)` | 12.00 m | 1.95 |
| **C-PA-S1** | `perimetral_parcial` | Dormitorio Niña PA-17 (Gemela 1) | `(5.80, 17.60) -> (8.80, 17.60)` | 3.00 m | 0.90 |
| **C-PA-S2** | `perimetral_parcial` | Baño Compartido Hijos PA-19 | `(8.80, 17.60) -> (11.80, 17.60)` | 3.00 m | 0.90 |
| **C-PA-S3** | `perimetral_parcial` | Dormitorio Niño PA-18 (Gemela 2) | `(11.80, 17.60) -> (14.80, 17.60)` | 3.00 m | 0.90 |
| **C-PA-S4** | `perimetral_parcial` | Master Suite PA-20 (Esquina SE) | `(14.80, 17.60) -> (17.80, 17.60)` | 3.00 m | 0.90 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(5.80, 8.00) -> (5.80, 17.60)` | 9.60 m | -1.85 |
| **C-PA-O1** | `perimetral_parcial` | Habitación Multiusos PA-25 | `(5.80, 8.00) -> (5.80, 12.80)` | 4.80 m | -0.85 |
| **C-PA-O2** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(5.80, 12.80) -> (5.80, 17.60)` | 4.80 m | -0.85 |
| **C-PA-E0** | `perimetral_total` | Fondo Total Fachada Este P1 | `(17.80, 8.00) -> (17.80, 17.60)` | 9.60 m | 1.85 |
| **C-PA-E1** | `perimetral_parcial` | Baño Suite PA-22 | `(17.80, 8.00) -> (17.80, 10.40)` | 2.40 m | 0.85 |
| **C-PA-E2** | `perimetral_parcial` | Vestidor Suite PA-21 | `(17.80, 10.40) -> (17.80, 12.80)` | 2.40 m | 0.85 |
| **C-PA-E3** | `perimetral_parcial` | Master Suite PA-20 | `(17.80, 12.80) -> (17.80, 17.60)` | 4.80 m | 0.85 |
| **C-PA-I1** | `interior_x` | Ancho Interior Claustro PA-07 | `(11.00, 6.45) -> (14.20, 6.45)` | 3.20 m | 0.00 |
| **C-PA-I2** | `interior_y` | Fondo Interior Claustro PA-07 | `(11.45, 6.00) -> (11.45, 9.20)` | 3.20 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro P1, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-P1** | `SUBCUADRO` | PA-16 | `(9.40, 11.70)` | Subcuadro Secundario P1 (alimentado 3x10 mm² desde CGMP PB-13 vía patinillo) | SUB-P1 |
| **EL-L21** | `LUZ` | PA-25 | `(7.80, 9.70)` | C1-P1 Downlights 3000K + escena Cine Multiusos / Dorm. 4 | L-21 |
| **EL-L22** | `LUZ` | PA-22 | `(16.00, 9.20)` | C1-P1 Downlights IP44 + espejo LED Baño Suite | L-22 |
| **EL-L23** | `LUZ` | PA-19 | `(10.30, 15.20)` | C1-P1 Downlights IP44 + espejo doble LED Baño Hijos | L-23 |
| **EL-L24** | `LUZ` | PA-16 | `(10.70, 12.10)` | C1-P1 Foso perimetral galería claustro | L-24 |
| **EL-L25** | `LUZ` | PA-21 | `(16.00, 11.60)` | C1-P1 Carril lineal vestidor | L-25 |
| **EL-L26** | `LUZ` | PA-17 | `(7.30, 15.20)` | C1-P1 Punto central + lectura Dorm. Niña | L-26 |
| **EL-L27** | `LUZ` | PA-18 | `(13.30, 15.20)` | C1-P1 Punto central + lectura Dorm. Niño | L-27 |
| **EL-L28** | `LUZ` | PA-20 | `(16.30, 15.20)` | C1-P1 Foso cabecero + mesillas Suite | L-28 |
| **EL-S21** | `SCHUKO` | PA-25 | `(6.20, 9.70)` | C2-P1 Tomas cabecero + escritorio Multiusos | S-21 |
| **EL-S22** | `SCHUKO` | PA-22 | `(17.35, 9.20)` | C5-P1 Base doble IP44 lavabo Suite | S-22 |
| **EL-S23** | `SCHUKO` | PA-19 | `(10.80, 13.30)` | C5-P1 Base doble IP44 lavabo doble Baño Hijos | S-23 |
| **EL-S24** | `SCHUKO` | PA-17 | `(6.20, 14.80)` | C2-P1 Tomas cabecero + escritorio Niña | S-24 |
| **EL-S25** | `SCHUKO` | PA-18 | `(12.20, 14.80)` | C2-P1 Tomas cabecero + mesa Lego Niño | S-25 |
| **EL-S26** | `SCHUKO` | PA-20 | `(17.35, 14.80)` | C2-P1 Tomas mesillas + USB-C Master Suite | S-26 |
| **EL-R21** | `RJ45` | PA-25 | `(6.20, 10.60)` | Toma doble RJ45 Cat 6A Multiusos / Cine | RJ45-21 |
| **EL-R22** | `RJ45` | PA-16 | `(11.50, 12.10)` | Punto de acceso Wi-Fi 7 PoE Galería P1 | AP-P1 |
| **EL-R23** | `RJ45` | PA-17 | `(6.20, 16.40)` | Toma doble RJ45 Cat 6A Dorm. Niña | RJ45-23 |
| **EL-R24** | `RJ45` | PA-18 | `(12.20, 16.40)` | Toma doble RJ45 Cat 6A Dorm. Niño | RJ45-24 |
| **EL-R25** | `RJ45` | PA-20 | `(15.20, 16.40)` | Toma doble RJ45 Cat 6A Master Suite | RJ45-25 |

### 3.2 Líneas Principales Eléctricas P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR21** | `LINEA_POTENCIA` | Montante Patinillo -> Subcuadro P1 | `(9.40, 8.20); (9.40, 11.70)` | Derivación 3x10 mm² |
| **EL-TR22** | `LINEA_POTENCIA` | Subcuadro P1 -> Troncales Dormitorios y Suite | `(9.40, 11.70); (9.40, 12.40); (16.30, 12.40); (7.30, 12.40)` | Troncales P1 |
| **EL-TR23** | `LINEA_DATOS` | Montante Rack -> AP-P1 y Multiusos | `(9.40, 8.20); (9.40, 12.10); (11.50, 12.10)` | Troncal S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Unidad Exterior en Cubierta Plana Noroeste, Patinillo y Bocas VMC P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-25 | `(7.60, 6.80)` | 8 kW R290 (Cubierta PB-13 +3,15m) | Unidad Exterior silenciosa sobre cubierta plana de PB-13/Garaje a 2 m del Hidrokit |
| **CL-PAT-P1** | `PATINILLO_CLIMA` | PA-25 | `(9.40, 8.20)` | Montante PB ↔ P1 | Patinillo vertical VMC + Eléctrico central |
| **VMC-I21** | `VMC_IMPULSION` | PA-25 | `(7.80, 9.20)` | +35 m³/h | Boca impulsión Multiusos / Dorm. 4 |
| **VMC-I22** | `VMC_IMPULSION` | PA-17 | `(7.30, 14.00)` | +35 m³/h | Boca impulsión Dorm. Niña |
| **VMC-I23** | `VMC_IMPULSION` | PA-18 | `(13.30, 14.00)` | +35 m³/h | Boca impulsión Dorm. Niño |
| **VMC-I24** | `VMC_IMPULSION` | PA-20 | `(16.30, 14.00)` | +40 m³/h | Boca impulsión Master Suite |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(10.30, 14.20)` | -45 m³/h | Boca extracción Baño Hijos |
| **VMC-E22** | `VMC_EXTRACCION` | PA-21 | `(16.00, 11.20)` | -25 m³/h | Boca extracción Vestidor Suite |
| **VMC-E23** | `VMC_EXTRACCION` | PA-22 | `(16.00, 9.00)` | -40 m³/h | Boca extracción Baño Suite |

### 4.2 Trazado de Conductos VMC y Línea Aerotermia P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D21** | `LINEA_AEROTERMIA` | Cubierta UE -> Bajante directa PB-13 | `(7.60, 6.80); (8.40, 6.80); (8.40, 8.00)` | Línea frigorífica corta directa a Hidrokit PB-13 |
| **CL-D22** | `DUCTO_IMPULSION` | Patinillo -> Troncal Galería -> Niña y Multiusos | `(9.40, 8.20); (9.40, 12.10); (7.30, 12.10); (7.30, 14.00)` | ComfoTube Ø90 mm |
| **CL-D23A** | `DUCTO_IMPULSION` | Troncal Galería -> Niño y Master Suite | `(9.40, 12.10); (16.30, 12.10); (16.30, 14.00)` | ComfoTube Ø90 mm |
| **CL-D23B** | `DUCTO_IMPULSION` | Derivación Dorm. Niño | `(13.30, 12.10); (13.30, 14.00)` | ComfoTube Ø90 mm |
| **CL-D24** | `DUCTO_EXTRACCION` | Baño Hijos -> Patinillo | `(10.30, 14.20); (10.30, 11.80); (9.40, 11.80); (9.40, 8.20)` | ComfoTube Ø90 mm |
| **CL-D25** | `DUCTO_EXTRACCION` | Baño Suite y Vestidor -> Patinillo | `(16.00, 9.00); (16.00, 11.20); (14.40, 11.20); (14.40, 11.80); (9.40, 11.80); (9.40, 8.20)` | ComfoTube Ø90 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector P1 y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(10.20, 11.70)` | Colector P1 acero inox 9 circuitos | COL-P1 (9V) |
| **SR-TH21** | `TERMOSTATO` | PA-25 | `(7.60, 11.10)` | Termostato Habitación Multiusos | T-21 |
| **SR-TH22** | `TERMOSTATO` | PA-19 | `(9.20, 13.20)` | Termostato Baño Hijos | T-22 |
| **SR-TH23** | `TERMOSTATO` | PA-17 | `(8.20, 13.20)` | Termostato Dorm. Niña | T-23 |
| **SR-TH24** | `TERMOSTATO` | PA-18 | `(12.20, 13.20)` | Termostato Dorm. Niño | T-24 |
| **SR-TH25** | `TERMOSTATO` | PA-20 | `(15.20, 13.20)` | Termostato Master Suite | T-25 |
| **SR-TH26** | `TERMOSTATO` | PA-22 | `(14.60, 10.00)` | Termostato Baño Suite | T-26 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PA-01** | PA-25 | `(6.00, 8.20) -> (9.60, 11.20)` | 15 | `general` | 70 m |
| **SR-PA-02** | PA-22 | `(14.40, 8.20) -> (17.60, 10.20)` | 10 | `bano` | 64 m |
| **SR-PA-03** | PA-19 | `(9.00, 13.00) -> (11.60, 17.40)` | 10 | `bano` | 88 m |
| **SR-PA-04** | PA-16 | `(7.40, 11.60) -> (14.00, 12.60)` | 15 | `general` | 42 m |
| **SR-PA-05** | PA-21 | `(14.40, 10.60) -> (17.60, 12.60)` | 15 | `general` | 48 m |
| **SR-PA-06** | PA-17 | `(6.00, 13.00) -> (8.60, 16.65)` | 15 | `general` | 68 m |
| **SR-PA-07** | PA-18 | `(12.00, 13.00) -> (14.60, 16.65)` | 15 | `general` | 68 m |
| **SR-PA-08** | PA-20 | `(15.00, 13.00) -> (17.60, 16.65)` | 15 | `general` | 68 m |
| **SR-PA-09V** | PA-SUR | `(6.00, 16.75) -> (17.60, 17.45)` | 10 | `ventanal` | 90 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-P1** | `VANO_DIAFANO` | Galería Mirador Claustro PA-07B ↔ PA-16 | `(11.00, 11.40) -> (14.20, 11.40)` | Galería abierta al claustro |
| **VD-25** | `VANO_DIAFANO` | Conexión diáfana Vestíbulo ↔ Multiusos PA-25 | `(5.80, 11.40) -> (7.20, 11.40)` | Espacio 100% continuo sin tabique |
| **P-12** | `PUERTA_BATIENTE` | Galería PA-16 -> Habitación Multiusos PA-25 | `(7.20, 12.65) -> (7.20, 11.80)` | Batiente acústica 0,85 m (-X) abre hacia pared Sur |
| **P-13** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niña PA-17 | `(8.70, 12.80) -> (7.85, 12.80)` | Batiente 0,85 m (+Y) pegada a pared este |
| **P-11** | `PUERTA_BATIENTE` | Galería PA-16 -> Baño Hijos PA-19 | `(8.90, 12.80) -> (9.75, 12.80)` | Batiente fonoaislante 0,85 m (+Y) pegada a pared oeste |
| **P-14** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niño PA-18 | `(11.90, 12.80) -> (12.75, 12.80)` | Batiente acústica 0,85 m (+Y) pegada a pared oeste |
| **P-15** | `PUERTA_BATIENTE` | Galería PA-16 -> Vestidor / Master Suite PA-21 | `(14.20, 12.65) -> (14.20, 11.80)` | Acceso noble Master Suite 0,85 m (+X) |
| **VD-16** | `VANO_DIAFANO` | Conexión Fluida Vestidor PA-21 ↔ Dormitorio Suite PA-20 | `(15.20, 12.80) -> (17.00, 12.80)` | Paso diáfano suelo a techo 1,80 m |
| **P-17** | `PUERTA_CORREDERA` | Vestidor PA-21 -> Baño Suite PA-22 | `(15.50, 10.40) -> (16.50, 10.40)` | Corredera vidrio/roble 1,00 m |
| **C-11** | `VENTANA` | Ventana Oeste Multiusos PA-25 (sobre cubierta garaje) | `(5.80, 9.00) -> (5.80, 11.00)` | Ventana tarde 2,00 m con vistas despejadas sobre cubierta ajardinada |
| **C-11N** | `VENTANA` | Ventana Norte Multiusos PA-25 | `(6.80, 8.00) -> (8.80, 8.00)` | Ventana norte panorámica 2,00 m |
| **C-12** | `VENTANA` | Ventana Oeste Dormitorio Niña PA-17 | `(5.80, 14.10) -> (5.80, 15.90)` | Ventana oeste tarde 1,80 m |
| **C-13** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niña PA-17 | `(6.30, 17.60) -> (8.30, 17.60)` | Suelo a techo 2,00 m sobre Porche Sur |
| **C-14** | `VENTANA` | Ventana Sur Baño Hijos PA-19 | `(9.65, 17.60) -> (10.95, 17.60)` | Oscilobatiente mate sur 1,30 m |
| **C-15** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niño PA-18 | `(12.30, 17.60) -> (14.30, 17.60)` | Suelo a techo 2,00 m sobre Porche Sur |
| **C-16** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(15.30, 17.60) -> (17.30, 17.60)` | Suelo a techo 2,00 m sobre Porche Sur |
| **C-17** | `VENTANA` | Ventana Este Vestidor PA-21 | `(17.80, 11.00) -> (17.80, 12.20)` | Ventana vestidor 1,20 m al jardín Este |
| **C-18** | `VENTANA` | Ventana Este Baño Suite PA-22 | `(17.80, 8.60) -> (17.80, 9.80)` | Ventana baño suite 1,20 m al jardín Este |
| **C-19** | `VENTANAL_CORREDERA` | Cristalera Galería Sur Claustro PA-07B | `(11.15, 9.20) -> (14.05, 9.20)` | Cristalera panorámica al arce 2,90 m |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Bounding Box (X1, Y1) a (X2, Y2) | Etiqueta | Acabado / Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-CAMA-20** | `CAMA_MATRIMONIO` | PA-20 | `(15.70, 14.30) -> (17.80, 16.10)` | Cama King 1,80×2,00 | Cama centrada en pared este con cabecero tapizado roble/lino |
| **MOB-MES-20N** | `MESILLA` | PA-20 | `(17.35, 13.70) -> (17.80, 14.20)` | Mesilla N | Mesilla suspendida roble europeo con USB-C |
| **MOB-MES-20S** | `MESILLA` | PA-20 | `(17.35, 16.20) -> (17.80, 16.70)` | Mesilla S | Mesilla suspendida roble europeo con USB-C |
| **MOB-BAN-22** | `BANERA_HIDROMASAJE` | PA-22 | `(17.00, 8.15) -> (17.80, 10.05)` | Bañera Hidromasaje 1,90×0,80m | Bañera acrílica hidromasaje bajo ventana Este C-18 |
| **MOB-DUC-22** | `DUCHA_WALK_IN` | PA-22 | `(14.20, 8.00) -> (15.40, 9.10)` | Ducha 1,20×1,10m | Plato enrasado porcelánico C3 con rociador Rainshower |
| **MOB-MAM-22** | `MAMPARA` | PA-22 | `(15.40, 8.00) -> (15.40, 9.10)` | Mampara Vidrio | Vidrio templado fijo 10 mm extraclaro |
| **MOB-LAV-22** | `LAVABO_DOBLE` | PA-22 | `(15.50, 8.00) -> (16.90, 8.55)` | Lavabo Doble 1,40m | Mueble suspendido roble con doble seno y espejo LED |
| **MOB-INO-22** | `INODORO_SUSPENDIDO` | PA-22 | `(14.20, 9.55) -> (14.95, 10.25)` | WC Suspendido | Geberit Sigma Rimless en hornacina privada suroeste |
| **MOB-LIB-07B** | `LIBRERIA` | PA-07B | `(13.80, 9.40) -> (14.20, 11.20)` | Librería Baja 1,80m | Librería baja de roble H=0,90 m frente a claustro |
| **MOB-BUT-07B** | `BUTACA` | PA-07B | `(11.80, 10.25) -> (12.65, 11.10)` | Lounge Chair | Butaca ergonómica de lectura orientada al arce japonés |
| **MOB-OTO-07B** | `REPOSAPIES` | PA-07B | `(11.85, 9.65) -> (12.60, 10.10)` | Reposapiés | Otomana tapizada en lino a juego |
| **MOB-TAB-07B** | `MESITA` | PA-07B | `(12.85, 10.35) -> (13.30, 10.80)` | Velador Ø45 | Mesa auxiliar redonda roble y piedra natural |
| **MOB-LMP-07B** | `LAMPARA_PIE` | PA-07B | `(12.90, 10.90) -> (13.25, 11.25)` | Lámpara Pie | Lámpara orientable negro texturado RAL 9005 ST |
| **MOB-ARM-17** | `ARMARIO` | PA-17 | `(5.80, 12.80) -> (7.60, 13.40)` | Armario Empotrado 1,80m | Armario empotrado suelo a techo en testero de entrada |
| **MOB-CAMA-17** | `CAMA_INDIVIDUAL` | PA-17 | `(7.70, 13.85) -> (8.80, 15.85)` | Cama 1,10×2,00 | Cama individual apoyada en pared este |
| **MOB-MES-17** | `MESILLA` | PA-17 | `(8.30, 13.30) -> (8.80, 13.75)` | Mesilla | Mesilla suspendida roble con carga USB-C |
| **MOB-ESC-17** | `ESCRITORIO` | PA-17 | `(5.80, 14.20) -> (6.45, 15.80)` | Escritorio 1,60m | Mesa de estudio bajo ventana Oeste C-12 |
| **MOB-LIB-17** | `LIBRERIA` | PA-17 | `(5.80, 16.05) -> (6.20, 17.40)` | Gran Librería 1,35m | Librería modular suelo a techo para libros y estudio |
| **MOB-ARM-18** | `ARMARIO` | PA-18 | `(13.00, 12.80) -> (14.80, 13.40)` | Armario Empotrado 1,80m | Armario empotrado suelo a techo en testero de entrada |
| **MOB-CAMA-18** | `CAMA_INDIVIDUAL` | PA-18 | `(13.70, 13.85) -> (14.80, 15.85)` | Cama 1,10×2,00 | Cama individual apoyada en pared este |
| **MOB-MES-18** | `MESILLA` | PA-18 | `(13.70, 13.30) -> (14.20, 13.75)` | Mesilla | Mesilla suspendida roble |
| **MOB-LEG-18** | `MESA_LEGOS` | PA-18 | `(11.80, 14.00) -> (12.60, 16.00)` | Mesa Legos 2,00m | Gran estación de montaje Lego con gaveteros inferiores |
| **MOB-EST-18** | `LIBRERIA` | PA-18 | `(11.80, 16.20) -> (12.20, 17.40)` | Vitrina Modelos | Vitrina estantería para exposición de maquetas Lego |
| **MOB-LAV-19** | `LAVABO_DOBLE` | PA-19 | `(10.00, 12.80) -> (11.80, 13.35)` | Doble Lavabo 1,80m | Mueble suspendido horizontal en pared norte con dos senos |
| **MOB-BAN-19** | `BANERA` | PA-19 | `(8.80, 13.80) -> (9.55, 15.50)` | Bañera Niños 1,70m | Bañera ergonómica en pared oeste |
| **MOB-DUC-19** | `DUCHA_WALK_IN` | PA-19 | `(8.80, 15.75) -> (9.80, 17.35)` | Ducha Walk-in 1,60m | Plato a cota cero en pared oeste libre de ventana Sur |
| **MOB-MAM-19** | `MAMPARA` | PA-19 | `(9.80, 15.75) -> (9.80, 17.35)` | Mampara Vidrio | Mampara fija vidrio templado 10 mm |
| **MOB-INO-19** | `INODORO_SUSPENDIDO` | PA-19 | `(11.05, 16.90) -> (11.75, 17.60)` | WC Suspendido | Geberit Sigma Rimless adosado a pared sur en hornacina |
| **MOB-ARM-19** | `ARMARIO` | PA-19 | `(11.35, 14.20) -> (11.80, 15.60)` | Armario Toallas | Armario lencero empotrado suelo a techo |
| **MOB-ESC-25** | `ESCRITORIO` | PA-25 | `(5.80, 8.00) -> (7.30, 8.65)` | Despacho Esquina NO | Mesa de trabajo en ángulo noroeste |
| **MOB-TV-25** | `MUEBLE_TV` | PA-25 | `(9.35, 8.20) -> (9.80, 11.20)` | Mueble Cine / Consolas | Credenza multimedia baja en muro ciego este |
| **MOB-PAN-25** | `PANTALLA_CINE` | PA-25 | `(9.25, 8.40) -> (9.32, 11.00)` | Pantalla Cine 100" | Pantalla motorizada en techo / OLED 85" en muro este |
| **MOB-SOF-25** | `SOFA` | PA-25 | `(5.80, 9.00) -> (6.80, 11.10)` | Sofá-Cama Italiano | Sofá apertura italiana en pared oeste mirando al cine este |
| **MOB-SOF2-25** | `SOFA` | PA-25 | `(5.80, 11.50) -> (6.65, 12.50)` | Sillón-Cama Relax | Sillón convertible en cama individual en ángulo suroeste |
| **MOB-LIB-25** | `LIBRERIA` | PA-25 | `(8.80, 8.00) -> (9.30, 8.70)` | Librería Norte | Estantería colecciones y libros en esquina noreste |
