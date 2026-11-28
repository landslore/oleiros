# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Optimizada Passivhaus (~165 m² construidos totales · Coches en Tándem Lateral Enrasados a Fachada Norte)

Este documento actúa como el **Master Plan Semántico de Planta Baja** (Single Source of Truth). Permite a cualquier agente de IA o software CAD consultar instantáneamente las dimensiones, coordenadas envolventes y puntos de enganche de cada estancia sin parsear archivos vectoriales.

* **Cota de Nivel General:** `±0,00 m` (Pavimento terminado interior y enrasado exterior cota cero).
* **Superficie Útil Interior PB:** `75,00 m²`.
* **Superficie Construida PB Cerrada:** `88,00 m²` (Ocupación: **14,6 %** sobre parcela de 600 m², ampliamente legal s/ límite del 20 % = 120 m² PXOM Oleiros Ord. 2B).
* **Superficies Exteriores Vinculadas:** Pérgola aparcamiento lateral 2 coches en línea (28,50 m²), Porche Peatonal Norte (5,55 m²), Patio Claustro Abierto (10,24 m²), Porche Sur Techado (32,55 m² · Fondo 3,00 m), Pradera Césped Sur (162,00 m²).
* **Pérgola en Tándem Enrasada a Fachada Norte:** Empieza exactamente en la línea de fachada Norte (`Y = 5.00`) y desciende hacia el Sur hasta `Y = 15.00` a lo largo de la linde Oeste (`X = 1.00..3.85`). **Cero salientes hacia el Norte**, dejando el frente de entrada noble y ajardinado con el Porche Peatonal `PB-02`.
* **Churrasqueira y Chimenea:** En el extremo Este del Porche Sur (`X = 17.00 m`), con chimenea de granito moreno exterior.

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB Optimizada)

*Escala de coordenadas canónica: 50 unidades de plano = 1,00 metro real.*

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-01** | Pérgola Lateral 2 Coches en Línea | `(1.00, 5.00) -> (3.85, 15.00)` | 2,85 × 10,00 m | 28,50 m² | Oeste / Lateral | Coches en tándem, enrasada con fachada Norte (Y=5.00), paso a Mudroom y Sala Técnica |
| **PB-02** | Porche Peatonal Norte | `(6.15, 3.50) -> (9.85, 5.00)` | 3,70 × 1,50 m | 5,55 m² | Norte / Calle | Entrada noble ajardinada, granito abujardado cota +0,05 m ante puerta pivotante C-01 |
| **PB-03** | Zaguán Mudroom Cortavientos | `(3.85, 5.00) -> (6.15, 8.50)` | 2,30 × 3,50 m | 8,05 m² | Noroeste | Banco zapatero 16 pares, secador y esclusa térmica con puerta a pérgola |
| **PB-04** | Hall / Recibidor Principal | `(6.15, 5.00) -> (9.85, 8.50)` | 3,70 × 3,50 m | 12,95 m² | Norte / Central | Puerta noble pivotante y vista directa al patio claustro |
| **PB-05** | Despacho / Suite Invitados | `(9.85, 5.00) -> (13.65, 8.50)`| 3,80 × 3,50 m | 13,30 m² | Norte | Ventana Norte sin reflejos, sofá-cama y puerta acústica |
| **PB-06** | Baño Completo PB + Distribuidor | `(13.65, 5.00) -> (17.00, 8.50)`| 3,35 × 3,50 m | 11,72 m² | Noreste | Ducha cota cero 120×80 cm, inodoro Geberit y distribuidor neutro |
| **PB-13** | Sala Técnica / Surf Passivhaus | `(3.85, 8.50) -> (6.15, 12.50)` | 2,30 × 4,00 m | 9,20 m² | Oeste / Servicio | Aerotermia Vaillant, VMC Zehnder y racks surf con salida a pérgola |
| **PB-12** | Escalera Volada Roble | `(6.15, 8.50) -> (7.50, 12.50)` | 1,35 × 4,00 m | 5,40 m² | Oeste / Patio | 17 peldaños, zanca oculta y luz cenital de claustro |
| **PB-09** | Galería Pasillo Oeste Claustro | `(7.50, 8.50) -> (10.00, 12.50)`| 2,50 × 4,00 m | 10,00 m² | Oeste / Patio | Conecta hall y salón bordeando el patio por el oeste con vistas al arce |
| **PB-07** | Patio Claustro Abierto | `(10.00, 8.50) -> (13.20, 11.70)`| 3,20 × 3,20 m | 10,24 m² | Núcleo Bioclimático | **100% abierto al cielo.** Arce japonés, tarima Iroko y canaleta AISI 316 |
| **PB-07B**| Galería Paso Sur Claustro | `(10.00, 11.70) -> (13.20, 12.50)`| 3,20 × 0,80 m | 2,56 m² | Claustro / Salón | Conexión acristalada de paso sur entre cocina, salón y galería oeste |
| **PB-08** | Cocina con Isla Santos / Dica | `(13.20, 8.50) -> (17.00, 12.50)`| 3,80 × 4,00 m | 15,20 m² | Este / Patio | Isla 2,80×1,00 m, frente columnas 3,80 m y salida a corrala |
| **PB-13B**| Lavandería y Plancha Oeste | `(3.85, 12.50) -> (6.15, 18.45)`| 2,30 × 5,95 m | 13,68 m² | Oeste / Servicio | Lavadora, secadora, lencería y claraboyas cenitales |
| **PB-10** | Salón - Comedor Principal | `(6.15, 12.50) -> (17.00, 18.45)`| 10,85 × 5,95 m | 64,55 m² | Sur / Claustro | Muro TV 77", chimenea estanca, conexión fluida a jardín y porche sur |
| **PB-13C**| Caseta Jardinería y Aperos | `(3.85, 18.45) -> (6.15, 21.45)`| 2,30 × 3,00 m | 6,90 m² | Oeste / Jardín | Robot cortacésped, herramientas y cierre oeste del porche |
| **PB-14** | Porche Sur Techado Expandido | `(6.15, 18.45) -> (17.00, 21.45)`| 10,85 × 3,00 m | 32,55 m² | Sur / Pradera | **Fondo libre 3,00 m.** Cubierto 100% por P1. Churrasqueira al Este |
| **PB-15** | Pradera Césped Natural Sur | `(1.00, 21.45) -> (20.00, 30.00)`| 19,00 × 8,55 m | 162,00 m² | Sur | Pradera llana, sol de mediodía y preinstalación piscina Fase 2 |

