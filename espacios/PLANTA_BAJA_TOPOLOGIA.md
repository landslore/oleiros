# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Definitiva Sin Sótano · Liáns / Montrove (Parcela 600 m² · Ord. 2B Oleiros)

Este documento actúa como el **Master Plan Semántico de Planta Baja** (Single Source of Truth) para la vivienda unifamiliar compacta **sin sótano** en parcela de **600 m² (Ordenanza 2B PXOM Oleiros)**, optimizada para equilibrar ubicación prime (Liáns / Montrove), presupuesto contenido y funcionalidad real:
* **Cota de Nivel Interior:** `0,00 m` (Nivel acceso parcela y Porche Sur a cota cero).
* **Ocupación Cerrada PB:** `114,20 m²` (casa `10,80 × 11,20 m` menos claustro abierto `2,60 × 2,60 m`) + `5,70 m²` (Almacén Jardinería/Herramientas `PB-13T`) = **`119,90 m²`** (**≤ 120,00 m² · 20 % exacto legal en 600 m²**).
* **Total Construido Cerrado PB + Trastero + P1:** `114,20 + 5,70 + 85,48 = 205,38 m²` (**≤ 210,00 m² · 100 % legal en Ord. 2B**).
* **Sin Sótano:** Cero excavación y cero riesgo de granito/humedad. **Lavandería + Sala Técnica (`PB-13`)** integrada en esquina Noreste de PB con puerta directa al exterior; **Almacén de Jardinería, Herramientas y Bicis (`PB-13T`)** adosado a la **Pérgola de 2 Coches (`PB-01`)** sin entrar tierra ni trastos en casa.

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB-A Sin Sótano · 600 m²)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-01** | Pérgola Ligera 2 Coches + Wallbox VE | `(1.00, 1.00) -> (6.40, 5.00)` | 5,40 × 4,00 m | 21,60 m² | Norte / Acceso | Pérgola abierta aluminio/iroko (no computa ocupación cerrada) + cargador VE |
| **PB-02** | Porche Peatonal Norte | `(6.65, 3.80) -> (9.85, 5.00)` | 3,20 × 1,20 m | 3,84 m² | Norte / Calle | Acceso noble peatonal sin coches, granito y puerta pivotante Iroko |
| **PB-13T** | Almacén Jardinería / Herramientas / Bicis | `(1.95, 5.00) -> (3.85, 8.00)` | 1,90 × 3,00 m | 5,70 m² | Oeste / Pérgola | Cuarto cerrado exterior adosado a pérgola coches; cero tierra dentro de casa |
| **PB-05** | Despacho / Habitación Invitados | `(3.85, 5.00) -> (6.65, 8.20)` | 2,80 × 3,20 m | 8,96 m² | Norte | Luz norte sin reflejos, sofá-cama y muro enrasado 1:1 con Baño PB-06 |
| **PB-04** | Hall / Recibidor Principal | `(6.65, 5.00) -> (11.55, 8.20)` | 4,90 × 3,20 m | 15,68 m² | Norte / Claustro | Vista axial directa al arce japonés del claustro y paso recto de 1,20 m |
| **PB-13** | Lavandería + Sala Técnica Passivhaus | `(11.55, 5.00) -> (14.65, 7.00)` | 3,10 × 2,00 m | 6,20 m² | Noreste / Servicio | Lavadora, secadora, pila, Hidrokit, VMC Zehnder, CGMP y puerta exterior Este |
| **PB-08B** | Despensa / Office Cocina | `(11.55, 7.00) -> (14.65, 8.30)` | 3,10 × 1,30 m | 4,03 m² | Este / Servicio | Estanterías continuas, congelador y paso directo desde Lavandería a Cocina |
| **PB-06** | Baño Completo PB (Bisagra) | `(3.85, 8.20) -> (6.65, 11.80)` | 2,80 × 3,60 m | 10,08 m² | Oeste / Baño | **A 4 pasos del Salón y Porche Sur** y pegado al Despacho |
| **PB-09** | Galería Pasillo Seguro Oeste | `(6.65, 8.20) -> (7.85, 11.80)` | 1,20 × 3,60 m | 4,32 m² | Paso Seguro | Pasillo limpio y recto de 1,20 m sin cruzar la escalera |
| **PB-12** | Escalera Volada Roble (PB↔P1) | `(7.85, 8.20) -> (8.95, 11.80)` | 1,10 × 3,60 m | 3,96 m² | Junto a Claustro | Escultura volada pegada al cristal del arce japonés; sube hacia Sur |
| **PB-07** | Patio Claustro Abierto | `(8.95, 8.20) -> (11.55, 10.80)` | 2,60 × 2,60 m | 6,76 m² | Núcleo Bioclimático | **100% abierto al cielo.** Arce japonés, tarima Iroko y canaleta AISI 316 |
| **PB-07B** | Galería Paso Sur Claustro | `(8.95, 10.80) -> (11.55, 11.80)` | 2,60 × 1,00 m | 2,60 m² | Claustro / Comedor | Paso acristalado conectando escalera, comedor y cocina |
| **PB-08** | Cocina con Isla Santos Fine | `(11.55, 8.30) -> (14.65, 11.80)` | 3,10 × 3,50 m | 10,85 m² | Este / Patio | Isla con Bora Pure, salida a claustro y eje 100% abierto hacia Barra Bar |
| **PB-10** | Salón Principal / Media Living | `(3.85, 11.80) -> (8.65, 16.20)` | 4,80 × 4,40 m | 21,12 m² | Suroeste / Porche | Gran pantalla 85"-98" en pared Oeste (luz Sur lateral a 90º sin reflejos), sofá modular y salida directa a Porche Sur |
| **PB-11** | Comedor Principal | `(8.65, 11.80) -> (11.85, 16.20)` | 3,20 × 4,40 m | 14,08 m² | Sur / Claustro | Proporción equilibrada mirando simultáneamente al claustro y porche sur |
| **PB-16** | Barra de Bar / Vinoteca In-Out | `(11.85, 11.80) -> (14.65, 16.20)` | 2,80 × 4,40 m | 12,32 m² | Sureste / Porche | Barra con taburetes, vinoteca y ventana pasaplatos al Porche/Churrasqueira |
| **PB-14** | Porche Sur Techado + Churrasqueira | `(3.85, 16.20) -> (14.65, 18.80)` | 10,80 × 2,60 m | 28,08 m² | Sur / Pradera | Tarima Iroko cota cero y Churrasqueira de granito al Este junto a Barra Bar |
| **PB-15** | Pradera Césped Natural Sur | `(1.00, 18.80) -> (17.50, 29.00)` | 16,50 × 10,20 m | 168,30 m² | Sur | Jardín llano soleado en parcela 600 m² y preinstalación piscina Fase 2 |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Vivienda Norte | `(3.85, 5.00) -> (14.65, 5.00)` | 10.80 m | -2.10 |
| **C-PB-N1** | `perimetral_parcial` | Despacho PB-05 | `(3.85, 5.00) -> (6.65, 5.00)` | 2.80 m | -1.00 |
| **C-PB-N2** | `perimetral_parcial` | Hall PB-04 | `(6.65, 5.00) -> (11.55, 5.00)` | 4.90 m | -1.00 |
| **C-PB-N3** | `perimetral_parcial` | Lavandería + Técnica PB-13 | `(11.55, 5.00) -> (14.65, 5.00)` | 3.10 m | -1.00 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Sur Salón-Comedor-Bar | `(3.85, 18.80) -> (14.65, 18.80)` | 10.80 m | 1.95 |
| **C-PB-S1** | `perimetral_parcial` | Salón PB-10 | `(3.85, 18.80) -> (8.65, 18.80)` | 4.80 m | 1.00 |
| **C-PB-S2** | `perimetral_parcial` | Comedor PB-11 | `(8.65, 18.80) -> (11.85, 18.80)` | 3.20 m | 1.00 |
| **C-PB-S3** | `perimetral_parcial` | Barra Bar PB-16 | `(11.85, 18.80) -> (14.65, 18.80)` | 2.80 m | 1.00 |
| **C-PB-O0** | `perimetral_total` | Fondo Total Vivienda + Porche Oeste | `(3.85, 5.00) -> (3.85, 18.80)` | 13.80 m | -2.40 |
| **C-PB-O1** | `perimetral_parcial` | Despacho PB-05 | `(3.85, 5.00) -> (3.85, 8.20)` | 3.20 m | -0.80 |
| **C-PB-O2** | `perimetral_parcial` | Baño PB-06 | `(3.85, 8.20) -> (3.85, 11.80)` | 3.60 m | -0.80 |
| **C-PB-O3** | `perimetral_parcial` | Salón PB-10 | `(3.85, 11.80) -> (3.85, 16.20)` | 4.40 m | -0.80 |
| **C-PB-O4** | `perimetral_parcial` | Porche Sur PB-14 | `(3.85, 16.20) -> (3.85, 18.80)` | 2.60 m | -0.80 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(14.65, 5.00) -> (14.65, 18.80)` | 13.80 m | 1.85 |
| **C-PB-E1** | `perimetral_parcial` | Lavandería + Técnica PB-13 | `(14.65, 5.00) -> (14.65, 7.00)` | 2.00 m | 0.85 |
| **C-PB-E2** | `perimetral_parcial` | Despensa PB-08B | `(14.65, 7.00) -> (14.65, 8.30)` | 1.30 m | 0.85 |
| **C-PB-E3** | `perimetral_parcial` | Cocina Santos PB-08 | `(14.65, 8.30) -> (14.65, 11.80)` | 3.50 m | 0.85 |
| **C-PB-E4** | `perimetral_parcial` | Barra Bar PB-16 | `(14.65, 11.80) -> (14.65, 16.20)` | 4.40 m | 0.85 |
| **C-PB-E5** | `perimetral_parcial` | Porche Sur PB-14 | `(14.65, 16.20) -> (14.65, 18.80)` | 2.60 m | 0.85 |
| **C-PB-I1** | `interior_x` | Ancho Interior Claustro PB-07 | `(8.95, 8.60) -> (11.55, 8.60)` | 2.60 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Claustro PB-07 | `(9.35, 8.20) -> (9.35, 10.80)` | 2.60 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Cuadro General CGMP, Wallbox VE, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | PB-13 | `(12.10, 5.35)` | Cuadro General Mando y Protección (ITC-BT-25 + FV + VE) | CGMP |
| **EL-WB** | `WALLBOX` | PB-01 | `(3.60, 4.65)` | C13 Cargador VE 7,4 kW monofásico en Pérgola 2 Coches | WALLBOX 7.4kW |
| **EL-L01** | `LUZ` | PB-02 | `(8.25, 4.40)` | C1 Baliza + aplique Porche Peatonal Norte | L-01 |
| **EL-L02** | `LUZ` | PB-05 | `(5.25, 6.60)` | C1 Downlights 3000K Despacho | L-02 |
| **EL-L03** | `LUZ` | PB-04 | `(9.10, 6.60)` | C1 Foso lineal LED Hall | L-03 |
| **EL-L04** | `LUZ` | PB-13 | `(13.10, 6.00)` | C1 Pantalla LED estanca Lavandería + Sala Técnica | L-04 |
| **EL-L05** | `LUZ` | PB-06 | `(5.25, 10.00)` | C1 Downlights IP44 + espejo LED Baño PB | L-05 |
| **EL-L06** | `LUZ` | PB-08 | `(13.10, 10.05)` | C1 Carril lineal isla Cocina Santos | L-06 |
| **EL-L07** | `LUZ` | PB-10 | `(6.25, 14.00)` | C1 Foso cortinero + ambiente Salón | L-07 |
| **EL-L08** | `LUZ` | PB-11 | `(10.25, 14.00)` | C1 Colgante lineal mesa Comedor | L-08 |
| **EL-L09** | `LUZ` | PB-16 | `(13.25, 14.00)` | C1 Colgantes sobre Barra de Bar | L-09 |
| **EL-L10** | `LUZ` | PB-14 | `(9.25, 17.50)` | C1 Downlights IP65 Porche Sur + Churrasqueira | L-10 |
| **EL-L11** | `LUZ` | PB-13T | `(2.90, 6.50)` | C1 Luminaria estanca IP65 Almacén Jardinería | L-11 |
| **EL-S01** | `SCHUKO` | PB-05 | `(4.20, 6.80)` | C2 Bases escritorio Despacho | S-01 |
| **EL-S02** | `SCHUKO` | PB-06 | `(4.20, 10.20)` | C5 Base doble IP44 lavabo Baño PB | S-02 |
| **EL-S03** | `SCHUKO` | PB-08 | `(14.25, 9.80)` | C3/C4 Inducción Bora + horno + encimera | S-03 |
| **EL-S04** | `SCHUKO` | PB-13 | `(14.25, 6.40)` | C4 Lavadora + Secadora circuitos dedicados 16A | S-04 |
| **EL-S05** | `SCHUKO` | PB-10 | `(4.20, 13.80)` | C2 Bloque TV 77" + audio Salón | S-05 |
| **EL-S06** | `SCHUKO` | PB-16 | `(14.25, 14.00)` | C2 Vinoteca + cafetera Barra Bar | S-06 |
| **EL-S07** | `SCHUKO` | PB-13T | `(3.45, 7.20)` | C2 Toma estanca IP55 herramientas / cargador bicis | S-07 |
| **EL-R01** | `RJ45` | PB-05 | `(4.20, 7.60)` | Toma doble RJ45 Cat 6A Despacho | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(4.20, 14.80)` | Toma doble RJ45 Cat 6A TV Salón | RJ45-02 |
| **EL-R03** | `RJ45` | PB-04 | `(8.20, 7.50)` | Punto de acceso Wi-Fi 7 PoE techo PB | AP-PB |

