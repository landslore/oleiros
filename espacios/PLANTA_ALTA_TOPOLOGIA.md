# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Parcela 735 m² Santa Cruz (Carretera a las Pedreiras) · 4 Piezas Sur de 2,80 m · Claustro 2,80×2,80 m

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth) adaptado a la parcela urbana de **`735 m²`** en **Santa Cruz – As Pedreiras (Oleiros)**:
1. **Volumen compacto sobre el cuerpo principal (`X = 5.40 -> 16.60`, `11,20 m` exactos):** El **Garaje Cerrado `PB-01`** (`X = 0.00 -> 5.40`) queda en una sola planta con cubierta plana ajardinada/sedum a `+3,15 m`, reduciendo el impacto volumétrico al Oeste y abriendo vistas desde la Sala Multiusos (`PA-25`).
2. **4 Piezas Sur exactamente de `2,80 × 4,80 m = 13,44 m²` (volando 1:1 sobre el Porche Sur de `3,00 m`):**
   * **Habitaciones infantiles 100 % gemelas:** `PA-17` (Niña, SO) y `PA-18` (Niño, Sur Centro-Este), ambas de **`2,80 × 4,80 m = 13,44 m²`** (+10 cm más anchas que la versión 600 m²), mirando hacia el jardín privado Sur y el valle verde al otro lado de la carretera.
   * **Baño Compartido Hijos (`PA-19`):** `2,80 × 4,80 m = 13,44 m²` central entre ambos dormitorios infantiles, con bañera infantil, ducha walk-in 1,50 m, doble lavabo 1,50 m e inodoro en hornacina Sur con vidrio traslúcido.
   * **Master Suite Matrimonio (`PA-20` + `PA-21` + `PA-22` = `30,00 m²` en esquina Sureste):** Dormitorio `PA-20` (`13,44 m²`) conectado mediante paso diáfano de `1,70 m` (`VD-16`) al Vestidor `PA-21` (`8,28 m²`, `21,72 m²` continuos) y Baño Privado `PA-22` (`8,28 m²` con bañera hidromasaje, ducha y ventana Este al jardín lateral de `6,30 m`).
