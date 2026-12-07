# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Parcela 735 m² Santa Cruz (Carretera a las Pedreiras) · Acceso Sur · Garaje Cerrado · B+1

Este documento actúa como el **Master Plan Semántico de Planta Baja (±0,00 m)** (Single Source of Truth) adaptado a la parcela urbana limpia de **`735 m²`** en **Santa Cruz – As Pedreiras (Oleiros)** (`27,25 m` frente Sur a Carretera de Santa Cruz a las Pedreiras · `27,45 m` Oeste · `28,25 m` Este · `25,65 m` Norte):
* **Implantación Bioclimática (Calle al Sur):** La vivienda se retranquea hacia el fondo **Norte** (`≥ 3,20 m` del linde Norte), liberando **`10,00 – 11,20 m` de jardín privado Sur + piscina** frente a la carretera (protegidos por cierre reglamentario de granito + seto alto) y **`~6,30 m` de jardín lateral Este**.
* **Acceso Rodado Recto Suroeste:** Vado en esquina Suroeste (lejos del paso de cebra existente en la esquina Sureste) subiendo en **línea recta perfecta** hasta la **puerta seccional doble orientada al SUR del Garaje Cerrado (`PB-01`)**, sin maniobras y sin invadir el jardín ni la piscina.
* **Ocupación Cerrada PB (`20 %` máx. = `147,00 m²`):** `113,12 m²` vivienda (`11,20 × 10,80 m` menos claustro abierto `2,80 × 2,80 m`) + `30,24 m²` **Garaje Cerrado 2 Coches (`PB-01`)** = **`143,36 m²`** (**`19,50 % ≤ 20,00 %`** ✅).
* **Total Construido Cerrado B+1 (`0,35` máx. = `257,25 m²`):** `143,36 + 101,92` = **`245,28 m²`** (**`0,3337 ≤ 0,3500`** ✅).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB · Parcela 735 m² Santa Cruz)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-01** | Garaje Cerrado 2 Coches + Surf/Bicis | `(0.00, 3.00) -> (5.40, 8.60)` | 5,40 × 5,60 m | 30,24 m² | Sur / Escudo O | Puerta seccional doble al Sur (entrada 100 % recta desde vado SO) + racks surf/bicis + Wallbox VE |
| **PB-02** | Porche Acceso Peatonal (Vuelo) | `(3.90, 8.60) -> (5.40, 10.00)` | 1,50 × 1,40 m | 2,10 m² | Oeste / Sur | Alero volado sin pilar protegiendo puerta pivotante Iroko 1,25 m frente a plazoleta |
| **PB-13** | Mudroom + Lavandería + Sala Técnica | `(5.40, 3.00) -> (9.10, 5.00)` | 3,70 × 2,00 m | 7,40 m² | Norte / Servicio | Paso directo en seco desde Garaje (P-07); banco mudroom, lavadora/secadora, Hidrokit, VMC y CGMP |
| **PB-05** | Despacho / Suite Invitados | `(9.10, 3.00) -> (13.00, 5.80)` | 3,90 × 2,80 m | 10,92 m² | Norte / Claustro | Gran ventana Norte sin reflejos + cristalera panorámica al Patio Claustro; sofá-cama italiano |
| **PB-08B** | Despensa / Office Cocina | `(13.00, 3.00) -> (16.60, 5.00)` | 3,60 × 2,00 m | 7,20 m² | Noreste / Servicio | Estanterías continuas, congelador vertical, puerta exterior servicio Este (P-06) y paso a Cocina |
| **PB-06** | Baño Completo PB (Bisagra) | `(5.40, 5.00) -> (7.90, 7.80)` | 2,50 × 2,80 m | 7,00 m² | Oeste Interior | A 3 pasos de Hall, Despacho y Salón/Porche Sur; ducha walk-in 1,35 m y bajantes agrupadas con PB-13 |
| **PB-04** | Hall / Recibidor Principal | `(5.40, 7.80) -> (7.90, 10.00)` | 2,50 × 2,20 m | 5,50 m² | Oeste / Claustro | Puerta pivotante Iroko Oeste con vista axial hacia Patio Claustro y arce japonés |
| **PB-09** | Galería Pasillo Seguro | `(7.90, 5.00) -> (9.10, 10.00)` | 1,20 × 5,00 m | 6,00 m² | Paso Seguro | Eje limpio de 1,20 m conectando Mudroom, Baño PB, Despacho, Hall y Salón sin cruzar escalera |
| **PB-12** | Escalera Volada Roble (PB↔P1) | `(9.10, 5.80) -> (10.20, 10.00)` | 1,10 × 4,20 m | 4,62 m² | Junto a Claustro | Escultura volada de peldaños de roble pegada al cristal Oeste del claustro; sube hacia Sur |
| **PB-07** | Patio Claustro Abierto | `(10.20, 5.80) -> (13.00, 8.60)` | 2,80 × 2,80 m | 7,84 m² | Núcleo Bioclimático | **100 % abierto al cielo (2,80×2,80 m).** Arce japonés, tarima Iroko y canaleta AISI 316 |
| **PB-07B** | Galería Paso Sur Claustro | `(10.20, 8.60) -> (13.00, 10.00)` | 2,80 × 1,40 m | 3,92 m² | Claustro / Comedor | Paso acristalado cota cero conectando escalera, comedor y cocina |
| **PB-08** | Cocina con Isla Santos Fine | `(13.00, 5.00) -> (16.60, 10.00)` | 3,60 × 5,00 m | 18,00 m² | Este / Patio | Gran isla 2,70×1,00 m con Bora Pure, ventana corrida Este al jardín y eje diáfano a Barra Bar |
| **PB-10** | Salón Principal / Media Living | `(5.40, 10.00) -> (10.20, 13.80)` | 4,80 × 3,80 m | 18,24 m² | Suroeste / Porche | Pantalla 85"–98" en muro Oeste ciego (escudo a carril/vecino Oeste + luz Sur lateral 90°) |
| **PB-11** | Comedor Principal | `(10.20, 10.00) -> (13.00, 13.80)` | 2,80 × 3,80 m | 10,64 m² | Sur / Claustro | Eje 1:1 con Patio Claustro y vista directa al Porche Sur y piscina privada |
| **PB-16** | Barra de Bar / Vinoteca In-Out | `(13.00, 10.00) -> (16.60, 13.80)` | 3,60 × 3,80 m | 13,68 m² | Sureste / Porche | Barra con taburetes, cava vinoteca y ventana guillotina pasaplatos a Porche/Churrasqueira |
| **PB-14** | Porche Sur Techado + Churrasqueira | `(5.40, 13.80) -> (16.60, 16.80)` | 11,20 × 3,00 m | 33,60 m² | Sur / Pradera | Fondo 3,00 m bajo voladizo 1:1 de P1; Churrasqueira de granito al Sureste |
| **PB-15** | Pradera Jardín Privado Sur + Piscina | `(5.40, 16.80) -> (21.50, 26.80)` | 16,10 × 10,00 m | 161,00 m² | Sur / Este | 10–11,2 m libres hasta cierre frontal de carretera Sur; piscina 7,5×3,5 m soleada y privada |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Edificación + Garaje (Norte) | `(0.00, 3.00) -> (16.60, 3.00)` | 16.60 m | -2.40 |
| **C-PB-N1** | `perimetral_parcial` | Garaje Cerrado PB-01 | `(0.00, 3.00) -> (5.40, 3.00)` | 5.40 m | -1.10 |
| **C-PB-N2** | `perimetral_parcial` | Mudroom + Lavandería PB-13 | `(5.40, 3.00) -> (9.10, 3.00)` | 3.70 m | -1.10 |
| **C-PB-N3** | `perimetral_parcial` | Despacho / Suite PB-05 | `(9.10, 3.00) -> (13.00, 3.00)` | 3.90 m | -1.10 |
| **C-PB-N4** | `perimetral_parcial` | Despensa / Office PB-08B | `(13.00, 3.00) -> (16.60, 3.00)` | 3.60 m | -1.10 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Fachada Sur (Vivienda + Porche) | `(5.40, 16.80) -> (16.60, 16.80)` | 11.20 m | 2.00 |
| **C-PB-S1** | `perimetral_parcial` | Salón PB-10 | `(5.40, 16.80) -> (10.20, 16.80)` | 4.80 m | 1.00 |
| **C-PB-S2** | `perimetral_parcial` | Comedor PB-11 | `(10.20, 16.80) -> (13.00, 16.80)` | 2.80 m | 1.00 |
| **C-PB-S3** | `perimetral_parcial` | Barra Bar PB-16 | `(13.00, 16.80) -> (16.60, 16.80)` | 3.60 m | 1.00 |
| **C-PB-O0** | `perimetral_total` | Fondo Total Vivienda + Porche (Oeste) | `(0.00, 3.00) -> (0.00, 16.80)` | 13.80 m | -1.90 |
| **C-PB-O1** | `perimetral_parcial` | Fondo Garaje Cerrado PB-01 | `(0.00, 3.00) -> (0.00, 8.60)` | 5.60 m | -0.85 |
| **C-PB-O2** | `perimetral_parcial` | Vuelo Porche / Hall PB-02 | `(0.00, 8.60) -> (0.00, 10.00)` | 1.40 m | -0.85 |
| **C-PB-O3** | `perimetral_parcial` | Muro Oeste Salón PB-10 | `(5.40, 10.00) -> (5.40, 13.80)` | 3.80 m | -0.85 |
| **C-PB-O4** | `perimetral_parcial` | Fondo Porche Sur PB-14 | `(5.40, 13.80) -> (5.40, 16.80)` | 3.00 m | -0.85 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(16.60, 3.00) -> (16.60, 16.80)` | 13.80 m | 1.90 |
| **C-PB-E1** | `perimetral_parcial` | Despensa PB-08B | `(16.60, 3.00) -> (16.60, 5.00)` | 2.00 m | 0.85 |
| **C-PB-E2** | `perimetral_parcial` | Cocina Santos PB-08 | `(16.60, 5.00) -> (16.60, 10.00)` | 5.00 m | 0.85 |
| **C-PB-E3** | `perimetral_parcial` | Barra Bar PB-16 | `(16.60, 10.00) -> (16.60, 13.80)` | 3.80 m | 0.85 |
| **C-PB-E4** | `perimetral_parcial` | Fondo Porche Sur PB-14 | `(16.60, 13.80) -> (16.60, 16.80)` | 3.00 m | 0.85 |
| **C-PB-I1** | `interior_x` | Ancho Interior Claustro PB-07 | `(10.20, 6.20) -> (13.00, 6.20)` | 2.80 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Claustro PB-07 | `(10.60, 5.80) -> (10.60, 8.60)` | 2.80 m | 0.00 |
| **C-PB-I3** | `interior_x` | Ancho Libre Galería Segura PB-09 | `(7.90, 7.00) -> (9.10, 7.00)` | 1.20 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Cuadros, Puntos de Luz, Tomas y Red

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | PB-13 | `(5.70, 3.40)` | Cuadro General de Mando y Protección + ICT + Switch PoE | CGMP |
| **EL-WB** | `WALLBOX` | PB-01 | `(5.10, 6.00)` | C13 Cargador VE 7,4 kW trifásico/monofásico (muro interior Este garaje) | WB VE |
| **EL-L01** | `LUZ` | PB-01 | `(2.70, 5.80)` | C1 Pantallas LED estancas IP65 + sensor presencia Garaje | L-01 |
| **EL-L02** | `LUZ` | PB-02 | `(4.65, 9.30)` | C1 Downlights IP65 2700K alero Porche Acceso | L-02 |
| **EL-L03** | `LUZ` | PB-13 | `(7.25, 4.00)` | C1 Luminaria LED 4000K Mudroom / Lavandería | L-03 |
| **EL-L04** | `LUZ` | PB-05 | `(11.05, 4.40)` | C1 Downlights DALI 3000K Despacho / Invitados | L-04 |
| **EL-L05** | `LUZ` | PB-08B | `(14.80, 4.00)` | C1 Lineal LED Despensa / Office | L-05 |
| **EL-L06** | `LUZ` | PB-06 | `(6.65, 6.40)` | C1 Downlights IP44 + espejo retroiluminado Baño PB | L-06 |
| **EL-L07** | `LUZ` | PB-04 | `(6.65, 8.90)` | C1 Foso perimetral DALI Hall | L-07 |
| **EL-L08** | `LUZ` | PB-08 | `(14.80, 7.50)` | C1 Luminaria lineal DALI sobre Isla Santos 2,70 m | L-08 |
| **EL-L09** | `LUZ` | PB-10 | `(7.80, 11.90)` | C1 Escena DALI Salón / Pantalla 85"-98" | L-09 |
| **EL-L10** | `LUZ` | PB-11 | `(11.60, 11.90)` | C1 Colgante lineal mesa Comedor | L-10 |
| **EL-L11** | `LUZ` | PB-16 | `(14.80, 11.90)` | C1 Colgantes Barra Bar + LED estantería | L-11 |
| **EL-L12** | `LUZ` | PB-14 | `(11.00, 15.30)` | C1 Downlights IP65 + aplique Churrasqueira Porche Sur | L-12 |
| **EL-S01** | `SCHUKO` | PB-01 | `(0.35, 3.80)` | C2 Tomas estancas IP54 banco herramientas / bicis | S-01 |
| **EL-S02** | `SCHUKO` | PB-13 | `(7.60, 3.30)` | C4 Lavadora + Secadora + bomba condensados | S-02 |
| **EL-S03** | `SCHUKO` | PB-08 | `(16.25, 7.50)` | C5 Tomas encimera Santos + horno + micro + inducción Bora | S-03 |
| **EL-S04** | `SCHUKO` | PB-10 | `(5.65, 11.90)` | C2 Bloque TV 85"-98" (4 Schuko + tubo oculto HDMI) | S-04 |
| **EL-R01** | `RJ45` | PB-05 | `(10.60, 3.30)` | Toma doble RJ45 Cat 6A puesto teletrabajo | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(5.65, 11.30)` | Toma doble RJ45 Cat 6A TV / Home Cinema | RJ45-02 |
| **EL-R03** | `RJ45` | PB-07B | `(11.60, 9.30)` | Punto acceso Wi-Fi 7 PoE techo PB | AP-PB |