---

## 2. Grafo de Adyacencias y Conexiones Físicas en Planta Baja

```text
[Calle Rúa dos Regos]
       │
       ├─────────────────────────────────────────┐
       ▼ (Entrada de vehículos al lateral Oeste)  ▼ (Acceso peatonal ajardinado al Norte)
[Pérgola Tándem PB-01 (10m x 2,85m)]        [Porche Peatonal Norte PB-02]
       │ (Enrasada con fachada Norte Y=5.00)      │ (Puerta Pivotante C-01)
       ├───────────────────┐                      ▼
       ▼                   ▼               [Hall Principal PB-04]
[Zaguán Mudroom PB-03] [Sala Técnica PB-13]       │
       │                                          ▼
       └─────────────────────────────► [Galería y Distribuidor]
                                         ├──► [Despacho / Suite PB-05]
                                         ├──► [Baño Completo PB-06]
                                         ├──► [Patio Claustro Abierto PB-07]
                                         ├──► [Cocina con Isla PB-08]
                                         └──► [Escalera Volada PB-12] ──► [P1]
                                                    │
                                                    ▼
                                     [Salón - Comedor Principal PB-10]
                                                    │
                                                    ▼
                                     [Porche Sur Techado PB-14 (3,00 m)]
```

---

## 3. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Edificación + Pérgola (Norte) | `(1.00, 5.00) -> (17.00, 5.00)` | 16.00 m | -2.60 |
| **C-PB-N1** | `perimetral_total` | Ancho Volumen Construido Principal (Norte) | `(3.85, 5.00) -> (17.00, 5.00)` | 13.15 m | -1.80 |
| **C-PB-N2** | `perimetral_parcial` | Pérgola Lateral Oeste | `(1.00, 5.00) -> (3.85, 5.00)` | 2.85 m | -0.80 |
| **C-PB-N3** | `perimetral_parcial` | Fachada Norte Mudroom PB-03 | `(3.85, 5.00) -> (6.15, 5.00)` | 2.30 m | -0.80 |
| **C-PB-N4** | `perimetral_parcial` | Fachada Norte Hall / Porche PB-02 | `(6.15, 3.50) -> (9.85, 3.50)` | 3.70 m | -0.60 |
| **C-PB-N5** | `perimetral_parcial` | Fachada Norte Despacho PB-05 | `(9.85, 5.00) -> (13.65, 5.00)` | 3.80 m | -0.80 |
| **C-PB-N6** | `perimetral_parcial` | Fachada Norte Baño PB-06 | `(13.65, 5.00) -> (17.00, 5.00)` | 3.35 m | -0.80 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Fachada Sur (Caseta + Porche) | `(3.85, 21.45) -> (17.00, 21.45)` | 13.15 m | 1.40 |
| **C-PB-S1** | `perimetral_parcial` | Ancho Caseta Jardín PB-13C | `(3.85, 21.45) -> (6.15, 21.45)` | 2.30 m | 0.65 |
| **C-PB-S2** | `perimetral_parcial` | Ancho Salón / Porche Sur PB-14 | `(6.15, 21.45) -> (17.00, 21.45)` | 10.85 m | 0.65 |
| **C-PB-O0** | `perimetral_total` | Fondo Total Edificación + Porche Sur (Oeste) | `(1.00, 5.00) -> (1.00, 21.45)` | 16.45 m | -1.60 |
| **C-PB-O1** | `perimetral_parcial` | Longitud Pérgola Tándem PB-01 | `(1.00, 5.00) -> (1.00, 15.00)` | 10.00 m | -0.75 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(17.00, 5.00) -> (17.00, 21.45)` | 16.45 m | 1.65 |
| **C-PB-E1** | `perimetral_parcial` | Crujía Norte (Baño PB-06) | `(17.00, 5.00) -> (17.00, 8.50)` | 3.50 m | 0.80 |
| **C-PB-E2** | `perimetral_parcial` | Crujía Central (Cocina PB-08) | `(17.00, 8.50) -> (17.00, 12.50)` | 4.00 m | 0.80 |
| **C-PB-E3** | `perimetral_parcial` | Crujía Sur (Salón-Comedor PB-10) | `(17.00, 12.50) -> (17.00, 18.45)` | 5.95 m | 0.80 |
| **C-PB-E4** | `perimetral_parcial` | Fondo Porche Sur PB-14 | `(17.00, 18.45) -> (17.00, 21.45)` | 3.00 m | 0.80 |
| **C-PB-I1** | `interior_x` | Ancho Interior Patio Claustro PB-07 | `(10.00, 8.95) -> (13.20, 8.95)` | 3.20 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Patio Claustro PB-07 | `(10.45, 8.50) -> (10.45, 11.70)` | 3.20 m | 0.00 |
| **C-PB-I3** | `interior_x` | Ancho Interior Cocina PB-08 | `(13.20, 12.15) -> (17.00, 12.15)` | 3.80 m | 0.00 |
| **C-PB-I4** | `interior_x` | Ancho Interior Salón-Comedor PB-10 | `(6.15, 16.90) -> (17.00, 16.90)` | 10.85 m | 0.00 |
| **C-PB-I5** | `interior_y` | Fondo Interior Salón-Comedor PB-10 | `(12.40, 12.50) -> (12.40, 18.45)` | 5.95 m | 0.00 |
| **C-PB-I6** | `interior_x` | Ancho Interior Sala Técnica PB-13 | `(3.85, 8.80) -> (6.15, 8.80)` | 2.30 m | 0.00 |
| **C-PB-I7** | `interior_y` | Fondo Interior Lavandería PB-13B | `(5.80, 12.50) -> (5.80, 18.45)` | 5.95 m | 0.00 |

---

## 4. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 4.1 Cuadros, Cargador VE, Tomas Schuko, Puntos de Luz y Red RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-CGMP** | `CGMP` | PB-13 | `(4.25, 9.10)` | Cuadro General de Mando y Protección (9,2 kW, IGA 40A, SPD Tipo 2) | CGMP |
| **EL-WB1** | `WALLBOX` | PB-01 | `(3.40, 9.60)` | Circuito C13 (32A, 6 mm²) Wallbox VE 7,4 kW modulación solar | WB VE 7.4kW |
| **EL-RK1** | `RJ45` | PB-13 | `(4.25, 10.30)` | Rack mural 19" 9U + Switch PoE 16p Cat 6A | RACK 19" |
| **EL-L01** | `LUZ` | PB-02 | `(8.00, 4.45)` | C1 Alumbrado Exterior IP65 (foco empotrado + sensor crepuscular) | L-01 |
| **EL-L02** | `LUZ` | PB-03 | `(5.00, 7.10)` | C1 Downlight LED 2700K + sensor presencia | L-02 |
| **EL-L03** | `LUZ` | PB-04 | `(8.00, 7.10)` | C1 Foso perimetral LED + punto central Hall | L-03 |
| **EL-L04** | `LUZ` | PB-05 | `(11.75, 6.85)` | C1 Luminaria lineal estudio 3000K + apliques | L-04 |
| **EL-L05** | `LUZ` | PB-06 | `(15.30, 6.85)` | C1 Downlight IP44 + retroiluminación espejo | L-05 |
| **EL-L06** | `LUZ` | PB-13 | `(4.85, 10.90)` | C1 Pantalla LED estanca IP65 4000K | L-06 |
| **EL-L07** | `LUZ` | PB-09 | `(8.75, 11.10)` | C1 Balizas rasantes + foso galería claustro | L-07 |
| **EL-L08** | `LUZ` | PB-08 | `(15.10, 10.75)` | C1 Carril magnético 48V DALI sobre isla Santos | L-08 |
| **EL-L09** | `LUZ` | PB-13B | `(5.00, 15.80)` | C1 Luminaria lineal LED 4000K zona plancha | L-09 |
| **EL-L10** | `LUZ` | PB-10 | `(9.00, 15.60)` | C1 Escena Salón (foso perimetral + proyectores DALI) | L-10 |
| **EL-L11** | `LUZ` | PB-10 | `(14.20, 15.60)` | C1 Luminaria suspendida mesa comedor 2700K | L-11 |
| **EL-L12** | `LUZ` | PB-14 | `(11.50, 20.30)` | C1 Downlights IP65 techo iroko Porche Sur | L-12 |
| **EL-L13** | `LUZ` | PB-01 | `(2.30, 11.50)` | C1 Apliques estancos IP65 pérgola tándem | L-13 |
| **EL-S01** | `SCHUKO` | PB-03 | `(4.15, 7.60)` | C2 Base doble 16A secador calzado / mudroom | S-01 |
| **EL-S02** | `SCHUKO` | PB-04 | `(6.50, 5.40)` | C2 Base 16A + USB-C consola recibidor | S-02 |
| **EL-S03** | `SCHUKO` | PB-05 | `(11.75, 5.40)` | C2 Bloque 4 tomas Schuko 16A mesa despacho | S-03 |
| **EL-S04** | `SCHUKO` | PB-06 | `(16.65, 6.20)` | C5 Base 16A IP44 junto a lavabo | S-04 |
| **EL-S05** | `SCHUKO` | PB-08 | `(15.10, 11.55)` | C3 25A Inducción Bora + C5 EVOline isla | S-05 |
| **EL-S06** | `SCHUKO` | PB-08 | `(16.65, 9.60)` | C4 Fuerza columnas (horno, micro, frigo, lavavajillas) | S-06 |
| **EL-S07** | `SCHUKO` | PB-13B | `(4.15, 14.80)` | C4.1/C4.2 Tomas independientes 16A lavadora y secadora | S-07 |
| **EL-S08** | `SCHUKO` | PB-10 | `(6.50, 15.40)` | C2 Bloque multimedia 6 Schuko 16A tras TV 77" | S-08 |
| **EL-S09** | `SCHUKO` | PB-10 | `(14.20, 18.05)` | C2 Base doble 16A zona comedor / aparador | S-09 |
| **EL-S10** | `SCHUKO` | PB-14 | `(16.60, 19.60)` | C2 Base doble estanca IP66 zona churrasqueira | S-10 |
| **EL-S11** | `SCHUKO` | PB-13C | `(4.20, 20.40)` | C2 Base estanca IP66 carga robot cortacésped | S-11 |
| **EL-R01** | `RJ45` | PB-05 | `(12.50, 5.40)` | Toma doble RJ45 Cat 6A (10 Gbps) puesto despacho | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(6.50, 16.35)` | Toma doble RJ45 Cat 6A tras TV 77" | RJ45-02 |
| **EL-R03** | `RJ45` | PB-10 | `(11.50, 14.30)` | Punto de acceso Wi-Fi 7 PoE techo Salón | AP-PB |
| **EL-R04** | `RJ45` | PB-14 | `(11.50, 19.20)` | Punto de acceso Wi-Fi 7 PoE exterior Porche Sur | AP-EXT |