### 3.2 Líneas Principales Eléctricas PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR01** | `LINEA_POTENCIA` | CGMP PB-13 -> Wallbox Pérgola PB-01 | `(12.10, 5.35); (3.60, 5.35); (3.60, 4.65)` | Línea VE 3x6 mm² |
| **EL-TR02** | `LINEA_POTENCIA` | CGMP PB-13 -> Patinillo Subcuadro P1 | `(12.10, 5.35); (12.10, 10.20)` | Derivación P1 3x10 mm² |
| **EL-TR03** | `LINEA_POTENCIA` | CGMP PB-13 -> Cocina y Barra Bar | `(12.10, 5.35); (14.25, 5.35); (14.25, 14.00)` | Troncales C3/C4 |
| **EL-TR04** | `LINEA_DATOS` | Rack PB-13 -> AP-PB y Despacho | `(12.10, 5.35); (8.20, 5.35); (8.20, 7.50); (4.20, 7.60)` | Red S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Equipos Principales en PB-13, Patinillo y Bocas VMC

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HIDRO** | `HIDROKIT` | PB-13 | `(13.20, 5.45)` | Aerotermia 8 kW + ACS 200 L | Unidad Interior Hidrokit + Inercia |
| **CL-VMC** | `VMC_CENTRAL` | PB-13 | `(14.15, 5.45)` | Zehnder ComfoAir Q350 | Recuperador de calor entálpico (η > 90 %) |
| **CL-PAT-PB** | `PATINILLO_CLIMA` | PB-08 | `(12.10, 10.20)` | Montante PB ↔ P1 | Patinillo vertical VMC + Eléctrico |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(5.25, 7.40)` | +30 m³/h | Boca impulsión Despacho |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(6.25, 13.00)` | +50 m³/h | Boca impulsión Salón |
| **VMC-I03** | `VMC_IMPULSION` | PB-11 | `(10.25, 13.00)` | +35 m³/h | Boca impulsión Comedor |
| **VMC-I04** | `VMC_IMPULSION` | PB-16 | `(13.25, 13.00)` | +25 m³/h | Boca impulsión Barra Bar |
| **VMC-E01** | `VMC_EXTRACCION` | PB-06 | `(5.25, 9.40)` | -45 m³/h | Boca extracción Baño PB |
| **VMC-E02** | `VMC_EXTRACCION` | PB-08 | `(13.10, 9.20)` | -50 m³/h | Boca extracción Cocina |
| **VMC-E03** | `VMC_EXTRACCION` | PB-13 | `(12.60, 6.45)` | -35 m³/h | Boca extracción Lavandería |

