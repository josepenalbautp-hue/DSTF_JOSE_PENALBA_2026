# AUDITORÍA REV01 — DIAGNÓSTICO BASE

Archivo auditado:
DSTF José Peñalba.dwg (versión anterior)

SHA-256:
342cf3e5c2645e50b2e7302c5c689c03c579dc689ea082535b870efdec0b6115

Estado:
Auditoría histórica. No representa todavía el DWG principal
actual del repositorio.

Próxima acción:
Reauditar el archivo principal actual.

# AUDITORÍA REV01 — DIAGNÓSTICO BASE (arquitectura y CAD)

**Proyecto:** DSTF — Diseño de Sistemas Térmicos y Fluídicos · UTP Centro Regional de Azuero · Prof. Marcelo Coronado
**Responsable:** José Peñalba · **Auditor operativo CAD:** Claude · **Fecha:** 2026-12-03
**Alcance de esta revisión:** solo auditoría arquitectónica y de CAD. No se dibujó ninguna instalación, no se diseñaron rociadores, no se adoptó ninguna cantidad de bajantes y no se modificó ningún archivo original.

> **Cómo se hizo (y sus límites).** No tengo AutoCAD. Trabajé sobre **copias** de los archivos, convertidas de DWG a DXF con LibreDWG 0.13.3 y leídas con ezdxf 1.4.5. La conversión emitió advertencias (objetos de estilo `TABLESTYLE`, `MATERIAL`, `MLEADERSTYLE` inestables y un handle no encontrado), así que **lo que no pudo traducirse queda marcado NO VERIFICABLE** y debe confirmarse abriendo el DWG en AutoCAD (ver sección I). Las imágenes de planta que revisé las generé yo desde el DXF; no son el plot de AutoCAD.

---

## A. ESTADO GENERAL

| Tema | Resultado |
|---|---|
| Tipo de dibujo | **2D plano.** Todos los puntos muestreados tienen Z = 0. No existe ninguna entidad con Z = −100 ni con elevaciones por nivel. |
| Organización | Un solo espacio modelo con **6 plantas** (Basement, Ground, First, Second, Third, Roof), **2 secciones** (A-A, B-B) y **2 elevaciones** (Front, West), dibujadas **una al lado de otra** en el eje X. Un layout (`Projects1200x1100`). |
| Unidades | **Inconsistentes (ALTA).** El archivo declara pulgadas (`INSUNITS = 1`), pero la geometría está en **metros** (puerta de 0.900, losas cada 3.00). |
| Niveles | Las secciones muestran **6 bandas ocupadas + cubierta**; solo hay **5 plantas ocupadas dibujadas** + Roof. Hay una banda sin planta rotulada (ALTA). |
| Plantas tipo | Second y Third son **casi idénticas, no idénticas** (83.8 % de rasgos coincidentes a 0.01 m; todos los inodoros y lavamanos coinciden en posición). |
| Instalaciones | **Cero entidades de instalaciones.** Existen 5 capas creadas para ello (`gas`, `agua caliente`, `agua fría`, `SCI`, `Layer1`), todas vacías. |
| Veinte niveles | **No verificable / no adoptado.** Evaluación preliminar en C.9. |
| Seis bajantes | **No adoptado.** Sin justificación todavía (ver C.5). |
| Observaciones | 0 CRÍTICAS · 3 ALTAS · 9 MEDIAS · 1 BAJA · 1 INFO (sección E). |

---

## B. ARCHIVOS EXAMINADOS

| Archivo | Tamaño | Formato | Rol | SHA-256 (de la copia que recibí) |
|---|---|---|---|---|
| `DSTF_José_Peñalba.dwg` | 1,122,258 B | DWG AC1032 (AutoCAD 2018–2020) | **Principal.** No modificado. | `342cf3e5c2645e50b2e7302c5c689c03c579dc689ea082535b870efdec0b6115` |
| `COMRL-Hsptlty-Htl_AM.bak` | 1,122,172 B | DWG AC1032 con extensión .bak | Respaldo. No usar como principal. | `b47fbbfe0f82de4e1ede8a5935e072aca9b3cbd8674dfb4857fff0adb6006d1e` |
| `DSTF_Aldo.dwg` | ≈13.8 MB | DWG AC1032 | Referencia de otro estudiante. No se copian sus datos. | `6fffc6dca9f31a891110189a2fe75b401e5cac5ad36e97c1532860204933eab6` |
| `DSTF-01, 02, 06, 07.pdf` | — | PDF con texto | Material académico. Leídos completos. | — |
| `DSTF-03-04.pdf`, `DSTF-05.pdf` | 53 y 35 pp. | PDF con texto | Material académico. **Solo inventarié títulos**; las fórmulas y criterios se leerán en la etapa de agua y SCI. | — |
| `NFPA13-2007.pdf`, `NFPA_20-2007-Espanol.pdf`, `nfpa_101_2006.pdf` | — | PDF con texto | Normas. Edición verificada en portada (ver G). | — |
| `NFPA14-…-2007.pdf` | 55 pp. | **Escaneo sin capa de texto** | Norma. Edición 2007 confirmada en la portada por OCR. No se puede buscar texto sin hacer OCR completo. | — |

*Nota:* el nombre del principal llegó como `DSTF_José_Peñalba.dwg` (guiones bajos); el encargo lo nombra `DSTF José Peñalba.dwg`. Probablemente es solo la subida; confirma el nombre real.

**Relación del `.bak`.** Es un guardado inmediatamente anterior del **mismo dibujo**: mismos 9,124 objetos con los mismos handles, mismas capas, mismo layout. Solo cambian valores de encabezado (HANDSEED, GUID de versión y marcas de tiempo; el último guardado del principal es unos 11 minutos posterior). Por el nombre (`COMRL-Hsptlty-Htl_AM`) es probable que el dibujo de origen se llamara así antes de guardarlo como DSTF; esto es una inferencia, no un dato.

