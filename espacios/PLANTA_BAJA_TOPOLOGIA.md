# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Iteración PB-A (Opción 3 con Sótano): Baño Bisagra Oeste + Eje Cocina–Barra Bar In-Out–Porche Sur

Este documento actúa como el **Master Plan Semántico de Planta Baja (±0,00 m)** (Single Source of Truth) en la iteración `PB-A + P1-A`. Al bajar garaje, sala técnica, surf y lavandería al sótano, la Planta Baja queda **100 % social y limpia**: desaparece la pérgola exterior de coches, el **Baño Completo PB (`PB-06`)** se sitúa en posición bisagra junto al Salón, Porche Sur y Despacho, y se crea una **Barra de Bar In-Out (`PB-16`)** conectada directamente a la Cocina y al Porche Sur con Churrasqueira.

* **Cota de Nivel General:** `±0,00 m` (Pavimento terminado interior y enrasado exterior cota cero).
* **Superficie Útil Interior PB:** `157,10 m²` (volumetría cuadrada `13,15 × 13,45 m` rodeando el Patio Claustro).
* **Superficies Exteriores Vinculadas:** Porche Peatonal Norte (`5,78 m²`), Patio Claustro Abierto (`10,24 m²`), Porche Sur Techado ancho completo (`39,45 m²` · Fondo `3,00 m`), Pradera Césped Sur (`162,00 m²`).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB-A)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-02** | Porche Peatonal Norte | `(7.15, 3.50) -> (11.15, 5.00)` | 4,00 × 1,50 m | 6,00 m² | Norte / Calle | Acceso noble ajardinado sin coches, granito abujardado y puerta pivotante Iroko |
| **PB-05** | Despacho / Habitación Invitados | `(3.85, 5.00) -> (7.15, 8.50)` | 3,30 × 3,50 m | 11,55 m² | Noroeste | Luz norte sin reflejos, sofá-cama y muro enrasado 1:1 con Baño PB-06 |
| **PB-04** | Hall / Recibidor Principal | `(7.15, 5.00) -> (13.20, 8.50)` | 6,05 × 3,50 m | 21,18 m² | Norte / Claustro | Vista axial directa al arce japonés del claustro y paso recto de 1,50 m a galería |
| **PB-08B** | Despensa / Office Cocina | `(13.20, 5.00) -> (17.00, 7.50)` | 3,80 × 2,50 m | 9,50 m² | Noreste | Columnas frío/despensa, bodega auxiliar y acceso directo a cocina |
| **PB-06** | Baño Completo PB (Bisagra) | `(3.85, 8.50) -> (7.15, 12.50)` | 3,30 × 4,00 m | 13,20 m² | Oeste / Baño | **Baño amplio (13,2 m²) a 4 pasos del Salón y Porche Sur** y pegado al Despacho |
| **PB-09** | Galería Pasillo Seguro Oeste | `(7.15, 8.50) -> (8.65, 12.50)` | 1,50 × 4,00 m | 6,00 m² | Paso Seguro | Pasillo limpio y recto de 1,50 m entre Hall, Baño PB y Salón sin cruzar la escalera |
| **PB-12** | Escalera Volada Roble (S↔PB↔P1) | `(8.65, 8.50) -> (10.00, 12.50)` | 1,35 × 4,00 m | 5,40 m² | Junto a Claustro | Escultura volada pegada al cristal del arce japonés; sube hacia Sur (Y=8.50→12.50) |
| **PB-07** | Patio Claustro Abierto | `(10.00, 8.50) -> (13.20, 11.70)` | 3,20 × 3,20 m | 10,24 m² | Núcleo Bioclimático | **100% abierto al cielo.** Arce japonés, tarima Iroko y canaleta AISI 316 |
| **PB-07B** | Galería Paso Sur Claustro | `(10.00, 11.70) -> (13.20, 12.50)` | 3,20 × 0,80 m | 2,56 m² | Claustro / Comedor | Paso acristalado conectando galería oeste, comedor y cocina |
| **PB-08** | Cocina con Isla Santos Fine | `(13.20, 7.50) -> (17.00, 12.50)` | 3,80 × 5,00 m | 19,00 m² | Este / Patio | Isla 2,80×1,00 m con Bora Pure, salida a claustro y eje directo hacia Barra Bar |
| **PB-10** | Salón Principal con Chimenea | `(3.85, 12.50) -> (9.85, 18.45)` | 6,00 × 5,95 m | 35,70 m² | Suroeste / Porche | Chimenea estanca 3 caras, TV 77", acceso inmediato a Baño PB y Porche Sur |
| **PB-11** | Comedor Principal | `(9.85, 12.50) -> (13.60, 18.45)` | 3,75 × 5,95 m | 22,31 m² | Sur / Claustro | Proporción equilibrada mirando simultáneamente al claustro y al jardín sur |
| **PB-16** | Barra de Bar / Vinoteca In-Out | `(13.60, 12.50) -> (17.00, 18.45)` | 3,40 × 5,95 m | 20,23 m² | Sureste / Porche | Barra con taburetes, tirador/vinoteca y ventana guillotina directa al Porche y Churrasqueira |
| **PB-14** | Porche Sur Techado + Churrasqueira | `(3.85, 18.45) -> (17.00, 21.45)` | 13,15 × 3,00 m | 39,45 m² | Sur / Pradera | Ancho completo cubierto por P1; Churrasqueira de granito al Este junto a la Barra Bar |
| **PB-15** | Pradera Césped Natural Sur | `(1.00, 21.45) -> (20.00, 30.00)` | 19,00 × 8,55 m | 162,00 m² | Sur | Jardín llano, sol de mediodía y preinstalación piscina Fase 2 |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Edificación PB (Norte) | `(3.85, 5.00) -> (17.00, 5.00)` | 13.15 m | -2.10 |
| **C-PB-N1** | `perimetral_parcial` | Despacho PB-05 | `(3.85, 5.00) -> (7.15, 5.00)` | 3.30 m | -0.85 |
| **C-PB-N2** | `perimetral_parcial` | Hall Principal PB-04 | `(7.15, 5.00) -> (13.20, 5.00)` | 6.05 m | -0.85 |
| **C-PB-N3** | `perimetral_parcial` | Despensa / Cocina PB-08B | `(13.20, 5.00) -> (17.00, 5.00)` | 3.80 m | -0.85 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Porche Sur PB-14 | `(3.85, 21.45) -> (17.00, 21.45)` | 13.15 m | 1.50 |
| **C-PB-S1** | `perimetral_parcial` | Ancho Salón PB-10 | `(3.85, 21.45) -> (9.85, 21.45)` | 6.00 m | 0.70 |
| **C-PB-S2** | `perimetral_parcial` | Ancho Comedor PB-11 | `(9.85, 21.45) -> (13.60, 21.45)` | 3.75 m | 0.70 |
| **C-PB-S3** | `perimetral_parcial` | Ancho Barra Bar PB-16 | `(13.60, 21.45) -> (17.00, 21.45)` | 3.40 m | 0.70 |
| **C-PB-O0** | `perimetral_total` | Fondo Total PB + Porche Sur (Oeste) | `(3.85, 5.00) -> (3.85, 21.45)` | 16.45 m | -1.65 |
| **C-PB-O1** | `perimetral_parcial` | Fondo Despacho PB-05 | `(3.85, 5.00) -> (3.85, 8.50)` | 3.50 m | -0.80 |
| **C-PB-O2** | `perimetral_parcial` | Fondo Baño PB-06 | `(3.85, 8.50) -> (3.85, 12.50)` | 4.00 m | -0.80 |
| **C-PB-O3** | `perimetral_parcial` | Fondo Salón PB-10 | `(3.85, 12.50) -> (3.85, 18.45)` | 5.95 m | -0.80 |
| **C-PB-O4** | `perimetral_parcial` | Fondo Porche Sur PB-14 | `(3.85, 18.45) -> (3.85, 21.45)` | 3.00 m | -0.80 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(17.00, 5.00) -> (17.00, 21.45)` | 16.45 m | 1.65 |
| **C-PB-E1** | `perimetral_parcial` | Despensa PB-08B | `(17.00, 5.00) -> (17.00, 7.50)` | 2.50 m | 0.80 |
| **C-PB-E2** | `perimetral_parcial` | Cocina Santos PB-08 | `(17.00, 7.50) -> (17.00, 12.50)` | 5.00 m | 0.80 |
| **C-PB-E3** | `perimetral_parcial` | Barra Bar PB-16 | `(17.00, 12.50) -> (17.00, 18.45)` | 5.95 m | 0.80 |
| **C-PB-E4** | `perimetral_parcial` | Porche Sur PB-14 | `(17.00, 18.45) -> (17.00, 21.45)` | 3.00 m | 0.80 |
| **C-PB-I1** | `interior_x` | Ancho Interior Patio Claustro PB-07 | `(10.00, 8.95) -> (13.20, 8.95)` | 3.20 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Patio Claustro PB-07 | `(10.45, 8.50) -> (10.45, 11.70)` | 3.20 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro PB, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-PB** | `SUBCUADRO` | PB-09 | `(7.80, 9.00)` | Subcuadro PB (alimentado 3x10 mm² desde CGMP en Sótano S-13) | SUB-PB |
| **EL-L01** | `LUZ` | PB-02 | `(9.50, 4.35)` | C1 Alumbrado exterior IP65 acceso norte | L-01 |
| **EL-L02** | `LUZ` | PB-05 | `(5.65, 6.85)` | C1 Luminaria lineal estudio 3000K + apliques | L-02 |
| **EL-L03** | `LUZ` | PB-04 | `(10.35, 6.85)` | C1 Foso perimetral LED Hall Principal | L-03 |
| **EL-L04** | `LUZ` | PB-06 | `(5.00, 10.90)` | C1 Downlights IP44 + espejo retroiluminado | L-04 |
| **EL-L05** | `LUZ` | PB-08 | `(15.10, 10.40)` | C1 Carril magnético 48V DALI sobre isla Santos | L-05 |
| **EL-L06** | `LUZ` | PB-10 | `(6.85, 15.60)` | C1 Escena Salón DALI 2700K | L-06 |
| **EL-L07** | `LUZ` | PB-11 | `(11.70, 15.60)` | C1 Luminaria suspendida mesa comedor | L-07 |
| **EL-L08** | `LUZ` | PB-16 | `(15.30, 15.60)` | C1 Colgantes barra de bar + LED vitrina botellas | L-08 |
| **EL-L09** | `LUZ` | PB-14 | `(10.40, 20.15)` | C1 Downlights IP65 techo iroko Porche Sur | L-09 |
| **EL-S01** | `SCHUKO` | PB-05 | `(5.65, 5.40)` | C2 Bloque 4 tomas Schuko mesa despacho | S-01 |
| **EL-S02** | `SCHUKO` | PB-06 | `(4.20, 11.40)` | C5 Base doble IP44 lavabo Baño PB | S-02 |
| **EL-S03** | `SCHUKO` | PB-08 | `(15.10, 11.50)` | C3 25A Inducción Bora + C5 EVOline isla | S-03 |
| **EL-S04** | `SCHUKO` | PB-10 | `(4.25, 15.40)` | C2 Bloque multimedia 6 Schuko tras TV 77" | S-04 |
| **EL-S05** | `SCHUKO` | PB-16 | `(16.55, 15.40)` | C4 Fuerza Barra Bar (vinoteca, tirador, hielo, cafetera) | S-05 |
| **EL-S06** | `SCHUKO` | PB-14 | `(16.60, 19.60)` | C2 Base doble estanca IP66 zona churrasqueira | S-06 |
| **EL-R01** | `RJ45` | PB-05 | `(6.35, 5.40)` | Toma doble RJ45 Cat 6A puesto despacho | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(4.25, 16.35)` | Toma doble RJ45 Cat 6A tras TV 77" | RJ45-02 |
| **EL-R03** | `RJ45` | PB-11 | `(11.70, 14.10)` | Punto de acceso Wi-Fi 7 PoE techo PB | AP-PB |
| **EL-R04** | `RJ45` | PB-14 | `(10.40, 19.20)` | Punto de acceso Wi-Fi 7 PoE Porche Sur | AP-EXT |