### 4.2 Trazado de Conductos VMC PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D01** | `DUCTO_IMPULSION` | VMC PB-13 -> Despacho PB-05 | `(14.15, 5.45); (14.15, 7.40); (5.25, 7.40)` | ComfoTube Ø90 mm |
| **CL-D02** | `DUCTO_IMPULSION` | VMC PB-13 -> Barra Bar, Comedor y Salón | `(14.15, 5.45); (13.25, 5.45); (13.25, 13.00); (6.25, 13.00)` | Troncal ComfoTube Ø90 mm |
| **CL-D03** | `DUCTO_EXTRACCION` | Cocina y Baño PB -> VMC PB-13 | `(5.25, 9.40); (7.25, 9.40); (7.25, 11.30); (13.10, 11.30); (13.10, 9.20); (14.15, 9.20); (14.15, 5.45)` | ComfoTube Ø90 mm |
| **CL-D04** | `DUCTO_IMPULSION` | VMC PB-13 -> Patinillo Subida P1 | `(14.15, 5.45); (12.10, 5.45); (12.10, 10.20)` | Montante ComfoTube Ø160 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector PB y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-PB** | `COLECTOR_SR` | PB-13 | `(12.10, 6.45)` | Colector PB acero inox 8 circuitos | COL-PB (8V) |
| **SR-TH01** | `TERMOSTATO` | PB-05 | `(6.25, 7.80)` | Termostato Despacho | T-01 |
| **SR-TH02** | `TERMOSTATO` | PB-04 | `(7.25, 7.80)` | Termostato Hall | T-02 |
| **SR-TH03** | `TERMOSTATO` | PB-06 | `(6.25, 11.40)` | Termostato Baño PB | T-03 |
| **SR-TH04** | `TERMOSTATO` | PB-08 | `(11.95, 11.40)` | Termostato Cocina | T-04 |
| **SR-TH05** | `TERMOSTATO` | PB-10 | `(6.65, 12.20)` | Termostato Salón-Comedor-Bar | T-05 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PB-01** | PB-05 | `(4.05, 5.20) -> (6.45, 8.00)` | 15 | `general` | 48 m |
| **SR-PB-02** | PB-04 | `(6.85, 5.20) -> (11.35, 8.00)` | 15 | `general` | 72 m |
| **SR-PB-03** | PB-06 | `(4.05, 8.40) -> (6.45, 11.60)` | 10 | `bano` | 74 m |
| **SR-PB-04** | PB-09 | `(6.85, 8.40) -> (7.65, 11.60)` | 15 | `general` | 24 m |
| **SR-PB-05** | PB-08 | `(11.75, 8.50) -> (14.45, 11.60)` | 15 | `general` | 58 m |
| **SR-PB-06** | PB-10 | `(4.05, 12.00) -> (8.45, 15.10)` | 15 | `general` | 74 m |
| **SR-PB-07** | PB-11 | `(8.85, 12.00) -> (11.65, 15.10)` | 15 | `general` | 54 m |
| **SR-PB-08** | PB-16 | `(12.05, 12.00) -> (14.45, 15.10)` | 15 | `general` | 48 m |
| **SR-PB-09V** | PB-SUR | `(4.05, 15.20) -> (14.45, 16.05)` | 10 | `ventanal` | 82 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-01** | `VANO_DIAFANO` | Salón PB-10 ↔ Comedor PB-11 (Sin muro) | `(8.65, 11.80) -> (8.65, 16.20)` | Espacio 100% diáfano sin tabique |
| **VD-02** | `VANO_DIAFANO` | Comedor PB-11 ↔ Barra Bar PB-16 (Sin muro) | `(11.85, 11.80) -> (11.85, 16.20)` | Espacio 100% diáfano sin tabique |
| **VD-03** | `VANO_DIAFANO` | Cocina PB-08 ↔ Barra Bar PB-16 (Sin muro) | `(11.85, 11.80) -> (14.65, 11.80)` | Conexión abierta cocina y barra |
| **VD-04** | `VANO_DIAFANO` | Galería PB-09 ↔ Salón PB-10 (Sin muro) | `(6.65, 11.80) -> (7.85, 11.80)` | Paso abierto 1,20 m |
| **VD-05** | `VANO_DIAFANO` | Hall PB-04 ↔ Galería PB-09 (Sin muro) | `(6.65, 8.20) -> (7.85, 8.20)` | Paso abierto recto 1,20 m |
| **VD-06** | `VANO_DIAFANO` | Paso Sur Claustro PB-07B ↔ Comedor PB-11 | `(8.95, 11.80) -> (11.55, 11.80)` | Paso abierto galería sur claustro |
| **P-01** | `PUERTA_PIVOTANTE` | Acceso Principal Porche Norte -> Hall | `(7.60, 5.00) -> (8.90, 5.00)` | Pivotante Iroko 1,30 m (+Y) |
| **P-02** | `PUERTA_BATIENTE` | Hall -> Despacho PB-05 | `(6.65, 7.10) -> (6.65, 7.95)` | Batiente acústica 0,85 m (-X) |
| **P-03** | `PUERTA_BATIENTE` | Galería PB-09 -> Baño Completo PB-06 | `(6.65, 10.65) -> (6.65, 11.50)` | Batiente enrasada 0,85 m (-X) |
| **P-04** | `PUERTA_CORREDERA` | Cocina PB-08 -> Despensa PB-08B | `(12.60, 8.30) -> (13.60, 8.30)` | Corredera embutida 1,00 m |
| **P-04B** | `PUERTA_CORREDERA` | Despensa PB-08B -> Lavandería PB-13 | `(12.60, 7.00) -> (13.60, 7.00)` | Corredera embutida 1,00 m |
| **P-05** | `PUERTA_BATIENTE` | Hall PB-04 -> Lavandería / Técnica PB-13 | `(11.55, 5.80) -> (11.55, 6.65)` | Batiente acústica 0,85 m (+X) |
| **P-06** | `PUERTA_BATIENTE` | Salida Servicio Este Lavandería PB-13 -> Tendedero | `(14.65, 5.80) -> (14.65, 6.65)` | Puerta exterior servicio 0,85 m (-X) |
| **P-07** | `PUERTA_BATIENTE` | Acceso Exterior Almacén Jardinería PB-13T (Norte) | `(2.40, 5.00) -> (3.40, 5.00)` | Puerta exterior 1,00 m hacia Pérgola (+Y) |
| **C-01** | `VENTANA` | Ventana Norte Despacho PB-05 | `(4.40, 5.00) -> (6.10, 5.00)` | Cortizo COR 80 1,70 m |
| **C-02** | `VENTANA` | Ventana Oeste Baño PB-06 | `(3.85, 9.20) -> (3.85, 10.40)` | Oscilobatiente mate 1,20 m |
| **C-03** | `VENTANA` | Ventana Horizontal Este Cocina PB-08 | `(14.65, 8.80) -> (14.65, 11.20)` | Ventana corrida encimera 2,40 m |
| **C-04** | `VENTANAL_CORREDERA` | Cristalera Norte Claustro | `(9.05, 8.20) -> (11.45, 8.20)` | Suelo a techo 2,40 m |
| **C-05** | `VENTANAL_CORREDERA` | Cristalera Este Claustro | `(11.55, 8.35) -> (11.55, 10.70)` | Corredera cota cero 2,35 m |
| **C-06** | `VENTANAL_CORREDERA` | Cristalera Oeste Claustro | `(8.95, 8.30) -> (8.95, 10.70)` | Fija panorámica 2,40 m |
| **C-07** | `VENTANAL_CORREDERA` | Gran Corredera Sur Salón → Porche | `(4.30, 16.20) -> (8.30, 16.20)` | Cortizo Cor Vision Plus 4,00 m |
| **C-08** | `VENTANAL_CORREDERA` | Corredera Sur Comedor → Porche | `(8.90, 16.20) -> (11.60, 16.20)` | Cortizo Cor Vision Plus 2,70 m |
| **C-09** | `VENTANA_PASAPLATOS` | Ventana Barra Bar → Porche/Churrasqueira | `(12.10, 16.20) -> (14.35, 16.20)` | Guillotina / plegable barra In-Out 2,25 m |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Coordenadas (X1, Y1) a (X2, Y2) | Elemento / Dimensión | Especificación Técnica y Acabado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-ARM-04** | `ARMARIO` | PB-04 | `(6.65, 5.20) -> (7.25, 7.00)` | Armario Gabanero 1,80m | Armario empotrado suelo a techo para abrigos y calzado enrasado en panel de roble |
| **MOB-CON-04** | `CONSOLA` | PB-04 | `(9.20, 5.00) -> (10.40, 5.40)` | Consola Recibidor 1,20m | Consola suspendida de roble macizo con cajón vaciabolsillos |
| **MOB-ESP-04** | `ESPEJO` | PB-04 | `(9.20, 5.00) -> (10.40, 5.08)` | Espejo Entrada | Espejo vertical suelo a techo con retroiluminación LED perimetral |
| **MOB-ESC-05** | `ESCRITORIO` | PB-05 | `(4.50, 5.15) -> (6.10, 5.95)` | Escritorio Roble 1,60m | Mesa de trabajo con pasacables y tomas Schuko/RJ45 bajo ventana norte C-01 |
| **MOB-LIB-05** | `LIBRERIA` | PB-05 | `(3.85, 5.20) -> (4.25, 6.80)` | Librería Documentos 1,60m | Estantería técnica suelo a techo de roble y perfilería antracita |
| **MOB-SOF-05** | `SOFA` | PB-05 | `(4.50, 7.30) -> (6.50, 8.20)` | Sofá-Cama Invitados | Sofá de apertura italiana con colchón de 140x200cm para dormitorio suite PB |
| **MOB-DUC-06** | `DUCHA_WALK_IN` | PB-06 | `(3.85, 8.20) -> (5.25, 9.20)` | Ducha Walk-in 1,40m | Plato a cota cero porcelánico C3 con desagüe lineal y rociador techo |
| **MOB-MAM-06** | `MAMPARA` | PB-06 | `(5.25, 8.20) -> (5.25, 9.20)` | Mampara Vidrio | Vidrio templado fijo 10 mm extraclaro antical |
| **MOB-LAV-06** | `LAVABO` | PB-06 | `(6.15, 8.50) -> (6.65, 9.70)` | Mueble Lavabo 1,20m | Mueble suspendido roble tostado con seno integrado y grifería empotrada negro mate |
| **MOB-INO-06** | `INODORO_SUSPENDIDO` | PB-06 | `(3.85, 10.60) -> (4.55, 11.30)` | WC Suspendido | Geberit Sigma Rimless con cisterna empotrada en murete técnico oeste |
| **MOB-ARM-06** | `ARMARIO` | PB-06 | `(5.75, 8.20) -> (6.65, 8.70)` | Armario Toallero | Armario lencero empotrado para toallas y productos cosméticos |
| **MOB-LAV-13** | `LAVADORA_SECADORA` | PB-13 | `(11.55, 5.00) -> (12.75, 5.65)` | Lavadora + Secadora | Columna / bancada de lavado Miele con amortiguación acústica |
| **MOB-PIL-13** | `BANCADA_COCINA` | PB-13 | `(12.75, 5.00) -> (13.35, 5.65)` | Pila Lavar Inox | Pila profunda de acero inox con grifo extensible |
| **MOB-EST-08B** | `ESTANTERIA` | PB-08B | `(11.55, 7.10) -> (11.95, 8.20)` | Estantería Despensa | Baldas continuas de suelo a techo fondo 40 cm para víveres |
| **MOB-CONG-08B** | `BANCADA_COCINA` | PB-08B | `(14.05, 7.10) -> (14.65, 8.20)` | Módulo Congelador | Congelador vertical No-Frost bajo encimera y almacenaje de reserva |
| **MOB-BAN-08** | `BANCADA_COCINA` | PB-08 | `(14.05, 8.30) -> (14.65, 11.80)` | Bancada Santos 3,50m | Fregadero bajo encimera 70cm, grifo extraíble con osmosis y lavavajillas integrable bajo ventana Este C-03 |
| **MOB-ISL-08** | `ISLA_COCINA` | PB-08 | `(12.20, 8.80) -> (13.20, 11.20)` | Isla Santos 2,40m | Isla central con placa inducción Bora Pure, extracción integrada y barra con 3 taburetes |
| **MOB-ARB-07** | `ARCE_JAPONES` | PB-07 | `(9.75, 9.00) -> (10.75, 10.00)` | Arce Japonés | Acer Palmatum central sobre grava volcánica y tarima Iroko (núcleo bioclimático) |
| **MOB-TV-10** | `MUEBLE_TV` | PB-10 | `(3.85, 12.60) -> (4.30, 15.40)` | Pantalla 85"-98" Pared Oeste | Mueble multimedia suspendido en pared Oeste con panel alistonado acústico de roble y TV 85"-98" (luz natural Sur a 90º lateral sin reflejos) |
| **MOB-SOF-10** | `SOFA` | PB-10 | `(6.10, 12.40) -> (7.90, 15.60)` | Gran Sofá Chaise Longue | Sofá modular en lino natural orientado frontalmente hacia pantalla Oeste (3,30 m visual) y abierto a Porche Sur |
| **MOB-MES-10** | `MESITA` | PB-10 | `(4.80, 13.40) -> (5.60, 14.60)` | Mesa Centro 1,20x0,80m | Mesa baja de centro en roble europeo y piedra caliza apomazada |
| **MOB-LIB-10** | `LIBRERIA` | PB-10 | `(4.40, 11.80) -> (6.40, 12.20)` | Aparador Bajo Roble 2,00m | Aparador bajo suspendido en pared norte divisoria con baño PB |
| **MOB-MES-11** | `MESA_COMEDOR` | PB-11 | `(9.35, 12.90) -> (11.15, 15.10)` | Mesa Comedor 8-10 Pax | Mesa de roble macizo 2,20x1,00m con 8 sillas de diseño ergonómicas |
| **MOB-BAR-16** | `BARRA_BAR` | PB-16 | `(12.20, 15.00) -> (14.30, 15.70)` | Barra Bar In-Out 2,10m | Barra de servicio con taburetes y ventana guillotina pasaplatos C-09 hacia Porche/Churrasqueira |
| **MOB-VIN-16** | `VINOTECA` | PB-16 | `(14.05, 12.20) -> (14.65, 14.40)` | Vinoteca Santos Cava | Bodega climatizada acristalada multitemperatura y mueble coctelero |
| **MOB-CHU-14** | `CHURRASQUEIRA` | PB-14 | `(13.65, 16.40) -> (14.65, 18.40)` | Churrasqueira Granito 2,00m | Barbacoa de granito silvestre de Oleiros con parrilla inox, campana y pila exterior |
| **MOB-MES-14** | `MESA_COMEDOR` | PB-14 | `(8.80, 16.70) -> (11.20, 18.45)` | Mesa Exterior Porche | Mesa exterior de teca/iroko para 8 comensales protegida del viento |
| **MOB-SOF-14** | `SOFA` | PB-14 | `(4.50, 16.70) -> (7.20, 18.45)` | Lounge Porche Sur | Sofá exterior modular resistente a intemperie costera con mesita baja |
| **MOB-EST-13T** | `ESTANTERIA` | PB-13T | `(1.95, 5.20) -> (2.45, 7.80)` | Banco Taller y Baldas | Banco de trabajo y estanterías metálicas para herramientas y jardinería |
| **MOB-BIC-13T** | `RACK_BICIS` | PB-13T | `(3.25, 5.20) -> (3.85, 7.80)` | Soportes Bicis y Surf | Racks verticales de pared para bicicletas eléctricas y tablas de surf |