---

## C. ELEMENTOS IDENTIFICADOS

### C.1 Estructura del dibujo (espacio modelo)

- 9,124 entidades: 6,270 LINE · 1,644 LWPOLYLINE · 504 ARC · 276 INSERT · 219 HATCH · 173 CIRCLE · 34 MTEXT · 2 ELLIPSE · 2 SPLINE. **No hay TEXT, DIMENSION, IMAGE ni xrefs.**
- 23 capas; 34 bloques no anónimos. Capas principales: `WALL 1 100`, `DOOR WINDOW 1 100` (1,076 entidades), `FURNITURE F 1 100`, `SEGMENTED 1 100`, `CUT 1 100`, además de numéricas (`0.1`, `0.2`, `1`, `2`, `5`…) por herencia del archivo de origen.
- Las 34 MTEXT son solo los rótulos de planta/sección/elevación. **No hay cotas de nivel, ejes rotulados ni notas de altura.**
- Plantas ordenadas por X (parte inferior, y ≈ 8–45) y secciones/elevaciones por encima (y ≈ 50–85).

| Dibujo | X0 (esquina izq. de muros)* | Envolvente de muros (aprox.) |
|---|---|---|
| Basement Floor Plan | 23.0 | 15.3 × 17.6 m |
| Ground Floor Plan | 69.0 | 15.3 × 17.6 m |
| First Floor Plan | 121.2 | 15.3 × 17.6 m |
| Second Floor Plan | 171.0 | 15.3 × 18.1 m |
| Third Floor Plan | 213.59 | 15.3 × 18.1 m |
| Roof Floor Plan | 262.9 | 12.4 × 17.9 m |

\*Separaciones entre plantas: 46.0, 52.2, 49.8, 42.59 y 49.3 m — **irregulares**. El desplazamiento Second→Third (42.59) sí está comprobado exacto con los inodoros (10 de 10 coinciden). Los demás X0 son estimaciones por el borde de muros (± centímetros).
La envolvente es el rectángulo de los muros, **no el área construida**.

### C.2 Tabla de niveles

Medida **por geometría en las secciones** (las losas aparecen como pares de líneas separadas 0.30). Las cotas son **coordenadas Y del dibujo** y su equivalente relativo a la línea base de la sección (Y = 56.23). **No son cotas rotuladas.** El emparejamiento banda↔planta es **mi interpretación por contenido** (baños públicos = Ground; cocina = First) y debe confirmarse.

| Nombre | Y de la cara superior de losa | Relativo a base | Altura a la losa siguiente | Planta dibujada | ¿Repetible? | Observaciones |
|---|---|---|---|---|---|---|
| Basement | base 56.23 (piso sin verificar) | 0.00 | 3.15 (hasta la 1.ª losa) | Basement Floor Plan | No | Parqueo (3 bloques AUTO + 1 Mercedes + rampa). Terreno natural a Y ≈ 57.88 (+1.65), solo visible en B-B. |
| Ground | 59.38 | +3.15 | 3.00 | Ground Floor Plan | No | Baños públicos, vestíbulo columnado, escalera, ascensor, 4 puestos de parqueo. |
| First | 62.38 | +6.15 | 3.00 | First Floor Plan | No | Cocina, baños (2 núcleos), salón abierto. |
| Second | 65.38 | +9.15 | 3.00 | Second Floor Plan | Con reservas | Habitaciones tipo hotel. |
| Third | 68.38 | +12.15 | 3.00 | Third Floor Plan | Con reservas | ≈ Second. |
| **(sin rotular)** | **71.38** | **+15.15** | 3.00 | **No existe** | Probable | **La sección A-A y B-B muestran una tercera banda de habitaciones.** |
| Roof | 74.38 | +18.15 | — | Roof Floor Plan | No | Parapeto en Y = 75.28. Cabezal de escalera y cuarto de máquinas por encima. |

La elevación Oeste muestra el mismo módulo de 3.00 m (líneas en 65.62, 68.62, 71.62 y 74.62; desfase de +0.24 respecto a la sección). La uso solo como apoyo.

### C.3 Inventario por planta (INSERT por nombre de bloque)

| Planta | Sanitarios y equipos (bloques) | Puertas (bloques) | Otros |
|---|---|---|---|
| Basement | ninguno | PUERTA 1.00 ×1 | AUTO 3 ×3, Mercd1_p ×1, P0.601 ×2, ARBUS ×3 |
| Ground | INODORO-FLUX ×5, urinario ×2, LAVA-OVALIN ×5, LAV-2 ×1, MINUSVALIDO ×1 | — | MAMPARA ×4, autos, vegetación |
| First | INODORO-FLUX ×4, INO-1 ×1, urinario ×1, LAVA-OVALIN ×4, LAV-2 ×1, LAV 2P ×1, LAVADERO ×1, cocina-2 ×1, REFRI 2P ×1 | — | MAMPARA ×2 |
| Second | INO-1 ×10, LAV-2 ×10, urinario ×1 | PUERTA 0.90 ×9, 0.70 ×10, 0.80 ×2 | CAMA ×5, CAMA 1.5 ×2, CAMA 1B ×1 |
| Third | INO-1 ×10, LAV-2 ×10, urinario ×1 | PUERTA 0.90 ×9, 0.70 ×10, 0.80 ×2 | CAMA ×6, CAMA 1.5 ×2, CAMA 1B ×1 |
| Roof | ninguno | PUERTA 0.80 ×1, 1.00 ×1 | — |

