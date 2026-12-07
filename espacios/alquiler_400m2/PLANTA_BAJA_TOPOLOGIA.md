# Casa Alquiler 400 m² — Planta Baja (±0,00 m)
## Parcela Segregada NO (400 m² · Frente Oeste 12,00 m) · 74,00 m² Cerrados (18,5 % ≤ 20 %)

Este documento actúa como el **Master Plan Semántico de Planta Baja** de la **Casa Compacta Atlántica de Alquiler (Larga Estancia LAU · 3D + Despacho / 3 Baños)** en la parcela segregada Noroeste de **`400 m²`**:
* **Ocupación Cerrada PB:** **`74,00 m²`** (`7,40 × 10,00 m` · 18,5 % ≤ 20 % legal en 400 m²).
* **Total Construido Cerrado B+1:** `74,00 + 59,20` = **`133,20 m²`** (0,333 ≤ 0,350 legal en 400 m²).
* **Privacidad Blindada hacia Vivienda Principal (Este):** La fachada Este (`X = 12.40`) es **100 % ciega** (alberga la escalera recta y el testero de salón/lavandería), garantizando cero vistas cruzadas hacia la parcela de `900 m²`.

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (ALQ-PB · 74,00 m² Cerrados)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ALQ-PB-00** | Pérgola 2 Coches + Wallbox VE | `(0.00, 3.00) -> (5.00, 7.80)` | 5,00 × 4,80 m | 24,00 m² | Oeste / Retranqueo | En retranqueo frontal 5 m a vial Oeste; no computa ocupación cerrada |
| **ALQ-PB-01** | Porche Acceso Peatonal Oeste | `(3.60, 7.80) -> (5.00, 9.40)` | 1,40 × 1,60 m | 2,24 m² | Oeste / Calle | Entrada cubierta independiente con puerta Iroko |
| **ALQ-PB-02** | Dormitorio 1 / Despacho PB | `(5.00, 3.00) -> (8.40, 6.00)` | 3,40 × 3,00 m | 10,20 m² | Norte / Oeste | Teletrabajo Inditex/A Coruña o 4º dormitorio accesible en PB |
| **ALQ-PB-03** | Baño Completo PB | `(5.00, 6.00) -> (7.30, 7.80)` | 2,30 × 1,80 m | 4,14 m² | Oeste | Ducha walk-in cota cero, lavabo y WC suspendido |
| **ALQ-PB-05B** | Paso Dormitorio-Baño PB | `(7.30, 6.00) -> (8.40, 7.80)` | 1,10 × 1,80 m | 1,98 m² | Interior | subzona sin_sello · Distribuidor limpio PB |
| **ALQ-PB-05** | Hall Recibidor Oeste | `(5.00, 7.80) -> (8.40, 9.20)` | 3,40 × 1,40 m | 4,76 m² | Oeste / Sur | Armario gabanero y paso abierto directo a Salón-Cocina |
| **ALQ-PB-04** | Lavandería + Aerotermia / Técnica | `(8.40, 3.00) -> (12.40, 5.00)` | 4,00 × 2,00 m | 8,00 m² | Norte | Lavadora/secadora, Hidrokit aerotermia, CGMP, colector SR y almacén |
| **ALQ-PB-07** | Cocina Abierta con Península | `(8.40, 5.00) -> (11.30, 9.20)` | 2,90 × 4,20 m | 12,18 m² | Centro / Sur | Cocina lineal + península desayunador 100 % abierta a Salón-Comedor |
| **ALQ-PB-06** | Escalera Recta (Muro Ciego E) | `(11.30, 5.00) -> (12.40, 9.20)` | 1,10 × 4,20 m | 4,62 m² | Este (Ciego) | Adosada al muro ciego Este; sube de Norte a Sur con armario bajo escalera |
| **ALQ-PB-08** | Salón - Comedor Diáfano Sur | `(5.00, 9.20) -> (12.40, 13.00)` | 7,40 × 3,80 m | 28,12 m² | Sur / Suroeste | 40,30 m² diáfanos con cocina; gran corredera Sur al porche privado |
| **ALQ-PB-09** | Porche Sur Techado Privado | `(5.00, 13.00) -> (12.40, 15.00)` | 7,40 × 2,00 m | 14,80 m² | Sur | Tarima Iroko y zona comedor exterior protegida |
| **ALQ-PB-10** | Jardín Privado Sur | `(0.00, 15.00) -> (12.40, 21.00)` | 12,40 × 6,00 m | 74,40 m² | Sur | Pradera privada independiente con seto alto frente al carril vecino |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-AP-N0** | `perimetral_total` | Ancho Total Pérgola + Vivienda (Norte) | `(0.00, 3.00) -> (12.40, 3.00)` | 12.40 m | -2.10 |
| **C-AP-N1** | `perimetral_parcial` | Pérgola 2 Coches Oeste | `(0.00, 3.00) -> (5.00, 3.00)` | 5.00 m | -0.95 |
| **C-AP-N2** | `perimetral_parcial` | Dormitorio / Despacho PB | `(5.00, 3.00) -> (8.40, 3.00)` | 3.40 m | -0.95 |
| **C-AP-N3** | `perimetral_parcial` | Lavandería + Técnica PB | `(8.40, 3.00) -> (12.40, 3.00)` | 4.00 m | -0.95 |
| **C-AP-S0** | `perimetral_total` | Ancho Total Fachada Sur | `(5.00, 15.00) -> (12.40, 15.00)` | 7.40 m | 1.45 |
| **C-AP-O0** | `perimetral_total` | Fondo Total Edificación + Porche (Oeste) | `(0.00, 3.00) -> (0.00, 15.00)` | 12.00 m | -1.65 |
| **C-AP-O1** | `perimetral_parcial` | Pérgola Oeste | `(0.00, 3.00) -> (0.00, 7.80)` | 4.80 m | -0.80 |
| **C-AP-O2** | `perimetral_parcial` | Porche Oeste / Hall | `(0.00, 7.80) -> (0.00, 9.20)` | 1.40 m | -0.80 |
| **C-AP-O3** | `perimetral_parcial` | Salón Sur | `(5.00, 9.20) -> (5.00, 13.00)` | 3.80 m | -0.80 |
| **C-AP-O4** | `perimetral_parcial` | Porche Sur | `(5.00, 13.00) -> (5.00, 15.00)` | 2.00 m | -0.80 |
| **C-AP-E0** | `perimetral_total` | Fachada Este 100 % Ciega (Privacidad) | `(12.40, 3.00) -> (12.40, 15.00)` | 12.00 m | 1.45 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Cuadro CGMP, Wallbox VE, Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | ALQ-PB-04 | `(11.90, 3.40)` | Cuadro General Independiente Casa Alquiler | CGMP |
| **EL-WB** | `WALLBOX` | ALQ-PB-00 | `(4.65, 5.40)` | C13 Preinstalación / Wallbox VE 7,4 kW | WB VE |
| **EL-L01** | `LUZ` | ALQ-PB-02 | `(6.70, 4.50)` | C1 Downlights 3000K Dormitorio/Despacho | L-01 |
| **EL-L02** | `LUZ` | ALQ-PB-03 | `(6.15, 6.90)` | C1 Downlight IP44 + espejo LED Baño PB | L-02 |
| **EL-L03** | `LUZ` | ALQ-PB-04 | `(10.40, 4.00)` | C1 Pantalla LED estanca Lavandería | L-03 |
| **EL-L04** | `LUZ` | ALQ-PB-07 | `(9.85, 7.10)` | C1 Luminaria lineal cocina + península | L-04 |
| **EL-L05** | `LUZ` | ALQ-PB-08 | `(7.20, 11.10)` | C1 Escena Salón 2700K | L-05 |
| **EL-L06** | `LUZ` | ALQ-PB-08 | `(10.50, 11.10)` | C1 Colgante mesa Comedor | L-06 |
| **EL-L07** | `LUZ` | ALQ-PB-09 | `(8.70, 14.00)` | C1 Downlights IP65 Porche Sur | L-07 |
| **EL-R01** | `RJ45` | ALQ-PB-02 | `(6.70, 3.35)` | Toma doble RJ45 Cat 6A puesto teletrabajo | RJ45-01 |
| **EL-R02** | `RJ45` | ALQ-PB-08 | `(5.40, 11.10)` | Toma doble RJ45 Cat 6A TV Salón | RJ45-02 |