### 3.2 Líneas Principales Eléctricas PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR1** | `LINEA_POTENCIA` | Montante Sótano -> Subcuadro PB | `(5.95, 10.20); (7.80, 10.20); (7.80, 9.00)` | Derivación 3x10 mm² desde CGMP S-13 |
| **EL-TR2** | `LINEA_POTENCIA` | Subcuadro PB -> Cocina y Barra Bar | `(7.80, 9.00); (7.80, 8.10); (15.10, 8.10); (15.10, 11.50); (16.55, 11.50); (16.55, 15.40)` | Líneas C3/C4 Cocina + Barra Bar |
| **EL-TR3** | `LINEA_DATOS` | Montante Rack S-13 -> Despacho y Salón | `(5.95, 10.20); (6.35, 10.20); (6.35, 5.40)` | Enlace S/FTP Cat 6A Despacho |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Patinillo y Bocas VMC PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-PAT-PB** | `PATINILLO_CLIMA` | PB-06 | `(5.95, 10.20)` | Paso Sótano ↔ PB ↔ P1 ↔ Azotea | Patinillo vertical aerotermia y conductos VMC Zehnder |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(5.65, 7.65)` | +35 m³/h | Boca impulsión Despacho PB-05 |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(6.85, 13.70)` | +55 m³/h | Boca impulsión Salón PB-10 |
| **VMC-I03** | `VMC_IMPULSION` | PB-11 | `(11.70, 13.70)` | +35 m³/h | Boca impulsión Comedor PB-11 |
| **VMC-I04** | `VMC_IMPULSION` | PB-16 | `(15.30, 13.70)` | +35 m³/h | Boca impulsión Barra Bar PB-16 |
| **VMC-E01** | `VMC_EXTRACCION` | PB-06 | `(5.00, 11.80)` | -50 m³/h | Boca extracción Baño PB-06 |
| **VMC-E02** | `VMC_EXTRACCION` | PB-08 | `(15.10, 9.20)` | -50 m³/h | Boca extracción Cocina PB-08 |
| **VMC-E03** | `VMC_EXTRACCION` | PB-08B | `(15.10, 6.30)` | -25 m³/h | Boca extracción Despensa PB-08B |