**Faltan bloques de ducha, bañera y fregadero de cocina.** Pueden estar dibujados con líneas en `FURNITURE F 1 100`. Mientras no se verifique, el inventario sanitario es **incompleto** (ver ARQ-004).

### C.4 Baños

- **Second y Third:** 10 inodoros + 10 lavamanos cada una, en la misma posición. Por inspección visual de la planta forman **5 zonas húmedas**: un baño aislado arriba-izquierda (junto a un recuadro de shaft), un baño aislado abajo-izquierda, un par arriba-derecha, un bloque central de 4 baños (dos pares espejados) y un par abajo-derecha. Los baños aparecen espejados contra muros compartidos. (Un agrupamiento automático por distancia fusionaba el par superior con el bloque central, por eso no lo uso.)
- **Ground:** baños públicos en la esquina noroeste (5 inodoros de fluxómetro, 2 urinarios, 1 accesible).
- **First:** dos núcleos de baños en la franja norte, más cocina y lavadero al oeste.
- Los inodoros son 4 pulg mínimo según el Decreto 323 citado en DSTF-01 (p. 21). Todavía no hay cálculo.

### C.5 Sobre «seis bajantes»

No hay base para adoptar ni descartar seis. Lo que el dibujo sí dice: hay 5 zonas húmedas por planta tipo. **No he verificado todavía** si los baños de Ground y First se alinean verticalmente con los de Second (tarea de REV02). Cuántas bajantes hacen falta dependerá de: el alineamiento vertical que se logre, las unidades de descarga acumuladas (tabla de DSTF-01, p. 12) y la capacidad de bajante (Wyly–Eaton, DSTF-01, p. 18). **Decisión pendiente para REV03.**

### C.6 Ventanas, puertas, columnas

- **Puertas:** 276 INSERT incluyen bloques `PUERTA 0.70/0.80/0.90/1.00` (verificado: 0.900 de ancho).
- **Ventanas:** **no son bloques.** Están dibujadas con LINE/LWPOLYLINE en `DOOR WINDOW 1 100`, la **misma capa** que otras líneas de puerta. No puedo contarlas ni localizarlas con fiabilidad (ver CAD-002).
- **Columnas:** no existen como bloques ni como polilíneas cerradas identificables (0 candidatos en `WALL 1 100`). Se ven en las plantas como recuadros dibujados con líneas, sobre todo en Ground (retícula de ejes punteados).
- **Muros:** `WALL 1 100` (Second y Third: 334 segmentos cada una).

### C.7 Escaleras, ascensores, shafts, cuartos técnicos (**candidatos, no confirmados**)

- **Escalera principal:** esquina inferior-izquierda de cada planta, continua en las secciones. En las plantas solo veo **una** escalera completa.
- **Ascensor (candidato):** recuadro con triángulo relleno junto a la escalera en Ground, First y Second. No hay rótulo.
- **Shafts/vacíos (candidatos):** recuadros con diagonales (símbolo convencional de vacío o ducto). En Second hay ≈ 5–6, y **por inspección visual al menos 4 coinciden en posición con recuadros en Roof** (no medí las coordenadas), lo que sugiere continuidad vertical. Su función (ducto, patio de luz, ascensor) **no está rotulada**; hace falta la leyenda del arquitecto.
- **Cubierta:** cabezal de escalera y cuarto de máquinas, 4 círculos con zigzag a la izquierda (¿tanques o equipos? NO VERIFICABLE).
- **Cuartos de bombas, tanque, cisterna:** **no identificados.** No hay rótulo ni geometría evidente.
- **Áreas de servicio:** cocina en First; sin cuarto de basura ni de equipos rotulado.

### C.8 Archivo de Aldo (solo referencia de organización)

- Unidades en **metros** (`INSUNITS = 6`). Extensiones del modelo corruptas (valores del orden de ±10⁶): hay entidades fugitivas; **no es un ejemplo a imitar en eso**.
- **Layouts por sistema/planta:** `1 PLAN PLOMERIA 100`, `2 PLAN PLOMERIA 200-800`, `3ISO SAN 1`, `5ISO ARAÑA`, `6SIST BOMB POT (2)`, `7PLAN PLUV SOTAN`, `8PLAN PLUV TECH`, `10ISO GAS`, `detalles`. Es una buena guía de **qué láminas entregar**.
- **Capas por sistema** (aguas negras, ventilación, agua fría, agua caliente, pluvial, gas, SCI) y arquitectura **por xref**. Niveles rotulados 100–800 con «TÍPICO NIVEL».
- Muchas capas heredadas de importaciones PDF (ruido).
- Es **otro edificio** (ocho niveles). No se copian dimensiones, caudales, diámetros ni pendientes.

### C.9 Evaluación preliminar de veinte niveles

**Veredicto:** *viable solo como ejercicio de columna vertical (diagramas), no como duplicación de plantas; NO adoptado.*

| Aspecto | Hallazgo |
|---|---|
| Geometría | Second y Third coinciden en baños y puertas, pero no en muros de fachada curva (ARQ-003). Hay que reconciliarlas **antes** de copiar. |
| Altura | 20 × 3.00 = **60 m** (ilustrativo; sin sótanos ni cubierta). |
| Presión estática ilustrativa | 1000 · 9.81 · 60 ≈ 588,600 Pa ≈ **5.89 bar ≈ 85 psi** en la base de un solo tramo → zonificación hidráulica obligatoria de estudiar (PRV o zonas). **No es diseño.** |
| NFPA 101 (2006) §3.3.28.7 | Edificio alto = piso ocupable a más de **75 ft (23 m)** sobre el nivel más bajo de acceso de vehículos de bomberos. Con la altura actual (ver abajo) no parece superarse (hipótesis); con 20 niveles sí. Eso cambia SCI, escaleras y ascensores. El hotel nuevo se trata en el cap. 28 (28.3.5 para rociadores): leer en la etapa SCI. |
| Altura actual vs 23 m | Último piso ocupado ≈ Y 71.38 vs terreno 57.88 → ≈ 13.5 m (**hipótesis**: el terreno de B-B no está verificado como nivel de acceso de bomberos). |
| Egreso y verticales | Una sola escalera y (aparentemente) un ascensor. Con 20 niveles hay que verificar egreso, capacidad de ascensor y tamaño de shafts. NO VERIFICABLE aún. |
| Estructura | Sin información. Un edificio de 20 niveles sobre esta huella exigiría revisión estructural que está fuera del alcance. |

