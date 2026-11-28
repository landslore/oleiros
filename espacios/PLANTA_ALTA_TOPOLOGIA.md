# Planta Alta: Topología Espacial, Bounding Boxes y Grafo de Adyacencia
## Opción A: 4 Dormitorios Completos + Sala Multiusos Atardecer (16 m²) + Galería Claustro

Este documento actúa como el **Master Plan Semántico de Planta Primera (+3,15 m)** (Single Source of Truth). Permite a cualquier agente de IA o software CAD consultar instantáneamente las dimensiones, coordenadas envolventes y puntos de enganche de las estancias de noche y ocio sin parsear archivos vectoriales.

* **Cota de Nivel General:** `+3,15 m` (Pavimento terminado de roble natural y porcelánico C3).
* **Altura Libre:** `2,65 m` a falso techo continuo con foso perimetral de iluminación indirecta.
* **Superficie Útil Interior P1:** `155,00 m²` útiles interiores.
* **Superficie Construida P1:** `175,00 m²` cerrados.
* **Programa Arquitectónico Optimizado (Opción A):**
  * **4 Dormitorios Completos:**
    1. **Master Suite Matrimonio (`PA-20`):** $13,35\text{ m²}$ zona dormitorio + Gran Vestidor en U `PA-21` ($17,10\text{ m²}$) + Baño privado de lujo `PA-22` ($15,20\text{ m²}$) con bañera exenta y ducha. Total suite: $45,65\text{ m²}$.
    2. **Dormitorio Infantil Niña (`PA-17`):** $14,68\text{ m²}$ ($3,30 \times 4,45\text{ m}$), ventanal de suelo a techo al Sur sobre porche.
    3. **Dormitorio Infantil Niño (`PA-18`):** $14,24\text{ m²}$ ($3,20 \times 4,45\text{ m}$), ventanal de suelo a techo al Sur sobre porche.
    4. **Dormitorio 4 / Invitados / Despacho P1 (`PA-25`):** $16,24\text{ m²}$ ($3,65 \times 4,45\text{ m}$), en esquina Suroeste con ventanal Sur y ventana Oeste al atardecer.
  * **Sala Multiusos Atardecer / Cine / Estar Familiar (`PA-19B`):**
    * $16,43\text{ m²}$ libres ($3,65 \times 4,50\text{ m}$), de formato cuadrangular óptimo en el Ala Oeste.
    * Incorpora el **Gran Mirador Panorámico C-18** ($3,00 \times 2,20\text{ m}$) orientado a poniente para contemplar el atardecer, sofá en L y pantalla multimedia 85".
    * Puerta independiente `P-19B` con acceso directo desde el distribuidor central general.
  * **Baño Compartido Hijos / Invitados (`PA-19`):**
    * $9,20\text{ m²}$ ($2,30 \times 4,00\text{ m}$), con mueble doble lavabo suspendido, ducha enrasada $150 \times 90\text{ cm}$, inodoro suspendido Geberit y ventana exterior Oeste `C-16`.
    * **Puerta `P-11` con acceso 100% directo e independiente** frente al desembarco de escalera en `Y = 12.50`. Cero intromisión en la sala multiusos.
  * **Galería Mirador y Rincón de Estudio Claustro (`PA-09` & `PA-16`):**
    * `PA-09` Galería Oeste ($10,00\text{ m²}$): Discurre entre la escalera y el patio, con gran frente acristalado continuo mirando al arce japonés.
    * `PA-16` Galería Sur y Zona Estudio ($25,65\text{ m²}$): Conecta el distribuidor con la suite este e integra un pupitre/estudio infantil frente a la luz cenital del claustro.
  * **Patio Claustro Abierto (`PA-07`):**
    * Hueco cenital libre al cielo de $3,20 \times 3,20\text{ m}$ ($10,24\text{ m²}$), exactamente coincidente 1:1 con Planta Baja.

---

## 1. Matriz Canónica de Estancias y Bounding Boxes (P1 Opción A)

*Escala de coordenadas canónica: 50 unidades de plano = 1,00 metro real.*