### 4.2 Trazado de Conductos VMC PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D01** | `DUCTO_IMPULSION` | Patinillo -> Despacho PB-05 | `(5.95, 10.20); (5.95, 7.65); (5.65, 7.65)` | ComfoTube Ø90 mm +35 m³/h |
| **CL-D02** | `DUCTO_IMPULSION` | Patinillo -> Salón, Comedor y Barra Bar | `(5.95, 10.20); (5.95, 13.70); (15.30, 13.70)` | Troncal ComfoTube Ø90 mm (+55/+35/+35 m³/h) |
| **CL-D03** | `DUCTO_EXTRACCION` | Baño PB-06 -> Patinillo | `(5.00, 11.80); (5.95, 11.80); (5.95, 10.20)` | ComfoTube Ø90 mm -50 m³/h |
| **CL-D04** | `DUCTO_EXTRACCION` | Cocina y Despensa -> Patinillo | `(15.10, 6.30); (15.10, 9.20); (15.10, 8.20); (5.75, 8.20); (5.75, 10.20); (5.95, 10.20)` | ComfoTube Ø90 mm (-50/-25 m³/h) |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector PB y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-PB** | `COLECTOR_SR` | PB-09 | `(7.60, 12.10)` | Colector PB acero inox 8 vías empotrado en galería oeste | COL-PB (8V) |
| **SR-TH01** | `TERMOSTATO` | PB-05 | `(7.10, 7.90)` | Termostato Despacho PB-05 | T-01 |
| **SR-TH02** | `TERMOSTATO` | PB-06 | `(6.80, 12.10)` | Termostato Baño PB-06 | T-02 |
| **SR-TH03** | `TERMOSTATO` | PB-08 | `(13.50, 9.00)` | Termostato Cocina PB-08 | T-03 |
| **SR-TH04** | `TERMOSTATO` | PB-10 | `(6.20, 13.00)` | Termostato Salón PB-10 | T-04 |
| **SR-TH05** | `TERMOSTATO` | PB-11 | `(10.30, 13.00)` | Termostato Comedor PB-11 | T-05 |
| **SR-TH06** | `TERMOSTATO` | PB-16 | `(14.00, 13.00)` | Termostato Barra Bar PB-16 | T-06 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm en Baño y Ventanales Sur · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PB-01** | PB-05 | `(4.05, 5.20) -> (6.95, 8.30)` | 15 | `general` | 62 m |
| **SR-PB-02** | PB-04 | `(7.35, 5.20) -> (13.00, 8.30)` | 15 | `general` | 96 m |
| **SR-PB-03** | PB-06 | `(4.05, 8.70) -> (6.95, 12.30)` | 10 | `bano` | 94 m |
| **SR-PB-04** | PB-09 | `(7.35, 8.70) -> (8.45, 12.30)` | 15 | `general` | 34 m |
| **SR-PB-05** | PB-08 | `(13.40, 7.70) -> (16.80, 12.30)` | 15 | `general` | 94 m |
| **SR-PB-06** | PB-10 | `(4.05, 12.70) -> (9.65, 17.25)` | 15 | `general` | 98 m |
| **SR-PB-07** | PB-11 | `(10.05, 12.70) -> (13.40, 17.25)` | 15 | `general` | 82 m |
| **SR-PB-08** | PB-16 | `(13.80, 12.70) -> (16.80, 17.25)` | 15 | `general` | 76 m |
| **SR-PB-09V** | PB-SUR | `(4.05, 17.35) -> (16.80, 18.30)` | 10 | `ventanal` | 98 m |