**Procedimiento recomendado para representarlo (sin accidentes de 2D):**
- **Opción A (recomendada para este curso):** trabajar las plantas reales como **planos 2D independientes**; dibujar **una planta tipo** con sus instalaciones, y representar los niveles adicionales con **diagrama isométrico de columnas** («TÍPICO NIVEL 2–N», como hace Aldo) y cálculos. No se superponen copias en el mismo lugar.
- **Opción B:** modelo 3D con Z por nivel (copiar a elevaciones Z = 0, 3.00, 6.00…). Es más pesado y exige disciplina de UCS y capas; poco recomendable para un principiante.
- **Condición previa para ambas:** definir con el profesor si los 20 niveles son alcance real o la hipótesis de un compañero. Ver J.

### C.10 Material académico y normas (inventario)

- **DSTF-01:** introducción, simbología, desagüe sanitario (unidades de artefacto, Hunter, Manning, Wyly–Eaton, ventilaciones).
- **DSTF-02:** tipos de ventilación, pozo de bombeo.
- **DSTF-03-04** (53 pp.) y **DSTF-05** (35 pp.): inventariados, **no analizados**.
- **DSTF-06:** desagüe pluvial (método racional, intensidad MOP, Manning).
- **DSTF-07:** gas (GLP/GN, caudal nominal, simultaneidad, Renouard).
- **Normas:** ver sección G.

---

## D. DEFICIENCIAS

1. Niveles: banda sin planta, sin cotas de nivel rotuladas.
2. Unidades mal declaradas (pulgadas por metros).
3. Capa `DOOR WINDOW 1 100` mezcla puertas y ventanas.
4. Plantas sin retícula de ejes rotulados y sin alineación común.
5. 20 líneas diagonales anómalas (4 por planta).
6. Capas de instalaciones incompletas y con un conflicto de tipo de línea.
7. Layout sin escala verificable y sin cajetín identificable.
8. Inventario sanitario incompleto (sin duchas ni fregaderos como bloques).
9. Material académico con cifras internas inconsistentes.
10. Normas: una escaneada, dos traducidas, vigencia en Panamá sin verificar.

---

## E. OBSERVACIONES CLASIFICADAS

Estados posibles: ABIERTO · EN PROCESO · CORREGIDO · VERIFICADO · NO VERIFICABLE.

### ALTA

**ARQ-001**
- **Sistema:** Arquitectura / niveles
- **Ubicación:** Secciones A-A y B-B vs plantas Second/Third
- **Problema:** Las secciones muestran 3 bandas de habitaciones sobre First (losas en Y = 65.38, 68.38, 71.38); solo existen plantas Second y Third.
- **Evidencia:** Losas con pares de líneas en Y = 59.08/59.38 · 62.08/62.38 · 65.08/65.38 · 68.08/68.38 · 71.08/71.38 · 74.08/74.38 en B-B; mismo patrón de 3 bandas de ventanas en A-A.
- **Criterio:** Cada nivel ocupado debe tener su planta (DSTF-01, p. 3: interpretación de planos).
- **Consecuencia:** Altura estática, número de niveles de bajantes, UD acumuladas y demanda de SCI podrían estar mal en un nivel.
- **Corrección:** Confirmar con el autor/profesor si hay un cuarto piso; si existe, rotular y dibujar su planta (en REV02, con autorización).
- **Verificación:** Medir las bandas con `DIST` y contarlas en ambas secciones.
- **Estado:** ABIERTO

**CAD-001**
- **Sistema:** CAD / unidades
- **Ubicación:** Encabezado del dibujo (`INSUNITS`, `LUNITS`, `MEASUREMENT`)
- **Problema:** `INSUNITS = 1` (pulgadas), pero la geometría está en metros. `MEASUREMENT = 0` (imperial). El archivo de Aldo está en metros (`INSUNITS = 6`).
- **Evidencia:** El bloque `PUERTA 0.90` mide 0.900 de ancho; las losas están cada 3.00. Si estuvieran en pulgadas, una planta mediría ≈ 0.4 m.
- **Criterio:** Unidades coherentes entre dibujo, xrefs y bloques.
- **Consecuencia:** Al insertar bloques o hacer xref entre dibujos con unidades distintas, AutoCAD escala con 39.37 o 0.0254; los elementos aparecerían 39 veces más grandes o chicos.
- **Corrección:** Fijar `INSUNITS = 6` **solo en la copia de trabajo**. Cambia la etiqueta, no la geometría.
- **Verificación:** `DIST` sobre una puerta de 0.90 y `INSUNITS` devuelve 6.
- **Estado:** ABIERTO