---

## 4. Aerotermia y Ventilación VMC (`layer-aerotermia`)

### 4.1 Equipos y Bocas PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HIDRO** | `HIDROKIT` | PB-13 | `(6.50, 3.45)` | Aerotermia 10 kW + ACS 250 L | Bomba calor aire-agua alta eficiencia |
| **CL-VMC** | `VMC_EQUIPO` | PB-13 | `(7.80, 3.45)` | Zehnder ComfoAir Q450 | Recuperador entálpico >90 % |
| **CL-PAT** | `PATINILLO_CLIMA` | PB-13 | `(8.75, 4.65)` | Montante vertical PB ↔ P1 | Conductos VMC + impulsión SR + bajantes |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(11.05, 5.10)` | +35 m³/h | Impulsión Despacho / Invitados |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(7.80, 10.90)` | +60 m³/h | Impulsión Salón Principal |
| **VMC-I03** | `VMC_IMPULSION` | PB-11 | `(11.60, 10.90)` | +45 m³/h | Impulsión Comedor Principal |
| **VMC-E01** | `VMC_EXTRACCION` | PB-13 | `(8.20, 4.30)` | -35 m³/h | Extracción Mudroom / Lavandería |
| **VMC-E02** | `VMC_EXTRACCION` | PB-06 | `(6.65, 5.70)` | -45 m³/h | Extracción Baño PB |
| **VMC-E03** | `VMC_EXTRACCION` | PB-08 | `(14.80, 6.20)` | -60 m³/h | Extracción Cocina Santos |

