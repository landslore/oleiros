# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Definitiva: Habitaciones Gemelas & Accesos Limpios · Liáns / Montrove (P1-A · 600 m² Ord. 2B)

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth) en la versión **sin sótano**, implementando:
1. **Habitaciones infantiles exactamente gemelas:** `PA-17` (Niña) y `PA-18` (Niño) tienen ambas exactamente **`2,70 × 5,00 m = 13,50 m²`** útiles.
2. **Entradas optimizadas y pegadas a la pared (máxima eficiencia distributiva):**
   * **Habitación Multiusos / Dormitorio 4 (`PA-25`):** Ampliada hacia el Este hasta abrazar el muro de la escalera (`X = 7,75 m`), aprovechando todo el vano norte (`12,84 m²` totales útiles en L). Su puerta `P-12` (`X=5.45, Y=13.70..12.85`) abre **hacia la pared Sur**, dejando el acceso y la subida hacia la zona norte de la estancia completamente libres.
   * **Dormitorio Infantil Niña (`PA-17`):** Puerta `P-13` (`X=6.50..5.65, Y=13.80`) pegada a la pared divisoria Este, abatiendo contra el tabique y no hacia el centro.
   * **Baño Compartido Hijos (`PA-19`):** Puerta `P-11` (`X=6.65..7.50, Y=13.80`) pegada a la pared divisoria Oeste, abatiendo contra el tabique, liberando 1,75 m limpios en el muro frontal para lavabos y sanitarios.
   * **Dormitorio Infantil Niño (`PA-18`):** Puerta `P-14` (`X=9.35..10.20, Y=13.80`) pegada a la pared divisoria Oeste, abatiendo contra el tabique para dejar todo el centro y testero libre a armarios y cama.
   * **Master Suite (`PA-20` / `PA-21`):** Puerta noble `P-15` (`X=11.55, Y=13.65..12.80`) en el muro Oeste del vestidor, accediendo desde la galería `PA-16`. El vestidor `PA-21` y el dormitorio `PA-20` forman un **espacio 100% fluido y continuo** (`19,70 m²` útiles conjuntos) conectado mediante un paso diáfano de suelo a techo de 1,70 m (`VD-16`), con luz natural cruzada Este+Sur y conexión al Baño Privado (`PA-22`, Norte mediante corredera `P-17`).
