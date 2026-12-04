# AUDITORÍA REV02 — LEVANTAMIENTO DE ARTEFACTOS SANITARIOS (DWG VIGENTE)

Proyecto: DSTF_JOSE_PENALBA_2026 · Asignatura: Diseño de Sistemas Térmicos y Fluídicos · Responsable: José Peñalba
Auditor: Claude (auditor operativo del CAD) · Fecha de auditoría: 2026-12-04 · Alcance: inventario arquitectónico para `MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx` (desagüe sanitario y agua potable fría). **Sin cálculos hidráulicos.**

## A. Estado general

**Resultado: levantamiento parcial con evidencia trazable; no apto todavía para pasar al Excel sin las confirmaciones de la sección J.**

- **El DWG NO pudo interpretarse.** Todo el conteo sale del **DXF REV02** (AC1032), leído completo con `ezdxf 1.4.5`. No hay conversor DWG→DXF disponible en este entorno. La coincidencia entre ese DXF y el DWG entregado **no es verificable** (hash del DWG en B).
- **Plantas sustentadas por planos:** 6 (Basement, Ground, First, Second, Third, Roof). **No se asumieron 20 niveles.**
- **Bloques sanitarios en plantas: 69** → **64 contables** y **5 condicionales** (por confirmar). Total de bloques coincide con el conteo directo del DXF (F.1).
- **Hallazgos críticos:** (1) las secciones A-A y B-B muestran **7 superficies de losa/cubierta** y un inodoro en la cota 71.38, pero solo hay 6 plantas: **puede faltar una planta** (E1); (2) el DWG no es legible (E2).
- La 2.ª y la 3.ª planta **no son idénticas** (F.3), aunque su inventario sanitario por bloques sí lo es (21 = 21).
- No existen rótulos de recintos: los recintos y el uso público/privado son **inferencias geométricas** marcadas como tales.
- No se modificó ningún archivo ni se creó geometría. No se tocó `09_ARCHITECTURAL_BASIS/ARTEFACTS.csv`.

## B. Archivos examinados

| Archivo (tal como se recibió) | Formato | Bytes | SHA-256 | Lo que se pudo inspeccionar |
|---|---|---:|---|---|
| `DSTF_José_Peñalba.dwg` | DWG (cabecera AC1032 = AutoCAD 2018+) | 1,096,461 | `809eb1aec7178022894642acd6cacd357750e109fd6de2ec557f8cf73749b4dd` | Solo cabecera y tamaño; geometría NO legible |
| `DSTF_JOSE_PENALBA_REV02.dxf` | DXF AC1032 (R2018), ANSI_1252 | 6,333,881 | `a40c12abefe3416c5db53b34c25a04f4a780a0f6cdf876945449e87af1545fb5` | Leído completo (Model, layout, capas, bloques) |
| `BASEMENT_FLOOR_PLAN_REV02.pdf` | PDF A1 vectorial, 1 pág. | 253,489 | `02949ec9b3507cc46f2b35ea787eb1862487055b39562dfce2923d8f5f3999ad` | Texto, rasterizado y vista |
| `GROUND_FLOOR_PLAN_REV02.pdf` | PDF A1 vectorial, 1 pág. | 370,980 | `ba9ea111db3f3785278dcff5c06699cffee7a30f494bdb6681ffe4a714ea2e0f` | Texto, rasterizado, recorte 220 ppp de baños y vista |
| `FIRST_FLOOR_PLAN_REV02.pdf` | PDF A1 vectorial, 1 pág. | 261,337 | `d699f0f1f3a7326cb3fbef6499a8de0c02d51777eae506def55a2fea755940f0` | Texto y rasterizado; NO contrastado visualmente |
| `SECOND_FLOOR_PLAN_REV02.pdf` | PDF A1 vectorial, 1 pág. | 283,257 | `e42b752859b2e792ce1d46d08acc9a5401b0e3b506e23bb4fae75ac69cfad26c` | Texto y rasterizado; NO contrastado visualmente |
| `THIRD_FLOOR_PLAN_REV02.pdf` | PDF A1 vectorial, 1 pág. | 287,231 | `a5bf82a63462548a71d6c4515447dfa7050d4283a931b782a52fc767ea568099` | Texto y rasterizado; NO contrastado visualmente |
| `ROOF_FLOOR_PLAN_REV02.pdf` | PDF A1 vectorial, 1 pág. | 229,268 | `b0a1df079ea17db0315bb30f4d39e520cf7c9e22b080b9fd9c2298985db0a5e8` | Texto, rasterizado y vista |