3. **Alineación Vertical 1:1 Perfecta:** El hueco cenital del Patio Claustro `PA-07` (`(10.20, 5.80) -> (13.00, 8.60)`, `2,80 × 2,80 m`) coincide al milímetro con `PB-07`, flanqueado por el **Mirador Lectura (`PA-07B`, `5,60 m²`)** y la **Sala Multiusos / Cine / Dormitorio 4 (`PA-25` + `PA-25B`, `13,66 m²`)**.
4. **Superficie Construida Cerrada P1:** **`101,92 m²`** (Total B+1 cerrado con PB + Garaje: **`245,28 m²`** ≤ `257,25 m²` legal en `735 m²` ✅).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1 · Parcela 735 m² Santa Cruz)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(10.20, 5.80) -> (13.00, 8.60)` | 2,80 × 2,80 m | 7,84 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B** | Galería Mirador Lectura Claustro | `(10.20, 8.60) -> (13.00, 10.60)` | 2,80 × 2,00 m | 5,60 m² | Claustro / Distribuidor | Rincón lectura panorámico frente al arce japonés |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(9.10, 7.40) -> (10.20, 10.60)` | 1,10 × 3,20 m | 3,52 m² | Junto a Claustro | Desembarco limpio en cota +3,15 m directo a Galería PA-16 |
| **PA-25** | Habitación Multiusos / Cine / Dorm. 4 | `(5.40, 7.40) -> (9.10, 10.60)` | 3,70 × 3,20 m / L | 11,84 m² | Norte y Oeste | **13,66 m² totales con vestíbulo**; sofá-cama, escritorio NO y cine 100" |
| **PA-25B** | Vestíbulo Acceso Multiusos | `(5.40, 10.60) -> (6.70, 12.00)` | 1,30 × 1,40 m | 1,82 m² | Interior / Galería | subzona sin_sello · Acceso diáfano sur conectado con PA-25 |
| **PA-16** | Galería Distribuidora Continua | `(6.70, 10.60) -> (13.00, 12.00)` | 6,30 × 1,40 m | 8,82 m² | Centro / Claustro | Paso continuo amplio de 1,40 m con entradas frontales independientes |
| **PA-17** | Dormitorio Infantil Niña (Esquina SO) | `(5.40, 12.00) -> (8.20, 16.80)` | 2,80 × 4,80 m | 13,44 m² | Sur y Oeste | **Gemela 1:1 (13,44 m²)**; puerta pegada a tabique este |
| **PA-19** | Baño Compartido Hijos (Central Sur) | `(8.20, 12.00) -> (11.00, 16.80)` | 2,80 × 4,80 m | 13,44 m² | Sur / Fachada | Entre ambos dormitorios infantiles; doble lavabo, bañera, ducha 1,50 m y WC Sur |
| **PA-18** | Dormitorio Infantil Niño (Sur C-E) | `(11.00, 12.00) -> (13.80, 16.80)` | 2,80 × 4,80 m | 13,44 m² | Sur / Porche | **Gemela 1:1 (13,44 m²)**; mesa Lego + vitrina, puerta pegada a tabique oeste |
| **PA-20** | Master Suite Matrimonio (Esquina SE) | `(13.80, 12.00) -> (16.60, 16.80)` | 2,80 × 4,80 m | 13,44 m² | Sur / Sureste | Esquina privada hacia jardín Este/Sur; vano diáfano 1,70 m al Vestidor |
| **PA-21** | Vestidor Suite Optimizado | `(13.00, 9.70) -> (16.60, 12.00)` | 3,60 × 2,30 m | 8,28 m² | Este / Claustro | Acceso noble P-15 desde galería; 21,72 m² fluidos con dormitorio PA-20 |
| **PA-22** | Baño Privado Suite Optimizado | `(13.00, 7.40) -> (16.60, 9.70)` | 3,60 × 2,30 m | 8,28 m² | Norte y Este | Simétrico en Norte (Y=7.40) con PA-25; bañera hidromasaje, ducha y ventana Este |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Fachada Norte P1 (Simétrica) | `(5.40, 7.40) -> (16.60, 7.40)` | 11.20 m | -3.10 |
| **C-PA-N1** | `perimetral_parcial` | Habitación Multiusos PA-25 (Ala NO) | `(5.40, 7.40) -> (9.10, 7.40)` | 3.70 m | -2.40 |
| **C-PA-N2** | `perimetral_parcial` | Hueco Escalera + Claustro (Centro) | `(9.10, 7.40) -> (13.00, 7.40)` | 3.90 m | -2.40 |
| **C-PA-N3** | `perimetral_parcial` | Baño Suite PA-22 (Ala NE) | `(13.00, 7.40) -> (16.60, 7.40)` | 3.60 m | -2.40 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur (Voladizo 1:1 Porche) | `(5.40, 16.80) -> (16.60, 16.80)` | 11.20 m | 1.95 |
| **C-PA-S1** | `perimetral_parcial` | Dormitorio Niña PA-17 (Gemela 1) | `(5.40, 16.80) -> (8.20, 16.80)` | 2.80 m | 0.90 |
| **C-PA-S2** | `perimetral_parcial` | Baño Compartido Hijos PA-19 | `(8.20, 16.80) -> (11.00, 16.80)` | 2.80 m | 0.90 |
| **C-PA-S3** | `perimetral_parcial` | Dormitorio Niño PA-18 (Gemela 2) | `(11.00, 16.80) -> (13.80, 16.80)` | 2.80 m | 0.90 |
| **C-PA-S4** | `perimetral_parcial` | Master Suite PA-20 (Esquina SE) | `(13.80, 16.80) -> (16.60, 16.80)` | 2.80 m | 0.90 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(5.40, 7.40) -> (5.40, 16.80)` | 9.40 m | -1.85 |
| **C-PA-O1** | `perimetral_parcial` | Habitación Multiusos PA-25 | `(5.40, 7.40) -> (5.40, 12.00)` | 4.60 m | -0.85 |
| **C-PA-O2** | `perimetral_parcial` | Dormitorio Niña PA-17 | `(5.40, 12.00) -> (5.40, 16.80)` | 4.80 m | -0.85 |
| **C-PA-E0** | `perimetral_total` | Fondo Total Fachada Este P1 | `(16.60, 7.40) -> (16.60, 16.80)` | 9.40 m | 1.85 |
| **C-PA-E1** | `perimetral_parcial` | Baño Suite PA-22 | `(16.60, 7.40) -> (16.60, 9.70)` | 2.30 m | 0.85 |
| **C-PA-E2** | `perimetral_parcial` | Vestidor Suite PA-21 | `(16.60, 9.70) -> (16.60, 12.00)` | 2.30 m | 0.85 |
| **C-PA-E3** | `perimetral_parcial` | Master Suite PA-20 | `(16.60, 12.00) -> (16.60, 16.80)` | 4.80 m | 0.85 |
| **C-PA-I1** | `interior_x` | Ancho Interior Claustro PA-07 | `(10.20, 6.20) -> (13.00, 6.20)` | 2.80 m | 0.00 |
| **C-PA-I2** | `interior_y` | Fondo Interior Claustro PA-07 | `(10.60, 5.80) -> (10.60, 8.60)` | 2.80 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro, Puntos de Luz y Red P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB** | `SUBCUADRO` | PA-16 | `(9.40, 10.90)` | Subcuadro Planta Alta + Domótica DALI/Persianas | SUB-P1 |
| **EL-L21** | `LUZ` | PA-25 | `(7.25, 9.00)` | C1-P1 Downlights DALI + pantalla cine 100" | L-21 |
| **EL-L22** | `LUZ` | PA-07B | `(11.60, 9.60)` | C1-P1 Luminaria lectura mirador Claustro | L-22 |
| **EL-L23** | `LUZ` | PA-17 | `(6.80, 14.40)` | C1-P1 Punto central + lectura Dorm. Niña | L-23 |
| **EL-L24** | `LUZ` | PA-19 | `(9.60, 14.40)` | C1-P1 Downlights IP44 + espejo LED Baño Niños | L-24 |
| **EL-L25** | `LUZ` | PA-18 | `(12.40, 14.40)` | C1-P1 Punto central + lectura Dorm. Niño | L-25 |
| **EL-L26** | `LUZ` | PA-20 | `(15.20, 14.40)` | C1-P1 Foso cabecero + mesillas Master Suite | L-26 |
| **EL-L27** | `LUZ` | PA-21 | `(14.80, 10.85)` | C1-P1 Lineal LED vertical Vestidor Suite | L-27 |
| **EL-L28** | `LUZ` | PA-22 | `(14.80, 8.55)` | C1-P1 Downlights IP44 + espejo Baño Suite | L-28 |
| **EL-R21** | `RJ45` | PA-16 | `(10.00, 11.30)` | Punto acceso Wi-Fi 7 PoE techo P1 | AP-P1 |
| **EL-R22** | `RJ45` | PA-25 | `(5.70, 9.00)` | Toma doble RJ45 Cat 6A Cine / Gaming | RJ45-25 |

---

## 4. Aerotermia y Ventilación VMC (`layer-aerotermia`)

### 4.1 Equipos y Bocas P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-25 | `(7.20, 6.20)` | 10 kW R290 (Cubierta baja Norte PB) | Unidad exterior silenciosa sobre cubierta baja PB-13 |
| **VMC-I21** | `VMC_IMPULSION` | PA-25 | `(7.25, 8.20)` | +35 m³/h | Impulsión Multiusos / Cine |
| **VMC-I22** | `VMC_IMPULSION` | PA-17 | `(6.80, 13.60)` | +30 m³/h | Impulsión Dormitorio Niña |
| **VMC-I23** | `VMC_IMPULSION` | PA-18 | `(12.40, 13.60)` | +30 m³/h | Impulsión Dormitorio Niño |
| **VMC-I24** | `VMC_IMPULSION` | PA-20 | `(15.20, 13.60)` | +40 m³/h | Impulsión Master Suite |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(9.60, 13.40)` | -50 m³/h | Extracción Baño Compartido Hijos |
| **VMC-E22** | `VMC_EXTRACCION` | PA-22 | `(14.80, 8.00)` | -50 m³/h | Extracción Baño Privado Suite |

