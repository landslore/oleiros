# Planta Baja: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Versión Compacta Legal 600 m² (Ord. 2B Oleiros) — PB-A: Baño Bisagra + Barra Bar In-Out + Claustro

Este documento actúa como el **Master Plan Semántico de Planta Baja (±0,00 m)** (Single Source of Truth) en la versión compacta `PB-A + P1-A + Sótano`, diseñada exactamente para cumplir **PXOM Oleiros Ordenanza 2B en parcela estándar de 600 m²** (Ocupación cerrada `114,20 m²` ≤ `120 m²` límite 20 %).

* **Cota de Nivel General:** `±0,00 m` (Pavimento terminado interior y enrasado exterior cota cero).
* **Huella Cerrada PB (sin patio abierto):** `114,20 m²` (`10,80 × 11,20 m` menos claustro `2,60 × 2,60 m`).
* **Superficies Exteriores Vinculadas:** Porche Peatonal Norte (`3,84 m²`), Patio Claustro Abierto (`6,76 m²`), Porche Sur Techado (`28,08 m²` · Fondo `2,60 m`), Pradera Césped Sur (`172,80 m²`).

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (PB-A Compacta 600 m²)

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Observaciones Funcionales |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PB-02** | Porche Peatonal Norte | `(6.65, 3.80) -> (9.85, 5.00)` | 3,20 × 1,20 m | 3,84 m² | Norte / Calle | Acceso noble ajardinado sin coches, granito y puerta pivotante Iroko |
| **PB-05** | Despacho / Habitación Invitados | `(3.85, 5.00) -> (6.65, 8.20)` | 2,80 × 3,20 m | 8,96 m² | Noroeste | Luz norte sin reflejos, sofá-cama y muro enrasado 1:1 con Baño PB-06 |
| **PB-04** | Hall / Recibidor Principal | `(6.65, 5.00) -> (11.55, 8.20)` | 4,90 × 3,20 m | 15,68 m² | Norte / Claustro | Vista axial directa al arce japonés del claustro y paso recto de 1,20 m |
| **PB-08B** | Despensa / Office Cocina | `(11.55, 5.00) -> (14.65, 7.20)` | 3,10 × 2,20 m | 6,82 m² | Noreste | Columnas frío/despensa y acceso directo a cocina |
| **PB-06** | Baño Completo PB (Bisagra) | `(3.85, 8.20) -> (6.65, 11.80)` | 2,80 × 3,60 m | 10,08 m² | Oeste / Baño | **A 4 pasos del Salón y Porche Sur** y pegado al Despacho |
| **PB-09** | Galería Pasillo Seguro Oeste | `(6.65, 8.20) -> (7.85, 11.80)` | 1,20 × 3,60 m | 4,32 m² | Paso Seguro | Pasillo limpio y recto de 1,20 m sin cruzar la escalera |
| **PB-12** | Escalera Volada Roble (S↔PB↔P1) | `(7.85, 8.20) -> (8.95, 11.80)` | 1,10 × 3,60 m | 3,96 m² | Junto a Claustro | Escultura volada pegada al cristal del arce japonés; sube hacia Sur |
| **PB-07** | Patio Claustro Abierto | `(8.95, 8.20) -> (11.55, 10.80)` | 2,60 × 2,60 m | 6,76 m² | Núcleo Bioclimático | **100% abierto al cielo.** Arce japonés, tarima Iroko y canaleta AISI 316 |
| **PB-07B** | Galería Paso Sur Claustro | `(8.95, 10.80) -> (11.55, 11.80)` | 2,60 × 1,00 m | 2,60 m² | Claustro / Comedor | Paso acristalado conectando escalera, comedor y cocina |
| **PB-08** | Cocina con Isla Santos Fine | `(11.55, 7.20) -> (14.65, 11.80)` | 3,10 × 4,60 m | 14,26 m² | Este / Patio | Isla 2,40×1,00 m con Bora Pure, salida a claustro y eje hacia Barra Bar |
| **PB-10** | Salón Principal con Chimenea | `(3.85, 11.80) -> (8.65, 16.20)` | 4,80 × 4,40 m | 21,12 m² | Suroeste / Porche | Chimenea estanca 3 caras, TV 77", acceso inmediato a Baño PB y Porche |
| **PB-11** | Comedor Principal | `(8.65, 11.80) -> (11.85, 16.20)` | 3,20 × 4,40 m | 14,08 m² | Sur / Claustro | Proporción equilibrada mirando simultáneamente al claustro y jardín sur |
| **PB-16** | Barra de Bar / Vinoteca In-Out | `(11.85, 11.80) -> (14.65, 16.20)` | 2,80 × 4,40 m | 12,32 m² | Sureste / Porche | Barra con taburetes, vinoteca y ventana pasaplatos al Porche/Churrasqueira |
| **PB-14** | Porche Sur Techado + Churrasqueira | `(3.85, 16.20) -> (14.65, 18.80)` | 10,80 × 2,60 m | 28,08 m² | Sur / Pradera | Tarima Iroko cota cero y Churrasqueira de granito al Este junto a Barra Bar |
| **PB-15** | Pradera Césped Natural Sur | `(1.00, 18.80) -> (17.50, 29.00)` | 16,50 × 10,20 m | 168,30 m² | Sur | Jardín llano soleado en parcela 600 m² y preinstalación piscina Fase 2 |

