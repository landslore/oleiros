# Ficha de Estancia: [PB-13] Sala Técnica / Surf & Bicis

* **ID Plano:** `PB-13` / `E-13` (Corazón Técnico de Instalaciones y Deporte).
* **Superficie Útil:** `9,20 m²` (Dimensiones interiores: `2,30 m × 4,00 m`).
* **Cota de Nivel Z:** `-0,05 m` (Ligero desnivel para contención de aguas de limpieza).
* **Rango de Coordenadas Globales:** `(3.85, 8.50) -> (6.15, 12.50)` m.

---

## 1. Delimitación Perimetral y Conexiones de Enganche

### Cara NORTE (Y = 8.50 m, X: 3.85 a 6.15 m)
* **Linde:** `PB-03 (Zaguán Mudroom Térmico)`.
* **Conexión de Enganche:**
  * **Puerta Estanca P-02:** Puerta batiente cortafuegos EI2-30 con junta acústica y de estanqueidad.

### Cara SUR (Y = 12.50 m, X: 3.85 a 6.15 m)
* **Linde:** `PB-13B (Lavandería y Plancha)`.
* **Conexión de Enganche:**
  * **Puerta Batiente P-03:** Conexión directa hacia la zona de lavado.

### Cara ESTE (X = 6.15 m, Y: 8.50 a 12.50 m)
* **Linde:** Muro de apoyo de la escalera volada `PB-12` y **patinillo vertical de instalaciones** (`X=5.95, Y=10.20`) hacia P1 y cubierta (+6,50 m).

### Cara OESTE (X = 3.85 m, Y: 8.50 a 12.50 m)
* **Linde:** Pérgola lateral 2 coches en tándem (`PB-01`). Paso directo de acometida `C13` hacia el **Wallbox VE 7,4 kW** situado en el paramento exterior de la pérgola (`X=3.55, Y=9.60`).

---

## 2. Equipamiento e Instalaciones Passivhaus (Fuente de la Verdad)

* **Electricidad y Telecomunicaciones (`layer-electricidad`):**
  * **CGMP (`EL-CGMP` en `4.25, 9.10`):** Cuadro General de Mando y Protección (9,2 kW, IGA 40A, SPD Tipo 2), con derivación individual 3×10 mm² al **Subcuadro P1** (`PA-16`) y línea `C13` (32A, 3×6 mm²) al **Wallbox VE 7,4 kW** en `PB-01`.
  * **Rack de Datos (`EL-RK1` en `4.25, 10.30`):** Rack mural 19" 9U con switch PoE 16 puertos Cat 6A (10 Gbps) alimentando todas las tomas RJ45 y puntos de acceso Wi-Fi 7 de PB y P1.
* **Aerotermia y VMC Zehnder (`layer-aerotermia`):**
  * **Hidrokit Aerotermia 200 L (`CL-HK1` en `5.45, 9.30`):** Unidad interior bibloc de 8 kW con acumulador integrado de ACS de **200 litros** en acero inoxidable, conectada por el patinillo vertical (`5.95, 10.20`) a la **Unidad Exterior R290 en azotea (+6,50 m)**.
  * **Ventilación de Doble Flujo VMC (`CL-VMC` en `5.45, 11.10`):** Unidad central **Zehnder ComfoAir Q350** con recuperador entálpico de calor (rendimiento > 90%), filtros F7/G4 y red de conductos *ComfoTube Ø90 mm* de impulsión y extracción para PB y P1.
* **Suelo Radiante (`layer-suelo-radiante`):**
  * **Colector PB (`SR-COL-PB` en `5.85, 12.10`):** Colector de acero inoxidable de 8 circuitos con caudalímetros y actuadores 24V (paso **10 cm** en baño PB y franja de ventanales Sur; paso **15 cm** en resto de estancias).
* **Inversor Solar e Híbrido:** Inversor híbrido 6 kW conectado al campo fotovoltaico de cubierta (`PA-24`) con hueco para batería LFP de 10 kWh.
* **Zona Surf & Deporte:**
  * Racks verticales y horizontales acolchados para 4 tablas de surf.
  * Manguera termostática interior con pila de lavado profundo en acero inox para endulzado de trajes y material deportivo.
  * Soporte de pared para 2 bicicletas gravel/MTB con tomas de recarga e-bike.

---

## 3. Anexo de Materiales y Armonía Visual

> Cumple estrictamente con [CRITERIOS_MATERIALES_Y_ARMONIA.md](../CRITERIOS_MATERIALES_Y_ARMONIA.md).

* **Pavimento:** Hormigón pulido continuo con sellador epoxi antipolvo antideslizante C3 en tonalidad gris cemento neutro. Sumidero sifónico central enrasado.
* **Paredes:** Pintura al silicato lavable blanca con zócalo perimetral impermeabilizado de 20 cm.