### 4.2 Acometidas y Líneas Principales Eléctricas

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR1** | `LINEA_POTENCIA` | CGMP -> Wallbox VE | `(4.25, 9.10); (3.85, 9.10); (3.85, 9.60); (3.40, 9.60)` | Línea C13 3x6 mm² RZ1-K |
| **EL-TR2** | `LINEA_POTENCIA` | CGMP -> Subcuadro P1 (Montante) | `(4.25, 9.10); (6.00, 9.10); (6.00, 12.20)` | Derivación 3x10 mm² por patinillo a P1 |
| **EL-TR3** | `LINEA_POTENCIA` | CGMP -> Cocina Fuerza C3/C4 | `(4.25, 9.10); (6.00, 9.10); (6.00, 8.20); (15.10, 8.20); (15.10, 11.55)` | Líneas C3 (6 mm²) + C4 (2,5 mm²) |
| **EL-TR4** | `LINEA_DATOS` | Rack 19" -> Despacho y Salón | `(4.25, 10.30); (6.00, 10.30); (6.00, 8.00); (12.50, 8.00); (12.50, 5.40)` | Enlace S/FTP Cat 6A a Despacho |
| **EL-TR5** | `LINEA_DATOS` | Rack 19" -> TV Salón y AP | `(4.25, 10.30); (6.00, 10.30); (6.00, 16.35); (6.50, 16.35)` | Enlace S/FTP Cat 6A a TV 77" |