---

## 2. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PB-N0** | `perimetral_total` | Ancho Total Edificación PB (Norte) | `(3.85, 5.00) -> (14.65, 5.00)` | 10.80 m | -2.00 |
| **C-PB-N1** | `perimetral_parcial` | Despacho PB-05 | `(3.85, 5.00) -> (6.65, 5.00)` | 2.80 m | -0.80 |
| **C-PB-N2** | `perimetral_parcial` | Hall Principal PB-04 | `(6.65, 5.00) -> (11.55, 5.00)` | 4.90 m | -0.80 |
| **C-PB-N3** | `perimetral_parcial` | Despensa / Cocina PB-08B | `(11.55, 5.00) -> (14.65, 5.00)` | 3.10 m | -0.80 |
| **C-PB-S0** | `perimetral_total` | Ancho Total Porche Sur PB-14 | `(3.85, 18.80) -> (14.65, 18.80)` | 10.80 m | 1.50 |
| **C-PB-S1** | `perimetral_parcial` | Ancho Salón PB-10 | `(3.85, 18.80) -> (8.65, 18.80)` | 4.80 m | 0.70 |
| **C-PB-S2** | `perimetral_parcial` | Ancho Comedor PB-11 | `(8.65, 18.80) -> (11.85, 18.80)` | 3.20 m | 0.70 |
| **C-PB-S3** | `perimetral_parcial` | Ancho Barra Bar PB-16 | `(11.85, 18.80) -> (14.65, 18.80)` | 2.80 m | 0.70 |
| **C-PB-O0** | `perimetral_total` | Fondo Total PB + Porche Sur | `(3.85, 5.00) -> (3.85, 18.80)` | 13.80 m | -1.60 |
| **C-PB-O1** | `perimetral_parcial` | Despacho PB-05 | `(3.85, 5.00) -> (3.85, 8.20)` | 3.20 m | -0.75 |
| **C-PB-O2** | `perimetral_parcial` | Baño PB-06 | `(3.85, 8.20) -> (3.85, 11.80)` | 3.60 m | -0.75 |
| **C-PB-O3** | `perimetral_parcial` | Salón PB-10 | `(3.85, 11.80) -> (3.85, 16.20)` | 4.40 m | -0.75 |
| **C-PB-O4** | `perimetral_parcial` | Porche Sur PB-14 | `(3.85, 16.20) -> (3.85, 18.80)` | 2.60 m | -0.75 |
| **C-PB-E0** | `perimetral_total` | Fondo Total Fachada Este | `(14.65, 5.00) -> (14.65, 18.80)` | 13.80 m | 1.60 |
| **C-PB-E1** | `perimetral_parcial` | Despensa PB-08B | `(14.65, 5.00) -> (14.65, 7.20)` | 2.20 m | 0.75 |
| **C-PB-E2** | `perimetral_parcial` | Cocina Santos PB-08 | `(14.65, 7.20) -> (14.65, 11.80)` | 4.60 m | 0.75 |
| **C-PB-E3** | `perimetral_parcial` | Barra Bar PB-16 | `(14.65, 11.80) -> (14.65, 16.20)` | 4.40 m | 0.75 |
| **C-PB-E4** | `perimetral_parcial` | Porche Sur PB-14 | `(14.65, 16.20) -> (14.65, 18.80)` | 2.60 m | 0.75 |
| **C-PB-I1** | `interior_x` | Ancho Interior Claustro PB-07 | `(8.95, 8.60) -> (11.55, 8.60)` | 2.60 m | 0.00 |
| **C-PB-I2** | `interior_y` | Fondo Interior Claustro PB-07 | `(9.35, 8.20) -> (9.35, 10.80)` | 2.60 m | 0.00 |