---

## 4. Aerotermia y Climatización (`layer-aerotermia`)

### 4.1 Equipos y Bocas

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HIDRO** | `HIDROKIT` | ALQ-PB-04 | `(9.60, 3.45)` | Aerotermia 6 kW + ACS 190 L | Bomba calor aire-agua compacta + ACS |
| **CL-PAT** | `PATINILLO_CLIMA` | ALQ-PB-04 | `(11.00, 4.60)` | Montante PB ↔ P1 | Patinillo vertical instalaciones |
| **VMC-I01** | `VMC_IMPULSION` | ALQ-PB-02 | `(6.70, 5.20)` | +30 m³/h | Impulsión Dormitorio/Despacho PB |
| **VMC-I02** | `VMC_IMPULSION` | ALQ-PB-08 | `(8.70, 10.20)` | +60 m³/h | Impulsión Salón-Comedor |
| **VMC-E01** | `VMC_EXTRACCION` | ALQ-PB-03 | `(6.15, 6.40)` | -40 m³/h | Extracción Baño PB |
| **VMC-E02** | `VMC_EXTRACCION` | ALQ-PB-07 | `(9.85, 5.80)` | -50 m³/h | Extracción Cocina |

---

## 5. Suelo Radiante (`layer-suelo-radiante`)

