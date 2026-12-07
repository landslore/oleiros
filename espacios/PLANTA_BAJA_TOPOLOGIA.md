# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Parcela 735 m² Santa Cruz (Opción 2: Casa Pasante · Acceso Sur · Refugio Trasero Norte)

Este documento actúa como el **Master Plan Semántico de Planta Baja (±0,00 m)** (Single Source of Truth) para la **Opción 2** sobre la parcela de **`735 m²`** en **Carretera de Santa Cruz a las Pedreiras (Oleiros)**:
* **Acceso Sur directo en `5 m`:** Garaje Cerrado 2 coches (`PB-01`, `30,24 m²`) en esquina Suroeste (vado lejos del paso de cebra SE) + Porche Entrada Sur (`PB-02`) con puerta pivotante de Iroko entrando al Hall (`PB-04`).
* **Corazón Bioclimático Pasante:** Patio Claustro (`PB-07`, `2,80 × 2,80 m`) **abierto al Sur bajo la U de Planta Alta**, metiendo el sol de invierno directo al Comedor (`PB-11`) y al Salón (`PB-10`).
* **Refugio Privado 100 % Trasero (Norte):** Salón TV 85"–98" (muro Oeste ciego), Comedor Pasante y Barra Bar In-Out (`42,56 m²`) abiertos al **Porche-Refugio Norte (`33,60 m²`)**, Churrasqueira Noreste y **Pradera + Piscina Norte** — totalmente aislados acústica y visualmente de la carretera Sur.
* **Ocupación Cerrada PB (`20 %` máx. = `147,00 m²`):** `113,12 m²` vivienda + `30,24 m²` Garaje Cerrado = **`143,36 m²`** (**`19,50 % ≤ 20,00 %`** ✅).
* **Total Construido Cerrado B+1 (`0,35` máx. = `257,25 m²`):** `143,36 + 101,92` = **`245,28 m²`** (**`0,3337 ≤ 0,3500`** ✅).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB · Opción 2 Santa Cruz 735 m²)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-15** | Pradera Refugio Trasero Norte + Piscina | `(0.00, 1.50) -> (19.50, 9.80)` | 19,50 × 8,30 m | 161,85 m² | Norte / Este | Jardín 100 % privado tras la casa mirando a pradera abierta; piscina 7,5×3,5 m soleada en verano |
| **PB-14** | Porche-Refugio Trasero Norte + Churrasq. | `(5.40, 9.80) -> (16.60, 12.80)` | 11,20 × 3,00 m | 33,60 m² | Norte / Secreto | Bajo voladizo 1:1 de P1; 100 % oculto y silencioso frente a la carretera Sur; Churrasqueira NE |
| **PB-10** | Salón Principal / Media Living | `(5.40, 12.80) -> (10.20, 16.60)` | 4,80 × 3,80 m | 18,24 m² | Noroeste / Pasante | Pantalla 85"–98" en muro Oeste ciego (escudo vecino O + luz Norte uniforme + sol desde claustro) |
| **PB-11** | Comedor Principal (Pasante) | `(10.20, 12.80) -> (13.00, 16.60)` | 2,80 × 3,80 m | 10,64 m² | Norte ↔ Claustro S | Eje 100 % pasante conectando el Porche-Refugio Norte con el Patio Claustro Soleado Sur |
| **PB-16** | Barra de Bar / Vinoteca In-Out | `(13.00, 12.80) -> (16.60, 16.60)` | 3,60 × 3,80 m | 13,68 m² | Noreste / Porche | Barra con taburetes, cava vinoteca y ventana guillotina pasaplatos a Porche/Churrasqueira NE |
| **PB-06** | Baño Completo PB (Bisagra) | `(5.40, 16.60) -> (7.90, 19.00)` | 2,50 × 2,40 m | 6,00 m² | Oeste Interior | A 2 pasos del Salón y Porche/Piscina Norte; ducha walk-in 1,35 m y bajantes agrupadas con PB-13 |
| **PB-13** | Mudroom + Lavandería + Sala Técnica | `(5.40, 19.00) -> (7.90, 21.60)` | 2,50 × 2,60 m | 6,50 m² | Oeste / Servicio | **Acceso 100 % en seco desde Garaje (P-07)**; banco mudroom, lavadora/secadora, Hidrokit, VMC y CGMP |
| **PB-04** | Hall / Recibidor Principal (Acceso Sur) | `(5.40, 21.60) -> (9.10, 23.60)` | 3,70 × 2,00 m | 7,40 m² | Sur / Llegada | Puerta pivotante Iroko 1,25 m en fachada Sur (P-01) + armario gabanero + vista al interior |
| **PB-09** | Galería Pasillo Seguro | `(7.90, 16.60) -> (9.10, 21.60)` | 1,20 × 5,00 m | 6,00 m² | Paso Seguro | Eje recto de 1,20 m conectando Hall Sur, Despacho, Mudroom, Baño PB y Salón sin cruzar escalera |
| **PB-12** | Escalera Volada Roble (PB↔P1) | `(9.10, 16.60) -> (10.20, 20.80)` | 1,10 × 4,20 m | 4,62 m² | Junto a Claustro | Escultura volada de peldaños de roble pegada al cristal Oeste del Claustro; sube hacia Norte |
| **PB-07B** | Galería Paso Norte Claustro | `(10.20, 16.60) -> (13.00, 18.00)` | 2,80 × 1,40 m | 3,92 m² | Claustro / Comedor | Paso acristalado cota cero conectando Escalera, Comedor y Cocina frente al arce japonés |
| **PB-07** | Patio Claustro Abierto (Bajo U Sur) | `(10.20, 18.00) -> (13.00, 20.80)` | 2,80 × 2,80 m | 7,84 m² | Núcleo Solar Sur | **100 % abierto al cielo y a la U Sur de P1 (2,80×2,80 m).** Arce japonés y tarima Iroko |
| **PB-05** | Despacho / Suite Invitados (1 Pl. Sur) | `(9.10, 20.80) -> (13.00, 23.60)` | 3,90 × 2,80 m | 10,92 m² | Sur / Claustro | **Volumen bajo (1 planta) bajo la U abierta al Sur**; celosía Iroko a calle + cristalera al Claustro |
| **PB-08** | Cocina con Isla Santos Fine | `(13.00, 16.60) -> (16.60, 21.60)` | 3,60 × 5,00 m | 18,00 m² | Este / Claustro | Gran isla 2,70×1,00 m con Bora Pure mirando al Claustro, ventana corrida Este al jardín y eje a Bar |
| **PB-08B** | Despensa / Office Cocina | `(13.00, 21.60) -> (16.60, 23.60)` | 3,60 × 2,00 m | 7,20 m² | Sureste / Servicio | Estanterías continuas, congelador vertical, puerta servicio Este (P-06) y filtro hacia fachada Sur |
| **PB-01** | Garaje Cerrado 2 Coches + Surf/Bicis | `(0.00, 18.00) -> (5.40, 23.60)` | 5,40 × 5,60 m | 30,24 m² | Sur / Escudo O | Puerta seccional doble Sur (acceso recto en 5 m desde vado SO) + cubierta vegetal + Wallbox VE |
| **PB-02** | Porche Entrada Peatonal Sur (Vuelo) | `(5.40, 23.60) -> (8.40, 24.80)` | 3,00 × 1,20 m | 3,60 m² | Sur / Calle | Alero arquitectónico Iroko protegiendo la entrada peatonal desde el jardín filtro Sur |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Fachada Norte (Porche-Refugio) | `(5.40, 9.80) -> (16.60, 9.80)` | 11.20 m | -2.10 |
| **C-PB-N1** | `perimetral_parcial` | Salón PB-10 | `(5.40, 9.80) -> (10.20, 9.80)` | 4.80 m | -1.00 |
| **C-PB-N2** | `perimetral_parcial` | Comedor PB-11 | `(10.20, 9.80) -> (13.00, 9.80)` | 2.80 m | -1.00 |
| **C-PB-N3** | `perimetral_parcial` | Barra Bar PB-16 | `(13.00, 9.80) -> (16.60, 9.80)` | 3.60 m | -1.00 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Fachada Sur (Garaje + Vivienda) | `(0.00, 23.60) -> (16.60, 23.60)` | 16.60 m | 2.60 |
| **C-PB-S1** | `perimetral_parcial` | Garaje Cerrado PB-01 | `(0.00, 23.60) -> (5.40, 23.60)` | 5.40 m | 1.50 |
| **C-PB-S2** | `perimetral_parcial` | Hall Sur PB-04 | `(5.40, 23.60) -> (9.10, 23.60)` | 3.70 m | 1.50 |
| **C-PB-S3** | `perimetral_parcial` | Despacho 1 Pl. Sur PB-05 | `(9.10, 23.60) -> (13.00, 23.60)` | 3.90 m | 1.50 |
| **C-PB-S4** | `perimetral_parcial` | Despensa PB-08B | `(13.00, 23.60) -> (16.60, 23.60)` | 3.60 m | 1.50 |
| **C-PB-O0** | `perimetral_total` | Fondo Total Vivienda + Porche Norte (Oeste) | `(0.00, 9.80) -> (0.00, 23.60)` | 13.80 m | -1.90 |
| **C-PB-O1** | `perimetral_parcial` | Porche-Refugio Norte PB-14 | `(5.40, 9.80) -> (5.40, 12.80)` | 3.00 m | -0.85 |
| **C-PB-O2** | `perimetral_parcial` | Muro Oeste Salón PB-10 | `(5.40, 12.80) -> (5.40, 16.60)` | 3.80 m | -0.85 |
| **C-PB-O3** | `perimetral_parcial` | Fondo Garaje Cerrado PB-01 | `(0.00, 18.00) -> (0.00, 23.60)` | 5.60 m | -0.85 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(16.60, 9.80) -> (16.60, 23.60)` | 13.80 m | 1.90 |
| **C-PB-E1** | `perimetral_parcial` | Porche-Refugio Norte PB-14 | `(16.60, 9.80) -> (16.60, 12.80)` | 3.00 m | 0.85 |
| **C-PB-E2** | `perimetral_parcial` | Barra Bar PB-16 | `(16.60, 12.80) -> (16.60, 16.60)` | 3.80 m | 0.85 |
| **C-PB-E3** | `perimetral_parcial` | Cocina Santos PB-08 | `(16.60, 16.60) -> (16.60, 21.60)` | 5.00 m | 0.85 |
| **C-PB-E4** | `perimetral_parcial` | Despensa PB-08B | `(16.60, 21.60) -> (16.60, 23.60)` | 2.00 m | 0.85 |
| **C-PB-I1** | `interior_x` | Ancho Interior Claustro PB-07 | `(10.20, 18.45) -> (13.00, 18.45)` | 2.80 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Claustro PB-07 | `(10.60, 18.00) -> (10.60, 20.80)` | 2.80 m | 0.00 |
| **C-PB-I3** | `interior_x` | Ancho Libre Galería Segura PB-09 | `(7.90, 19.60) -> (9.10, 19.60)` | 1.20 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Cuadros, Puntos de Luz, Tomas y Red PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | PB-13 | `(5.70, 21.25)` | Cuadro General de Mando y Protección + ICT + Switch PoE | CGMP |
| **EL-WB** | `WALLBOX` | PB-01 | `(5.10, 21.00)` | C13 Cargador VE 7,4 kW (muro interior Este garaje) | WB VE |
| **EL-L01** | `LUZ` | PB-01 | `(2.70, 20.80)` | C1 Pantallas LED estancas IP65 + sensor presencia Garaje | L-01 |
| **EL-L02** | `LUZ` | PB-02 | `(6.90, 24.20)` | C1 Downlights IP65 2700K alero Entrada Sur | L-02 |
| **EL-L03** | `LUZ` | PB-13 | `(6.65, 20.30)` | C1 Luminaria LED 4000K Mudroom / Lavandería | L-03 |
| **EL-L04** | `LUZ` | PB-05 | `(11.05, 22.20)` | C1 Downlights DALI 3000K Despacho / Invitados | L-04 |
| **EL-L05** | `LUZ` | PB-08B | `(14.80, 22.60)` | C1 Lineal LED Despensa / Office | L-05 |
| **EL-L06** | `LUZ` | PB-06 | `(6.65, 17.80)` | C1 Downlights IP44 + espejo retroiluminado Baño PB | L-06 |
| **EL-L07** | `LUZ` | PB-04 | `(7.25, 22.60)` | C1 Foso perimetral DALI Hall Sur | L-07 |
| **EL-L08** | `LUZ` | PB-08 | `(14.80, 19.10)` | C1 Luminaria lineal DALI sobre Isla Santos 2,70 m | L-08 |
| **EL-L09** | `LUZ` | PB-10 | `(7.80, 14.70)` | C1 Escena DALI Salón / Pantalla 85"-98" | L-09 |
| **EL-L10** | `LUZ` | PB-11 | `(11.60, 14.70)` | C1 Colgante lineal mesa Comedor Pasante | L-10 |
| **EL-L11** | `LUZ` | PB-16 | `(14.80, 14.70)` | C1 Colgantes Barra Bar + LED estantería | L-11 |
| **EL-L12** | `LUZ` | PB-14 | `(11.00, 11.30)` | C1 Downlights IP65 + aplique Churrasqueira Porche Norte | L-12 |
| **EL-S01** | `SCHUKO` | PB-01 | `(0.35, 18.80)` | C2 Tomas estancas IP54 banco herramientas / bicis | S-01 |
| **EL-S02** | `SCHUKO` | PB-13 | `(7.50, 21.20)` | C4 Lavadora + Secadora + bomba condensados | S-02 |
| **EL-S03** | `SCHUKO` | PB-08 | `(16.25, 19.10)` | C5 Tomas encimera Santos + horno + inducción Bora | S-03 |
| **EL-S04** | `SCHUKO` | PB-10 | `(5.65, 14.70)` | C2 Bloque TV 85"-98" (4 Schuko + tubo oculto HDMI) | S-04 |
| **EL-R01** | `RJ45` | PB-05 | `(10.60, 23.25)` | Toma doble RJ45 Cat 6A puesto teletrabajo | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(5.65, 15.30)` | Toma doble RJ45 Cat 6A TV / Home Cinema | RJ45-02 |
| **EL-R03** | `RJ45` | PB-07B | `(11.60, 17.30)` | Punto acceso Wi-Fi 7 PoE techo PB | AP-PB |