**ARQ-002**
- **Sistema:** Arquitectura / elevaciones
- **Ubicación:** Todo el dibujo
- **Problema:** No existen cotas de nivel, NPT ni rótulos de altura; no hay Z.
- **Evidencia:** 0 DIMENSION, 0 TEXT; todas las MTEXT son rótulos de lámina.
- **Criterio:** Elevaciones no se inventan (regla 3).
- **Consecuencia:** Cotas de colectores, pendientes y altura estática **NO VERIFICABLES** hasta tener niveles oficiales.
- **Corrección:** Obtener cotas del arquitecto/profesor, o adoptar la medición geométrica de C.2 como supuesto declarado en `ASSUMPTIONS_REGISTER.md`.
- **Verificación:** Contrastar con rótulos del plano original, si existe.
- **Estado:** NO VERIFICABLE

### MEDIA

**ARQ-003**
- **Sistema:** Arquitectura / plantas tipo
- **Ubicación:** Second vs Third
- **Problema:** Casi idénticas, no idénticas.
- **Evidencia:** 83.8 % de rasgos coincidentes (0.01 m) en LINE/LWPOLYLINE/INSERT; muros 321.3 m vs 329.1 m (296 de 318 segmentos iguales); diferencias en segmentos de fachada curva y de ventana; CAMA ×5 vs ×6; bloque `A$C1E3A252D` ×4 vs ×6. Inodoros y lavamanos: 10 de 10 coinciden.
- **Criterio:** Comparar antes de duplicar (encargo, sección 7).
- **Consecuencia:** Duplicar a ciegas arrastra diferencias de fachada.
- **Corrección:** Decidir cuál es la planta maestra y reconciliar la otra.
- **Verificación:** Superponer con `COPY` base punto + `ID`, o comparar visualmente con capas aisladas.
- **Estado:** ABIERTO

**CAD-002**
- **Sistema:** CAD / capas
- **Ubicación:** Capa `DOOR WINDOW 1 100`
- **Problema:** 1,076 entidades mezclan puertas y ventanas.
- **Evidencia:** Ventanas son LINE/LWPOLYLINE, no bloques; no hay capa de ventanas aparte.
- **Criterio:** Coordinar tuberías con la geometría de ventanas (encargo, sección 15).
- **Consecuencia:** Imposible contar o seleccionar ventanas por capa.
- **Corrección:** Proponer capa `A-WINDOW` en REV02 (con autorización).
- **Verificación:** `LAYISO` sobre la capa y revisar.
- **Estado:** ABIERTO

**CAD-003**
- **Sistema:** CAD / capas MEP
- **Ubicación:** `gas`, `agua caliente`, `agua fría`, `SCI`, `Layer1`
- **Problema:** Están vacías; `Layer1` duplica `gas`; `agua caliente` usa `ACAD_ISO12W100`, el **mismo tipo de línea que `CUT 1 100`** (líneas de corte); faltan capas de sanitario, ventilación, pluvial y bajantes; los nombres tienen espacios y tilde.
- **Evidencia:** Propiedades de capa del DXF; la simbología del profesor está en DSTF-01, p. 4.
- **Criterio:** Convención de capas y simbología (DSTF-01, p. 4).
- **Consecuencia:** Confusión visual entre agua caliente y líneas de corte.
- **Corrección:** Definir la convención de capas en REV02.
- **Verificación:** `LAYER` → Administrador de propiedades.
- **Estado:** ABIERTO

**CAD-004**
- **Sistema:** CAD / geometría
- **Ubicación:** Ground, First, Second, Third, Roof
- **Problema:** 20 líneas diagonales largas (4 por planta): 16 en `FURNITURE F 1 100`, 4 en `SEGMENTED 1 100` (Ground). No son arquitectura ni mobiliario.
- **Evidencia:** Ejemplo en Second: (171.0, 18.6)→(189.0, 16.2). Se repiten con la misma forma relativa en cada planta.
- **Criterio:** Dibujo limpio y mediciones fiables.
- **Consecuencia:** Distorsionan extensiones y selecciones.
- **Corrección:** **No borrar sin autorización.** Aislar y revisar.
- **Verificación:** `QSELECT` Línea, Longitud > 9, capa indicada; luego `LIST`.
- **Estado:** ABIERTO

**CAD-005**
- **Sistema:** CAD / layouts
- **Ubicación:** Layout `Projects1200x1100`
- **Problema:** Un solo layout (papel 1200 × 1100 mm) con 10 viewports; no pude leer las escalas de los viewports ni identificar un cajetín. Los bloques `A1` (30 inserciones) y `A4` (7) no están clasificados.
- **Evidencia:** La conversión devolvió viewports sin dimensiones.
- **Criterio:** Planos con escala y cajetín (DSTF-01, p. 5–6: contenido del proyecto).
- **Consecuencia:** Sin escala verificada no se puede garantizar legibilidad.
- **Corrección:** Revisar en AutoCAD.
- **Verificación:** Seleccionar cada viewport y leer escala en Propiedades.
- **Estado:** NO VERIFICABLE

**ARQ-004**
- **Sistema:** Sanitario / inventario
- **Ubicación:** Todas las plantas
- **Problema:** No hay bloques de ducha, bañera ni fregadero de cocina; hay un bloque `urinario` en Second y Third que no esperaba en baños de habitación.
- **Evidencia:** Conteo de INSERT por nombre (C.3).
- **Criterio:** UD por artefacto (DSTF-01, p. 12).
- **Consecuencia:** UD y caudales subestimados.
- **Corrección:** Inventario visual por planta, en revisión.
- **Verificación:** Marcar cada artefacto y contrastar con el conteo.
- **Estado:** ABIERTO