| ID | Estancia / Espacio | Cota Real en Metros (X1, Y1) a (X2, Y2) | Dimensión Libre (Ancho × Fondo) | Sup. Útil | Orientación Solar | Vistas / Ventilación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PA-07** | Patio Claustro Abierto (Hueco Cenital) | `(10.00, 8.50) -> (13.20, 11.70)` | 3,20 × 3,20 m | 10,24 m² | Núcleo Bioclimático | Hueco libre al cielo vertical 1:1 coincidente con PB-07 |
| **PA-07B**| Galería Paso Sur Claustro | `(10.00, 11.70) -> (13.20, 12.50)`| 3,20 × 0,80 m | 2,56 m² | Claustro / Distribuidor | Paso vidriado sur entre galería oeste y zona este |
| **PA-12** | Hueco y Desembarco Escalera Volada | `(6.15, 8.50) -> (7.50, 12.50)` | 1,35 × 4,00 m | 5,40 m² | Oeste / Cenital | Doble altura sobre escalera roble. Desembarco en cota +3,15 m a Y = 12.50 m |
| **PA-09** | Galería Mirador Oeste Claustro | `(7.50, 8.50) -> (10.00, 12.50)`| 2,50 × 4,00 m | 10,00 m² | Este / Claustro | Cristalera continua mirando al arce japonés del patio central |
| **PA-19** | Baño Compartido Hijos / Invitados | `(3.85, 8.50) -> (6.15, 12.50)` | 2,30 × 4,00 m | 9,20 m² | Oeste / Fachada | Ventana exterior Oeste C-16, doble seno, ducha 150×90 cm y puerta P-11 al desembarco |
| **PA-19B**| Sala Multiusos Atardecer / Cine | `(3.85, 12.50) -> (7.50, 17.00)` | 3,65 × 4,50 m | 16,43 m² | Oeste / Poniente | **16 m² formato óptimo.** Gran Mirador C-18 al atardecer, sofá L, pantalla 85", puerta P-19B |
| **PA-16** | Galería Distribuidora y Rincón Estudio | `(7.50, 12.50) -> (13.20, 17.00)`| 5,70 × 4,50 m | 25,65 m² | Centro / Claustro | Cristalera panorámica C-15 (3,20 m) con vistas directas al claustro y rincón de estudio |
| **PA-25** | Dormitorio 4 / Invitados / Despacho P1 | `(3.85, 17.00) -> (7.50, 21.45)` | 3,65 × 4,45 m | 16,24 m² | Sur y Oeste | Doble orientación: ventanal Sur sobre porche y ventana Oeste al atardecer |
| **PA-17** | Dormitorio Infantil Niña | `(7.50, 17.00) -> (10.80, 21.45)`| 3,30 × 4,45 m | 14,68 m² | Sur / Jardín | Ventanal suelo a techo C-12 (2,40 m) volando sobre porche sur |
| **PA-18** | Dormitorio Infantil Niño | `(10.80, 17.00) -> (14.00, 21.45)`| 3,20 × 4,45 m | 14,24 m² | Sur / Jardín | Ventanal suelo a techo C-13 (2,40 m) volando sobre porche sur |
| **PA-20** | Master Suite Matrimonio (Dormitorio) | `(14.00, 17.00) -> (17.00, 21.45)`| 3,00 × 4,45 m | 13,35 m² | Sur / Sureste | Ventanal suelo a techo C-14 (2,80 m) volando sobre porche sur |
| **PA-21** | Gran Vestidor Suite (sobre Cocina) | `(13.20, 12.50) -> (17.00, 17.00)`| 3,80 × 4,50 m | 17,10 m² | Este / Claustro | Armarios continuos en U, tocador, luz natural y paso privado a baño suite |
| **PA-22** | Baño Privado Suite (sobre Cocina) | `(13.20, 8.50) -> (17.00, 12.50)`| 3,80 × 4,00 m | 15,20 m² | Norte y Este | Doble seno, bañera exenta y ducha 160×90 cm, ventanas C-11 (N) y C-11B (E) |
| **PA-24** | Campo Solar Fotovoltaico (6,3 kWp)| `Cubierta Superior (+6,50 m)` | Azotea Alta P1 | 42,00 m² | Sur 30° Óptimo | 14 paneles monocristalinos 450W libres de sombras |