---

## 4. Aerotermia y Ventilación VMC (`layer-aerotermia`)

### 4.1 Equipos y Bocas PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HIDRO** | `HIDROKIT` | PB-13 | `(5.95, 19.45)` | Aerotermia 10 kW + ACS 250 L | Bomba calor aire-agua alta eficiencia |
| **CL-VMC** | `VMC_EQUIPO` | PB-13 | `(7.10, 19.45)` | Zehnder ComfoAir Q450 | Recuperador entálpico >90 % |
| **CL-PAT** | `PATINILLO_CLIMA` | PB-13 | `(7.55, 20.15)` | Montante vertical PB ↔ P1 | Conductos VMC + impulsión SR + bajantes |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(11.05, 21.50)` | +35 m³/h | Impulsión Despacho / Invitados |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(7.80, 15.70)` | +60 m³/h | Impulsión Salón Principal |
| **VMC-I03** | `VMC_IMPULSION` | PB-11 | `(11.60, 15.70)` | +45 m³/h | Impulsión Comedor Principal |
| **VMC-E01** | `VMC_EXTRACCION` | PB-13 | `(6.65, 20.80)` | -35 m³/h | Extracción Mudroom / Lavandería |
| **VMC-E02** | `VMC_EXTRACCION` | PB-06 | `(6.65, 18.40)` | -45 m³/h | Extracción Baño PB |
| **VMC-E03** | `VMC_EXTRACCION` | PB-08 | `(14.80, 20.30)` | -60 m³/h | Extracción Cocina Santos |