**Recibidos vs solicitados.** *No se recibieron:* `DSTF José Peñalba.bak`, `DSTF-01.pdf`, `DSTF-03-04.pdf`, la auditoría REV01 ni `ARTEFACTS.csv`. El DWG llegó como `DSTF_José_Peñalba.dwg` (el original se llama `DSTF José Peñalba.dwg`): no se puede confirmar que sea el vigente; solo se garantiza el hash.

**Herramientas realmente usadas:** `ezdxf` (lectura de INSERT, capas, layouts, viewports, bloques, bounding boxes), `matplotlib` (render del DXF con handles), `poppler`/`PyMuPDF` (texto y rasterizado de PDF). **No usadas:** AutoCAD, conversor ODA/LibreDWG (no disponibles).

**Fechas de los archivos (metadatos):** PDFs creados 2026-12-04 03:58:38 UTC; DXF guardado por última vez el 2026-12-04 20:29:16 UTC por `josep`; dibujo base creado 2021-06-17. El DXF es ~16.5 h posterior a los PDFs: los PDFs podrían no reflejar el último estado.

**Qué dicen los PDFs:** su capa de texto solo contiene el título de la planta y las marcas de corte (A, B). **No hay nombres de recintos ni de aparatos.**

## C. Elementos identificados

### C.1 Plantas y vistas (DXF, espacio Model)

| Vista | Rótulo (x; y) | Marcadores de corte A (x) | Ventana de planta usada (x) |
|---|---|---|---|
| Basement Floor Plan | 25.40; 15.62 | 21.03 – 43.65 | 17 – 50 |
| Ground Floor Plan | 71.81; 13.11 | 67.03 – 93.90 | 60 – 100 |
| First Floor Plan | 123.91; 14.85 | 119.10 – 142.40 | 112 – 150 |
| Second Floor Plan | 174.32; 14.81 | 168.86 – 192.17 | 160 – 200 |
| Third Floor Plan | 216.73; 14.91 | 211.45 – 234.76 | 205 – 245 |
| Roof Floor Plan | 265.78; 14.88 | 260.81 – 284.12 | 255 – 290 |
| Section A-A / B-B, Front Elevation, West Elevation | y≈55–56 | — | y ≥ 50 (fuera de plantas) |

- Layout `Projects1200x1100`: 11 viewports (1 general + 10 de detalle = 6 plantas, 2 secciones, 2 elevaciones). **Ningún viewport tiene capas congeladas.**
- **Referencias externas:** 0. **Bloques dinámicos:** 0 (sin bloques anónimos `*U` ni diccionarios de extensión).
- **Capas:** 23, todas encendidas, descongeladas y desbloqueadas; 0 entidades con bandera de invisibilidad. Las capas `gas`, `agua caliente`, `agua fría`, `SCI` y `Layer1` existen pero **tienen 0 entidades** en Model (línea base limpia, sin tuberías).
- **Sin recintos rotulados:** el Model solo tiene 34 textos (títulos de vista y marcas de corte).

### C.2 Resumen de artefactos por planta y tipo (solo bloques en plantas)

`n (+m cond.)` = n contables + m condicionales por confirmar.