### 5.1 Colector y Circuitos PEX-a

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL** | `COLECTOR_SR` | ALQ-PB-04 | `(10.40, 4.65)` | Colector PB 6 circuitos | COL-PB |

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-01** | ALQ-PB-02 | `(5.20, 3.20) -> (8.20, 5.80)` | 15 | `general` | 54 m |
| **SR-02** | ALQ-PB-03 | `(5.20, 6.20) -> (7.10, 7.60)` | 10 | `bano` | 34 m |
| **SR-03** | ALQ-PB-07 | `(8.60, 5.20) -> (11.10, 9.00)` | 15 | `general` | 56 m |
| **SR-04** | ALQ-PB-08 | `(5.20, 9.40) -> (12.20, 12.10)` | 15 | `general` | 115 m |
| **SR-05V** | ALQ-PB-08 | `(5.20, 12.20) -> (12.20, 12.85)` | 10 | `ventanal` | 58 m |

---

## 6. Carpinterías, Puertas y Ventanas (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-01** | `VANO_DIAFANO` | Hall PB-05 ↔ Salón PB-08 | `(5.00, 9.20) -> (8.40, 9.20)` | Espacio fluido abierto |
| **VD-02** | `VANO_DIAFANO` | Cocina PB-07 ↔ Salón-Comedor PB-08 | `(8.40, 9.20) -> (11.30, 9.20)` | Cocina abierta con península |
| **VD-03** | `VANO_DIAFANO` | Hall PB-05 ↔ Paso PB-05B | `(7.30, 7.80) -> (8.40, 7.80)` | Paso libre 1,10 m |
| **P-01** | `PUERTA_PIVOTANTE` | Acceso Principal Oeste -> Hall PB-05 | `(5.00, 8.05) -> (5.00, 9.05)` | Puerta entrada Iroko 1,00 m (+X) |
| **P-02** | `PUERTA_BATIENTE` | Paso PB-05B -> Dormitorio/Despacho PB-02 | `(7.45, 6.00) -> (8.30, 6.00)` | Batiente 0,85 m (-Y) |
| **P-03** | `PUERTA_BATIENTE` | Paso PB-05B -> Baño PB-03 | `(7.30, 6.90) -> (7.30, 7.70)` | Batiente 0,80 m (-X) |
| **P-04** | `PUERTA_CORREDERA` | Cocina PB-07 -> Lavandería PB-04 | `(9.40, 5.00) -> (10.30, 5.00)` | Corredera embutida 0,90 m |
| **C-01** | `VENTANA` | Ventana Norte Dormitorio/Despacho PB-02 | `(5.80, 3.00) -> (7.60, 3.00)` | Cortizo RPT 1,80 m |
| **C-02** | `VENTANA` | Ventana Norte Lavandería PB-04 | `(9.60, 3.00) -> (11.20, 3.00)` | Oscilobatiente 1,60 m |
| **C-03** | `VENTANA` | Ventana Oeste Baño PB-03 | `(5.00, 6.50) -> (5.00, 7.30)` | Oscilobatiente mate 0,80 m |
| **C-04** | `VENTANAL_CORREDERA` | Gran Corredera Sur Salón-Comedor → Porche | `(5.50, 13.00) -> (11.90, 13.00)` | Corredera Cortizo 6,40 m en 2 tramos |

