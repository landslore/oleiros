# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Parcela ~900 m² (+ 400 m² Segregada NO) · Acceso Oeste · Garaje Cerrado · B+1 Llana

Este documento actúa como el **Master Plan Semántico de Planta Baja (±0,00 m)** (Single Source of Truth) adaptado a la nueva parcela llana de **`~900 m²`** (resultante de segregar **`400 m²`** en esquina Noroeste con `12,00 m` de frente sobre la finca matriz de `~1.300 m²`, manteniendo **`13,21 m`** de frente a vial **Oeste**):
* **Cota de Nivel General:** `±0,00 m` (Parcela 100 % llana; continuidad cota cero calle → garaje → vivienda → porche → jardín).
* **Implantación Bioclimática:** Alineada paralela a la linde Noreste (`46,97 m`, retranqueo `3,00 m`), abriendo la fachada principal de día al **Sur-Suroeste (~200°)** y utilizando el **Garaje Cerrado Oeste (`PB-01`)** + **Muro ciego TV 85"–98" (`PB-10`)** como escudo acústico y visual absoluto frente a la parcela segregada de `400 m²`.
* **Ocupación Cerrada PB:** `126,56 m²` (vivienda `12,00 × 11,40 m` menos claustro abierto `3,20 × 3,20 m`) + `32,48 m²` (**Garaje Cerrado 2 Coches + Surf/Bicis `PB-01`**) = **`159,04 m²`** (**17,67 %** sobre `900 m²` · ≤ `180,00 m²` / 20 % legal).
* **Total Construido Cerrado B+1 (`PB + Garaje + P1`):** `159,04 + 111,36` = **`270,40 m²`** (**0,300 m²/m²** · ≤ `315,00 m²` / 0,350 legal en `900 m²`).
* **Mejoras desbloqueadas frente a 600 m²:** **Garaje cerrado 2 coches (`32,48 m²`)** con entrada directa en seco al Mudroom/Lavandería (`PB-13`), **Patio Claustro ampliado a `3,20 × 3,20 m` (`10,24 m²`)**, **Porche Sur ampliado a `3,20 m` de fondo (`38,40 m²`)**, **Cocina Santos ampliada (`18,72 m²`)** con sol de mañana Este, y **Porche Peatonal Oeste (`PB-02`)** con vista axial al arce japonés.

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB · Parcela 900 m² Acceso Oeste)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-01** | Garaje Cerrado 2 Coches + Surf/Bicis | `(0.00, 3.00) -> (5.80, 8.60)` | 5,80 × 5,60 m | 32,48 m² | Oeste / Escudo | Garaje cerrado 2 plazas + racks surf/bicis + Wallbox VE; muro Oeste ciego frente a segregada 400 m² |
| **PB-02** | Porche Peatonal Oeste | `(3.80, 8.60) -> (5.80, 10.40)` | 2,00 × 1,80 m | 3,60 m² | Oeste / Llegada | Acceso noble protegido del viento Norte por el garaje; puerta pivotante Iroko 1,30 m |
| **PB-13** | Mudroom + Lavandería + Sala Técnica | `(5.80, 3.00) -> (9.80, 5.00)` | 4,00 × 2,00 m | 8,00 m² | Norte / Servicio | Paso directo en seco desde Garaje (P-07); banco mudroom, lavadora/secadora, Hidrokit, VMC y CGMP |
| **PB-05** | Despacho / Suite Invitados | `(9.80, 3.00) -> (14.20, 6.00)` | 4,40 × 3,00 m | 13,20 m² | Norte / Claustro | Gran ventana Norte sin reflejos + cristalera panorámica al Patio Claustro; sofá-cama italiano |
| **PB-08B** | Despensa / Office Cocina | `(14.20, 3.00) -> (17.80, 5.20)` | 3,60 × 2,20 m | 7,92 m² | Noreste / Servicio | Estanterías continuas, congelador vertical, puerta exterior servicio Este (P-06) y paso a Cocina |
| **PB-06** | Baño Completo PB (Bisagra) | `(5.80, 5.00) -> (8.60, 8.00)` | 2,80 × 3,00 m | 8,40 m² | Oeste Interior | **A 3 pasos del Hall, Despacho y Salón/Porche Sur**; ducha walk-in 1,40 m y bajantes agrupadas con PB-13 |
| **PB-04** | Hall / Recibidor Principal | `(5.80, 8.00) -> (8.60, 10.40)` | 2,80 × 2,40 m | 6,72 m² | Oeste / Claustro | Puerta pivotante Oeste con **vista axial directa hacia el Patio Claustro y arce japonés** |
| **PB-09** | Galería Pasillo Seguro | `(8.60, 5.00) -> (9.80, 10.40)` | 1,20 × 5,40 m | 6,48 m² | Paso Seguro | Eje limpio de 1,20 m conectando Mudroom, Baño PB, Despacho, Hall y Salón sin cruzar escalera |
| **PB-12** | Escalera Volada Roble (PB↔P1) | `(9.80, 6.00) -> (11.00, 10.40)` | 1,20 × 4,40 m | 5,28 m² | Junto a Claustro | Escultura volada de peldaños de roble pegada al cristal Oeste del claustro; sube hacia Sur |
| **PB-07** | Patio Claustro Abierto | `(11.00, 6.00) -> (14.20, 9.20)` | 3,20 × 3,20 m | 10,24 m² | Núcleo Bioclimático | **100% abierto al cielo (ampliado a 3,20×3,20 m).** Arce japonés, tarima Iroko y canaleta AISI 316 |
| **PB-07B** | Galería Paso Sur Claustro | `(11.00, 9.20) -> (14.20, 10.40)` | 3,20 × 1,20 m | 3,84 m² | Claustro / Comedor | Paso acristalado cota cero conectando escalera, comedor y cocina |
| **PB-08** | Cocina con Isla Santos Fine | `(14.20, 5.20) -> (17.80, 10.40)` | 3,60 × 5,20 m | 18,72 m² | Este / Patio | Gran isla 2,80×1,00 m con Bora Pure, ventana corrida Este al jardín y eje diáfano a Barra Bar |
| **PB-10** | Salón Principal / Media Living | `(5.80, 10.40) -> (11.00, 14.40)` | 5,20 × 4,00 m | 20,80 m² | Suroeste / Porche | Pantalla 85"–98" en muro Oeste ciego (escudo a segregada + luz Sur lateral 90° sin reflejos) |
| **PB-11** | Comedor Principal | `(11.00, 10.40) -> (14.20, 14.40)` | 3,20 × 4,00 m | 12,80 m² | Sur / Claustro | Eje 1:1 con Patio Claustro y vista directa al Porche Sur y piscina |
| **PB-16** | Barra de Bar / Vinoteca In-Out | `(14.20, 10.40) -> (17.80, 14.40)` | 3,60 × 4,00 m | 14,40 m² | Sureste / Porche | Barra con taburetes, cava vinoteca y ventana guillotina pasaplatos al Porche/Churrasqueira |
| **PB-14** | Porche Sur Techado + Churrasqueira | `(5.80, 14.40) -> (17.80, 17.60)` | 12,00 × 3,20 m | 38,40 m² | Sur / Pradera | **Fondo ampliado a 3,20 m** bajo voladizo 1:1 de P1; Churrasqueira de granito al Sureste |
| **PB-15** | Pradera Césped Natural Sur + Piscina | `(0.00, 17.60) -> (20.50, 29.00)` | 20,50 × 11,40 m | 233,70 m² | Sur-Suroeste | Jardín llano privado soleado (parcela 900 m²), piscina y seto alto de privacidad al Sur |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Edificación + Garaje (Norte) | `(0.00, 3.00) -> (17.80, 3.00)` | 17.80 m | -2.40 |
| **C-PB-N1** | `perimetral_parcial` | Garaje Cerrado PB-01 | `(0.00, 3.00) -> (5.80, 3.00)` | 5.80 m | -1.10 |
| **C-PB-N2** | `perimetral_parcial` | Mudroom + Lavandería PB-13 | `(5.80, 3.00) -> (9.80, 3.00)` | 4.00 m | -1.10 |
| **C-PB-N3** | `perimetral_parcial` | Despacho / Suite PB-05 | `(9.80, 3.00) -> (14.20, 3.00)` | 4.40 m | -1.10 |
| **C-PB-N4** | `perimetral_parcial` | Despensa / Office PB-08B | `(14.20, 3.00) -> (17.80, 3.00)` | 3.60 m | -1.10 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Fachada Sur (Vivienda + Porche) | `(5.80, 17.60) -> (17.80, 17.60)` | 12.00 m | 2.00 |
| **C-PB-S1** | `perimetral_parcial` | Salón PB-10 | `(5.80, 17.60) -> (11.00, 17.60)` | 5.20 m | 1.00 |
| **C-PB-S2** | `perimetral_parcial` | Comedor PB-11 | `(11.00, 17.60) -> (14.20, 17.60)` | 3.20 m | 1.00 |
| **C-PB-S3** | `perimetral_parcial` | Barra Bar PB-16 | `(14.20, 17.60) -> (17.80, 17.60)` | 3.60 m | 1.00 |
| **C-PB-O0** | `perimetral_total` | Fondo Total Vivienda + Porche (Oeste) | `(0.00, 3.00) -> (0.00, 17.60)` | 14.60 m | -1.90 |
| **C-PB-O1** | `perimetral_parcial` | Fondo Garaje Cerrado PB-01 | `(0.00, 3.00) -> (0.00, 8.60)` | 5.60 m | -0.85 |
| **C-PB-O2** | `perimetral_parcial` | Porche Oeste / Hall PB-02 | `(0.00, 8.60) -> (0.00, 10.40)` | 1.80 m | -0.85 |
| **C-PB-O3** | `perimetral_parcial` | Muro Oeste Salón PB-10 | `(5.80, 10.40) -> (5.80, 14.40)` | 4.00 m | -0.85 |
| **C-PB-O4** | `perimetral_parcial` | Fondo Porche Sur PB-14 | `(5.80, 14.40) -> (5.80, 17.60)` | 3.20 m | -0.85 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(17.80, 3.00) -> (17.80, 17.60)` | 14.60 m | 1.90 |
| **C-PB-E1** | `perimetral_parcial` | Despensa PB-08B | `(17.80, 3.00) -> (17.80, 5.20)` | 2.20 m | 0.85 |
| **C-PB-E2** | `perimetral_parcial` | Cocina Santos PB-08 | `(17.80, 5.20) -> (17.80, 10.40)` | 5.20 m | 0.85 |
| **C-PB-E3** | `perimetral_parcial` | Barra Bar PB-16 | `(17.80, 10.40) -> (17.80, 14.40)` | 4.00 m | 0.85 |
| **C-PB-E4** | `perimetral_parcial` | Fondo Porche Sur PB-14 | `(17.80, 14.40) -> (17.80, 17.60)` | 3.20 m | 0.85 |
| **C-PB-I1** | `interior_x` | Ancho Interior Claustro PB-07 | `(11.00, 6.45) -> (14.20, 6.45)` | 3.20 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Claustro PB-07 | `(11.45, 6.00) -> (11.45, 9.20)` | 3.20 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Cuadro General CGMP, Wallbox VE, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | PB-13 | `(6.20, 3.40)` | Cuadro General Mando y Protección (ITC-BT-25 + FV + VE + Acometida Oeste) | CGMP |
| **EL-WB** | `WALLBOX` | PB-01 | `(5.35, 5.80)` | C13 Cargador VE 7,4 kW monofásico interior Garaje Cerrado | WALLBOX 7.4kW |
| **EL-L00** | `LUZ` | PB-01 | `(2.90, 5.80)` | C1 Pantallas LED estancas IP65 + sensor movimiento Garaje | L-00 |
| **EL-L01** | `LUZ` | PB-02 | `(4.80, 9.50)` | C1 Baliza + aplique Porche Peatonal Oeste | L-01 |
| **EL-L02** | `LUZ` | PB-13 | `(7.80, 4.00)` | C1 Luminaria LED 4000K Mudroom + Lavandería | L-02 |
| **EL-L03** | `LUZ` | PB-05 | `(12.00, 4.50)` | C1 Downlights 3000K Despacho / Suite | L-03 |
| **EL-L04** | `LUZ` | PB-08B | `(16.00, 4.10)` | C1 Pantalla LED Despensa / Office | L-04 |
| **EL-L05** | `LUZ` | PB-06 | `(7.20, 6.50)` | C1 Downlights IP44 + espejo LED Baño PB | L-05 |
| **EL-L06** | `LUZ` | PB-04 | `(7.20, 9.20)` | C1 Foso lineal LED Hall Principal | L-06 |
| **EL-L07** | `LUZ` | PB-08 | `(16.00, 7.80)` | C1 Carril lineal 48V sobre isla Cocina Santos | L-07 |
| **EL-L08** | `LUZ` | PB-10 | `(8.40, 12.40)` | C1 Foso cortinero + ambiente DALI Salón | L-08 |
| **EL-L09** | `LUZ` | PB-11 | `(12.60, 12.40)` | C1 Colgante lineal mesa Comedor | L-09 |
| **EL-L10** | `LUZ` | PB-16 | `(16.00, 12.40)` | C1 Colgantes sobre Barra de Bar In-Out | L-10 |
| **EL-L11** | `LUZ` | PB-14 | `(11.80, 16.00)` | C1 Downlights IP65 techo Iroko Porche Sur + Churrasqueira | L-11 |
| **EL-S00** | `SCHUKO` | PB-01 | `(2.90, 3.40)` | C2 Bases estancas IP55 banco taller / cargador bicis | S-00 |
| **EL-S01** | `SCHUKO` | PB-13 | `(7.60, 3.40)` | C4 Lavadora + Secadora circuitos dedicados 16A | S-01 |
| **EL-S02** | `SCHUKO` | PB-05 | `(12.00, 3.40)` | C2 Bloque 4 bases escritorio Despacho | S-02 |
| **EL-S03** | `SCHUKO` | PB-06 | `(8.20, 6.30)` | C5 Base doble IP44 lavabo Baño PB | S-03 |
| **EL-S04** | `SCHUKO` | PB-08 | `(17.35, 7.80)` | C3/C4 Inducción Bora + horno + encimera Santos | S-04 |
| **EL-S05** | `SCHUKO` | PB-10 | `(6.20, 12.20)` | C2 Bloque multimedia TV 85"–98" + audio Salón | S-05 |
| **EL-S06** | `SCHUKO` | PB-16 | `(17.35, 12.40)` | C2 Vinoteca + cafetera Barra Bar | S-06 |
| **EL-S07** | `SCHUKO` | PB-14 | `(17.35, 15.80)` | C2 Base doble estanca IP66 zona Churrasqueira | S-07 |
| **EL-R01** | `RJ45` | PB-05 | `(12.80, 3.40)` | Toma doble RJ45 Cat 6A Despacho | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(6.20, 13.10)` | Toma doble RJ45 Cat 6A TV 85"–98" Salón | RJ45-02 |
| **EL-R03** | `RJ45` | PB-09 | `(9.20, 8.60)` | Punto de acceso Wi-Fi 7 PoE techo central PB | AP-PB |