| Tipo | BASEMENT | GROUND | FIRST | SECOND | THIRD | ROOF | Total |
|---|---|---|---|---|---|---|---|
| Inodoro con tanque | 0 | 0 | 1 | 10 | 10 | 0 | **21** |
| Inodoro con fluxómetro | 0 | 3 (+2 cond.) | 4 | 0 | 0 | 0 | **7 (+2 cond.)** |
| Inodoro accesible (tipo de descarga no determinado) | 0 | 1 | 0 | 0 | 0 | 0 | **1** |
| Urinal | 0 | 2 | 0 (+1 cond.) | 0 (+1 cond.) | 0 (+1 cond.) | 0 | **2 (+3 cond.)** |
| Lavamanos (ovalín) | 0 | 5 | 4 | 0 | 0 | 0 | **9** |
| Lavamanos (rectangular, bloque LAV-2) | 0 | 1 | 1 | 10 | 10 | 0 | **22** |
| Fregador de 2 pozas | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| Fregador/lavadero de 1 poza | 0 | 0 | 1 | 0 | 0 | 0 | **1** |
| Baño o ducha | 0 | 0 | 0 | 0 | 0 | 0 | **0 (NO VERIFICABLE por bloque)** |
| Bidet | 0 | 0 | 0 | 0 | 0 | 0 | **0 (NO VERIFICABLE por bloque)** |
| Cuarto de aseo | 0 | 0 | 0 | 0 | 0 | 0 | **0 (NO VERIFICABLE por bloque)** |

Contables: **64** · Condicionales: **5** · Bloques sanitarios en plantas: **69**.

### C.3 Inventario por recinto (detalle completo con handles y coordenadas en el CSV)

**Planta baja (Ground)**
- G-SS-A (3 cabinas): 3 inodoros con fluxómetro `2EFC, 2F2B, 2F2C` + 2 ovalines `2F0D, 2F36`.
- G-SS-B (central): 2 urinales `2F4C, 2F49` + 3 ovalines `2F53, 2F4D, 2F52`.
- G-CX (dos cubículos cruzados por una «X»): 2 inodoros con fluxómetro `2F37, 2F40` → **condicionales**.
- G-ACC (baño accesible): 1 inodoro accesible `331F` + 1 lavamanos `330D`.

**Primer piso (First)**
- F-WC-A (baño pequeño NO): 1 inodoro con tanque `302B` + 1 lavamanos `302C`.
- F-SS-B (4 cabinas): 4 inodoros con fluxómetro `3080, 307F, 308F, 308E` + 4 ovalines `309A, 3099, 30A6, 30A5` + 1 «urinario» dudoso `3098` (**condicional**).
- F-COC (cocina): fregador 2 pozas `304A` + fregador/lavadero 1 poza `2C83`.

**Segundo y tercer piso (10 baños de habitación por planta; handles en la 2.ª | 3.ª)**

| Código | Recinto (inferido) | Segundo piso | Tercer piso |
|---|---|---|---|
| B01 | Baño noroeste | INO-1 30EA; LAV-2 30EB | INO-1 35A4; LAV-2 35A5 |
| B02 | Baño noreste superior | INO-1 30F6; LAV-2 30F0 | INO-1 35B0; LAV-2 35AA |
| B03 | Baño noreste inferior | INO-1 30EF; LAV-2 30F3 | INO-1 35A9; LAV-2 35AD |
| B04 | Centro-superior, lado izq. | INO-1 30AB; LAV-2 30AC | INO-1 3565; LAV-2 3566 |
| B05 | Centro-superior, lado der. | INO-1 30B0; LAV-2 30B1 | INO-1 356A; LAV-2 356B |
| B06 | Centro-inferior, lado izq. | INO-1 30BA; LAV-2 30BB | INO-1 3574; LAV-2 3575 |
| B07 | Centro-inferior, lado der. | INO-1 30BF; LAV-2 30C0 | INO-1 3579; LAV-2 357A |
| B08 | Suroeste (con 'urinario') | INO-1 30CC; LAV-2 30CD; urinario 30CE | INO-1 3586; LAV-2 3587; urinario 3588 |
| B09 | Sureste, lado izq. | INO-1 30DC; LAV-2 30DD | INO-1 3596; LAV-2 3597 |
| B10 | Sureste, lado der. | INO-1 30DF; LAV-2 30E0 | INO-1 3599; LAV-2 359A |