---

## 3. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 3.1 Subcuadro PB, Puntos de Luz, Schuko y RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-PB** | `SUBCUADRO` | PB-09 | `(7.25, 8.65)` | Subcuadro PB (alimentado 3x10 mm² desde CGMP S-13) | SUB-PB |
| **EL-L01** | `LUZ` | PB-02 | `(8.25, 4.45)` | C1 Alumbrado exterior IP65 acceso norte | L-01 |
| **EL-L02** | `LUZ` | PB-05 | `(5.25, 6.60)` | C1 Luminaria lineal estudio 3000K | L-02 |
| **EL-L03** | `LUZ` | PB-04 | `(9.10, 6.60)` | C1 Foso perimetral LED Hall | L-03 |
| **EL-L04** | `LUZ` | PB-06 | `(5.25, 10.20)` | C1 Downlights IP44 + espejo LED | L-04 |
| **EL-L05** | `LUZ` | PB-08 | `(13.10, 9.60)` | C1 Carril magnético 48V DALI isla Santos | L-05 |
| **EL-L06** | `LUZ` | PB-10 | `(6.25, 14.10)` | C1 Escena Salón DALI 2700K | L-06 |
| **EL-L07** | `LUZ` | PB-11 | `(10.25, 14.10)` | C1 Colgante mesa comedor | L-07 |
| **EL-L08** | `LUZ` | PB-16 | `(13.25, 14.10)` | C1 Colgantes barra bar + LED vitrina | L-08 |
| **EL-L09** | `LUZ` | PB-14 | `(9.25, 17.50)` | C1 Downlights IP65 techo iroko Porche Sur | L-09 |
| **EL-S01** | `SCHUKO` | PB-05 | `(5.25, 5.40)` | C2 Bloque 4 tomas Schuko despacho | S-01 |
| **EL-S02** | `SCHUKO` | PB-06 | `(4.20, 10.80)` | C5 Base doble IP44 lavabo | S-02 |
| **EL-S03** | `SCHUKO` | PB-08 | `(13.10, 10.70)` | C3 25A Inducción Bora + EVOline isla | S-03 |
| **EL-S04** | `SCHUKO` | PB-10 | `(4.20, 14.00)` | C2 Bloque multimedia 6 Schuko TV 77" | S-04 |
| **EL-S05** | `SCHUKO` | PB-16 | `(14.25, 14.00)` | C4 Fuerza Barra Bar (vinoteca, tirador, hielo) | S-05 |
| **EL-S06** | `SCHUKO` | PB-14 | `(14.25, 17.20)` | C2 Base doble estanca IP66 churrasqueira | S-06 |
| **EL-R01** | `RJ45` | PB-05 | `(5.90, 5.40)` | Toma doble RJ45 Cat 6A despacho | RJ45-01 |
| **EL-R02** | `RJ45` | PB-10 | `(4.20, 14.90)` | Toma doble RJ45 Cat 6A TV 77" | RJ45-02 |
| **EL-R03** | `RJ45` | PB-11 | `(10.25, 12.80)` | Punto de acceso Wi-Fi 7 PoE PB | AP-PB |
| **EL-R04** | `RJ45` | PB-14 | `(9.25, 16.70)` | Punto de acceso Wi-Fi 7 PoE Porche Sur | AP-EXT |