---

## 5. Suelo Radiante (`layer-suelo-radiante`)

### 5.1 Colector y Circuitos PEX-a PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL** | `COLECTOR_SR` | PB-13 | `(8.40, 4.70)` | Colector PB 8 circuitos equilibrados | COL-PB |

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-01** | PB-05 | `(9.30, 3.20) -> (12.80, 5.60)` | 15 | `general` | 64 m |
| **SR-02** | PB-06 | `(5.60, 5.20) -> (7.70, 7.60)` | 10 | `bano` | 50 m |
| **SR-03** | PB-04 | `(5.60, 8.00) -> (8.90, 9.80)` | 15 | `general` | 48 m |
| **SR-04** | PB-08 | `(13.20, 5.20) -> (16.40, 9.80)` | 15 | `general` | 96 m |
| **SR-05** | PB-10 | `(5.60, 10.20) -> (10.00, 12.90)` | 15 | `general` | 82 m |
| **SR-06** | PB-11 | `(10.20, 10.20) -> (12.90, 12.90)` | 15 | `general` | 54 m |
| **SR-07** | PB-16 | `(13.10, 10.20) -> (16.40, 12.90)` | 15 | `general` | 62 m |
| **SR-08V** | PB-10 | `(5.60, 13.00) -> (16.40, 13.65)` | 10 | `ventanal` | 76 m |