Cada baño = 1 inodoro con tanque + 1 lavamanos; el baño B08 además tiene 1 «urinario» (condicional) por planta.

**Basement y Roof:** 0 artefactos sanitarios identificados.

### C.4 Capas y bloques relevantes

Capas con arquitectura: `WALL 1 100`, `DOOR WINDOW 1 100`, `FURNITURE F 1 100`, `CUT 1 100`, `SEGMENTED 1 100`, `HATCH F 1 100`, `TREE I 1 100`, `01-Text 1 100`. Los **aparatos sanitarios en plantas están en la capa `2`** (todos los bloques de baño) y, para los fregadores de cocina, en la `0.1`. Las capas numéricas (`0.1`, `0.2`, `1`, `2`, `4`, `5`, `0.5`) no tienen nombre descriptivo (no se renombró nada).

| Bloque | Capa(s) | Total | Distribución | Clasificación | Confianza |
|---|---|---:|---|---|---|
| `INO-1` | `2` | 21 | FIR:1 SEC:10 THI:10 | Sanitario: inodoro con tanque (por geometría 0.70×0.50 y render) | Probable→Verificado |
| `INODORO-FLUX` | `2` | 9 | GRO:5 FIR:4 | Sanitario: inodoro con fluxómetro | Verificado |
| `LAV 2P` | `0.1` | 1 | FIR:1 | Sanitario: fregador de 2 pozas (cocina) | Probable |
| `LAV-2` | `2` | 22 | GRO:1 FIR:1 SEC:10 THI:10 | Sanitario: lavamanos rectangular | Verificado |
| `LAVA-OVALIN` | `2` | 9 | GRO:5 FIR:4 | Sanitario: lavamanos ovalín | Verificado |
| `LAVADERO` | `0.1` | 1 | FIR:1 | Sanitario: fregador/lavadero de 1 poza (cocina) | Probable |
| `MINUSVALIDO` | `2` | 1 | GRO:1 | Sanitario: inodoro accesible | Probable |
| `urinario` | `2` | 5 | GRO:2 FIR:1 SEC:1 THI:1 | Sanitario: urinal (3 de 5 en duda) | Verificado / dudoso |
| `1C-TOPPIECE` | `0.1` | 3 |  Fuera:3 | Símbolo en sección: inodoro con tanque (no cuenta) | Probable |
| `2C-ACQUABELL` | `4` | 1 |  Fuera:1 | Símbolo en sección: aparato no identificado (no cuenta) | No verificable |
| `6C-ACADEMY` | `0.1` | 1 |  Fuera:1 | Símbolo en sección: urinal (no cuenta) | Probable |
| `7C-TOPPIECEFLUX` | `0.5/4` | 2 |  Fuera:2 | Símbolo en sección: inodoro con fluxómetro (no cuenta) | Probable |
| `A$C1E3A252D` | `0.1` | 10 | SEC:4 THI:6 | No sanitario: sillones/bancas de corredor | Probable |
| `A1` | `0.2` | 30 |  Fuera:30 | No identificado; fuera de plantas (y≥50) | No verificable |
| `A4` | `5` | 7 |  Fuera:7 | No identificado; fuera de plantas (y≥50) | No verificable |
| `ARBUS` | `0.2` | 34 | BAS:3 GRO:19 FIR:4 SEC:4 THI:4 | No sanitario: vegetación | Probable |
| `AUTO 3` | `0.1` | 7 | BAS:3 GRO:4 | No sanitario: vehículo | Verificado |
| `CAMA` | `0.1` | 11 | SEC:5 THI:6 | No sanitario: cama | Verificado |
| `CAMA1.5` | `0.1` | 4 | SEC:2 THI:2 | No sanitario: cama | Verificado |
| `CAMA1B` | `0.1` | 2 | SEC:1 THI:1 | No sanitario: cama | Verificado |
| `MAMPARA` | `1` | 6 | GRO:4 FIR:2 | No sanitario: par espejo, símbolo de hoja doble | Probable |
| `Mercd1_p` | `0.1` | 1 | BAS:1 | No sanitario: vehículo | Verificado |
| `REFRI 2P` | `0.2` | 1 | FIR:1 | No sanitario: refrigerador | Verificado |
| `VV1.0` | `1` | 1 | FIR:1 | No sanitario: ventana/vano | Probable |
| `cocina-2` | `0.2` | 1 | FIR:1 | No sanitario: cocina (gas fuera de alcance) | Verificado |
| `ovalin` | `0.1` | 1 |  Fuera:1 | Símbolo en sección: ovalín (no cuenta) | Probable |
| `silla` | `0.2` | 10 | FIR:9 SEC:1 | No sanitario: silla | Verificado |