### 3.2 Líneas Principales Eléctricas PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR1** | `LINEA_POTENCIA` | Montante Sótano -> Subcuadro PB | `(5.60, 9.80); (7.25, 9.80); (7.25, 8.65)` | Derivación 3x10 mm² |
| **EL-TR2** | `LINEA_POTENCIA` | Subcuadro PB -> Cocina y Barra Bar | `(7.25, 8.65); (7.25, 7.80); (13.10, 7.80); (13.10, 10.70); (14.25, 10.70); (14.25, 14.00)` | Líneas C3/C4 |
| **EL-TR3** | `LINEA_DATOS` | Montante Rack -> Despacho | `(5.60, 9.80); (5.90, 9.80); (5.90, 5.40)` | Enlace S/FTP Cat 6A |

---

## 4. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 4.1 Patinillo y Bocas VMC PB

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-PAT-PB** | `PATINILLO_CLIMA` | PB-06 | `(5.60, 9.80)` | Paso Sótano ↔ PB ↔ P1 ↔ Azotea | Patinillo vertical aerotermia y VMC |
| **VMC-I01** | `VMC_IMPULSION` | PB-05 | `(5.25, 7.40)` | +30 m³/h | Boca impulsión Despacho |
| **VMC-I02** | `VMC_IMPULSION` | PB-10 | `(6.25, 12.60)` | +50 m³/h | Boca impulsión Salón |
| **VMC-I03** | `VMC_IMPULSION` | PB-11 | `(10.25, 12.60)` | +30 m³/h | Boca impulsión Comedor |
| **VMC-I04** | `VMC_IMPULSION` | PB-16 | `(13.25, 12.60)` | +30 m³/h | Boca impulsión Barra Bar |
| **VMC-E01** | `VMC_EXTRACCION` | PB-06 | `(5.25, 11.10)` | -45 m³/h | Boca extracción Baño PB |
| **VMC-E02** | `VMC_EXTRACCION` | PB-08 | `(13.10, 8.60)` | -50 m³/h | Boca extracción Cocina |
| **VMC-E03** | `VMC_EXTRACCION` | PB-08B | `(13.10, 6.10)` | -25 m³/h | Boca extracción Despensa |

### 4.2 Conductos VMC PB

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D01** | `DUCTO_IMPULSION` | Patinillo -> Despacho | `(5.60, 9.80); (5.60, 7.40); (5.25, 7.40)` | ComfoTube Ø90 mm |
| **CL-D02** | `DUCTO_IMPULSION` | Patinillo -> Salón, Comedor y Bar | `(5.60, 9.80); (5.60, 12.60); (13.25, 12.60)` | Troncal ComfoTube Ø90 mm |
| **CL-D03** | `DUCTO_EXTRACCION` | Baño PB -> Patinillo | `(5.25, 11.10); (5.60, 11.10); (5.60, 9.80)` | ComfoTube Ø90 mm |
| **CL-D04** | `DUCTO_EXTRACCION` | Cocina y Despensa -> Patinillo | `(13.10, 6.10); (13.10, 8.60); (13.10, 7.90); (5.40, 7.90); (5.40, 9.80); (5.60, 9.80)` | ComfoTube Ø90 mm |

---