---

## 7. Mobiliario Fijo y Sanitario CAD (`layer-mobiliario`)

| ID | Tipo | Estancia | Coordenadas (X1, Y1) a (X2, Y2) | Elemento / Dimensión | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MOB-C1** | `COCHE` | ALQ-PB-00 | `(0.35, 3.35) -> (4.65, 5.15)` | Coche 1 | Plaza Norte bajo pérgola ligera |
| **MOB-C2** | `COCHE` | ALQ-PB-00 | `(0.35, 5.65) -> (4.65, 7.45)` | Coche 2 (EV) | Plaza Sur junto a Wallbox VE |
| **MOB-ESC-02** | `ESCRITORIO` | ALQ-PB-02 | `(5.80, 3.15) -> (7.40, 3.85)` | Escritorio 1,60m | Puesto teletrabajo bajo ventana Norte |
| **MOB-SOF-02** | `SOFA` | ALQ-PB-02 | `(5.20, 4.90) -> (7.20, 5.85)` | Sofá-Cama Doble | Convertible en 4º dormitorio completo |
| **MOB-ARM-02** | `ARMARIO` | ALQ-PB-02 | `(7.80, 3.10) -> (8.40, 4.90)` | Armario 1,80m | Armario empotrado suelo a techo |
| **MOB-DUC-03** | `DUCHA_WALK_IN` | ALQ-PB-03 | `(5.00, 6.00) -> (6.20, 6.90)` | Ducha 1,20m | Plato cota cero porcelánico C3 |
| **MOB-MAM-03** | `MAMPARA` | ALQ-PB-03 | `(6.20, 6.00) -> (6.20, 6.90)` | Mampara | Vidrio templado fijo 8 mm |
| **MOB-LAV-03** | `LAVABO` | ALQ-PB-03 | `(6.50, 6.00) -> (7.30, 6.50)` | Lavabo 0,80m | Mueble suspendido roble |
| **MOB-INO-03** | `INODORO_SUSPENDIDO` | ALQ-PB-03 | `(5.00, 7.15) -> (5.70, 7.75)` | WC | Geberit suspendido |
| **MOB-LAV-04** | `LAVADORA_SECADORA` | ALQ-PB-04 | `(8.50, 3.05) -> (9.70, 3.70)` | Lav. + Sec. | Zona lavandería + almacenaje |
| **MOB-BAN-07** | `BANCADA_COCINA` | ALQ-PB-07 | `(8.40, 5.10) -> (9.00, 8.70)` | Bancada 3,60m | Fregadero, lavavajillas, columnas frigo/horno |
| **MOB-ISL-07** | `ISLA_COCINA` | ALQ-PB-07 | `(9.95, 5.70) -> (10.85, 8.40)` | Península 2,70m | Placa inducción + barra 3 taburetes |
| **MOB-TV-08** | `MUEBLE_TV` | ALQ-PB-08 | `(5.00, 9.70) -> (5.45, 12.20)` | TV 65"–75" | Mueble TV en muro Oeste (luz Sur lateral 90°) |
| **MOB-SOF-08** | `SOFA` | ALQ-PB-08 | `(7.20, 9.70) -> (8.70, 12.30)` | Sofá Chaise Longue | Orientado al Oeste y al jardín Sur |
| **MOB-MES-08** | `MESITA` | ALQ-PB-08 | `(6.05, 10.40) -> (6.75, 11.50)` | Mesa Centro | Roble natural |
| **MOB-COM-08** | `MESA_COMEDOR` | ALQ-PB-08 | `(9.60, 10.00) -> (11.60, 12.00)` | Mesa Comedor 6–8 Pax | Mesa roble frente a ventanal Sur |
| **MOB-EXT-09** | `MESA_COMEDOR` | ALQ-PB-09 | `(7.40, 13.45) -> (10.00, 14.65)` | Mesa Porche Sur | Comedor exterior techado 6 pax |