---

## 5. Suelo Radiante (`layer-suelo-radiante`)

### 5.1 Colector y Circuitos PEX-a PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL** | `COLECTOR_SR` | PB-13 | `(7.45, 20.90)` | Colector PB 8 circuitos equilibrados | COL-PB |

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-01** | PB-05 | `(9.30, 21.00) -> (12.80, 23.40)` | 15 | `general` | 64 m |
| **SR-02** | PB-06 | `(5.60, 16.80) -> (7.70, 18.80)` | 10 | `bano` | 48 m |
| **SR-03** | PB-04 | `(5.60, 21.80) -> (8.90, 23.40)` | 15 | `general` | 44 m |
| **SR-04** | PB-08 | `(13.20, 16.80) -> (16.40, 21.40)` | 15 | `general` | 96 m |
| **SR-05** | PB-10 | `(5.60, 13.70) -> (10.00, 16.40)` | 15 | `general` | 82 m |
| **SR-06** | PB-11 | `(10.20, 13.70) -> (12.90, 16.40)` | 15 | `general` | 54 m |
| **SR-07** | PB-16 | `(13.10, 13.70) -> (16.40, 16.40)` | 15 | `general` | 62 m |
| **SR-08V** | PB-10 | `(5.60, 12.95) -> (16.40, 13.60)` | 10 | `ventanal` | 76 m |