3. **Distribución simétrica y porche:** `PA-17`, `PA-19`, `PA-18` y `PA-20` vuelan 1:1 sobre el Porche Sur techado (`Y = 18.80 m`).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1-A Multiusos Ampliada & Puertas Eficientes)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(8.95, 8.20) -> (11.55, 10.80)` | 2,60 × 2,60 m | 6,76 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B** | Galería Paso Sur Claustro | `(8.95, 10.80) -> (11.55, 12.60)` | 2,60 × 1,80 m | 4,68 m² | Claustro / Distribuidor | Paso vidriado frente al arce japonés |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(7.75, 9.80) -> (8.95, 12.60)` | 1,20 × 2,80 m | 3,36 m² | Junto a Claustro | Alineación con subida de escalera volada de roble |
| **PA-25** | Habitación Multiusos / Dormitorio 4 | `(3.85, 9.80) -> (7.75, 12.60)` | 3,90 × 2,80 m / L | 10,92 m² | Norte y Oeste | **Ampliada hacia el Este hasta escalera PA-12**; cota útil total con vestíbulo 12,84 m² |
| **PA-25B** | Vestíbulo Acceso Multiusos | `(3.85, 12.60) -> (5.45, 13.80)` | 1,60 × 1,20 m | 1,92 m² | Interior / Galería | subzona sin_sello · Entrada diáfana sur conectada con PA-25 mediante vano abierto |
| **PA-16** | Galería Distribuidora Continua | `(5.45, 12.60) -> (11.85, 13.80)` | 6,40 × 1,20 m | 7,68 m² | Centro / Claustro | **Paso continuo de 1,20 m:** da acceso frontal independiente a las estancias |
| **PA-17** | Dormitorio Infantil Niña (Esquina SO) | `(3.85, 13.80) -> (6.55, 18.80)` | 2,70 × 5,00 m | 13,50 m² | Sur y Oeste | **Idéntico en m² al de su hermano (13,50 m²)**; puerta pegada a pared este abatiendo hacia tabique |
| **PA-19** | Baño Compartido Hijos (Central Sur) | `(6.55, 13.80) -> (9.25, 18.80)` | 2,70 × 5,00 m | 13,50 m² | Sur / Fachada | **Entre los dos dormitorios infantiles**; puerta pegada a pared oeste abatiendo hacia tabique |
| **PA-18** | Dormitorio Infantil Niño (Sur Centro-Este) | `(9.25, 13.80) -> (11.95, 18.80)` | 2,70 × 5,00 m | 13,50 m² | Sur / Porche | **Idéntico en m² al de su hermana (13,50 m²)**; puerta pegada a pared oeste abatiendo hacia tabique |
| **PA-20** | Master Suite Matrimonio (Esquina Sureste) | `(11.95, 13.80) -> (14.65, 18.80)` | 2,70 × 5,00 m | 13,50 m² | Sur / Sureste | Vuela 1:1 sobre Porche Sur; ventanal sur, conectada a vestidor y baño suite |
| **PA-21** | Vestidor Suite Optimizado | `(11.55, 11.80) -> (14.65, 13.80)` | 3,10 × 2,00 m | 6,20 m² | Este / Claustro | Armarios dobles en paralelo (4,8 m lineales) y luz natural |
| **PA-22** | Baño Privado Suite Optimizado | `(11.55, 9.80) -> (14.65, 11.80)` | 3,10 × 2,00 m | 6,20 m² | Norte y Este | **Alineado en Norte a Y=9.80 m con Multiusos**; doble seno, ducha y ventana Este |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Fachada Norte P1 (Simétrica) | `(3.85, 9.80) -> (14.65, 9.80)` | 10.80 m | -1.80 |
| **C-PA-N1** | `perimetral_parcial` | Habitación Multiusos PA-25 (Ala Noroeste) | `(3.85, 9.80) -> (7.75, 9.80)` | 3.90 m | -0.80 |
| **C-PA-N2** | `perimetral_parcial` | Hueco Central Claustro / Escalera | `(7.75, 9.80) -> (11.55, 9.80)` | 3.80 m | -0.80 |
| **C-PA-N3** | `perimetral_parcial` | Baño Suite PA-22 (Ala Noreste) | `(11.55, 9.80) -> (14.65, 9.80)` | 3.10 m | -0.80 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur (Coincidente con Porche) | `(3.85, 18.80) -> (14.65, 18.80)` | 10.80 m | 1.85 |
| **C-PA-S1** | `perimetral_parcial` | Dormitorio Niña PA-17 (Gemela 1) | `(3.85, 18.80) -> (6.55, 18.80)` | 2.70 m | 0.90 |
| **C-PA-S2** | `perimetral_parcial` | Baño Compartido Hijos PA-19 | `(6.55, 18.80) -> (9.25, 18.80)` | 2.70 m | 0.90 |
| **C-PA-S3** | `perimetral_parcial` | Dormitorio Niño PA-18 (Gemela 2) | `(9.25, 18.80) -> (11.95, 18.80)` | 2.70 m | 0.90 |
| **C-PA-S4** | `perimetral_parcial` | Master Suite PA-20 (Esquina SE) | `(11.95, 18.80) -> (14.65, 18.80)` | 2.70 m | 0.90 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(3.85, 9.80) -> (3.85, 18.80)` | 9.00 m | -1.75 |
| **C-PA-O1** | `perimetral_parcial` | Habitación Multiusos PA-25 | `(3.85, 9.80) -> (3.85, 13.80)` | 4.00 m | -0.80 |
| **C-PA-O2** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(3.85, 13.80) -> (3.85, 18.80)` | 5.00 m | -0.80 |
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
| **EL-L21** | `LUZ` | PA-25 | `(5.80, 11.20)` | C1-P1 Downlights 3000K + lectura Multiusos / Dorm. 4 | L-21 |
| **EL-L22** | `LUZ` | PA-22 | `(13.10, 10.80)` | C1-P1 Downlights IP44 + espejo LED Baño Suite | L-22 |
| **EL-L23** | `LUZ` | PA-19 | `(7.90, 16.30)` | C1-P1 Downlights IP44 + espejo doble LED Baño Hijos | L-23 |
| **EL-L24** | `LUZ` | PA-16 | `(8.65, 13.20)` | C1-P1 Foso perimetral galería claustro | L-24 |
| **EL-L25** | `LUZ` | PA-21 | `(13.10, 12.80)` | C1-P1 Carril lineal vestidor | L-25 |
| **EL-L26** | `LUZ` | PA-17 | `(5.20, 16.30)` | C1-P1 Punto central + lectura Dorm. Niña | L-26 |
| **EL-L27** | `LUZ` | PA-18 | `(10.60, 16.30)` | C1-P1 Punto central + lectura Dorm. Niño | L-27 |
| **EL-L28** | `LUZ` | PA-20 | `(13.30, 16.30)` | C1-P1 Foso cabecero + mesillas Suite | L-28 |
| **EL-S21** | `SCHUKO` | PA-25 | `(4.20, 11.20)` | C2-P1 Tomas cabecero + escritorio Dorm. 4 | S-21 |
| **EL-S22** | `SCHUKO` | PA-22 | `(14.25, 10.80)` | C5-P1 Base doble IP44 lavabo Suite | S-22 |
| **EL-S23** | `SCHUKO` | PA-19 | `(7.00, 15.00)` | C5-P1 Base doble IP44 lavabo Baño Hijos | S-23 |
| **EL-S24** | `SCHUKO` | PA-17 | `(4.20, 15.00)` | C2-P1 Tomas cabecero + escritorio Niña | S-24 |
| **EL-S25** | `SCHUKO` | PA-18 | `(9.60, 15.00)` | C2-P1 Tomas cabecero + escritorio Niño | S-25 |
| **EL-S26** | `SCHUKO` | PA-20 | `(14.25, 15.00)` | C2-P1 Tomas mesillas + USB-C Suite | S-26 |
| **EL-R21** | `RJ45` | PA-25 | `(4.20, 12.00)` | Toma doble RJ45 Cat 6A Multiusos / Trabajo | RJ45-21 |
| **EL-R22** | `RJ45` | PA-16 | `(8.65, 12.80)` | Punto de acceso Wi-Fi 7 PoE Galería P1 | AP-P1 |
| **EL-R23** | `RJ45` | PA-17 | `(4.20, 17.50)` | Toma doble RJ45 Cat 6A Dorm. Niña | RJ45-23 |
| **EL-R24** | `RJ45` | PA-18 | `(9.60, 17.50)` | Toma doble RJ45 Cat 6A Dorm. Niño | RJ45-24 |
| **EL-R25** | `RJ45` | PA-20 | `(12.30, 17.50)` | Toma doble RJ45 Cat 6A Master Suite | RJ45-25 |