Puertas (`PUERTA *`, `P0.*`) omitidas de la tabla; se usaron solo como corroboración (F.2).

## D. Deficiencias

1. **DWG ilegible** en este entorno (R2018 comprimido; sin conversor). El inventario se apoya en el DXF.
2. **Sin rótulos de recintos** ni de uso: «público/privado», «habitación» y los códigos de recinto son inferidos.
3. **Tres planos PDF (1.º, 2.º, 3.º) rasterizados pero no contrastados visualmente**; para esas plantas la evidencia es el DXF y su render. Planta baja, sótano y azotea sí se vieron.
4. **Duchas, bañeras, bidés y cuartos de aseo no están representados por bloque** → 0 por bloque (NO VERIFICABLE), no 0 reales.
5. **No hay acotaciones de nivel (cotas de piso) rotuladas**; la correspondencia planta ↔ cota de sección es una hipótesis (E1).
6. **Unidades:** `$INSUNITS = 1` (pulgadas) y `$MEASUREMENT = 0` (inglés), pero el dibujo está claramente en metros (E4).
7. No se revisó el contenido del `.bak`, ni REV01, ni el material del curso (no entregados).
8. Handles tomados del DXF: normalmente coinciden con los del DWG, pero no se pudo comprobar.

## E. Observaciones (clasificadas)