---

## 6. Carpinterías, Puertas, Ventanas y Pasos Diáfanos (`layer-carpinterias`)

| ID | Tipo | Tramo / Ubicación | Coordenadas (X1, Y1) a (X2, Y2) | Apertura / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **VD-01** | `VANO_DIAFANO` | Salón PB-10 ↔ Comedor PB-11 (Sin muro) | `(9.85, 12.50) -> (9.85, 18.45)` | Espacio 100% diáfano sin tabique |
| **VD-02** | `VANO_DIAFANO` | Comedor PB-11 ↔ Barra Bar PB-16 (Sin muro) | `(13.60, 12.50) -> (13.60, 18.45)` | Espacio 100% diáfano sin tabique |
| **VD-03** | `VANO_DIAFANO` | Cocina PB-08 ↔ Barra Bar PB-16 (Sin muro) | `(13.60, 12.50) -> (17.00, 12.50)` | Conexión abierta cocina y barra |
| **VD-04** | `VANO_DIAFANO` | Galería PB-09 ↔ Salón PB-10 (Sin muro) | `(7.15, 12.50) -> (8.65, 12.50)` | Transición diáfana hacia zona día (1,50 m) |
| **VD-05** | `VANO_DIAFANO` | Hall PB-04 ↔ Galería PB-09 (Sin muro) | `(7.15, 8.50) -> (8.65, 8.50)` | Paso abierto recto 1,50 m Hall → Galería |
| **VD-06** | `VANO_DIAFANO` | Paso Sur Claustro PB-07B ↔ Comedor PB-11 | `(10.00, 12.50) -> (13.20, 12.50)` | Paso abierto galería sur claustro |
| **P-01** | `PUERTA_PIVOTANTE` | Acceso Principal Porche Norte -> Hall | `(8.80, 5.00) -> (10.20, 5.00)` | Pivotante Iroko 1,40 m (+Y) |
| **P-02** | `PUERTA_BATIENTE` | Hall/Galería -> Despacho PB-05 | `(7.15, 7.30) -> (7.15, 8.20)` | Batiente acústica 0,90 m (-X) |
| **P-03** | `PUERTA_BATIENTE` | Galería PB-09 -> Baño Completo PB-06 | `(7.15, 11.30) -> (7.15, 12.15)` | Batiente enrasada 0,85 m (-X) |
| **P-04** | `PUERTA_CORREDERA` | Cocina PB-08 -> Despensa PB-08B | `(14.50, 7.50) -> (15.50, 7.50)` | Corredera embutida 1,00 m |
| **P-05** | `PUERTA_CORREDERA` | Hall PB-04 -> Cocina PB-08 | `(13.20, 7.55) -> (13.20, 8.45)` | Corredera acristalada 0,90 m |
| **C-01** | `VENTANA` | Ventana Norte Despacho PB-05 | `(4.50, 5.00) -> (6.80, 5.00)` | Ventana Cortizo COR 80 2,30 m |
| **C-02** | `VENTANA` | Ventana Oeste Baño PB-06 (Translúcida) | `(3.85, 9.60) -> (3.85, 10.80)` | Oscilobatiente mate 1,20 m |
| **C-03** | `VENTANA` | Ventana Horizontal Este Cocina PB-08 | `(17.00, 8.40) -> (17.00, 11.40)` | Ventana corrida sobre encimera 3,00 m |
| **C-04** | `VENTANAL_CORREDERA` | Cristalera Norte Claustro (Hall → Patio) | `(10.10, 8.50) -> (13.10, 8.50)` | Fijo/corredera suelo a techo 3,00 m |
| **C-05** | `VENTANAL_CORREDERA` | Cristalera Este Claustro (Cocina → Patio) | `(13.20, 8.60) -> (13.20, 11.60)` | Corredera cota cero 3,00 m |
| **C-06** | `VENTANAL_CORREDERA` | Cristalera Oeste Claustro (Escalera → Patio) | `(10.00, 8.60) -> (10.00, 11.60)` | Cristalera fija panorámica 3,00 m |
| **C-07** | `VENTANAL_CORREDERA` | Gran Corredera Sur Salón PB-10 → Porche | `(4.40, 18.45) -> (9.50, 18.45)` | Cortizo Cor Vision Plus 5,10 m |
| **C-08** | `VENTANAL_CORREDERA` | Corredera Sur Comedor PB-11 → Porche | `(10.10, 18.45) -> (13.30, 18.45)` | Cortizo Cor Vision Plus 3,20 m |
| **C-09** | `VENTANA_PASAPLATOS` | Ventana Barra Bar PB-16 → Porche/Churrasqueira | `(14.00, 18.45) -> (16.60, 18.45)` | Guillotina / plegable barra In-Out 2,60 m |