### 3.2 Líneas Principales Eléctricas PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR01** | `LINEA_POTENCIA` | CGMP PB-13 -> Wallbox Garaje PB-01 | `(6.20, 3.40); (5.35, 3.40); (5.35, 5.80)` | Línea VE C13 3x6 mm² RZ1-K |
| **EL-TR02** | `LINEA_POTENCIA` | CGMP PB-13 -> Patinillo Subcuadro P1 | `(6.20, 3.40); (9.40, 3.40); (9.40, 8.20)` | Derivación P1 3x10 mm² |
| **EL-TR03** | `LINEA_POTENCIA` | CGMP PB-13 -> Cocina y Barra Bar | `(6.20, 3.40); (17.35, 3.40); (17.35, 12.40)` | Troncales C3/C4 |
| **EL-TR04** | `LINEA_DATOS` | Rack PB-13 -> Despacho, AP-PB y Salón | `(6.20, 3.40); (9.20, 3.40); (9.20, 8.60); (6.20, 8.60); (6.20, 13.10)` | Red S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Equipos Principales en PB-13, Patinillo y Bocas VMC

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HIDRO** | `HIDROKIT` | PB-13 | `(8.40, 3.45)` | Aerotermia 8 kW + ACS 200 L | Unidad Interior Hidrokit + Inercia (pegada a cubierta garaje UE) |
| **CL-VMC** | `VMC_CENTRAL` | PB-13 | `(9.30, 3.45)` | Zehnder ComfoAir Q350 | Recuperador de calor entálpico (η > 90 %) |
| **CL-PAT-PB** | `PATINILLO_CLIMA` | PB-09 | `(9.40, 8.20)` | Montante PB ↔ P1 | Patinillo vertical VMC + Eléctrico central |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(12.00, 5.20)` | +35 m³/h | Boca impulsión Despacho / Invitados |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(8.40, 11.40)` | +55 m³/h | Boca impulsión Salón |
| **VMC-I03** | `VMC_IMPULSION` | PB-11 | `(12.60, 11.40)` | +35 m³/h | Boca impulsión Comedor |
| **VMC-I04** | `VMC_IMPULSION` | PB-16 | `(16.00, 11.40)` | +25 m³/h | Boca impulsión Barra Bar |
| **VMC-E01** | `VMC_EXTRACCION` | PB-13 | `(7.00, 4.40)` | -35 m³/h | Boca extracción Mudroom / Lavandería |
| **VMC-E02** | `VMC_EXTRACCION` | PB-06 | `(7.20, 6.00)` | -45 m³/h | Boca extracción Baño PB |
| **VMC-E03** | `VMC_EXTRACCION` | PB-08 | `(16.00, 7.00)` | -50 m³/h | Boca extracción Cocina |

