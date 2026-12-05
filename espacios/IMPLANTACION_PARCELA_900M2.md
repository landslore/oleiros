# Implantación y Segregación de Parcela — 1.300 m² (900 m² Vivienda + 400 m² Segregada NO)

> **Single Source of Truth de Implantación Urbanística — Rama `feature/ajuste-parcela-acceso-oeste`**  
> **Parcela Matriz:** `~1.300 m²` (llana, cota `±0,00 m`, acceso por vial público al **Oeste** con `25,21 m` de frente).  
> **Operación de Segregación:** Segregación compacta en esquina **Noroeste** de **`400 m²`** (`12,00 m` frente a calle Oeste) + Parcela Principal de **`~900 m²`** (`13,21 m` frente a calle Oeste).

---

## 1. Geometría Perimetral de la Parcela Matriz (~1.300 m²)

| Lindero | Orientación | Longitud | Condicionante / Entorno |
| :--- | :---: | :---: | :--- |
| **Frente Vial** | Oeste | `25,21 m` | Calle pública urbanizada; se divide en `12,00 m` (Norte, segregada) + `13,21 m` (Sur, acceso propio). |
| **Linde Noroeste** | NO | `16,48 m` | Contiene **Demolición 1** (bloque auxiliar estrecho); queda íntegro dentro de la parcela segregada de `400 m²`. |
| **Linde Noreste** | NE | `46,97 m` | Linde larga de referencia (~115° azimut); contiene **Demolición 2** (construcción de 2 cuerpos al Este). |
| **Linde Sureste** | SE | `32,40 m` | Cierre del fondo privado Este/Sureste. |
| **Linde Suroeste** | SO | `30,62 m` | Colinda con jardín vecino y bloque residencial en altura al Sur → pantalla vegetal perimetral recomendada. |
| **Perímetro Total** | — | **`151,68 m`** | **Superficie catastral estimada: `~1.300 m²` (terreno llano `±0,00 m`).** |

---

## 2. Estrategia de Segregación (400 m² NO + 900 m² Vivienda Principal)

| Parámetro | Parcela Segregada (NO) | Parcela Principal (Nuestra Vivienda) | Requisito PXOM Oleiros (Ref. Ord. 2B*) |
| :--- | :---: | :---: | :---: |
| **Superficie Neta** | `400,00 m²` | `~900,00 m²` | ≥ `400 m²` (a confirmar en Cédula) |
| **Frente a Vial Oeste** | `12,00 m` | `13,21 m` | ≥ `12,00 m` (ambas cumplen) |
| **Ocupación Máx. PB (20 %)** | `80,00 m²` | **`180,00 m²`** | Proyecto PB cerrada: **`159,04 m²` (17,67 %)** ✅ |
| **Edificabilidad Máx. (0,35)** | `140,00 m²` | **`315,00 m²`** | Proyecto B+1 cerrado: **`270,40 m²` (0,300)** ✅ |
| **Altura Máxima** | `B+1` (`≤ 7,00 m`) | `B+1` (`+6,50 m` coronación) | `B+1` (`≤ 7,00 m`) ✅ |
| **Retranqueos Mínimos** | `5 m` vial / `3 m` lindes | `5 m` vial / `≥ 3,00 m` a todos los lindes | Verificado en plano de implantación ✅ |
| **Demoliciones Asignadas** | Bloque 1 (NO, `16,48 m`) | Bloque 2 (E/NE, 2 cuerpos) | Proyecto de derribo conjunto recomendado |

*\*Nota: confirmar ordenanza definitiva, alineaciones oficiales y cesiones de frente de vial mediante Cédula Urbanística del Concello de Oleiros.*

---

## 3. Implantación Bioclimática y Convivencia entre Parcelas

1. **Alineación paralela a la linde Noreste (`46,97 m`):**
   * La vivienda se alinea en paralelo a la linde NE respetando el retranqueo de **`3,00 m`** al Norte/Noreste y **`≥ 3,00 m`** a la linde interior con la parcela segregada (`400 m²`) y a la linde SE (`32,40 m`).
   * La fachada principal de día (Salón, Comedor, Barra Bar, Porche Sur y los 4 dormitorios/baño de P1) queda orientada al **Sur-Suroeste (~200°)**, captando sol pleno de mediodía y tarde con protección frente al viento *Nordés* (NE).
2. **Acceso Oeste (`13,21 m` de frente) sin cruzar el jardín principal:**
   * Carril rodado limpio (`3,50 m` de ancho) discurriendo pegado a la valla compartida con la parcela de `400 m²`, desembocando en la **plazoleta de llegada Oeste** frente a la puerta seccional doble (`5,00 m`) del **Garaje Cerrado `PB-01`**.
   * Acceso peatonal ajardinado en paralelo llegando al **Porche Peatonal Oeste `PB-02`**, protegido del viento Norte por el volumen del garaje y con vista axial directa al Patio Claustro al abrir la puerta pivotante `P-01`.
3. **Escudo acústico y privacidad absoluta frente a la parcela segregada (`400 m²`):**
   * La parcela de `400 m²` queda al **Oeste / Noroeste** de nuestra vivienda → **cero sombras** sobre nuestra casa, porche o piscina.
   * Toda la fachada **Oeste** de nuestra PB está protegida por muros ciegos de **Garaje Cerrado (`PB-01`)** + **Muro TV 85"–98" del Salón (`PB-10`)**, sin ventanas mirando a la futura vivienda vecina/alquiler.
4. **Alejamiento del bloque residencial del Sur:**
   * Al empujar la edificación contra el retranqueo de `3,00 m` de la linde NE (`46,97 m`), se abren **`12 – 16 m` de pradera Sur/Suroeste + Piscina** totalmente soleados, rematados con seto perimetral de privacidad (`h = 2,50–3,00 m`) en el linde SO (`30,62 m`).

---

## 4. Plano Vectorial de Implantación Generado

* Script generador: [`generate_implantacion_parcela_900m2.py`](file:///home/antigravity/landslore/oleiros/generate_implantacion_parcela_900m2.py)
* Plano SVG/PNG: `propuestas/compilador_agnostico/plano_implantacion_parcela_900m2.png`