## 5. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 5.1 Colector PB y Termostatos

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-PB** | `COLECTOR_SR` | PB-09 | `(7.25, 11.40)` | Colector PB acero inox 8 vías | COL-PB (8V) |
| **SR-TH01** | `TERMOSTATO` | PB-05 | `(6.30, 7.60)` | Termostato Despacho | T-01 |
| **SR-TH02** | `TERMOSTATO` | PB-06 | `(6.30, 11.40)` | Termostato Baño PB | T-02 |
| **SR-TH03** | `TERMOSTATO` | PB-08 | `(11.85, 8.60)` | Termostato Cocina | T-03 |
| **SR-TH04** | `TERMOSTATO` | PB-10 | `(5.80, 12.20)` | Termostato Salón | T-04 |
| **SR-TH05** | `TERMOSTATO` | PB-11 | `(9.10, 12.20)` | Termostato Comedor | T-05 |
| **SR-TH06** | `TERMOSTATO` | PB-16 | `(12.20, 12.20)` | Termostato Barra Bar | T-06 |

### 5.2 Circuitos PEX-a Ø16 mm (10 cm Baño y Ventanales Sur · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PB-01** | PB-05 | `(4.05, 5.20) -> (6.45, 8.00)` | 15 | `general` | 48 m |
| **SR-PB-02** | PB-04 | `(6.85, 5.20) -> (11.35, 8.00)` | 15 | `general` | 72 m |
| **SR-PB-03** | PB-06 | `(4.05, 8.40) -> (6.45, 11.60)` | 10 | `bano` | 74 m |
| **SR-PB-04** | PB-09 | `(6.85, 8.40) -> (7.65, 11.60)` | 15 | `general` | 24 m |
| **SR-PB-05** | PB-08 | `(11.75, 7.40) -> (14.45, 11.60)` | 15 | `general` | 72 m |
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
| **P-04** | `PUERTA_CORREDERA` | Cocina PB-08 -> Despensa PB-08B | `(12.60, 7.20) -> (13.60, 7.20)` | Corredera embutida 1,00 m |
| **P-05** | `PUERTA_CORREDERA` | Hall PB-04 -> Cocina PB-08 | `(11.55, 7.25) -> (11.55, 8.15)` | Corredera acristalada 0,90 m |
| **C-01** | `VENTANA` | Ventana Norte Despacho PB-05 | `(4.40, 5.00) -> (6.10, 5.00)` | Cortizo COR 80 1,70 m |
| **C-02** | `VENTANA` | Ventana Oeste Baño PB-06 | `(3.85, 9.20) -> (3.85, 10.40)` | Oscilobatiente mate 1,20 m |
| **C-03** | `VENTANA` | Ventana Horizontal Este Cocina PB-08 | `(14.65, 8.00) -> (14.65, 10.80)` | Ventana corrida encimera 2,80 m |
| **C-04** | `VENTANAL_CORREDERA` | Cristalera Norte Claustro | `(9.05, 8.20) -> (11.45, 8.20)` | Suelo a techo 2,40 m |
| **C-05** | `VENTANAL_CORREDERA` | Cristalera Este Claustro | `(11.55, 8.30) -> (11.55, 10.70)` | Corredera cota cero 2,40 m |
| **C-06** | `VENTANAL_CORREDERA` | Cristalera Oeste Claustro | `(8.95, 8.30) -> (8.95, 10.70)` | Fija panorámica 2,40 m |
| **C-07** | `VENTANAL_CORREDERA` | Gran Corredera Sur Salón → Porche | `(4.30, 16.20) -> (8.30, 16.20)` | Cortizo Cor Vision Plus 4,00 m |
| **C-08** | `VENTANAL_CORREDERA` | Corredera Sur Comedor → Porche | `(8.90, 16.20) -> (11.60, 16.20)` | Cortizo Cor Vision Plus 2,70 m |
| **C-09** | `VENTANA_PASAPLATOS` | Ventana Barra Bar → Porche/Churrasqueira | `(12.10, 16.20) -> (14.35, 16.20)` | Guillotina / plegable barra In-Out 2,25 m |