| # | Clase | Observación |
|---|---|---|
| E1 | **CRÍTICA** | Las secciones A-A y B-B tienen losas en Y = 56.23 (base) y pares 59.08/59.38, 62.08/62.38, 65.08/65.38, 68.08/68.38, 71.08/71.38 y 74.08/74.38 (separación 3.00): **7 superficies**. Solo existen 6 plantas. El símbolo `1C-TOPPIECE` (inodoro con tanque) aparece en 65.38, 68.38 y **71.38**; los inodoros con tanque de las plantas solo están en 1.º, 2.º y 3.º. Hipótesis (no verificada): falta una planta superior (¿cuarto piso?) o las secciones vienen de un diseño anterior con un nivel más. **No se extrapoló ninguna planta.** |
| E2 | **CRÍTICA** | DWG no legible; correspondencia DXF↔DWG no demostrada y DXF guardado ~16.5 h después de los PDFs. |
| E3 | ALTA | Planta baja: dos cubículos con inodoro (`2F37`, `2F40`) están cruzados por una «X». Condicionales hasta decidir (ducto, vacío o área por rediseñar). |
| E4 | ALTA | Unidades: cabecera en pulgadas, geometría en metros (inodoro 0.70×0.50; separación entre losas 3.00). **Inferido, no cambiado.** Afecta longitudes y pendientes del Excel. |
| E5 | ALTA | 2.ª y 3.ª **no son idénticas** (F.3): difieren sillón/cama/sillas y líneas de muro y puertas repartidas por toda la planta. No usar como «planta tipo» sin confirmación. |
| E6 | ALTA | Bloque `urinario` dudoso: `3098` (1.º, entre dos ovalines) y `30CE`/`3588` (baño B08 de la 2.ª/3.ª, dentro de un baño de habitación). Posible bidet o lavamanos de esquina. |
| E7 | MEDIA | Duchas, bidés y cuartos de aseo: 0 bloques. Hay áreas embaldosadas con un círculo pequeño junto a cada baño de habitación (posible ducha con sumidero) dibujadas solo como geometría. |
| E8 | MEDIA | Círculos sin bloque: `3156, 315E, 3160` (1.º, r=0.25; ¿lavadoras?) y `3381/3382` (2.º) y `363A/363B` (3.º) (r≈0.25/0.23). No contados. |
| E9 | MEDIA | 8 símbolos de aparatos están **dentro de las secciones** (`1C-TOPPIECE`×3, `7C-TOPPIECEFLUX`×2, `6C-ACADEMY`, `ovalin`, `2C-ACQUABELL`): no son aparatos de planta. Excluidos. |
| E10 | MEDIA | 10 baños de habitación por planta pero solo 8 bloques de cama en la 2.ª (`CAMA`×5, `CAMA1.5`×2, `CAMA1B`×1) y 9 en la 3.ª: la relación baño↔habitación no es 1:1. Verificar uso de recintos. |
| E11 | BAJA | **Duplicados potenciales descartados:** (a) pares espejo de INO-1/LAV-2 separados 0.15 m en la 2.ª/3.ª (escala X −1/+1): son dos baños contiguos; (b) `MAMPARA` en pares espejo en el mismo punto: símbolo de hoja doble, no ducha; (c) `LAV 2P` y `LAVADERO` (0.2 m entre inserciones): cajas envolventes no solapadas. Solape entre bounding boxes de sanitarios: 0 pares > 0.01 m². |
| E12 | BAJA | Capas MEP vacías (`gas`, `agua caliente`, `agua fría`, `SCI`, `Layer1`) y capas numéricas sin nombre. |
| E13 | BAJA | PDFs sin texto de recintos; el sótano tiene un símbolo cuadrado con círculo sin identificar (posible sumidero/registro), no contado. |

**Discrepancias con la auditoría REV01: NO VERIFICABLE.** No se recibieron el `.bak`, el informe REV01 ni `ARTEFACTS.csv`, y no se reutilizó ningún conteo previo. Para compararlo, cargar esos archivos y contrastar contra la tabla C.2 por tipo y planta.

## F. Comprobaciones matemáticas

**F.1 Conciliación de conteos.** Datos: INSERT del Model asignados por ventana de planta (C.1). Variable: N(t,p) = bloques de tipo t en planta p [piezas]. Ecuación: N(t) = Σp N(t,p), comparada con el conteo directo de INSERT del bloque en todo el Model.

| Bloque | BAS | GRO | FIR | SEC | THI | ROO | Σ plantas | Conteo directo Model | Δ |
|---|---|---|---|---|---|---|---|---|---|
| INO-1 | 0 | 0 | 1 | 10 | 10 | 0 | 21 | 21 | 0 |
| LAV-2 | 0 | 1 | 1 | 10 | 10 | 0 | 22 | 22 | 0 |
| INODORO-FLUX | 0 | 5 | 4 | 0 | 0 | 0 | 9 | 9 | 0 |
| urinario | 0 | 2 | 1 | 1 | 1 | 0 | 5 | 5 | 0 |
| LAVA-OVALIN | 0 | 5 | 4 | 0 | 0 | 0 | 9 | 9 | 0 |
| MINUSVALIDO | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| LAV 2P | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| LAVADERO | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| **Total** | 0 | 14 | 13 | 21 | 21 | 0 | **69** | **69** | **0** |

Sustitución del total: 0+14+13+21+21+0 = 69. Verificación: 64 contables + 5 condicionales = 69 = 69 ✔. Conclusión: ningún bloque sanitario quedó sin asignar y ninguno se contó dos veces.