---

## 5. Suelo Radiante (`layer-suelo-radiante`)

### 5.1 Colector y Circuitos P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(8.80, 10.90)` | Colector P1 7 circuitos | COL-P1 |

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-P1-01** | PA-25 | `(5.60, 7.60) -> (8.90, 10.40)` | 15 | `general` | 64 m |
| **SR-P1-02** | PA-17 | `(5.60, 12.20) -> (8.00, 16.60)` | 15 | `general` | 72 m |
| **SR-P1-03** | PA-19 | `(8.40, 12.20) -> (10.80, 16.60)` | 10 | `bano` | 98 m |
| **SR-P1-04** | PA-18 | `(11.20, 12.20) -> (13.60, 16.60)` | 15 | `general` | 72 m |
| **SR-P1-05** | PA-20 | `(14.00, 12.20) -> (16.40, 16.60)` | 15 | `general` | 72 m |
| **SR-P1-06** | PA-21 | `(13.20, 9.90) -> (16.40, 11.80)` | 15 | `general` | 44 m |
| **SR-P1-07** | PA-22 | `(13.20, 7.60) -> (16.40, 9.50)` | 10 | `bano` | 58 m |

---

## 6. Carpinterías, Puertas y Ventanas (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-11** | `VANO_DIAFANO` | PA-25 ↔ PA-25B Vestíbulo | `(5.40, 10.60) -> (6.70, 10.60)` | Paso abierto Multiusos |
| **VD-12** | `VANO_DIAFANO` | Galería PA-16 ↔ Mirador PA-07B | `(10.20, 10.60) -> (13.00, 10.60)` | Rincón de lectura integrado |
| **VD-16** | `VANO_DIAFANO` | Master Suite PA-20 ↔ Vestidor PA-21 | `(14.30, 12.00) -> (16.00, 12.00)` | Paso diáfano suelo a techo 1,70 m |
| **P-12** | `PUERTA_BATIENTE` | Galería PA-16 -> Vestíbulo Multiusos PA-25B | `(6.70, 11.85) -> (6.70, 11.00)` | Batiente 0,85 m (-X) contra muro Sur |
| **P-13** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niña PA-17 | `(8.05, 12.00) -> (7.20, 12.00)` | Batiente 0,85 m (+Y) pegada a tabique Este |
| **P-11** | `PUERTA_BATIENTE` | Galería PA-16 -> Baño Hijos PA-19 | `(8.35, 12.00) -> (9.20, 12.00)` | Batiente 0,85 m (+Y) pegada a tabique Oeste |
| **P-14** | `PUERTA_BATIENTE` | Galería PA-16 -> Dormitorio Niño PA-18 | `(11.15, 12.00) -> (12.00, 12.00)` | Batiente 0,85 m (+Y) pegada a tabique Oeste |
| **P-15** | `PUERTA_BATIENTE` | Galería PA-16 -> Vestidor Suite PA-21 | `(13.00, 11.75) -> (13.00, 10.90)` | Acceso noble Master Suite 0,85 m (+X) |
| **P-17** | `PUERTA_CORREDERA` | Vestidor PA-21 -> Baño Suite PA-22 | `(14.40, 9.70) -> (15.25, 9.70)` | Corredera embutida 0,85 m |
| **C-11** | `VENTANA` | Ventana Norte Multiusos PA-25 | `(6.20, 7.40) -> (8.30, 7.40)` | Ventana Cortizo RPT 2,10 m |
| **C-12** | `VENTANA` | Ventana Oeste Multiusos PA-25 | `(5.40, 8.20) -> (5.40, 9.80)` | Vistas sobre cubierta vegetal garaje |
| **C-13** | `VENTANAL_FIJO` | Cristalera Claustro Mirador PA-07B | `(10.40, 8.60) -> (12.80, 8.60)` | Panorámica arce japonés |
| **C-14** | `VENTANA` | Ventana Este Baño Suite PA-22 | `(16.60, 7.90) -> (16.60, 9.20)` | Oscilobatiente 1,30 m al jardín Este |
| **C-15** | `VENTANA` | Ventana Este Vestidor PA-21 | `(16.60, 10.20) -> (16.60, 11.50)` | Luz natural cruzada 1,30 m |
| **C-16** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niña PA-17 | `(5.90, 16.80) -> (7.70, 16.80)` | Suelo a techo 1,80 m + lamas solares |
| **C-17** | `VENTANA` | Ventanal Traslúcido Sur Baño Hijos PA-19 | `(8.70, 16.80) -> (10.50, 16.80)` | Vidrio mate privacidad simétrico 1,80 m |
| **C-18** | `VENTANAL_CORREDERA` | Ventanal Sur Dormitorio Niño PA-18 | `(11.50, 16.80) -> (13.30, 16.80)` | Suelo a techo 1,80 m + lamas solares |
| **C-19** | `VENTANAL_CORREDERA` | Ventanal Sur Master Suite PA-20 | `(14.30, 16.80) -> (16.10, 16.80)` | Suelo a techo 1,80 m al jardín y valle Sur |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Bounding Box (X1, Y1) a (X2, Y2) | Etiqueta | Acabado / Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-SOF-25** | `SOFA` | PA-25 | `(7.20, 7.60) -> (8.95, 9.80)` | Sofá-Cama Cine | Frente a pantalla 100" pared Oeste |
| **MOB-TV-25** | `MUEBLE_TV` | PA-25 | `(5.40, 8.00) -> (5.80, 10.10)` | Cine 100" | Pantalla proyección / OLED |
| **MOB-BUT-07B** | `SOFA` | PA-07B | `(10.70, 9.05) -> (12.40, 10.15)` | Rincón Lectura | Butaca + reposapiés mirando al arce |
| **MOB-CAMA-17** | `CAMA_INDIVIDUAL` | PA-17 | `(5.50, 13.70) -> (7.50, 14.80)` | Cama 1,05×2,00 | Cabecero pared Oeste |
| **MOB-ESC-17** | `ESCRITORIO` | PA-17 | `(5.55, 15.65) -> (7.45, 16.35)` | Escritorio 1,90m | Bajo ventanal Sur |
| **MOB-ARM-17** | `ARMARIO` | PA-17 | `(5.45, 12.05) -> (7.10, 12.65)` | Armario 1,65m | Empotrado en testero Norte |
| **MOB-LAV-19** | `LAVABO_DOBLE` | PA-19 | `(9.30, 12.05) -> (10.90, 12.60)` | Doble Lavabo 1,60m | En testero Norte liberado |
| **MOB-BAN-19** | `BANERA` | PA-19 | `(8.25, 13.10) -> (9.05, 14.80)` | Bañera Infantil | Pared Oeste |
| **MOB-DUC-19** | `DUCHA_WALK_IN` | PA-19 | `(10.05, 13.10) -> (10.95, 14.70)` | Ducha 1,60m | Walk-in cota cero |
| **MOB-INO-19** | `INODORO_SUSPENDIDO` | PA-19 | `(8.40, 15.90) -> (9.20, 16.65)` | WC | En pared Sur discreto |
| **MOB-CAMA-18** | `CAMA_INDIVIDUAL` | PA-18 | `(11.70, 13.70) -> (13.70, 14.80)` | Cama 1,05×2,00 | Cabecero pared Este |
| **MOB-ESC-18** | `ESCRITORIO` | PA-18 | `(11.75, 15.65) -> (13.65, 16.35)` | Mesa Lego/Estudio | Bajo ventanal Sur |
| **MOB-ARM-18** | `ARMARIO` | PA-18 | `(12.10, 12.05) -> (13.75, 12.65)` | Armario 1,65m | Empotrado en testero Norte |
| **MOB-CAMA-20** | `CAMA_MATRIMONIO` | PA-20 | `(14.20, 13.50) -> (16.50, 15.30)` | Cama King 1,80×2,00 | Cabecero Este mirando al jardín Sur |
| **MOB-ARM-21A** | `ARMARIO` | PA-21 | `(13.10, 9.75) -> (14.20, 11.95)` | Vestidor Oeste | Doble frente de armarios roble |
| **MOB-ARM-21B** | `ARMARIO` | PA-21 | `(15.95, 9.75) -> (16.55, 11.95)` | Vestidor Este | Armarios suelo a techo bajo ventana |
| **MOB-BAN-22** | `BANERA` | PA-22 | `(14.70, 7.45) -> (16.50, 8.40)` | Hidromasaje | Bajo ventana Este al jardín |
| **MOB-DUC-22** | `DUCHA_WALK_IN` | PA-22 | `(13.05, 7.45) -> (14.40, 8.45)` | Ducha 1,35m | Walk-in cota cero |
| **MOB-LAV-22** | `LAVABO_DOBLE` | PA-22 | `(13.05, 9.10) -> (14.35, 9.65)` | Doble Lavabo | Mueble suspendido roble |
| **MOB-INO-22** | `INODORO_SUSPENDIDO` | PA-22 | `(15.70, 8.90) -> (16.50, 9.60)` | WC | Geberit suspendido |