**ARQ-005**
- **Sistema:** Arquitectura / coordinación vertical
- **Ubicación:** Alineación entre plantas
- **Problema:** Separaciones irregulares (46.0, 52.2, 49.8, 42.59, 49.3 m) y ningún eje rotulado (A, B, 1, 2…).
- **Evidencia:** C.1.
- **Criterio:** Bajantes y montantes deben alinearse verticalmente.
- **Consecuencia:** Errores de alineación de columnas entre niveles.
- **Corrección:** Definir un punto base común por planta en REV02.
- **Verificación:** `ID` sobre el mismo punto (p. ej. esquina del ascensor) en cada planta.
- **Estado:** ABIERTO

**DOC-001**
- **Sistema:** Material académico
- **Ubicación:** DSTF-01, 06, 07
- **Problema:** (a) DSTF-01 p. 9 da **2 %** de pendiente mínima de colectora, pero su tabla (p. 17) da **0.5 % (0.005)** para ≤ 12 pulg; (b) DSTF-06 p. 3 rotula Q = C·I·A en «m²/seg» (debe ser m³/s); (c) DSTF-06 p. 14 llama «bajante sanitaria» a la pluvial; (d) DSTF-07 usa PCS del GLP de 22,380/27,842 kcal/m³ (p. 4) pero tablas de consumo con 26,695 (p. 18).
- **Evidencia:** Verificado con las láminas.
- **Criterio:** Decreto 323, art. 30 (pendientes) según DSTF-01, p. 24.
- **Consecuencia:** Cálculos distintos según la fuente.
- **Corrección:** Consultar al profesor cuál prevalece.
- **Verificación:** Comparar con el texto del Decreto 323.
- **Estado:** ABIERTO

**NOR-001**
- **Sistema:** Normativa
- **Ubicación:** Carpeta de normas
- **Problema:** NFPA 14 es un escaneo sin texto; NFPA 13 y 20 son traducciones al español; no está verificada la adopción de estas ediciones en Panamá.
- **Evidencia:** Ver G.
- **Criterio:** «No sustituyas silenciosamente las ediciones entregadas»; separar académico de reglamentario.
- **Consecuencia:** El diseño podría diferir del reglamento aplicable.
- **Corrección:** Declarar las ediciones entregadas como referencia académica y registrar aparte los reglamentos panameños.
- **Verificación:** Consultar JTIA y Cuerpo de Bomberos.
- **Estado:** NO VERIFICABLE

### BAJA

**CAD-006**
- **Sistema:** CAD / presentación
- **Ubicación:** Capas, estilos, archivo
- **Problema:** Capas numéricas heredadas (`0.1`, `0.2`, `1`, `2`, `5`), un solo `DIMSTYLE` (`Standard`, `DIMSCALE = 1`), nombre de archivo con tilde y espacios.
- **Evidencia:** Tablas del DXF.
- **Criterio:** Buenas prácticas de gestión de dibujos.
- **Consecuencia:** Menor; confusión y problemas con GitHub.
- **Corrección:** Nombre sin tildes en REV01 (p. ej. `DSTF_JosePenalba_REV01.dwg`).
- **Verificación:** Revisar nombre y capas.
- **Estado:** ABIERTO

### INFO

**INF-001** — `COMRL-Hsptlty-Htl_AM.bak` es el guardado previo del mismo dibujo (ver B). No se usa para nada más.

---

## F. COMPROBACIONES MATEMÁTICAS

*(Verificaciones de este diagnóstico; no son cálculos de diseño.)*

| # | Dato / variable | Ecuación | Sustitución | Resultado | Conclusión |
|---|---|---|---|---|---|
| F1 | Escala del dibujo | ancho de bloque `PUERTA 0.90` | medición del bloque | 0.900 | Unidades = **metros** (CAD-001) |
| F2 | Altura entre losas | Δ de Y entre pares de líneas | 62.38 − 59.38 y siguientes | 3.00 m (×5); espesor 0.30 | Módulo regular de 3.00 m |
| F3 | Desplazamiento Second→Third | Δx entre inodoros | 217.59 − 175.003 | **42.59** (10/10) | Alineación comprobada |
| F4 | Diferencia Second vs Third | rasgos idénticos / totales | tolerancia 0.01 m | **83.8 %**; muros 321.3 vs 329.1 m | No son idénticas |
| F5 | Presión estática ilustrativa (20 niveles) | P = ρ·g·h | 1000 · 9.81 · 60 | 588,600 Pa = 5.89 bar ≈ 85.4 psi | Solo orientativa; **NO VERIFICABLE** hasta tener niveles |
| F6 | Altura actual vs edificio alto | 71.38 − 57.88 | — | ≈ 13.5 m < 23 m (hipótesis) | NFPA 101 §3.3.28.7 no se supera hoy |
| F7 | Intensidad pluvial (DSTF-06, p. 4) | I = 294/(36 + Tc), Tc = 5 | 294/41 | 7.1707 in/h = 5.059·10⁻⁵ m/s | Coincide con la lámina (5.060·10⁻⁵) ✔ |
| F8 | Caudal nominal de gas (DSTF-07, p. 17–18) | Qn = GC/PCS | 10,317/9,500; 11,159/26,695 | 1.086; 0.418 m³/h | Coinciden con las tablas ✔ |
| F9 | Capacidad de bajante (control de la fórmula de DSTF-01, p. 18) | Q = 27.8 · rs^(5/3) · D^(8/3) | rs = 7/24, D = 4 pulg | 143.8 gpm | Orden de magnitud razonable; **no es dato de diseño** |

---

## G. REFERENCIAS NORMATIVAS

### Referencias académicas (las que entregó el profesor)

| Documento | Edición verificada | Observaciones |
|---|---|---|
| NFPA 13 | 2007 (traducción al español) | Rociadores |
| NFPA 14 | 2007 (portada del escaneo, por OCR) | Tuberías verticales y mangueras; sin texto |
| NFPA 20 | 2007 (español) | Bombas |
| NFPA 101 | 2006 (inglés) | Verificado §3.3.28.7 (edificio alto) y cap. 28 (hoteles nuevos) |
| Decreto 323 de 1971 | según DSTF-01 y DSTF-02 | Arts. 30, 44, 46, 74, 75, 77 citados en las láminas; **texto no visto** |