**F.2 Corroboración cruzada con puertas** (consistencia, no prueba): `P0.6SH` (puertas de cabina) = 5 en Ground y 4 en First = inodoros con fluxómetro (5 y 4) ✔. `PUERTA 0.70` = 10 en Second y 10 en Third = baños de habitación (10 y 10) ✔; Ground y First tienen 1 cada una (baño accesible y F-WC-A).

**F.3 2.ª vs 3.ª planta.** Datos: ventanas x 160–200 y 202.59–242.59; desplazamiento Δx = 213.8086 − 171.2211 = **42.5875** (coincide con los marcadores de corte: 211.45 − 168.86 = 42.59). Entidades en ventana: 784 (2.ª) y 775 (3.ª). Con par exacto (tipo, capa, puntos y radio a 0.01): **732**. Sin par: **52** en la 2.ª y **43** en la 3.ª (incluyen 1 MTEXT de título en cada una). Bloques sanitarios: 21 = 21 en posiciones relativas idénticas ✔. Diferencias en bloques: solo en 2.ª `silla`×1; solo en 3.ª `CAMA`×1 y `A$C1E3A252D`×2. Conclusión: **no idénticas**; el inventario sanitario sí coincide.

**F.4 Solapes.** Para cada par de sanitarios de la misma planta se calculó el área de intersección de cajas envolventes: 0 pares con área > 0.01 m².

**F.5 Unidades.** Dato: INO-1 mide 0.70 × 0.50; losas separadas 3.00 en secciones. Resultado: unidades de dibujo ≈ metros; cabecera = pulgadas ⇒ inconsistencia (E4). No se aplicó ninguna conversión.

## G. Referencias normativas

Ninguna aplicada. **NO VERIFICABLE:** no se recibió `DSTF-01.pdf` ni `DSTF-03-04.pdf`. No se asignaron UD ni UA, no se dimensionó ninguna tubería, bajante, pendiente, caudal, bomba ni almacenamiento, y no se asumieron seis bajantes.

## H. Correcciones

No se ejecutó ninguna. Propuestas **pendientes de su autorización y siempre sobre una copia**:
1. Confirmar/corregir las unidades del dibujo (E4).
2. Añadir rótulos de recintos en una capa de texto nueva (en la copia).
3. Revisar y, si procede, reemplazar los bloques `urinario` dudosos (E6).
4. Resolver el nivel posiblemente faltante o corregir las secciones (E1).
5. Decidir el tratamiento de la «X» en la planta baja (E3).

## I. Instrucciones de AutoCAD (solo lectura, sobre una copia)

**I.1 Trabajar sobre una copia.** Dónde: Explorador de Windows. Qué hacer: copiar `DSTF José Peñalba.dwg` a una carpeta de trabajo fuera de `00_ORIGINALES_NO_MODIFICAR` y abrir la copia. Verificar: la barra de título muestra la ruta de la copia. Revertir: cerrar sin guardar.

**I.2 Ver las unidades.** Comando: `UNITS` (Enter). Dónde: ventana *Drawing Units*. Qué mirar: «Insertion scale / Units to scale inserted content». Valor esperado según el DXF: *Inches* (inconsistente con metros). Verificar: anotar el valor. Revertir: **Cancel** (no cambia nada).

**I.3 Contar bloques por planta.**
1. Pestaña *Model*. Comando `SELECT`, Enter; escriba `W`, Enter; primera esquina `160,10`, Enter; segunda `200,48`, Enter; Enter (ventana de la 2.ª planta).
2. Comando `QSELECT`, Enter. *Apply to:* **Current selection**; *Object type:* **Block Reference**; *Properties:* **Name**; *Operator:* **= Equals**; *Value:* `INO-1`; *How to apply:* Include in new selection set; **OK**.
3. Abra la paleta *Properties* (`Ctrl+1`): el desplegable superior muestra `Block Reference (10)`. Ese es el resultado esperado para la 2.ª planta.
4. Repita con `LAV-2` (10) y `urinario` (1). Ventanas: 1.ª `112,10`–`150,48`; 3.ª `205,10`–`245,48`; Ground `60,10`–`100,48`.
Verificar: compare con la tabla F.1. Revertir: tecla `Esc` (no modifica el dibujo).