---

## 2. Grafo de Circulación 100% Independiente y Limpio

```text
               [Escalera Volada PB-12 desde PB (Ala Oeste)]
                                    │
                   (Doble altura abierta con luz cenital)
                                    ▼ (Llegada en cota +3,15 m a Y = 12.50 m)
                      [Desembarco de Escalera P1]
                                    │
         ┌──────────────────────────┼──────────────────────────┬──────────────────────────┐
         │ (P-11: Puerta Norte)     │ (P-19B: Puerta Oeste)    │ (Pasillo hacia el Sur)   │ (Galerías Claustro PA-09/16)
         ▼                          ▼                          ▼                          ▼
   [BAÑO HIJOS / INVITADOS]     [SALA MULTIUSOS ATARDECER]  [DISTRIBUIDOR DE NOCHE]    [Vistas al Arce Japonés]
        (PA-19, 9,20 m²)            (PA-19B, 16,43 m²)                 │               Zona de estudio integrada
     ★ VENTANA EXTERIOR C-16      ★ GRAN MIRADOR PONIENTE C-18         ├──────────┬──────────┬──────────┐
     Doble seno + Ducha 150×90    Sofá L + Pantalla 85"                │ (P-25)   │ (P-12)   │ (P-13)   │ (P-14)
     Acceso 100% independiente    Estar familiar y cine                ▼          ▼          ▼          ▼
                                                                  [DORM. 4]  [DORM. NIÑA][DORM. NIÑO][MASTER SUITE]
                                                                   (PA-25)    (PA-17)    (PA-18)     ├──► [Dorm. PA-20 (13,4m²)]
                                                                  16,24 m²   14,68 m²   14,24 m²     └──► [Ala Este Privada]
                                                                 (Sur+Oeste)(Jardín Sur)(Jardín Sur)        ├──► [Vestidor PA-21 (17,1m²)]
                                                                                                            └──► [Baño Suite PA-22 (15,2m²)]
```

---

## 3. Cotas Interiores y Perimetrales (`layer-cotas`)