---

## 6. Carpinterías, Puertas y Ventanas (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-01** | `VANO_DIAFANO` | Hall PB-04 ↔ Galería PB-09 | `(7.90, 8.00) -> (7.90, 9.90)` | Vista axial directa al Claustro |
| **VD-02** | `VANO_DIAFANO` | Galería PB-09 ↔ Salón PB-10 | `(7.90, 10.00) -> (9.10, 10.00)` | Paso fluido 1,20 m sin puerta |
| **VD-03** | `VANO_DIAFANO` | Galería Sur PB-07B ↔ Comedor PB-11 | `(10.20, 10.00) -> (13.00, 10.00)` | Conexión diáfana Claustro-Comedor |
| **VD-04** | `VANO_DIAFANO` | Cocina PB-08 ↔ Barra Bar PB-16 | `(13.00, 10.00) -> (16.60, 10.00)` | Eje continuo Cocina-Bar |
| **VD-05** | `VANO_DIAFANO` | Salón PB-10 ↔ Comedor PB-11 | `(10.20, 10.00) -> (10.20, 13.80)` | Espacio diáfano Sur 42,56 m² |
| **VD-06** | `VANO_DIAFANO` | Comedor PB-11 ↔ Barra Bar PB-16 | `(13.00, 10.00) -> (13.00, 13.80)` | Espacio diáfano Sur 42,56 m² |
| **P-01** | `PUERTA_PIVOTANTE` | Porche Acceso PB-02 -> Hall PB-04 | `(5.40, 8.70) -> (5.40, 9.95)` | Puerta pivotante Iroko 1,25 m (+X) |
| **P-02** | `PUERTA_BATIENTE` | Galería PB-09 -> Mudroom PB-13 | `(8.05, 5.00) -> (8.95, 5.00)` | Batiente enrasada 0,90 m (-Y) |
| **P-03** | `PUERTA_CORREDERA` | Galería PB-09 -> Despacho PB-05 | `(9.10, 5.05) -> (9.10, 5.75)` | Corredera embutida 0,70–0,85 m |
| **P-04** | `PUERTA_BATIENTE` | Galería PB-09 -> Baño PB-06 | `(7.90, 6.75) -> (7.90, 7.60)` | Batiente enrasada 0,85 m (-X) |
| **P-05** | `PUERTA_CORREDERA` | Cocina PB-08 -> Despensa PB-08B | `(13.90, 5.00) -> (14.80, 5.00)` | Corredera embutida 0,90 m |
| **P-06** | `PUERTA_BATIENTE` | Despensa PB-08B -> Jardín Este | `(16.60, 3.60) -> (16.60, 4.50)` | Puerta servicio Este 0,90 m (+X) |
| **P-07** | `PUERTA_BATIENTE` | Garaje PB-01 -> Mudroom PB-13 | `(5.40, 3.80) -> (5.40, 4.70)` | Cortafuegos EI2-45 acceso en seco (+X) |
| **P-08** | `VENTANAL_CORREDERA` | Puerta Seccional Doble Sur Garaje PB-01 | `(0.45, 8.60) -> (4.95, 8.60)` | Seccional motorizada RAL 9005 4,50 m (entrada recta Sur) |
| **C-01** | `VENTANA` | Ventana Norte Mudroom PB-13 | `(6.50, 3.00) -> (8.10, 3.00)` | Cortizo RPT 1,60 m |
| **C-02** | `VENTANA` | Ventana Norte Despacho PB-05 | `(9.80, 3.00) -> (12.30, 3.00)` | Ventana horizontal 2,50 m luz Norte |
| **C-03** | `VENTANA` | Ventana Corrida Este Cocina PB-08 | `(16.60, 5.80) -> (16.60, 9.20)` | Ventana horizontal 3,40 m sobre bancada |
| **C-04** | `VENTANAL_FIJO` | Cristalera Claustro Norte (Despacho) | `(10.40, 5.80) -> (12.80, 5.80)` | Fijo triple vidrio hacia arce japonés |
| **C-05** | `VENTANAL_FIJO` | Cristalera Claustro Oeste (Escalera) | `(10.20, 6.00) -> (10.20, 8.40)` | Fijo vertical triple vidrio junto a peldaños |
| **C-06** | `VENTANAL_CORREDERA` | Corredera Claustro Sur (PB-07B) | `(10.40, 8.60) -> (12.80, 8.60)` | Salida cota cero a tarima Claustro |
| **C-07** | `VENTANAL_FIJO` | Cristalera Claustro Este (Cocina) | `(13.00, 6.00) -> (13.00, 8.40)` | Vistas directas desde Isla Santos |
| **C-08** | `VENTANAL_CORREDERA` | Gran Corredera Sur Salón + Comedor | `(5.80, 13.80) -> (12.80, 13.80)` | Cor Vision Plus 7,00 m hacia Porche Sur |
| **C-09** | `VENTANAL_CORREDERA` | Ventana Guillotina Pasaplatos Barra Bar | `(13.60, 13.80) -> (16.10, 13.80)` | Conexión In-Out Barra ↔ Porche/Churrasqueira |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Coordenadas (X1, Y1) a (X2, Y2) | Elemento / Dimensión | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-C1** | `COCHE` | PB-01 | `(0.45, 3.55) -> (2.35, 8.05)` | Coche 1 (Oeste) | Entrada recta desde calle Sur |
| **MOB-C2** | `COCHE` | PB-01 | `(2.95, 3.55) -> (4.85, 8.05)` | Coche 2 (VE) | Entrada recta Sur junto a Wallbox VE |
| **MOB-RACK-01** | `ARMARIO` | PB-01 | `(0.40, 3.00) -> (4.80, 3.40)` | Racks Surf/Bicis | Pared Norte garaje (tablas + bicis + carga) |
| **MOB-BAN-13** | `BANCO` | PB-13 | `(5.50, 4.45) -> (7.10, 4.95)` | Banco Mudroom | Calzado y abrigos al entrar del garaje |
| **MOB-LAV-13** | `LAVADORA_SECADORA` | PB-13 | `(7.25, 3.05) -> (8.45, 3.70)` | Lav. + Sec. | Torre lavado + encimera doblado |
| **MOB-ESC-05** | `ESCRITORIO` | PB-05 | `(9.60, 3.15) -> (11.60, 3.90)` | Escritorio 2,00m | Puesto teletrabajo bajo ventana Norte |
| **MOB-SOF-05** | `SOFA` | PB-05 | `(10.00, 4.65) -> (12.20, 5.65)` | Sofá-Cama Italiano | Convertible en dormitorio completo PB |
| **MOB-ARM-05** | `ARMARIO` | PB-05 | `(12.40, 3.10) -> (13.00, 4.90)` | Armario 1,80m | Armario empotrado invitados |
| **MOB-DUC-06** | `DUCHA_WALK_IN` | PB-06 | `(5.40, 5.00) -> (6.75, 5.95)` | Ducha 1,35m | Plato cota cero porcelánico C3 |
| **MOB-MAM-06** | `MAMPARA` | PB-06 | `(6.75, 5.00) -> (6.75, 5.95)` | Mampara | Vidrio fijo templado 8 mm |
| **MOB-LAV-06** | `LAVABO` | PB-06 | `(5.40, 6.20) -> (6.05, 7.60)` | Lavabo 1,40m | Mueble suspendido roble |
| **MOB-INO-06** | `INODORO_SUSPENDIDO` | PB-06 | `(7.05, 5.05) -> (7.80, 5.75)` | WC | Geberit suspendido |
| **MOB-ARM-04** | `ARMARIO` | PB-04 | `(5.50, 7.85) -> (7.30, 8.40)` | Gabanero 1,80m | Armario oculto enrasado en Hall |
| **MOB-ARB-07** | `ARBOL` | PB-07 | `(11.10, 6.70) -> (12.10, 7.70)` | Acer Palmatum | Arce japonés central sobre tarima Iroko |
| **MOB-DES-08B** | `BANCADA_COCINA` | PB-08B | `(13.10, 3.05) -> (16.50, 3.60)` | Estantería Despensa | Congelador vertical + almacenaje continuo |
| **MOB-BAN-08** | `BANCADA_COCINA` | PB-08 | `(15.95, 5.10) -> (16.60, 9.70)` | Bancada Santos 4,6m | Fregadero, lavavajillas y columnas |
| **MOB-ISL-08** | `ISLA_COCINA` | PB-08 | `(13.70, 6.10) -> (14.70, 8.80)` | Isla Santos 2,70m | Dekton + placa Bora Pure + taburetes |
| **MOB-TV-10** | `MUEBLE_TV` | PB-10 | `(5.40, 10.60) -> (5.90, 13.10)` | Pantalla 85"-98" | Muro acústico ciego Oeste (luz Sur lateral 90°) |
| **MOB-SOF-10** | `SOFA` | PB-10 | `(8.00, 10.50) -> (9.65, 13.20)` | Sofá Modular L | Orientado a pantalla Oeste y vistas Sur |
| **MOB-MES-10** | `MESITA` | PB-10 | `(6.65, 11.20) -> (7.45, 12.50)` | Mesa Centro | Roble natural |
| **MOB-COM-11** | `MESA_COMEDOR` | PB-11 | `(10.70, 10.60) -> (12.50, 13.10)` | Comedor 8-10 Pax | Eje visual directo Claustro ↔ Porche Sur |
| **MOB-BAR-16** | `BARRA_BAR` | PB-16 | `(13.50, 12.60) -> (16.20, 13.45)` | Barra Bar In-Out | Vinoteca + pasaplatos guillotina al Porche |
| **MOB-EXT-14** | `MESA_COMEDOR` | PB-14 | `(8.60, 14.50) -> (12.20, 15.90)` | Comedor Porche 10 Pax | Bajo voladizo 3,00 m |
| **MOB-CHU-14** | `CHURRASQUEIRA` | PB-14 | `(15.50, 14.10) -> (16.55, 16.30)` | Churrasqueira Granito | Parrilla de granito gallego + fregadero exterior |
| **MOB-PIS-15** | `PISCINA` | PB-15 | `(9.60, 19.30) -> (17.10, 22.80)` | Piscina 7,5×3,5m | Salina soleada protegida de la carretera Sur |