### 3.2 Líneas Principales Eléctricas P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR21** | `LINEA_POTENCIA` | Montante Patinillo -> Subcuadro P1 | `(12.10, 10.20); (12.10, 12.80); (11.00, 12.80)` | Derivación 3x10 mm² |
| **EL-TR22** | `LINEA_POTENCIA` | Subcuadro P1 -> Troncales Dormitorios | `(11.00, 12.80); (11.00, 13.50); (5.80, 13.50); (5.80, 11.20)` | Troncales P1 |
| **EL-TR23** | `LINEA_DATOS` | Montante Rack -> AP-P1 | `(12.10, 10.20); (11.00, 12.80); (8.65, 12.80)` | Troncal S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Unidad Exterior en Cubierta Noreste, Patinillo y Bocas VMC P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-22 | `(13.20, 8.80)` | 8 kW R290 (Cubierta PB-13 +3,15m) | Unidad Exterior oculta sobre cubierta plana de Lavandería PB-13 |
| **CL-PAT-P1** | `PATINILLO_CLIMA` | PA-22 | `(12.10, 10.20)` | Montante PB ↔ P1 | Patinillo vertical VMC + Eléctrico |
| **VMC-I21** | `VMC_IMPULSION` | PA-25 | `(6.80, 11.20)` | +30 m³/h | Boca impulsión Multiusos / Dorm. 4 |
| **VMC-I22** | `VMC_IMPULSION` | PA-17 | `(5.20, 15.00)` | +35 m³/h | Boca impulsión Dorm. Niña |
| **VMC-I23** | `VMC_IMPULSION` | PA-18 | `(10.60, 15.00)` | +35 m³/h | Boca impulsión Dorm. Niño |
| **VMC-I24** | `VMC_IMPULSION` | PA-20 | `(13.30, 15.00)` | +40 m³/h | Boca impulsión Master Suite |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(7.90, 15.00)` | -45 m³/h | Boca extracción Baño Hijos |
| **VMC-E22** | `VMC_EXTRACCION` | PA-21 | `(13.10, 12.30)` | -25 m³/h | Boca extracción Vestidor Suite |
| **VMC-E23** | `VMC_EXTRACCION` | PA-22 | `(13.10, 10.40)` | -40 m³/h | Boca extracción Baño Suite |

### 4.2 Trazado de Conductos VMC y Línea Aerotermia P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D21** | `LINEA_AEROTERMIA` | Cubierta UE -> Bajante directa PB-13 | `(13.20, 8.80); (13.20, 9.80)` | Línea frigorífica corta directa a Hidrokit PB-13 |
| **CL-D22** | `DUCTO_IMPULSION` | Patinillo -> Troncal Galería -> Dorm. Niña y Multiusos | `(12.10, 10.20); (12.10, 13.20); (6.80, 13.20); (6.80, 11.20)` | ComfoTube Ø90 mm |
| **CL-D23A** | `DUCTO_IMPULSION` | Derivación Dorm. Niño | `(10.60, 13.20); (10.60, 15.00)` | ComfoTube Ø90 mm |
| **CL-D23B** | `DUCTO_IMPULSION` | Derivación Master Suite | `(12.10, 13.20); (13.30, 13.20); (13.30, 15.00)` | ComfoTube Ø90 mm |
| **CL-D24** | `DUCTO_EXTRACCION` | Baño Hijos -> Patinillo | `(7.90, 15.00); (7.90, 13.20); (12.10, 13.20); (12.10, 10.20)` | ComfoTube Ø90 mm |
| **CL-D25** | `DUCTO_EXTRACCION` | Baño Suite y Vestidor -> Patinillo | `(13.10, 12.30); (13.10, 10.40); (12.10, 10.20)` | ComfoTube Ø90 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector P1 y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(11.00, 12.80)` | Colector P1 acero inox 8 circuitos | COL-P1 (8V) |
| **SR-TH21** | `TERMOSTATO` | PA-25 | `(5.80, 12.40)` | Termostato Habitación Multiusos | T-21 |
| **SR-TH22** | `TERMOSTATO` | PA-19 | `(7.00, 14.15)` | Termostato Baño Hijos | T-22 |
| **SR-TH23** | `TERMOSTATO` | PA-17 | `(6.00, 14.15)` | Termostato Dorm. Niña | T-23 |
| **SR-TH24** | `TERMOSTATO` | PA-18 | `(9.70, 14.15)` | Termostato Dorm. Niño | T-24 |
| **SR-TH25** | `TERMOSTATO` | PA-20 | `(12.30, 14.15)` | Termostato Master Suite | T-25 |
| **SR-TH26** | `TERMOSTATO` | PA-22 | `(11.90, 11.40)` | Termostato Baño Suite | T-26 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PA-01** | PA-25 | `(3.95, 9.90) -> (7.65, 12.50)` | 15 | `general` | 58 m |
| **SR-PA-02** | PA-22 | `(11.75, 10.00) -> (14.45, 11.60)` | 10 | `bano` | 48 m |
| **SR-PA-03** | PA-19 | `(6.75, 14.00) -> (9.05, 18.60)` | 10 | `bano` | 74 m |
| **SR-PA-04** | PA-16 | `(5.65, 12.80) -> (11.65, 13.60)` | 15 | `general` | 36 m |
| **SR-PA-05** | PA-21 | `(11.75, 12.00) -> (14.45, 13.60)` | 15 | `general` | 36 m |
| **SR-PA-06** | PA-17 | `(4.05, 14.00) -> (6.35, 17.80)` | 15 | `general` | 64 m |
| **SR-PA-07** | PA-18 | `(9.45, 14.00) -> (11.75, 17.80)` | 15 | `general` | 64 m |
| **SR-PA-08** | PA-20 | `(12.15, 14.00) -> (14.45, 17.80)` | 15 | `general` | 64 m |
| **SR-PA-09V** | PA-SUR | `(4.05, 17.90) -> (14.45, 18.65)` | 10 | `ventanal` | 84 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-P1** | `VANO_DIAFANO` | Galería Paso Sur Claustro PA-07B ↔ PA-16 | `(8.95, 12.60) -> (11.55, 12.60)` | Galería abierta al claustro |
| **VD-25** | `VANO_DIAFANO` | Conexión diáfana Vestíbulo ↔ Multiusos PA-25 | `(3.85, 12.60) -> (5.45, 12.60)` | Espacio 100% continuo sin tabique |
| **P-12** | `PUERTA_BATIENTE` | Galería PA-16 -> Habitación Multiusos PA-25 | `(5.45, 13.70) -> (5.45, 12.85)` | **Batiente acústica 0,85 m (-X) abre hacia pared Sur dejando libre subida norte** |
| **P-13** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niña PA-17 | `(6.50, 13.80) -> (5.65, 13.80)` | **Batiente 0,85 m (+Y) pegada a pared este abriendo hacia el tabique** |
| **P-11** | `PUERTA_BATIENTE` | Galería PA-16 -> Baño Hijos PA-19 | `(6.65, 13.80) -> (7.50, 13.80)` | **Batiente fonoaislante 0,85 m (+Y) pegada a pared oeste abriendo hacia el tabique** |
| **P-14** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niño PA-18 | `(9.35, 13.80) -> (10.20, 13.80)` | **Batiente acústica 0,85 m (+Y) pegada a pared oeste abriendo hacia el tabique** |
| **P-15** | `PUERTA_BATIENTE` | Galería PA-16 -> Vestidor / Master Suite PA-21 | `(11.55, 13.65) -> (11.55, 12.80)` | **Acceso noble Master Suite 0,85 m (+X) desde galería a vestidor/distribuidor privado** |
| **VD-16** | `VANO_DIAFANO` | Conexión Fluida Vestidor PA-21 ↔ Dormitorio Suite PA-20 | `(12.45, 13.80) -> (14.15, 13.80)` | **Paso diáfano suelo a techo 1,70 m (espacio fluido continuo · dintel oculto para corredera opcional)** |
| **P-17** | `PUERTA_CORREDERA` | Vestidor PA-21 -> Baño Suite PA-22 | `(12.60, 11.80) -> (13.60, 11.80)` | Corredera vidrio/roble 1,00 m |
| **C-11** | `VENTANA` | Ventana Oeste Multiusos PA-25 | `(3.85, 10.60) -> (3.85, 12.40)` | Ventana tarde 1,80 m |
| **C-11N** | `VENTANA` | Ventana Norte Multiusos PA-25 | `(4.80, 9.80) -> (6.80, 9.80)` | Ventana norte panorámica 2,00 m |
| **C-12** | `VENTANA` | Ventana Oeste Dormitorio Niña PA-17 | `(3.85, 15.00) -> (3.85, 16.80)` | Ventana oeste tarde 1,80 m |
| **C-13** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niña PA-17 | `(4.30, 18.80) -> (6.10, 18.80)` | Suelo a techo 1,80 m sobre Porche Sur |
| **C-14** | `VENTANA` | Ventana Sur Baño Hijos PA-19 | `(7.25, 18.80) -> (8.55, 18.80)` | Oscilobatiente mate sur 1,30 m |
| **C-15** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niño PA-18 | `(9.70, 18.80) -> (11.50, 18.80)` | Suelo a techo 1,80 m sobre Porche Sur |
| **C-16** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(12.40, 18.80) -> (14.20, 18.80)` | Suelo a techo 1,80 m sobre Porche Sur |
| **C-17** | `VENTANA` | Ventana Este Vestidor PA-21 | `(14.65, 12.25) -> (14.65, 13.35)` | Ventana vestidor 1,10 m |
| **C-18** | `VENTANA` | Ventana Este Baño Suite PA-22 | `(14.65, 10.25) -> (14.65, 11.35)` | Ventana baño suite 1,10 m |
| **C-19** | `VENTANAL_CORREDERA` | Cristalera Galería Sur Claustro PA-07B | `(9.05, 10.80) -> (11.45, 10.80)` | Cristalera panorámica al arce 2,40 m |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Bounding Box (X1, Y1) a (X2, Y2) | Etiqueta | Acabado / Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-CAMA-20** | `CAMA_MATRIMONIO` | PA-20 | `(12.65, 15.40) -> (14.65, 17.20)` | Cama King 1,80×2,00 | Cama centrada en pared este con cabecero tapizado roble/lino |
| **MOB-MES-20N** | `MESILLA` | PA-20 | `(14.20, 14.80) -> (14.65, 15.30)` | Mesilla N | Mesilla suspendida roble europeo con base USB-C |
| **MOB-MES-20S** | `MESILLA` | PA-20 | `(14.20, 17.30) -> (14.65, 17.80)` | Mesilla S | Mesilla suspendida roble europeo con base USB-C |
| **MOB-BAN-22** | `BANERA_HIDROMASAJE` | PA-22 | `(13.90, 9.80) -> (14.65, 11.50)` | Bañera Hidromasaje 1,70×0,75m | Bañera acrílica hidromasaje bajo ventana este C-18 |
| **MOB-DUC-22** | `DUCHA_WALK_IN` | PA-22 | `(11.55, 9.80) -> (12.55, 10.80)` | Ducha 1,00×1,00m | Plato enrasado porcelánico C3 con rociador Rainshower en techo |
| **MOB-MAM-22** | `MAMPARA` | PA-22 | `(12.55, 9.80) -> (12.55, 10.80)` | Mampara Vidrio | Vidrio templado fijo 10 mm extraclaro |
| **MOB-LAV-22** | `LAVABO` | PA-22 | `(12.70, 9.80) -> (13.80, 10.30)` | Lavabo 1,10m | Mueble suspendido roble con seno encimera y espejo LED |
| **MOB-INO-22** | `INODORO_SUSPENDIDO` | PA-22 | `(11.55, 11.10) -> (12.25, 11.80)` | WC Suspendido | Geberit Sigma Rimless en hornacina privada suroeste |
| **MOB-LIB-07B** | `LIBRERIA` | PA-07B | `(11.20, 10.90) -> (11.55, 12.50)` | Librería Baja 1,60m | Librería baja de roble H=0,90m con baldas para libros y arte |
| **MOB-BUT-07B** | `BUTACA` | PA-07B | `(9.50, 11.50) -> (10.35, 12.35)` | Lounge Chair | Butaca ergonómica de lectura orientada al patio claustro |
| **MOB-OTO-07B** | `REPOSAPIES` | PA-07B | `(9.55, 10.95) -> (10.30, 11.40)` | Reposapiés | Otomana/reposapiés tapizado en lino a juego con butaca |
| **MOB-TAB-07B** | `MESITA` | PA-07B | `(10.50, 11.60) -> (10.95, 12.05)` | Velador Ø45 | Mesa auxiliar redonda de roble y piedra natural |
| **MOB-LMP-07B** | `LAMPARA_PIE` | PA-07B | `(10.55, 12.15) -> (10.90, 12.50)` | Lámpara Pie | Lámpara de lectura orientable negro texturado RAL 9005 ST |
| **MOB-ARM-17** | `ARMARIO` | PA-17 | `(3.85, 13.80) -> (5.45, 14.40)` | Armario Empotrado 1,60m | Armario empotrado suelo a techo en testero de entrada sin reducir el ancho útil |
| **MOB-CAMA-17** | `CAMA_INDIVIDUAL` | PA-17 | `(5.50, 14.80) -> (6.55, 16.80)` | Cama 1,05×2,00 | Cama individual apoyada en pared este con cabecero al este/norte |
| **MOB-MES-17** | `MESILLA` | PA-17 | `(6.05, 14.25) -> (6.55, 14.70)` | Mesilla | Mesilla de noche suspendida roble con base de carga USB-C |
| **MOB-ESC-17** | `ESCRITORIO` | PA-17 | `(3.85, 15.20) -> (4.45, 16.80)` | Escritorio 1,60m | Mesa de estudio suspendida con iluminación natural directa de ventana oeste C-12 |
| **MOB-LIB-17** | `LIBRERIA` | PA-17 | `(3.85, 17.10) -> (4.25, 18.60)` | Gran Librería 1,50m | Librería modular suelo a techo para colecciones de libros y estudio |
| **MOB-ARM-18** | `ARMARIO` | PA-18 | `(10.35, 13.80) -> (11.95, 14.40)` | Armario Empotrado 1,60m | Armario empotrado suelo a techo en testero de entrada sin reducir el ancho útil |
| **MOB-CAMA-18** | `CAMA_INDIVIDUAL` | PA-18 | `(10.90, 14.80) -> (11.95, 16.80)` | Cama 1,05×2,00 | Cama individual apoyada en pared este |
| **MOB-MES-18** | `MESILLA` | PA-18 | `(10.90, 14.25) -> (11.40, 14.70)` | Mesilla | Mesilla de noche suspendida roble |
| **MOB-LEG-18** | `MESA_LEGOS` | PA-18 | `(9.25, 15.00) -> (10.05, 17.00)` | Mesa Legos 2,00m | Gran estación de montaje Lego con gaveteros inferiores y tableros base |
| **MOB-EST-18** | `LIBRERIA` | PA-18 | `(9.25, 17.30) -> (9.60, 18.60)` | Vitrina Modelos | Vitrina estantería para exposición de maquetas Lego terminadas |
| **MOB-LAV-19** | `LAVABO_DOBLE` | PA-19 | `(7.65, 13.80) -> (9.25, 14.35)` | Doble Lavabo 1,60m | Mueble suspendido horizontal en pared norte con dos senos independientes |
| **MOB-BAN-19** | `BANERA` | PA-19 | `(6.55, 14.80) -> (7.30, 16.50)` | Bañera Niños 1,70m | Bañera ergonómica en pared oeste |
| **MOB-DUC-19** | `DUCHA_WALK_IN` | PA-19 | `(6.55, 16.80) -> (7.55, 18.40)` | Ducha Walk-in 1,60m | Plato a cota cero en pared oeste sin solaparse con la ventana C-14 |
| **MOB-MAM-19** | `MAMPARA` | PA-19 | `(7.55, 16.80) -> (7.55, 18.40)` | Mampara Vidrio | Mampara fija de vidrio templado 10 mm paralela al pasillo central |
| **MOB-INO-19** | `INODORO_SUSPENDIDO` | PA-19 | `(8.55, 18.10) -> (9.25, 18.80)` | WC Suspendido | Geberit Sigma Rimless adosado directamente a la pared sur en hornacina privada |
| **MOB-ARM-19** | `ARMARIO` | PA-19 | `(8.80, 15.20) -> (9.25, 16.60)` | Armario Toallas | Armario lencero empotrado suelo a techo para toallas y ropa limpia |
| **MOB-ESC-25** | `ESCRITORIO` | PA-25 | `(3.85, 9.80) -> (5.25, 10.45)` | Despacho Esquina NO | Mesa de trabajo en ángulo noroeste según flecha de croquis del usuario |
| **MOB-TV-25** | `MUEBLE_TV` | PA-25 | `(7.30, 10.00) -> (7.75, 12.40)` | Mueble Cine / Consolas | Credenza multimedia baja en muro ciego este para consolas y equipo de sonido |
| **MOB-PAN-25** | `PANTALLA_CINE` | PA-25 | `(7.22, 10.20) -> (7.28, 12.20)` | Pantalla Cine 100" | Pantalla motorizada en techo / TV OLED 85" en muro este |
| **MOB-SOF-25** | `SOFA` | PA-25 | `(3.85, 10.70) -> (4.85, 12.50)` | Sofá-Cama Italiano | Sofá de apertura italiana adosado a pared oeste mirando al cine este |
| **MOB-SOF2-25** | `SOFA` | PA-25 | `(3.85, 12.60) -> (4.65, 13.50)` | Sillón-Cama Relax | Sillón convertible en cama individual en ángulo suroeste según croquis |
| **MOB-LIB-25** | `LIBRERIA` | PA-25 | `(6.80, 9.80) -> (7.25, 10.50)` | Librería Norte | Estantería para colecciones y libros en esquina noreste |