| ID | Tipo | Tramo / Descripción | Coordenadas (X1, Y1) a (X2, Y2) | Medida (m) | Desfase (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C-PA-N0** | `perimetral_total` | Ancho Total Planta Primera (Norte) | `(3.85, 8.50) -> (17.00, 8.50)` | 13.15 m | -2.10 |
| **C-PA-N1** | `perimetral_parcial` | Ala Oeste Norte (Baño Hijos PA-19) | `(3.85, 8.50) -> (6.15, 8.50)` | 2.30 m | -1.00 |
| **C-PA-N2** | `perimetral_parcial` | Hueco Escalera PA-12 | `(6.15, 8.50) -> (7.50, 8.50)` | 1.35 m | -1.00 |
| **C-PA-N3** | `perimetral_parcial` | Galería Mirador Oeste PA-09 | `(7.50, 8.50) -> (10.00, 8.50)` | 2.50 m | -1.00 |
| **C-PA-N4** | `perimetral_parcial` | Hueco Claustro Abierto PA-07 | `(10.00, 8.50) -> (13.20, 8.50)` | 3.20 m | -1.00 |
| **C-PA-N5** | `perimetral_parcial` | Ala Este Norte (Baño Suite PA-22) | `(13.20, 8.50) -> (17.00, 8.50)` | 3.80 m | -1.00 |
| **C-PA-S0** | `perimetral_total` | Ancho Total Fachada Sur Dormitorios | `(3.85, 21.45) -> (17.00, 21.45)` | 13.15 m | 1.85 |
| **C-PA-S1** | `perimetral_parcial` | Dormitorio 4 / Invitados PA-25 | `(3.85, 21.45) -> (7.50, 21.45)` | 3.65 m | 0.90 |
| **C-PA-S2** | `perimetral_parcial` | Dormitorio Infantil Niña PA-17 | `(7.50, 21.45) -> (10.80, 21.45)` | 3.30 m | 0.90 |
| **C-PA-S3** | `perimetral_parcial` | Dormitorio Infantil Niño PA-18 | `(10.80, 21.45) -> (14.00, 21.45)` | 3.20 m | 0.90 |
| **C-PA-S4** | `perimetral_parcial` | Master Suite Dormitorio PA-20 | `(14.00, 21.45) -> (17.00, 21.45)` | 3.00 m | 0.90 |
| **C-PA-O0** | `perimetral_total` | Fondo Total Fachada Oeste P1 | `(3.85, 8.50) -> (3.85, 21.45)` | 12.95 m | -1.80 |
| **C-PA-O1** | `perimetral_parcial` | Fondo Baño Hijos PA-19 | `(3.85, 8.50) -> (3.85, 12.50)` | 4.00 m | -0.85 |
| **C-PA-O2** | `perimetral_parcial` | Fondo Sala Multiusos PA-19B | `(3.85, 12.50) -> (3.85, 17.00)` | 4.50 m | -0.85 |
| **C-PA-O3** | `perimetral_parcial` | Fondo Dormitorio 4 PA-25 | `(3.85, 17.00) -> (3.85, 21.45)` | 4.45 m | -0.85 |
| **C-PA-E0** | `perimetral_total` | Fondo Total Fachada Este P1 | `(17.00, 8.50) -> (17.00, 21.45)` | 12.95 m | 1.80 |
| **C-PA-E1** | `perimetral_parcial` | Fondo Baño Suite PA-22 | `(17.00, 8.50) -> (17.00, 12.50)` | 4.00 m | 0.85 |
| **C-PA-E2** | `perimetral_parcial` | Fondo Vestidor Suite PA-21 | `(17.00, 12.50) -> (17.00, 17.00)` | 4.50 m | 0.85 |
| **C-PA-E3** | `perimetral_parcial` | Fondo Master Suite PA-20 | `(17.00, 17.00) -> (17.00, 21.45)` | 4.45 m | 0.85 |
| **C-PA-I1** | `interior_x` | Ancho Interior Patio Claustro PA-07 | `(10.00, 8.95) -> (13.20, 8.95)` | 3.20 m | 0.00 |
| **C-PA-I2** | `interior_y` | Fondo Interior Patio Claustro PA-07 | `(10.45, 8.50) -> (10.45, 11.70)` | 3.20 m | 0.00 |
| **C-PA-I3** | `interior_x` | Ancho Interior Sala Multiusos PA-19B | `(3.85, 16.45) -> (7.50, 16.45)` | 3.65 m | 0.00 |
| **C-PA-I4** | `interior_x` | Ancho Interior Galería Estudio PA-16 | `(7.50, 16.45) -> (13.20, 16.45)` | 5.70 m | 0.00 |
| **C-PA-I5** | `interior_x` | Ancho Interior Vestidor PA-21 | `(13.20, 16.45) -> (17.00, 16.45)` | 3.80 m | 0.00 |

---

## 4. Electricidad y Mecanismos REBT (`layer-electricidad`)

### 4.1 Subcuadro P1, Tomas Schuko, Puntos de Luz y Red RJ45

| ID | Tipo | Estancia | Coordenada (X, Y) | Circuito / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **EL-SUB-P1** | `SUBCUADRO` | PA-16 | `(7.75, 12.85)` | Subcuadro Secundario P1 (alimentado 3x10 mm² desde CGMP PB-13, C1-P1 a C5-P1) | SUB-P1 |
| **EL-L21** | `LUZ` | PA-19 | `(5.00, 10.90)` | C1-P1 Downlights IP44 + espejo LED anti-vaho | L-21 |
| **EL-L22** | `LUZ` | PA-09 | `(8.75, 11.00)` | C1-P1 Foso LED lineal galería oeste claustro | L-22 |
| **EL-L23** | `LUZ` | PA-22 | `(15.10, 10.90)` | C1-P1 Downlights IP44 + luz indirecta bañera | L-23 |
| **EL-L24** | `LUZ` | PA-19B | `(5.65, 15.15)` | C1-P1 Escena Cine DALI regulable 2700K | L-24 |
| **EL-L25** | `LUZ` | PA-16 | `(10.35, 15.15)` | C1-P1 Foso perimetral + luz pupitre estudio | L-25 |
| **EL-L26** | `LUZ` | PA-21 | `(15.10, 15.15)` | C1-P1 Carril lineal vestidor + LED interior armarios | L-26 |
| **EL-L27** | `LUZ` | PA-25 | `(5.65, 19.60)` | C1-P1 Punto central + apliques cabecero Dorm. 4 | L-27 |
| **EL-L28** | `LUZ` | PA-17 | `(9.15, 19.60)` | C1-P1 Punto central + luz lectura Dorm. Niña | L-28 |
| **EL-L29** | `LUZ` | PA-18 | `(12.40, 19.60)` | C1-P1 Punto central + luz lectura Dorm. Niño | L-29 |
| **EL-L30** | `LUZ` | PA-20 | `(15.50, 19.60)` | C1-P1 Foso cabecero + colgantes mesillas Suite | L-30 |
| **EL-S21** | `SCHUKO` | PA-19 | `(4.20, 11.40)` | C5-P1 Base doble IP44 junto a lavabo doble | S-21 |
| **EL-S22** | `SCHUKO` | PA-22 | `(16.60, 11.40)` | C5-P1 Base doble IP44 junto a lavabo Suite | S-22 |
| **EL-S23** | `SCHUKO` | PA-19B | `(7.15, 14.75)` | C2-P1 Bloque 6 Schuko 16A pantalla 85" / gaming | S-23 |
| **EL-S24** | `SCHUKO` | PA-16 | `(10.35, 12.90)` | C2-P1 Bloque 4 Schuko 16A mesa estudio claustro | S-24 |
| **EL-S25** | `SCHUKO` | PA-21 | `(16.60, 15.60)` | C2-P1 Base doble 16A tocador / plancha vapor | S-25 |
| **EL-S26** | `SCHUKO` | PA-25 | `(4.20, 18.20)` | C2-P1 Tomas cabecero + mesa escritorio Dorm. 4 | S-26 |
| **EL-S27** | `SCHUKO` | PA-17 | `(7.85, 18.20)` | C2-P1 Tomas cabecero + escritorio Dorm. Niña | S-27 |
| **EL-S28** | `SCHUKO` | PA-18 | `(11.15, 18.20)` | C2-P1 Tomas cabecero + escritorio Dorm. Niño | S-28 |
| **EL-S29** | `SCHUKO` | PA-20 | `(16.60, 18.60)` | C2-P1 Tomas mesillas con USB-C PD Master Suite | S-29 |
| **EL-R21** | `RJ45` | PA-19B | `(7.15, 15.60)` | Toma doble RJ45 Cat 6A 10 Gbps Sala Cine/Gaming | RJ45-21 |
| **EL-R22** | `RJ45` | PA-16 | `(10.35, 13.70)` | Punto de acceso Wi-Fi 7 PoE techo Galería P1 | AP-P1 |
| **EL-R23** | `RJ45` | PA-25 | `(4.20, 19.60)` | Toma doble RJ45 Cat 6A escritorio Dorm. 4 | RJ45-23 |
| **EL-R24** | `RJ45` | PA-17 | `(7.85, 19.60)` | Toma doble RJ45 Cat 6A escritorio Dorm. Niña | RJ45-24 |
| **EL-R25** | `RJ45` | PA-18 | `(11.15, 19.60)` | Toma doble RJ45 Cat 6A escritorio Dorm. Niño | RJ45-25 |
| **EL-R26** | `RJ45` | PA-20 | `(14.35, 19.60)` | Toma doble RJ45 Cat 6A Master Suite | RJ45-26 |

### 4.2 Acometidas y Líneas Principales Eléctricas P1

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **EL-TR21** | `LINEA_POTENCIA` | Montante CGMP PB-13 -> Subcuadro P1 | `(6.00, 12.20); (7.75, 12.20); (7.75, 12.85)` | Derivación individual 3x10 mm² |
| **EL-TR22** | `LINEA_POTENCIA` | Subcuadro P1 -> Distribución Zona Sur | `(7.75, 12.85); (7.75, 16.65); (15.50, 16.65)` | Troncales alumbrado y fuerza P1 |
| **EL-TR23A** | `LINEA_DATOS` | Montante Rack PB -> Sala Cine RJ45 | `(6.00, 12.20); (6.00, 15.60); (7.15, 15.60)` | Troncal S/FTP Cat 6A Sala Cine |
| **EL-TR23B** | `LINEA_DATOS` | Montante Rack PB -> AP-P1 Galería | `(6.00, 12.20); (6.00, 13.70); (10.35, 13.70)` | Troncal S/FTP Cat 6A PoE AP-P1 |

---

## 5. Aerotermia y Climatización VMC Zehnder (`layer-aerotermia`)

### 5.1 Unidad Exterior en Azotea, Patinillo y Bocas VMC P1

| ID | Tipo | Estancia | Coordenada (X, Y) | Caudal / Potencia | Especificación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CL-UE1** | `UNIDAD_EXTERIOR` | PA-19 | `(4.95, 9.35)` | 8 kW R290 (Azotea +6,50m) | Unidad Exterior Aerotermia en azotea sobre bancada antivibratoria |
| **CL-PAT-P1** | `PATINILLO_CLIMA` | PA-19 | `(5.95, 10.20)` | Montante PB ↔ P1 ↔ Azotea | Patinillo vertical refrigerante Aerotermia + plenums VMC Zehnder |
| **VMC-I21** | `VMC_IMPULSION` | PA-19B | `(5.65, 13.40)` | +35 m³/h | Boca impulsión Sala Multiusos / Cine |
| **VMC-I22** | `VMC_IMPULSION` | PA-25 | `(5.65, 17.95)` | +30 m³/h | Boca impulsión Dormitorio 4 / Invitados |
| **VMC-I23** | `VMC_IMPULSION` | PA-17 | `(9.15, 17.95)` | +30 m³/h | Boca impulsión Dormitorio Infantil Niña |
| **VMC-I24** | `VMC_IMPULSION` | PA-18 | `(12.40, 17.95)` | +30 m³/h | Boca impulsión Dormitorio Infantil Niño |
| **VMC-I25** | `VMC_IMPULSION` | PA-20 | `(15.50, 17.95)` | +40 m³/h | Boca impulsión Master Suite Matrimonio |
| **VMC-E21** | `VMC_EXTRACCION` | PA-19 | `(5.00, 11.75)` | -40 m³/h | Boca extracción Baño Compartido Hijos |
| **VMC-E22** | `VMC_EXTRACCION` | PA-21 | `(15.10, 13.40)` | -25 m³/h | Boca extracción Vestidor Suite |
| **VMC-E23** | `VMC_EXTRACCION` | PA-22 | `(15.10, 11.75)` | -40 m³/h | Boca extracción Baño Privado Suite |

### 5.2 Trazado de Red de Conductos VMC y Línea a Unidad Exterior Azotea

| ID | Tipo | Tramo | Trazado Polilínea (X, Y) | Diámetro / Especificación |
| :--- | :--- | :--- | :--- | :--- |
| **CL-D21** | `LINEA_AEROTERMIA` | Patinillo -> Unidad Exterior Azotea | `(5.95, 10.20); (5.95, 9.35); (4.95, 9.35)` | Línea frigorífica/hidráulica aislada a cubierta +6,50 m |
| **CL-D22** | `DUCTO_IMPULSION` | Patinillo -> Sala Multiusos y Dorm. 4 | `(5.95, 10.20); (5.95, 13.40); (5.65, 13.40); (5.65, 17.95)` | ComfoTube Ø90 mm doble (+35/+30 m³/h) |
| **CL-D23T** | `DUCTO_IMPULSION` | Troncal Galería -> Master Suite | `(5.95, 10.20); (6.45, 10.20); (6.45, 16.05); (15.50, 16.05); (15.50, 17.95)` | Troncal ComfoTube Ø90 mm falso techo galería |
| **CL-D23A** | `DUCTO_IMPULSION` | Derivación Dormitorio Niña PA-17 | `(9.15, 16.05); (9.15, 17.95)` | ComfoTube Ø90 mm +30 m³/h |
| **CL-D23B** | `DUCTO_IMPULSION` | Derivación Dormitorio Niño PA-18 | `(12.40, 16.05); (12.40, 17.95)` | ComfoTube Ø90 mm +30 m³/h |
| **CL-D24** | `DUCTO_EXTRACCION` | Baño Hijos PA-19 -> Patinillo | `(5.00, 11.75); (5.95, 11.75); (5.95, 10.20)` | ComfoTube Ø90 mm -40 m³/h |
| **CL-D25** | `DUCTO_EXTRACCION` | Baño Suite y Vestidor -> Patinillo | `(15.10, 13.40); (15.10, 11.75); (13.40, 11.75); (13.40, 12.10); (5.95, 12.10); (5.95, 10.20)` | ComfoTube Ø90 mm doble (-40/-25 m³/h) |

---

## 6. Suelo Radiante-Refrescante (`layer-suelo-radiante`)

### 6.1 Colector P1 y Termostatos Zonales

| ID | Tipo | Estancia | Coordenada (X, Y) | Vías / Especificación | Etiqueta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-COL-P1** | `COLECTOR_SR` | PA-16 | `(8.50, 12.85)` | Colector P1 acero inox 9 circuitos empotrado en galería distribuidora | COL-P1 (9V) |
| **SR-TH21** | `TERMOSTATO` | PA-19 | `(5.80, 12.10)` | Termostato zona Baño Hijos PA-19 | T-21 |
| **SR-TH22** | `TERMOSTATO` | PA-19B | `(7.20, 13.10)` | Termostato zona Sala Multiusos PA-19B | T-22 |
| **SR-TH23** | `TERMOSTATO` | PA-25 | `(7.20, 17.40)` | Termostato zona Dormitorio 4 PA-25 | T-23 |
| **SR-TH24** | `TERMOSTATO` | PA-17 | `(7.80, 17.40)` | Termostato zona Dormitorio Niña PA-17 | T-24 |
| **SR-TH25** | `TERMOSTATO` | PA-18 | `(11.10, 17.40)` | Termostato zona Dormitorio Niño PA-18 | T-25 |
| **SR-TH26** | `TERMOSTATO` | PA-20 | `(14.30, 17.40)` | Termostato zona Master Suite PA-20 | T-26 |
| **SR-TH27** | `TERMOSTATO` | PA-22 | `(13.60, 12.10)` | Termostato zona Baño Suite PA-22 | T-27 |

### 6.2 Circuitos y Paso de Tubería PEX-a Ø16 mm (10 cm baños/ventanales · 15 cm resto)

| ID | Estancia | Zona (X1, Y1) a (X2, Y2) | Paso (cm) | Tipo Zona | Longitud Est. (m) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SR-PA-01** | PA-19 | `(4.05, 8.70) -> (5.95, 12.30)` | 10 | `bano` | 72 m |
| **SR-PA-02** | PA-22 | `(13.40, 8.70) -> (16.80, 12.30)` | 10 | `bano` | 96 m |
| **SR-PA-03** | PA-19B | `(4.75, 12.70) -> (7.30, 16.80)` | 15 | `general` | 68 m |
| **SR-PA-03V** | PA-19B | `(4.05, 12.70) -> (4.65, 16.80)` | 10 | `ventanal` | 28 m |
| **SR-PA-04** | PA-16 | `(7.70, 12.70) -> (13.00, 16.80)` | 15 | `general` | 92 m |
| **SR-PA-05** | PA-21 | `(13.40, 12.70) -> (16.80, 16.80)` | 15 | `general` | 84 m |
| **SR-PA-06** | PA-25 | `(4.05, 17.20) -> (7.30, 20.35)` | 15 | `general` | 66 m |
| **SR-PA-07** | PA-17 | `(7.70, 17.20) -> (10.60, 20.35)` | 15 | `general` | 62 m |
| **SR-PA-08** | PA-18 | `(11.00, 17.20) -> (13.80, 20.35)` | 15 | `general` | 60 m |
| **SR-PA-09** | PA-20 | `(14.20, 17.20) -> (16.80, 20.35)` | 15 | `general` | 58 m |
| **SR-PA-10V** | PA-SUR | `(4.05, 20.45) -> (16.80, 21.25)` | 10 | `ventanal` | 98 m |