---

## 6. Carpinterías, Puertas y Ventanas (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-01** | `VANO_DIAFANO` | Hall PB-04 ↔ Galería PB-09 | `(7.90, 21.60) -> (9.10, 21.60)` | Paso abierto 1,20 m desde Hall Sur |
| **VD-02** | `VANO_DIAFANO` | Galería PB-09 ↔ Salón PB-10 | `(7.90, 16.60) -> (9.10, 16.60)` | Paso fluido 1,20 m al Salón Norte |
| **VD-03** | `VANO_DIAFANO` | Galería Norte PB-07B ↔ Comedor PB-11 | `(10.20, 16.60) -> (13.00, 16.60)` | Conexión diáfana Claustro-Comedor |
| **VD-04** | `VANO_DIAFANO` | Cocina PB-08 ↔ Barra Bar PB-16 | `(13.00, 16.60) -> (16.60, 16.60)` | Eje continuo Cocina-Bar |
| **VD-05** | `VANO_DIAFANO` | Salón PB-10 ↔ Comedor PB-11 | `(10.20, 12.80) -> (10.20, 16.60)` | Espacio diáfano Norte 42,56 m² |
| **VD-06** | `VANO_DIAFANO` | Comedor PB-11 ↔ Barra Bar PB-16 | `(13.00, 12.80) -> (13.00, 16.60)` | Espacio diáfano Norte 42,56 m² |
| **P-01** | `PUERTA_PIVOTANTE` | Porche Entrada Sur PB-02 -> Hall PB-04 | `(6.20, 23.60) -> (7.45, 23.60)` | Puerta pivotante Iroko 1,25 m (-Y) |
| **P-02** | `PUERTA_BATIENTE` | Galería PB-09 -> Mudroom PB-13 | `(7.90, 20.40) -> (7.90, 21.30)` | Batiente enrasada 0,90 m (-X) |
| **P-03** | `PUERTA_CORREDERA` | Galería PB-09 -> Despacho PB-05 | `(9.10, 20.85) -> (9.10, 21.55)` | Corredera embutida 0,70–0,85 m |
| **P-04** | `PUERTA_BATIENTE` | Galería PB-09 -> Baño PB-06 | `(7.90, 16.85) -> (7.90, 17.70)` | Batiente enrasada 0,85 m (-X) |
| **P-05** | `PUERTA_CORREDERA` | Cocina PB-08 -> Despensa PB-08B | `(13.90, 21.60) -> (14.80, 21.60)` | Corredera embutida 0,90 m |
| **P-06** | `PUERTA_BATIENTE` | Despensa PB-08B -> Jardín Este | `(16.60, 22.10) -> (16.60, 23.00)` | Puerta servicio Este 0,90 m (+X) |
| **P-07** | `PUERTA_BATIENTE` | Garaje PB-01 -> Mudroom PB-13 | `(5.40, 19.80) -> (5.40, 20.70)` | Cortafuegos EI2-45 acceso en seco (+X) |
| **P-08** | `VENTANAL_CORREDERA` | Puerta Seccional Doble Sur Garaje PB-01 | `(0.45, 23.60) -> (4.95, 23.60)` | Seccional motorizada RAL 9005 4,50 m (acceso directo 5 m) |
| **C-02** | `VENTANA` | Ventana Sur con Celosía Iroko Despacho PB-05 | `(9.80, 23.60) -> (12.30, 23.60)` | Cortizo RPT 2,50 m + lamas Iroko privacidad |
| **C-03** | `VENTANA` | Ventana Corrida Este Cocina PB-08 | `(16.60, 17.40) -> (16.60, 20.80)` | Ventana horizontal 3,40 m sobre bancada al jardín Este |
| **C-04** | `VENTANAL_FIJO` | Cristalera Claustro Sur (Despacho) | `(10.40, 20.80) -> (12.80, 20.80)` | Fijo triple vidrio hacia arce japonés |
| **C-05** | `VENTANAL_FIJO` | Cristalera Claustro Oeste (Escalera) | `(10.20, 18.20) -> (10.20, 20.60)` | Fijo vertical triple vidrio junto a peldaños |
| **C-06** | `VENTANAL_CORREDERA` | Corredera Claustro Norte (PB-07B) | `(10.40, 18.00) -> (12.80, 18.00)` | Salida cota cero al Claustro + entrada sol Sur |
| **C-07** | `VENTANAL_FIJO` | Cristalera Claustro Este (Cocina) | `(13.00, 18.20) -> (13.00, 20.60)` | Vistas directas desde Isla Santos al arce |
| **C-08** | `VENTANAL_CORREDERA` | Gran Corredera Norte Salón + Comedor | `(5.80, 12.80) -> (12.80, 12.80)` | Cor Vision Plus 7,00 m hacia Porche-Refugio Norte |
| **C-09** | `VENTANAL_CORREDERA` | Ventana Guillotina Pasaplatos Barra Bar | `(13.60, 12.80) -> (16.10, 12.80)` | Conexión In-Out Barra ↔ Porche/Churrasqueira NE |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Coordenadas (X1, Y1) a (X2, Y2) | Elemento / Dimensión | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-PIS-15** | `PISCINA` | PB-15 | `(7.50, 3.00) -> (15.00, 6.50)` | Piscina 7,5×3,5m | Salina tras la casa (100 % privada · sol pleno verano) |
| **MOB-EXT-14** | `MESA_COMEDOR` | PB-14 | `(8.60, 10.70) -> (12.20, 12.10)` | Comedor Porche 10 Pax | Porche-Refugio Norte 3,00 m |
| **MOB-CHU-14** | `CHURRASQUEIRA` | PB-14 | `(15.50, 10.30) -> (16.55, 12.50)` | Churrasqueira Granito | Parrilla de granito gallego + fregadero NE |
| **MOB-TV-10** | `MUEBLE_TV` | PB-10 | `(5.40, 13.50) -> (5.90, 16.00)` | Pantalla 85"-98" | Muro acústico ciego Oeste (luz Norte uniforme) |
| **MOB-SOF-10** | `SOFA` | PB-10 | `(8.00, 13.40) -> (9.65, 16.10)` | Sofá Modular L | Orientado a pantalla Oeste y vistas Refugio Norte |
| **MOB-MES-10** | `MESITA` | PB-10 | `(6.65, 14.10) -> (7.45, 15.40)` | Mesa Centro | Roble natural |
| **MOB-COM-11** | `MESA_COMEDOR` | PB-11 | `(10.70, 13.50) -> (12.50, 16.00)` | Comedor 8-10 Pax | Eje visual directo Porche Norte ↔ Claustro Sur |
| **MOB-BAR-16** | `BARRA_BAR` | PB-16 | `(13.50, 13.15) -> (16.20, 14.00)` | Barra Bar In-Out | Vinoteca + pasaplatos guillotina al Porche NE |
| **MOB-DUC-06** | `DUCHA_WALK_IN` | PB-06 | `(5.40, 16.60) -> (6.75, 17.50)` | Ducha 1,35m | Plato cota cero porcelánico C3 |
| **MOB-MAM-06** | `MAMPARA` | PB-06 | `(6.75, 16.60) -> (6.75, 17.50)` | Mampara | Vidrio fijo templado 8 mm |
| **MOB-LAV-06** | `LAVABO` | PB-06 | `(5.40, 17.75) -> (6.05, 18.90)` | Lavabo 1,15m | Mueble suspendido roble |
| **MOB-INO-06** | `INODORO_SUSPENDIDO` | PB-06 | `(7.05, 18.15) -> (7.80, 18.85)` | WC | Geberit suspendido |
| **MOB-BAN-13** | `BANCO` | PB-13 | `(5.50, 20.95) -> (7.10, 21.50)` | Banco Mudroom | Calzado y abrigos al entrar del garaje |
| **MOB-LAV-13** | `LAVADORA_SECADORA` | PB-13 | `(6.45, 19.05) -> (7.75, 19.70)` | Lav. + Sec. | Torre lavado + encimera doblado |
| **MOB-ARM-04** | `ARMARIO` | PB-04 | `(5.50, 21.65) -> (7.40, 22.25)` | Gabanero 1,90m | Armario oculto enrasado en Hall Sur |
| **MOB-ARB-07** | `ARBOL` | PB-07 | `(11.10, 18.90) -> (12.10, 19.90)` | Acer Palmatum | Arce japonés central bajo U abierta al Sur |
| **MOB-ESC-05** | `ESCRITORIO` | PB-05 | `(9.60, 22.70) -> (11.60, 23.45)` | Escritorio 2,00m | Puesto teletrabajo bajo celosía Iroko Sur |
| **MOB-SOF-05** | `SOFA` | PB-05 | `(10.00, 20.95) -> (12.20, 21.95)` | Sofá-Cama Italiano | Convertible en dormitorio completo PB |
| **MOB-ARM-05** | `ARMARIO` | PB-05 | `(12.40, 21.65) -> (13.00, 23.50)` | Armario 1,85m | Armario empotrado invitados |
| **MOB-BAN-08** | `BANCADA_COCINA` | PB-08 | `(15.95, 16.90) -> (16.60, 21.50)` | Bancada Santos 4,6m | Fregadero, lavavajillas y columnas |
| **MOB-ISL-08** | `ISLA_COCINA` | PB-08 | `(13.70, 17.80) -> (14.70, 20.50)` | Isla Santos 2,70m | Dekton + placa Bora Pure + taburetes |
| **MOB-DES-08B** | `BANCADA_COCINA` | PB-08B | `(13.10, 23.00) -> (16.50, 23.55)` | Estantería Despensa | Congelador vertical + almacenaje continuo |
| **MOB-C1** | `COCHE` | PB-01 | `(0.45, 18.55) -> (2.35, 23.05)` | Coche 1 (Oeste) | Entrada recta en 5 m desde calle Sur |
| **MOB-C2** | `COCHE` | PB-01 | `(2.95, 18.55) -> (4.85, 23.05)` | Coche 2 (VE) | Entrada recta en 5 m junto a Wallbox VE |
| **MOB-RACK-01** | `ARMARIO` | PB-01 | `(0.40, 18.00) -> (4.80, 18.40)` | Racks Surf/Bicis | Pared Norte garaje (tablas + bicis + carga) |