---

## 5. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 5.1 Equipos Principales y Bocas de Impulsión / Extracción

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-HK1** | `HIDROKIT` | PB-13 | `(5.45, 9.30)` | 8 kW · ACS 200 L | Hidrokit Aerotermia bibloc con depósito ACS 200L inox |
| **CL-VMC** | `VMC_CENTRAL` | PB-13 | `(5.45, 11.20)` | 350 m³/h (η>90%) | Unidad VMC Doble Flujo Zehnder ComfoAir Q350 + filtros F7/G4 |
| **CL-PAT** | `PATINILLO_CLIMA` | PB-13 | `(5.95, 10.20)` | Subida P1 + Azotea | Patinillo vertical refrigerante a unidad exterior azotea + conductos VMC P1 |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(11.75, 7.65)` | +35 m³/h | Boca impulsión aire nuevo Despacho (Zehnder ComfoTube Ø90) |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(8.50, 13.70)` | +60 m³/h | Boca impulsión aire nuevo Salón Oeste |
| **VMC-I03** | `VMC_IMPULSION` | PB-10 | `(14.50, 13.70)` | +40 m³/h | Boca impulsión aire nuevo Comedor Este |
| **VMC-E01** | `VMC_EXTRACCION` | PB-03 | `(5.00, 5.75)` | -30 m³/h | Boca extracción Mudroom |
| **VMC-E02** | `VMC_EXTRACCION` | PB-06 | `(15.30, 7.65)` | -50 m³/h | Boca extracción Baño PB |
| **VMC-E03** | `VMC_EXTRACCION` | PB-08 | `(15.30, 9.20)` | -50 m³/h | Boca extracción Cocina |
| **VMC-E04** | `VMC_EXTRACCION` | PB-13B | `(5.00, 13.90)` | -30 m³/h | Boca extracción Lavandería |