### 4.2 Trazado de Conductos VMC PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D01** | `DUCTO_IMPULSION` | VMC PB-13 -> Despacho PB-05 | `(9.30, 3.45); (9.30, 5.20); (12.00, 5.20)` | ComfoTube Ø90 mm |
| **CL-D02** | `DUCTO_IMPULSION` | VMC PB-13 -> Salón, Comedor y Barra Bar | `(9.30, 3.45); (9.40, 3.45); (9.40, 11.40); (8.40, 11.40); (16.00, 11.40)` | Troncal ComfoTube Ø90 mm |
| **CL-D03** | `DUCTO_EXTRACCION` | Cocina y Baño PB -> VMC PB-13 | `(16.00, 7.00); (16.00, 5.50); (9.10, 5.50); (9.10, 6.00); (7.20, 6.00); (9.10, 6.00); (9.10, 3.45); (9.30, 3.45)` | ComfoTube Ø90 mm |
| **CL-D04** | `DUCTO_IMPULSION` | VMC PB-13 -> Patinillo Subida P1 | `(9.30, 3.45); (9.40, 3.45); (9.40, 8.20)` | Montante ComfoTube Ø160 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector PB y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-PB** | `COLECTOR_SR` | PB-13 | `(8.40, 4.55)` | Colector PB acero inox 9 circuitos | COL-PB (9V) |
| **SR-TH01** | `TERMOSTATO` | PB-05 | `(10.20, 5.60)` | Termostato Despacho / Suite | T-01 |
| **SR-TH02** | `TERMOSTATO` | PB-06 | `(8.20, 7.60)` | Termostato Baño PB | T-02 |
| **SR-TH03** | `TERMOSTATO` | PB-04 | `(8.20, 8.40)` | Termostato Hall | T-03 |
| **SR-TH04** | `TERMOSTATO` | PB-08 | `(14.60, 10.00)` | Termostato Cocina | T-04 |
| **SR-TH05** | `TERMOSTATO` | PB-10 | `(9.00, 10.80)` | Termostato Salón-Comedor-Bar | T-05 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baños y Ventanales · 15 cm resto · Sin suelo radiante en Garaje)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PB-01** | PB-13 | `(6.00, 3.20) -> (9.60, 4.80)` | 15 | `general` | 42 m |
| **SR-PB-02** | PB-05 | `(10.00, 3.20) -> (14.00, 5.80)` | 15 | `general` | 64 m |
| **SR-PB-03** | PB-06 | `(6.00, 5.20) -> (8.40, 7.80)` | 10 | `bano` | 66 m |
| **SR-PB-04** | PB-04 | `(6.00, 8.20) -> (8.40, 10.20)` | 15 | `general` | 38 m |
| **SR-PB-05** | PB-09 | `(8.80, 5.20) -> (9.60, 10.20)` | 15 | `general` | 30 m |
| **SR-PB-06** | PB-08 | `(14.40, 5.40) -> (17.60, 10.20)` | 15 | `general` | 86 m |
| **SR-PB-07** | PB-10 | `(6.00, 10.60) -> (10.80, 13.40)` | 15 | `general` | 80 m |
| **SR-PB-08** | PB-11 | `(11.20, 10.60) -> (14.00, 13.40)` | 15 | `general` | 52 m |
| **SR-PB-09** | PB-16 | `(14.40, 10.60) -> (17.60, 13.40)` | 15 | `general` | 58 m |
| **SR-PB-10V** | PB-SUR | `(6.00, 13.50) -> (17.60, 14.25)` | 10 | `ventanal` | 90 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-01** | `VANO_DIAFANO` | Salón PB-10 ↔ Comedor PB-11 (Sin muro) | `(11.00, 10.40) -> (11.00, 14.40)` | Espacio 100% diáfano sin tabique |
| **VD-02** | `VANO_DIAFANO` | Comedor PB-11 ↔ Barra Bar PB-16 (Sin muro) | `(14.20, 10.40) -> (14.20, 14.40)` | Espacio 100% diáfano sin tabique |
| **VD-03** | `VANO_DIAFANO` | Cocina PB-08 ↔ Barra Bar PB-16 (Sin muro) | `(14.20, 10.40) -> (17.80, 10.40)` | Conexión abierta cocina y barra |
| **VD-04** | `VANO_DIAFANO` | Hall PB-04 ↔ Galería PB-09 (Sin muro) | `(8.60, 8.00) -> (8.60, 10.40)` | Apertura limpia Hall-Galería hacia Claustro |
| **VD-05** | `VANO_DIAFANO` | Galería PB-09 ↔ Salón PB-10 (Sin muro) | `(8.60, 10.40) -> (9.80, 10.40)` | Paso abierto recto 1,20 m |
| **VD-06** | `VANO_DIAFANO` | Paso Sur Claustro PB-07B ↔ Comedor PB-11 | `(11.00, 10.40) -> (14.20, 10.40)` | Paso abierto galería sur claustro |
| **P-GAR** | `PUERTA_GARAJE` | Acceso Rodado Garaje Cerrado PB-01 (Sur) | `(0.40, 8.60) -> (5.40, 8.60)` | Seccional motorizada aislada RAL 9005 5,00 m |
| **P-01** | `PUERTA_PIVOTANTE` | Acceso Principal Porche Oeste -> Hall | `(5.80, 8.85) -> (5.80, 10.15)` | Pivotante Iroko 1,30 m (+X) eje visual al claustro |
| **P-07** | `PUERTA_BATIENTE` | Garaje PB-01 -> Mudroom / Lavandería PB-13 | `(5.80, 3.85) -> (5.80, 4.75)` | Puerta cortafuegos aislada en seco 0,90 m (+X) |
| **P-05** | `PUERTA_BATIENTE` | Mudroom / Lavandería PB-13 -> Galería PB-09 | `(8.85, 5.00) -> (9.70, 5.00)` | Batiente acústica 0,85 m (-Y) |
| **P-02** | `PUERTA_BATIENTE` | Galería PB-09 -> Despacho / Suite PB-05 | `(9.80, 5.10) -> (9.80, 5.95)` | Batiente acústica 0,85 m (+X) |
| **P-03** | `PUERTA_BATIENTE` | Galería PB-09 -> Baño Completo PB-06 | `(8.60, 6.95) -> (8.60, 7.80)` | Batiente enrasada 0,85 m (-X) |
| **P-04** | `PUERTA_CORREDERA` | Cocina PB-08 -> Despensa PB-08B | `(15.40, 5.20) -> (16.40, 5.20)` | Corredera embutida 1,00 m |
| **P-06** | `PUERTA_BATIENTE` | Salida Servicio Este Despensa PB-08B | `(17.80, 3.60) -> (17.80, 4.45)` | Puerta exterior servicio Este 0,85 m (-X) |
| **C-01** | `VENTANA` | Ventana Norte Despacho PB-05 | `(10.60, 3.00) -> (13.40, 3.00)` | Cortizo COR 80 2,80 m (luz norte sin reflejos) |
| **C-02** | `VENTANA` | Ventana Norte Lavandería / Mudroom PB-13 | `(6.60, 3.00) -> (8.20, 3.00)` | Oscilobatiente 1,60 m ventilación natural |
| **C-03** | `VENTANA` | Ventana Corrida Este Cocina PB-08 | `(17.80, 6.00) -> (17.80, 9.60)` | Ventana horizontal encimera 3,60 m al jardín Este |
| **C-04** | `VENTANAL_CORREDERA` | Cristalera Norte Claustro (Despacho) | `(11.15, 6.00) -> (14.05, 6.00)` | Suelo a techo 2,90 m |
| **C-05** | `VENTANAL_CORREDERA` | Cristalera Este Claustro (Cocina) | `(14.20, 6.15) -> (14.20, 9.05)` | Corredera cota cero 2,90 m |
| **C-06** | `VENTANAL_CORREDERA` | Cristalera Oeste Claustro (Escalera) | `(11.00, 6.15) -> (11.00, 9.05)` | Fija panorámica 2,90 m |
| **C-06S** | `VENTANAL_CORREDERA` | Cristalera Sur Claustro (Galería) | `(11.15, 9.20) -> (14.05, 9.20)` | Corredera cota cero 2,90 m |
| **C-07** | `VENTANAL_CORREDERA` | Gran Corredera Sur Salón → Porche | `(6.20, 14.40) -> (10.60, 14.40)` | Cortizo Cor Vision Plus 4,40 m |
| **C-08** | `VENTANAL_CORREDERA` | Corredera Sur Comedor → Porche | `(11.20, 14.40) -> (14.00, 14.40)` | Cortizo Cor Vision Plus 2,80 m |
| **C-09** | `VENTANA_PASAPLATOS` | Ventana Barra Bar → Porche/Churrasqueira | `(14.50, 14.40) -> (17.40, 14.40)` | Guillotina / plegable barra In-Out 2,90 m |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Coordenadas (X1, Y1) a (X2, Y2) | Elemento / Dimensión | Especificación Técnica y Acabado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-COC-01A** | `COCHE` | PB-01 | `(0.55, 3.85) -> (2.55, 8.35)` | Vehículo 1 (SUV) | Plaza Oeste cubierta 2,00×4,50 m con paso perimetral amplio |
| **MOB-COC-01B** | `COCHE` | PB-01 | `(3.10, 3.85) -> (5.10, 8.35)` | Vehículo 2 (EV) | Plaza Este cubierta 2,00×4,50 m junto a Wallbox VE 7,4 kW |
| **MOB-BIC-01** | `RACK_BICIS` | PB-01 | `(0.30, 3.05) -> (5.30, 3.65)` | Racks Surf / Bicis / Taller | Banco de trabajo y colgadores murales Norte para tablas de surf y bicis |
| **MOB-ARM-04** | `ARMARIO` | PB-04 | `(6.00, 8.00) -> (7.80, 8.55)` | Armario Gabanero 1,80m | Armario empotrado suelo a techo en roble natural en pared Norte del Hall |
| **MOB-CON-04** | `CONSOLA` | PB-04 | `(6.60, 9.95) -> (8.00, 10.35)` | Consola Recibidor 1,40m | Consola suspendida de roble macizo en tabique Sur del Hall |
| **MOB-LAV-13** | `LAVADORA_SECADORA` | PB-13 | `(6.60, 3.00) -> (7.80, 3.65)` | Lavadora + Secadora | Columna / bancada de lavado Miele bajo ventana Norte C-02 |
| **MOB-BAN-13** | `BANCO` | PB-13 | `(6.20, 4.40) -> (8.00, 4.95)` | Banco Mudroom 1,80m | Banco descalzador con zapatero ventilado y colgador neoprenos junto a P-07 |
| **MOB-ESC-05** | `ESCRITORIO` | PB-05 | `(10.90, 3.15) -> (13.10, 3.95)` | Escritorio Roble 2,20m | Gran mesa de trabajo bajo ventana Norte C-01 con doble puesto y RJ45 |
| **MOB-LIB-05** | `LIBRERIA` | PB-05 | `(13.75, 3.20) -> (14.20, 5.20)` | Librería Técnica 2,00m | Estantería suelo a techo de roble y acero antracita |
| **MOB-SOF-05** | `SOFA` | PB-05 | `(10.50, 5.05) -> (12.70, 5.95)` | Sofá-Cama Invitados | Sofá apertura italiana (colchón 150×200 cm) con vistas al Patio Claustro |
| **MOB-DUC-06** | `DUCHA_WALK_IN` | PB-06 | `(5.80, 5.00) -> (7.20, 6.05)` | Ducha Walk-in 1,40m | Plato a cota cero porcelánico C3 con desagüe lineal y rociador techo |
| **MOB-MAM-06** | `MAMPARA` | PB-06 | `(7.20, 5.00) -> (7.20, 6.05)` | Mampara Vidrio | Vidrio templado fijo 10 mm extraclaro antical |
| **MOB-LAV-06** | `LAVABO` | PB-06 | `(8.05, 5.30) -> (8.60, 6.60)` | Mueble Lavabo 1,30m | Mueble suspendido roble tostado con seno integrado y espejo LED |
| **MOB-INO-06** | `INODORO_SUSPENDIDO` | PB-06 | `(5.80, 6.90) -> (6.50, 7.60)` | WC Suspendido | Geberit Sigma Rimless empotrado en muro técnico Oeste |
| **MOB-EST-08B** | `ESTANTERIA` | PB-08B | `(14.20, 3.10) -> (14.65, 5.10)` | Estantería Despensa | Baldas continuas suelo a techo fondo 45 cm para víveres |
| **MOB-CONG-08B** | `BANCADA_COCINA` | PB-08B | `(15.00, 3.00) -> (17.20, 3.60)` | Módulo Congelador/Office | Congelador vertical No-Frost y bancada auxiliar de preparación |
| **MOB-BAN-08** | `BANCADA_COCINA` | PB-08 | `(17.20, 5.20) -> (17.80, 10.40)` | Bancada Santos 5,20m | Fregadero bajo encimera 70 cm, lavavajillas integrable y columnas bajo ventana Este C-03 |
| **MOB-ISL-08** | `ISLA_COCINA` | PB-08 | `(15.15, 6.10) -> (16.15, 9.10)` | Isla Santos 3,00m | Gran isla central con placa Bora Pure y barra para 4 taburetes mirando al Claustro |
| **MOB-ARB-07** | `ARCE_JAPONES` | PB-07 | `(12.00, 7.00) -> (13.20, 8.20)` | Arce Japonés | Acer Palmatum central en claustro ampliado 3,20×3,20 m sobre grava volcánica e Iroko |
| **MOB-TV-10** | `MUEBLE_TV` | PB-10 | `(5.80, 11.00) -> (6.25, 13.80)` | Pantalla 85"–98" Pared Oeste | Panel alistonado acústico de roble y OLED 85"–98" en muro Oeste ciego (escudo a segregada + luz Sur 90°) |
| **MOB-SOF-10** | `SOFA` | PB-10 | `(8.25, 10.90) -> (10.15, 13.90)` | Gran Sofá Chaise Longue | Sofá modular en lino orientado frontalmente hacia pantalla Oeste (3,50 m visual) y abierto a Porche Sur |
| **MOB-MES-10** | `MESITA` | PB-10 | `(6.90, 11.80) -> (7.70, 13.00)` | Mesa Centro 1,20×0,80m | Mesa baja de centro en roble europeo y caliza apomazada |
| **MOB-MES-11** | `MESA_COMEDOR` | PB-11 | `(11.60, 11.20) -> (13.60, 13.60)` | Mesa Comedor 8–10 Pax | Mesa roble macizo 2,40×1,05 m con 8–10 sillas ergonómicas |
| **MOB-BAR-16** | `BARRA_BAR` | PB-16 | `(14.60, 13.30) -> (17.20, 14.00)` | Barra Bar In-Out 2,60m | Barra de servicio con taburetes y ventana guillotina pasaplatos C-09 hacia Porche/Churrasqueira |
| **MOB-VIN-16** | `VINOTECA` | PB-16 | `(17.20, 10.80) -> (17.80, 13.10)` | Vinoteca Santos Cava | Bodega climatizada acristalada multitemperatura y mueble coctelero |
| **MOB-CHU-14** | `CHURRASQUEIRA` | PB-14 | `(16.70, 14.80) -> (17.80, 17.00)` | Churrasqueira Granito 2,20m | Barbacoa de granito silvestre gallego en extremo Sureste con campana y pila exterior |
| **MOB-MES-14** | `MESA_COMEDOR` | PB-14 | `(11.30, 15.10) -> (14.10, 17.00)` | Mesa Exterior Porche | Mesa exterior teca/iroko para 10 comensales bajo techo 3,20 m |
| **MOB-SOF-14** | `SOFA` | PB-14 | `(6.40, 15.10) -> (9.60, 17.00)` | Lounge Porche Sur | Gran sofá exterior modular en L resistente a clima atlántico |