**I.4 Ir a un handle y ver su handle.** Para zoom a un objeto, en AutoCAD completo: escriba `(setq e (handent "2F37"))`, Enter → devuelve `<Entity name: ...>`; luego `ZOOM`, Enter, `O`, Enter, `!e`, Enter, Enter. Verificar: la vista se centra en el inodoro del cubículo con la «X». Si devuelve `nil`, ese handle no existe en el DWG: avise. En AutoCAD LT (sin AutoLISP): haga clic en el objeto y use `LIST`, Enter; en la ventana de texto lea `Handle = ...`. Revertir: `ZOOM`, Enter, `P` (Previous).

**I.5 Capas y referencias externas.** Comando `LAYER` → revise las columnas *On / Freeze / Lock* (en el DXF todas están encendidas, descongeladas y desbloqueadas). Comando `XREF` → la paleta debe estar vacía. Cierre las paletas sin tocar nada.

**I.6 Coordenadas de un punto.** Comando `ID`, Enter; active *Object Snap → Insertion* y haga clic en el aparato; la línea de comandos muestra `X= Y=`. Verificar: compare con la columna `Coordenadas_modelo` del CSV (tolerancia 0.01).

## J. Datos pendientes

1. **Confirmar si el DXF REV02 es una exportación del DWG vigente** (o aportar un DXF recién exportado desde él) y entregar el `.bak`, REV01 y `ARTEFACTS.csv` para comparar.
2. **Planta que falta o secciones desactualizadas (E1):** ¿el edificio tiene un nivel sobre la 3.ª planta?
3. Decisión sobre los **2 cubículos con «X»** de la planta baja (E3).
4. ¿Qué es el bloque `urinario` en `3098`, `30CE` y `3588`? (E6)
5. ¿Existen duchas, bañeras, bidés o cuartos de aseo que no están como bloque? Indicar recintos (E7).
6. Uso real de cada recinto (público/privado, personal, cocina) y rótulos oficiales.
7. ¿Qué son los círculos `3156/315E/3160`, `3381/3382`, `363A/363B` y el símbolo del sótano? (E8, E13)
8. Aprobación del tratamiento de la 2.ª y 3.ª como plantas distintas aunque con igual inventario (E5).
9. `DSTF-01.pdf` y `DSTF-03-04.pdf` para fijar criterios más adelante (no ahora).

## K. Próximas tareas

1. Usted revisa C.2/CSV y responde la sección J.
2. Contrastar visualmente los PDF de 1.º, 2.º y 3.º con el DXF (pendiente de esta pasada).
3. Con el DWG verificado (I.3), actualizar el CSV a REV02.1 y recién entonces proponer la copia a `09_ARCHITECTURAL_BASIS/ARTEFACTS.csv` (no antes de su aprobación).
4. Volcar el inventario aprobado a la hoja `INVENTARIO` del Excel; **UD/UA, ramales, bajantes y agua fría quedan para el paso siguiente**, con criterios y datos suficientes.
5. Recomendación para completar el levantamiento: añadir rótulos de recintos y una capa específica de aparatos en la copia de trabajo.

## L. Registro de versiones

| Versión | Fecha | Autor | Cambio |
|---|---|---|---|
| 1.0 | 2026-12-04 | Claude (auditor operativo) | Primer levantamiento REV02 desde DXF; DWG no legible; CSV de 71 filas. |

Archivos generados: `AUDIT_CLAUDE_REV02_CURRENT_DWG.md`, `INVENTARIO_ARTEFACTOS_REV02.csv`. Ningún archivo original fue modificado.