### 5.2 Trazado de Red de Conductos VMC y Líneas Aerotermia

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D01** | `LINEA_AEROTERMIA` | Hidrokit 200L -> Patinillo Azotea | `(5.45, 9.30); (5.95, 9.30); (5.95, 10.20)` | Línea frigorífica/hidráulica aislada hacia Unidad Exterior Azotea |
| **CL-D02** | `DUCTO_IMPULSION` | Zehnder -> Despacho PB-05 | `(5.45, 11.20); (5.95, 11.20); (5.95, 7.90); (11.75, 7.90); (11.75, 7.65)` | ComfoTube Ø90 mm +35 m³/h |
| **CL-D03** | `DUCTO_IMPULSION` | Zehnder -> Salón y Comedor PB-10 | `(5.45, 11.20); (5.95, 11.20); (5.95, 13.70); (8.50, 13.70); (14.50, 13.70)` | ComfoTube Ø90 mm doble (+60/+40 m³/h) |
| **CL-D04** | `DUCTO_EXTRACCION` | Mudroom -> Zehnder | `(5.00, 5.75); (5.00, 11.20); (5.45, 11.20)` | ComfoTube Ø90 mm -30 m³/h |
| **CL-D05A** | `DUCTO_EXTRACCION` | Baño PB -> Zehnder | `(15.30, 7.65); (15.30, 8.20); (5.70, 8.20); (5.70, 11.20); (5.45, 11.20)` | ComfoTube Ø90 mm -50 m³/h |
| **CL-D05B** | `DUCTO_EXTRACCION` | Cocina -> Troncal Extracción | `(15.30, 9.20); (15.30, 8.20)` | ComfoTube Ø90 mm -50 m³/h |
| **CL-D06** | `DUCTO_EXTRACCION` | Lavandería -> Zehnder | `(5.00, 13.90); (5.45, 13.90); (5.45, 11.20)` | ComfoTube Ø90 mm -30 m³/h |