### Requisitos reglamentarios en Panamá (búsqueda web; **no verificado el texto vigente**)

- La **Junta Técnica de Ingeniería y Arquitectura (JTIA)** tiene reglamentos de rociadores (RSR) y de bombas estacionarias contra incendio (RBE); la Gaceta Oficial 29269-A (22-abr-2021) designa miembros de sus comités. Qué edición de NFPA adopta cada uno **no lo pude confirmar**. https://www.gacetaoficial.gob.pa/pdfTemp/29269_A/GacetaNo_29269a_20210422.pdf
- Para **GLP**, un documento de 2026 del MICI cita la Resolución 060-16 (19-oct-2016); otra fuente describe NFPA 58 (2004; 2009 en español) y NFPA 54 (2009 en español) como base. Contrastar antes de usar. https://mici.gob.pa/wp-content/uploads/2026/07/RT-PEC-CILINDRO-BORRADOR-CONSULTA-PUBLICA.pdf · https://faolex.fao.org/docs/pdf/pan174094.pdf
- **Sanitario:** Decreto 323 de 1971 (según el profesor). **Vigencia: NO VERIFICABLE.**
- **NFPA 101:** adopción en Panamá **no verificada**.

> **Regla:** en el proyecto se usan las ediciones entregadas como **referencia académica**; cualquier diferencia con un reglamento panameño se registra en `ASSUMPTIONS_REGISTER.md`, no se sustituye en silencio.

---

## H. CORRECCIONES PROPUESTAS Y ESTRATEGIA DE DESARROLLO

**Correcciones (todas en una copia de trabajo; nada se toca en el original):**
1. Unidades a metros en la copia (CAD-001).
2. Resolver la banda sin planta (ARQ-001) y registrar cotas (ARQ-002).
3. Aislar y revisar las 20 líneas anómalas, sin borrar (CAD-004).
4. Capas de arquitectura separadas para ventanas (CAD-002) y convención de capas MEP (CAD-003): **solo con autorización**.
5. Decidir planta maestra Second/Third (ARQ-003).

**Estrategia (propuesta, no aprobada):**
- **Arquitectura como referencia protegida.** Preferiblemente XREF en modo *Overlay* (comando `XREF`) desde un dibujo MEP aparte; requiere arreglar unidades primero. Alternativa más simple para empezar: trabajar sobre la copia REV01 con las capas de arquitectura bloqueadas (`LAYLCK`). Decisión a registrar en `DESIGN_DECISIONS.md`.
- **Orden de sistemas:** sanitario y ventilación **antes** de agua fría (REV03 → REV04 → REV05), porque los sistemas por gravedad imponen pendientes, alineación de bajantes y espacio de shafts, mientras que el agua a presión es mucho más flexible de trazar. La sugerencia de empezar por agua es preliminar y no se adopta.
- **Una planta tipo bien resuelta** (Second como candidata) y los niveles restantes por diagramas de columna.
- **No dibujar redes ni elegir bajantes** hasta cerrar ARQ-001, ARQ-002 y CAD-001.

---

## I. INSTRUCCIONES DE AUTOCAD (acciones de José, en orden de prioridad)

Todas son **de lectura o sobre una copia**. Si algo sale mal: cierra sin guardar, o `U` + Enter (deshacer), o vuelve a copiar el original.

### P1 — Crear la copia de trabajo y comprobar que el original no cambió
1. **Comando:** ninguno de AutoCAD; se hace en el Explorador de Windows.
2. **Dónde:** carpeta `00_ORIGINALES_NO_MODIFICAR`.
3. **Qué hacer:** copiar `DSTF José Peñalba.dwg` a `01_CAD` y renombrar la copia sin tildes, p. ej. `DSTF_JosePenalba_REV01.dwg`.
4. **Valor:** en PowerShell, `Get-FileHash -Algorithm SHA256 "ruta\al\original.dwg"`.
5. **Resultado esperado:** coincide con el SHA-256 de la sección B si el original no se ha guardado de nuevo desde que lo envió.
6. **Verificación:** comparar los dos hashes (original y copia deben ser idénticos al crear la copia).
7. **Revertir:** borrar la copia.

### P2 — Revisar errores del archivo
1. **Comando:** `AUDIT`
2. **Dónde:** escribir en la línea de comandos; abrir primero la copia REV01.
3. **Qué hacer:** responder **N** a «¿Corregir los errores detectados?» (solo informe).
4. **Resultado esperado:** informe en la ventana de comandos; apúntalo.
5. **Verificación:** lee el número de errores. Las advertencias de mi conversión no son necesariamente errores de AutoCAD.
6. **Revertir:** con N no cambia nada.

### P3 — Comprobar unidades (y corregirlas solo en la copia)
1. **Comando:** `DIST` y luego `UNITS`.
2. **Dónde:** línea de comandos.
3. **Qué hacer:** `DIST` → activar Snap a objetos (**F3**) → clic en los dos extremos del ancho de una puerta `PUERTA 0.90`. Anota la distancia. Después `UNITS`: en «Units to scale inserted content» elige **Meters**.
4. **Resultado esperado:** `DIST` ≈ 0.9000; el valor de `INSUNITS` pasa de 1 a 6.
5. **Verificación:** escribe `INSUNITS` y Enter; debe mostrar 6.
6. **Revertir:** `UNITS` y volver a Inches, o `U`.