---

## 6. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 6.1 Colector PB y Termostatos Zonales

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-PB** | `COLECTOR_SR` | PB-13 | `(5.85, 12.10)` | Colector PB acero inox 8 circuitos con caudalímetros y actuadores 24V | COL-PB (8V) |
| **SR-TH01** | `TERMOSTATO` | PB-04 | `(9.50, 6.20)` | Termostato zona Hall + Mudroom (h=1,45 m) | T-01 |
| **SR-TH02** | `TERMOSTATO` | PB-05 | `(10.20, 7.80)` | Termostato zona Despacho PB-05 | T-02 |
| **SR-TH03** | `TERMOSTATO` | PB-06 | `(14.00, 7.80)` | Termostato zona Baño PB-06 | T-03 |
| **SR-TH04** | `TERMOSTATO` | PB-08 | `(13.50, 9.00)` | Termostato zona Cocina PB-08 | T-04 |
| **SR-TH05** | `TERMOSTATO` | PB-10 | `(7.60, 13.00)` | Termostato zona Salón Oeste | T-05 |
| **SR-TH06** | `TERMOSTATO` | PB-10 | `(13.40, 13.00)` | Termostato zona Comedor Este | T-06 |

### 6.2 Circuitos y Paso de Tubería PEX-a Ø16 mm (10 cm baños/ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PB-01** | PB-03 | `(4.05, 5.20) -> (5.95, 8.30)` | 15 | `general` | 42 m |
| **SR-PB-02** | PB-04 | `(6.35, 5.20) -> (9.65, 8.30)` | 15 | `general` | 68 m |
| **SR-PB-03** | PB-05 | `(10.05, 5.20) -> (13.45, 8.30)` | 15 | `general` | 72 m |
| **SR-PB-04** | PB-06 | `(13.85, 5.20) -> (16.80, 8.30)` | 10 | `bano` | 88 m |
| **SR-PB-05** | PB-09 | `(7.70, 8.70) -> (9.80, 12.30)` | 15 | `general` | 52 m |
| **SR-PB-06** | PB-08 | `(13.40, 8.70) -> (16.80, 12.30)` | 15 | `general` | 78 m |
| **SR-PB-07** | PB-13B | `(4.05, 12.70) -> (5.95, 18.25)` | 15 | `general` | 70 m |
| **SR-PB-08A** | PB-10 | `(6.35, 12.70) -> (11.50, 17.25)` | 15 | `general` | 96 m |
| **SR-PB-08B** | PB-10 | `(11.65, 12.70) -> (16.80, 17.25)` | 15 | `general` | 96 m |
| **SR-PB-09** | PB-10 | `(6.35, 17.35) -> (16.80, 18.30)` | 10 | `ventanal` | 95 m |