### P4 — Medir niveles en las secciones y contar bandas
1. **Comando:** `ID` y `DIST`.
2. **Dónde:** en Section B-B y Section A-A (por encima de las plantas).
3. **Qué hacer:** con F3 activado, `DIST` entre las caras superiores de losas consecutivas; anota todas. Cuenta las bandas de habitaciones sobre el nivel de la cocina.
4. **Resultado esperado:** 3.00 m entre losas; tres bandas de habitaciones.
5. **Verificación:** si cuentas tres, ARQ-001 se confirma.
6. **Revertir:** no modifica nada.

### P5 — Inspeccionar las líneas diagonales (sin borrarlas)
1. **Comando:** `QSELECT`
2. **Dónde:** línea de comandos o clic derecho → *Select Similar/Quick Select*.
3. **Qué hacer:** *Apply to:* Entire drawing; *Object type:* Line; *Properties:* Length; *Operator:* > Greater than; *Value:* 9; OK. Luego `LIST` sobre una de ellas.
4. **Resultado esperado:** seleccionan las 20 diagonales (y quizá alguna línea legítima larga).
5. **Verificación:** `LIST` muestra capa y extremos; compara con el ejemplo de CAD-004.
6. **Revertir:** **Esc** deselecciona. **No pulses Supr.**

### P6 — Revisar el layout
1. **Comando:** pestaña del layout + `PROPERTIES` (**Ctrl+1**).
2. **Qué hacer:** clic en la pestaña `Projects1200x1100`; selecciona cada viewport y lee *Standard scale* / *Custom scale*.
3. **Resultado esperado:** tabla con la escala de cada uno de los 10 viewports.
4. **Verificación:** captura de pantalla de una muestra.
5. **Revertir:** no modifica nada.

### P7 — Capas
1. **Comando:** `LAYER`
2. **Qué hacer:** abre el Administrador, ordena por nombre y haz captura de pantalla. Revisa las capas `gas`, `agua caliente`, `agua fría`, `SCI`, `Layer1`: color, tipo de línea y si están vacías.
3. **Resultado esperado:** contrastar con CAD-003.
4. **Revertir:** no cambies nada todavía.

### P8 — Localizar ventanas, columnas y shafts por capas
1. **Comando:** `LAYISO` y después `LAYUNISO`.
2. **Dónde:** pestaña *Home* → panel *Layers* → *Isolate*.
3. **Qué hacer:** selecciona un objeto de `DOOR WINDOW 1 100` y ejecuta `LAYISO` para ver solo esa capa; repite con `WALL 1 100`.
4. **Resultado esperado:** ver qué es puerta y qué es ventana.
5. **Verificación:** haz capturas de cada planta.
6. **Revertir:** `LAYUNISO` restaura las capas.

*(Opcional)* Extracción de datos para tu auditoría con ChatGPT: *Insert* → *Data Extraction*, guardando un CSV en `02_EXPORTACIONES`.

---

## J. DATOS PENDIENTES

1. ¿Existe una cuarta planta tipo (nivel Y = 71.38)? ¿Qué rotulaba el autor original?
2. Cotas oficiales de nivel (NPT), cota de calle y cota de acometida; cota del colector público.
3. **Alcance académico:** ¿20 niveles es requerimiento o hipótesis de un compañero? Preguntar al **prof. Coronado**.
4. Uso y ocupación por área (habitaciones, restaurante, parqueo) y número de huéspedes.
5. Presión y caudal disponibles en la red de agua; punto de conexión.
6. Ubicación de cisterna, cuarto de bombas y tanque (no identificados).
7. Punto de descarga sanitaria y pluvial (red pública o tanque).
8. Datos estructurales (vigas y peraltes) para pasos de tuberías.
9. ¿Gas dentro del alcance? (hay un símbolo de cocina en First). Tipo de combustible.
10. Función de cada recuadro con diagonales (shaft/ducto/vacío) y del ascensor: leyenda del arquitecto.
11. Edición vigente de las normas panameñas (JTIA, Bomberos).
12. Nombre real del archivo principal (con espacios o guiones bajos).

---

## K. PRÓXIMAS TAREAS

1. José ejecuta P1–P8 y devuelve capturas y números.
2. **REV02:** resolver ARQ-001/002, CAD-001, convención de capas, punto base común, decisión de XREF, planta maestra.
3. **REV03:** sanitario (UD, bajantes, ramales, colectores) en la planta tipo.
4. **REV04:** ventilación. **REV05:** agua fría. **REV06:** agua caliente.
5. Leer a fondo DSTF-03-04 y DSTF-05, y NFPA 13/14/20, antes de agua y SCI.
6. Auditoría matemática independiente (ChatGPT) sobre los cálculos de cada revisión.
7. Crear `PROJECT_BRIEF.md`, `DESIGN_BASIS.md`, `ASSUMPTIONS_REGISTER.md`, `DESIGN_DECISIONS.md`, `ISSUE_REGISTER.md` (con estas 14 observaciones) y `REVISION_HISTORY.md`.

---

## L. REGISTRO DE VERSIONES

| Rev | Fecha | Descripción | Archivos | Estado |
|---|---|---|---|---|
| REV00 | — | Archivo inicial recibido | `DSTF José Peñalba.dwg` (original, sin cambios) | Conservar en `00_ORIGINALES_NO_MODIFICAR` |
| **REV01** | 2026-12-03 | **Diagnóstico base** (este documento) | Solo informe; ningún DWG modificado | Emitido; observaciones ABIERTAS |
| REV02 | — | Organización y arquitectura | Por definir | Pendiente de P1–P8 |

*Procedencia de los datos:* todo lo medido proviene de la conversión DXF de las copias; lo marcado NO VERIFICABLE requiere confirmación en AutoCAD.