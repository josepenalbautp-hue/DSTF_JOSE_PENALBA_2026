# AUDITORÍA DE LA VERSIÓN REV02 (DXF de las 03:29 a. m.) — RECONCILIACIÓN Y LEVANTAMIENTO DE ARTEFACTOS SANITARIOS (informe v2.0)

Proyecto: DSTF_JOSE_PENALBA_2026 · Asignatura: Diseño de Sistemas Térmicos y Fluídicos · Responsable: José Peñalba
Auditor: Claude · Fecha: 2026-12-04 · Reemplaza el informe v1.0 (también de REV02) · Alcance: inventario arquitectónico para `MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx`. **Sin cálculos hidráulicos.**
Criterio de clasificación (conservado): **CONTABLE** = símbolo identificable y perteneciente a una planta · **CONDICIONAL** = candidato que requiere confirmación · **NO VERIFICABLE** = no se puede establecer su función o pertenencia.

## A. Estado general

> **ALCANCE — LEER PRIMERO.** Este informe audita **solo la exportación `DSTF_JOSE_PENALBA_REV02.dxf` (guardada el 04/12/2026 a las 03:29 a. m.)**. **No es la auditoría final del DWG actualizado:** el DWG original se modificó por última vez a las **11:23 a. m.** y su exportación candidata, `DSTF_JOSE_PENALBA_REV02A.dxf` (SHA-256 declarado por el usuario: `D43D2D9A527BD976E921D9AD038CC7225CDD87AA0E40684C05CC0D78FD43C478`), **no se adjuntó**: no se abrió ni se pudo verificar su hash. **No se afirma que REV02 y REV02A sean equivalentes** (tampoco que difieran): no se pudieron comparar. Cuando REV02A llegue con ese hash exacto será la base prioritaria y este resultado quedará como auditoría de REV02. **Secciones y elevaciones: PENDIENTES** (no se adjuntaron).


**Para REV02, los conteos NO cambian respecto del informe v1.0: 69 bloques sanitarios en plantas = 64 CONTABLES + 5 CONDICIONALES.** Se recalcularon sobre el DXF `_1` (= REV02), no se copiaron del informe anterior. **No hay conteo para REV02A.**

- **Base documental:** el DXF y los 6 PDF recibidos ahora son **byte a byte idénticos** a los del informe v1.0 (mismo SHA-256). El tamaño del DXF coincide con el que informó PowerShell (6,333,881 B). **El DWG sí cambió:** hay al menos 3 estados (B.3) y ninguno de los dos subidos tiene el tamaño del DWG local (1,101,624 B).
- **El DWG ahora se pudo leer** (en copias de trabajo, con LibreDWG): el DWG `_1` y el DWG anterior coinciden con el DXF en **9,145 entidades, 0 diferencias** (por handle, tipo, capa, coordenadas y nombre de bloque). Esto **no** cubre el DWG local de las 11:23:57 ni REV02A, que no se recibieron; el DWG `_1` es del guardado de las 09:56:41.
- **Los 6 PDF se abrieron visualmente** y sus símbolos coinciden con el DXF (C.5).
- **Corrección de un error mío:** el informe v1.0 decía que el DXF se guardó 16.5 h *después* de los PDF; es falso (error de 12 h al convertir la fecha juliana). El DXF (03:29:16) es **anterior** a los PDF (03:47–04:10) y al DWG `_1` (09:56:41) (B.3).
- **Discrepancia 6 plantas vs 7 superficies:** sigue **abierta**. Lectura **preliminar** del DXF REV02: tres bandas de piso tipo en las secciones (65.38, 68.38, 71.38) frente a dos plantas tipo en los planos (C.7, E1). No se extrapoló ninguna planta ni se debe decidir con esto: faltan los archivos de secciones.
- **Secciones y elevaciones: PENDIENTES.** No se adjuntó ningún archivo de secciones ni de elevaciones. Lo de C.7 es solo una lectura preliminar de su geometría dentro del DXF REV02 (análisis numérico y render abierto); **no** es una inspección de los planos de sección.
- No se modificó ningún archivo original, ni el Excel maestro, ni `09_ARCHITECTURAL_BASIS/ARTEFACTS.csv`.

## B. Archivos examinados

### B.1 Archivos recibidos en esta ronda (tamaño y SHA-256 calculados por mí sobre los archivos subidos)

| Archivo | Formato | Bytes | SHA-256 | Inspección real |
|---|---|---:|---|---|
| `DSTF_JOSE_PENALBA_REV02_1.dxf` | DXF AC1032 | 6,333,881 | `a40c12abefe3416c5db53b34c25a04f4a780a0f6cdf876945449e87af1545fb5` | Leído completo con `ezdxf`; renders abiertos visualmente |
| `DSTF_José_Peñalba_1.dwg` | DWG AC1032 | 1,101,432 | `4673e9612f6eac590e9edfe9b88783b845f8c59680c7fa652261f03a752e0c73` | Copia de trabajo convertida con LibreDWG y comparada entidad por entidad con el DXF; el original no se tocó |
| `BASEMENT_FLOOR_PLAN_REV02_1.pdf` | PDF A1, 1 pág. | 253,489 | `02949ec9b3507cc46f2b35ea787eb1862487055b39562dfce2923d8f5f3999ad` | **Abierto visualmente** (recorte de planta) |
| `GROUND_FLOOR_PLAN_REV02_1.pdf` | PDF A1, 1 pág. | 370,980 | `ba9ea111db3f3785278dcff5c06699cffee7a30f494bdb6681ffe4a714ea2e0f` | **Abierto visualmente** (planta con handles superpuestos + acercamiento) |
| `FIRST_FLOOR_PLAN_REV02_1.pdf` | PDF A1, 1 pág. | 261,337 | `d699f0f1f3a7326cb3fbef6499a8de0c02d51777eae506def55a2fea755940f0` | **Abierto visualmente** (planta con handles superpuestos + acercamiento) |
| `SECOND_FLOOR_PLAN_REV02_1.pdf` | PDF A1, 1 pág. | 283,257 | `e42b752859b2e792ce1d46d08acc9a5401b0e3b506e23bb4fae75ac69cfad26c` | **Abierto visualmente** (planta con handles superpuestos + acercamiento) |
| `THIRD_FLOOR_PLAN_REV02_1.pdf` | PDF A1, 1 pág. | 287,231 | `a5bf82a63462548a71d6c4515447dfa7050d4283a931b782a52fc767ea568099` | **Abierto visualmente** (planta con handles superpuestos) |
| `ROOF_FLOOR_PLAN_REV02_1.pdf` | PDF A1, 1 pág. | 229,268 | `b0a1df079ea17db0315bb30f4d39e520cf7c9e22b080b9fd9c2298985db0a5e8` | **Abierto visualmente** (recorte de planta) |

### B.2 Datos aportados por el usuario (PowerShell) y qué se puede concluir

| Archivo local | Length | LastWriteTime | Hash |
|---|---:|---|---|
| `02_EXPORTACIONES\DXF\DSTF_JOSE_PENALBA_REV02.dxf` | 6,333,881 | 04/12/2026 03:29:16 a. m. | **No se imprimió** (la salida de `Get-FileHash` llegó vacía) |
| `00_ORIGINALES_NO_MODIFICAR\DSTF José Peñalba.dwg` | 1,101,624 | 04/12/2026 11:23:57 a. m. | **No se imprimió** |

**Identidad del DXF REV02 (tarea 3) — qué se puede y qué no confirmar:**
- Tamaño: 6,333,881 B = 6,333,881 B ✔ (subido vs PowerShell).
- Hora: la fecha de guardado interna del DXF (`$TDUPDATE`) equivale a **03:29:16**, igual al segundo al `LastWriteTime` ✔.
- Hash: el DXF subido tiene SHA-256 `a40c12ab…5fb5` (idéntico al de la v1.0). **El hash del archivo local no llegó**, así que la identidad exacta queda **consistente pero no demostrada por hash**. Para cerrarla: sección I.1.
- **REV02 no es la exportación del DWG actual:** se guardó a las 03:29 a. m. y el DWG original se modificó a las 11:23 a. m. (casi 8 h después). La candidata a corresponder con el DWG actual es REV02A (B.6), que no se adjuntó.
- **DWG: no coincide.** El local mide 1,101,624 B; los subidos miden 1,101,432 B (`_1`) y 1,096,461 B (anterior). El archivo local es de 11:23:57, es decir, posterior a lo subido (ver B.3).

### B.3 Cronología de estados (hora local de Panamá)

| Momento | Evento | Fuente |
|---|---|---|
| 2026-12-03 08:19:31 | Último guardado del DWG anterior (1,096,461 B; `809eb1ae…`) | cabecera del DWG convertido (`$TDUPDATE`) |
| 2026-12-04 03:29:16 | Guardado/exportación del DXF REV02 | cabecera del DXF = `LastWriteTime` informado |
| 2026-12-04 03:47:33 – 04:09:58 | Trazado de los 6 PDF (Roof 03:47:33, Basement 03:58:38, Ground 04:03:46, First 04:06:38, Second 04:08:06, Third 04:09:58) | metadatos de los PDF |
| 2026-12-04 09:56:41 | Último guardado del DWG `_1` (1,101,432 B; `4673e961…`) | cabecera del DWG convertido |
| 2026-12-04 11:23:57 | DWG local actual (1,101,624 B) — **no recibido** | PowerShell |
| (hora no informada) | Exportación `REV02A.dxf` — **no recibida** | usuario |

Notas: las horas de los DXF/DWG se convirtieron asumiendo que la fracción del día juliano cuenta desde la medianoche; esa convención se validó con **un** dato (el DXF coincide al segundo con su `LastWriteTime`), por lo que es plausible pero no está probada de forma independiente. Las fechas de los PDF son las cadenas crudas del trazador, sin zona horaria (se asumen locales). El `FINGERPRINTGUID` es el mismo en el DXF y en ambos DWG (mismo dibujo); el `VERSIONGUID` difiere en los tres (guardados distintos).

### B.4 Equivalencia DXF ↔ DWG (copias de trabajo; originales intactos)

- Herramienta: LibreDWG (`dwg2dxf`, conda-forge) sobre copias en un directorio temporal; el hash de la copia coincide con el del archivo subido. Avisos del conversor: clases «inestables» `TABLESTYLE` y `MATERIAL` (no geométricas).
- Comparación por (layout, handle): 9,145 entidades en ambos lados; **0 solo en un lado, 0 con contenido distinto** (tipo, capa, puntos redondeados a 0.001, nombre de bloque). Idéntico entre DWG `_1` y DWG anterior. Bloques: 36 = 36. Las 77 inserciones sanitarias (69 en plantas + 8 en secciones) coinciden en handle, nombre, capa y posición.
- Única diferencia de capas: `agua fría` aparece como `agua frí` en la conversión (se perdió la «a» acentuada por codificación; artefacto del conversor, no del dibujo).
- **No se comparó:** color, tipo de línea, grosor, contornos de sombreado más allá del patrón, estilos, diccionarios ni xdata. La conversión es de un tercero; la confirmación definitiva es en AutoCAD (sección I).

### B.5 Archivos de la v1.0 frente a los actuales

| Archivo | ¿Mismo SHA-256? | Bytes (v1.0 / actual) |
|---|---|---|
| `DSTF_JOSE_PENALBA_REV02.dxf` (v1.0) = `DSTF_JOSE_PENALBA_REV02_1.dxf` | **idéntico** | 6,333,881 / 6,333,881 |
| `BASEMENT_FLOOR_PLAN_REV02.pdf` (v1.0) = `BASEMENT_FLOOR_PLAN_REV02_1.pdf` | **idéntico** | 253,489 / 253,489 |
| `GROUND_FLOOR_PLAN_REV02.pdf` (v1.0) = `GROUND_FLOOR_PLAN_REV02_1.pdf` | **idéntico** | 370,980 / 370,980 |
| `FIRST_FLOOR_PLAN_REV02.pdf` (v1.0) = `FIRST_FLOOR_PLAN_REV02_1.pdf` | **idéntico** | 261,337 / 261,337 |
| `SECOND_FLOOR_PLAN_REV02.pdf` (v1.0) = `SECOND_FLOOR_PLAN_REV02_1.pdf` | **idéntico** | 283,257 / 283,257 |
| `THIRD_FLOOR_PLAN_REV02.pdf` (v1.0) = `THIRD_FLOOR_PLAN_REV02_1.pdf` | **idéntico** | 287,231 / 287,231 |
| `ROOF_FLOOR_PLAN_REV02.pdf` (v1.0) = `ROOF_FLOOR_PLAN_REV02_1.pdf` | **idéntico** | 229,268 / 229,268 |
| `DSTF_José_Peñalba.dwg` (v1.0) → `DSTF_José_Peñalba_1.dwg` | **DISTINTO** (`809eb1ae…` → `4673e961…`) | 1,096,461 / 1,101,432 |

**No recibidos:** `DSTF_JOSE_PENALBA_REV02A.dxf`, el DWG de las 11:23:57, `DSTF José Peñalba.bak`, `DSTF-01.pdf`, `DSTF-03-04.pdf`, informe REV01, `ARTEFACTS.csv` y **PDF de secciones**.

### B.6 REV02A — candidata prioritaria (NO ADJUNTADA)

| Dato | Valor |
|---|---|
| Archivo | `DSTF_JOSE_PENALBA_REV02A.dxf` |
| SHA-256 declarado por el usuario | `D43D2D9A527BD976E921D9AD038CC7225CDD87AA0E40684C05CC0D78FD43C478` (no verificado por mí) |
| ¿Adjunto? | **No.** Se calculó el SHA-256 de los 16 archivos subidos: ninguno coincide con ese valor y ninguno se llama REV02A |
| ¿Abierto o inspeccionado? | **No** |
| Relación con REV02 | **No determinada.** No se afirma equivalencia ni diferencia |

Condición de uso: el archivo adjunto debe tener **exactamente** ese SHA-256; si no, se tratará como otro archivo y se registrará su hash real. Al recibirla: (1) hash; (2) recalcular conteos; (3) comparar entidad por entidad con REV02 y, si se adjunta, con el DWG de las 11:23; (4) volver a contrastar los PDF (no se sabe si reflejan REV02A); (5) emitir la auditoría final con los nombres de archivo definitivos.

**Herramientas usadas:** `ezdxf` 1.4.5, LibreDWG (copias), PyMuPDF/poppler, matplotlib. No usadas: AutoCAD.

## C. Elementos identificados

### C.1 Plantas (sin cambio)

6 plantas sustentadas: Basement, Ground, First, Second, Third, Roof (rótulos del DXF y de los PDF). Layout `Projects1200x1100` con 11 viewports (1 general + 10 de detalle), **0 con capas congeladas**. **0** referencias externas, **0** bloques dinámicos, 23 capas todas encendidas/descongeladas/desbloqueadas, 0 entidades invisibles. Las capas `gas`, `agua caliente`, `agua fría`, `SCI` y `Layer1` están vacías (0 entidades). No existen rótulos de recintos (34 textos: títulos y marcas de corte).

### C.2 Separación: conteo de bloques (hecho geométrico) vs identificación funcional (inferencia)

Los **bloques** son hechos del DXF/DWG: nombre, handle y posición. La **función** de cada uno se deduce del símbolo (PDF abierto) y del recinto. Un bloque puede estar bien contado y mal identificado.

| Bloque | N.º de bloques en plantas | Distribución | Función propuesta | CONTABLE | CONDICIONAL |
|---|---:|---|---|---:|---:|
| `INO-1` | 21 | FIR:1 SEC:10 THI:10 | Inodoro con tanque | 21 | 0 |
| `INODORO-FLUX` | 9 | GRO:5 FIR:4 | Inodoro con fluxómetro | 7 | 2 |
| `urinario` | 5 | GRO:2 FIR:1 SEC:1 THI:1 | Urinal | 2 | 3 |
| `LAVA-OVALIN` | 9 | GRO:5 FIR:4 | Lavamanos ovalín | 9 | 0 |
| `LAV-2` | 22 | GRO:1 FIR:1 SEC:10 THI:10 | Lavamanos rectangular | 22 | 0 |
| `MINUSVALIDO` | 1 | GRO:1 | Inodoro accesible | 1 | 0 |
| `LAV 2P` | 1 | FIR:1 | Fregador de 2 pozas | 1 | 0 |
| `LAVADERO` | 1 | FIR:1 | Fregador/lavadero de 1 poza | 1 | 0 |
| **Total en plantas** | **69** | | | **64** | **5** |

Los 5 bloques `urinario` son **el mismo símbolo** (111 entidades, escala X −1) con rotaciones 180° (planta baja), 270° (1.º) y 360° (2.º y 3.º): el conteo de bloques es seguro; lo condicional es su función en 3 ubicaciones (C.6).

### C.3 Resumen por planta y tipo funcional

`n (+m cond.)` = n CONTABLES + m CONDICIONALES.

| Función | BASEMENT | GROUND | FIRST | SECOND | THIRD | ROOF | Total |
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

CONTABLES: **64** · CONDICIONALES: **5** · Bloques sanitarios en plantas: **69**. Detalle completo (handles, coordenadas, clase, evidencia y cambio frente a v1.0) en el CSV (73 filas).

### C.4 Inventario por recinto (inferido por geometría; sin rótulos)

**Planta baja:** SS-A (3 cabinas): 3 inodoros con fluxómetro `2EFC, 2F2B, 2F2C` + 2 ovalines `2F0D, 2F36` · SS-B (central): 2 urinales `2F4C, 2F49` + 3 ovalines `2F53, 2F4D, 2F52` · **CX (cubículos con «X»): 2 inodoros `2F37, 2F40` (CONDICIONAL)** · ACC (accesible): inodoro accesible `331F` + lavamanos `330D`.

**Primer piso:** WC-A: inodoro con tanque `302B` + lavamanos `302C` · SS-B (4 cabinas): 4 inodoros con fluxómetro `3080, 307F, 308F, 308E` + 4 ovalines `309A, 3099, 30A6, 30A5` + **«urinario» `3098` (CONDICIONAL)** · cocina: fregador de 2 pozas `304A` + fregador/lavadero `2C83`.

**Segundo y tercer piso** (10 baños de habitación por planta; 1 inodoro con tanque + 1 lavamanos cada uno; B08 además lleva 1 «urinario» CONDICIONAL):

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

**Basement y Roof:** 0 artefactos sanitarios.

### C.5 Contraste de los 6 PDF con el DXF (qué se abrió y cómo)

Los PDF (trazados entre 03:47 y 04:10) se contrastaron con **REV02**; no se sabe si reflejan REV02A ni el DWG de las 11:23. Método: se ajustó una transformación PDF↔DXF por planta con las 4 marcas de corte (A, A, B, B): residuo ≤ 0.3 pt (≈ 0.00 m) en las 6. Con ella se dibujaron los handles del DXF **sobre cada PDF** y se abrió la imagen; además se contaron los trazos vectoriales del PDF a ≤ 0.45 m de cada bloque.

| PDF | Abierto visualmente | Resultado |
|---|---|---|
| Ground | Sí: planta completa con handles + acercamiento a baños | 14/14 bloques sobre un símbolo de aparato (mín. 11 trazos). Coinciden: 5 inodoros con fluxómetro, 2 urinales de pared, 5 ovalines, 1 lavamanos, inodoro accesible con barras. |
| First | Sí: planta con handles + acercamiento | 13/13 (mín. 13). Coinciden: 4 inodoros con fluxómetro, 4 ovalines, 1 inodoro con tanque, 1 lavamanos, símbolo con válvula del «urinario» `3098`, fregadero de 2 pozas y fregadero con escurridor. |
| Second | Sí: planta con handles + acercamiento al baño B08 | 21/21 (mín. 11). 10 tazas con tanque, 10 lavamanos y el símbolo del «urinario» `30CE`. |
| Third | Sí: planta con handles (sin acercamiento por recinto) | 21/21 (mín. 11). Mismo patrón que la 2.ª. |
| Basement | Sí: recorte de planta | Sin aparatos. Hay 3 pozos/ductos marcados con «X» (el «posible sumidero» de la v1.0 era uno de ellos). |
| Roof | Sí: recorte de planta | Sin aparatos: azotea abierta, tragaluces/ductos con «X», torre de escalera y ascensor. |

Límites: el conteo de trazos solo prueba que hay dibujo en ese punto; la identidad del símbolo se juzgó mirando las imágenes. Otra observación: el PDF de Ground se trazó a otra escala (≈ 45.8 pt/m) que los demás (≈ 62 pt/m).

### C.6 Inserciones condicionales (tarea 6)

**Dos inodoros en los cubículos con «X» (`2F37`, `2F40`, planta baja).** Hechos: son bloques INODORO-FLUX en capa `2` como los otros 3 de la planta; el PDF los muestra con fluxómetro y puertas de cabina; hay 5 puertas `P0.6SH` en la planta y 5 inodoros con fluxómetro. La «X» son **dos líneas** (`2F32`: 72.16;35.17→74.31;36.14 y `2F33`: 74.31;35.17→72.16;36.03) en la capa `SEGMENTED 1 100`, tipo de línea TRAZO_Y_PUNTO, que cubren exactamente los dos cubículos. En este dibujo esa capa también contiene las «X» de pozos y vacíos (sótano, 1.º piso, atrio del 2.º piso). **Lectura:** la «X» probablemente marca un ducto/vacío (o anula los cubículos), pero un símbolo de vacío sobre inodoros dibujados es contradictorio. **No se puede decidir con el archivo → sigue CONDICIONAL (2).**

**Tres «urinarios» dudosos (`3098` en 1.º; `30CE` en 2.º; `3588` en 3.º).** Hechos: mismo bloque que los 2 urinales de planta baja; el PDF muestra el mismo símbolo con válvula. `3098` queda junto al muro entre dos ovalines (309A, 3099) separados ~0.7 m; `30CE` y `3588` están dentro de baños de habitación entre el lavamanos y el inodoro. **Lectura:** en habitación es atípico y parece un bidet dibujado con el bloque de urinal; en el 1.º puede ser un lavamanos/urinal de esquina. **Sigue CONDICIONAL (3).** Los 2 urinales de planta baja sí son CONTABLES.

### C.7 Secciones y niveles (tarea 5) — **PRELIMINAR / PENDIENTE**: solo geometría del DXF REV02; no se adjuntó ningún archivo de secciones ni de elevaciones

| Dato | Valor |
|---|---|
| Losas en Sección A-A | Y = 56.23 (base) y pares 59.08/59.38, 62.08/62.38, 65.08/65.38, 68.08/68.38, 71.08/71.38, 74.08/74.38 |
| Losas en Sección B-B | Mismos niveles (más una línea parcial en 57.88) |
| Superficies de piso/cubierta | 7: 56.23/56.38, 59.38, 62.38, 65.38, 68.38, 71.38, 74.38 (separación 3.00) |
| Plantas rotuladas | 6 |
| Similitud entre bandas (entidades con par exacto, A-A / B-B) | 65.38 vs 68.38: 95 % / 97 %; 68.38 vs 71.38: 95 % / 98 %; 62.38 vs 65.38: 8 % / 90 %; 59.38 vs 62.38: 4 % / 70 % |
| Símbolos de aparatos en A-A | `6C-ACADEMY`, `ovalin`, `7C-TOPPIECEFLUX` (capa 4) en 59.38–60.18; `7C-TOPPIECEFLUX` (capa 0.5) en 62.38; `1C-TOPPIECE` en 65.38, 68.38 y **71.38** |

**Lectura (hipótesis, no probada):** (1) El tipo de símbolo por cota es coherente con los aparatos de cada planta cerca del eje A-A (y≈33.5): urinal + inodoro con fluxómetro + ovalín ↔ planta baja (59.38); inodoro con fluxómetro ↔ 1.º (62.38); inodoro con tanque ↔ 2.º y 3.º (65.38, 68.38). La correspondencia planta↔cota **no está rotulada**. (2) La banda 71.38 es un piso completo casi idéntico a los dos pisos tipo y tiene su propio inodoro con tanque → las secciones muestran **tres** pisos tipo y los planos **dos**. (3) La Roof Floor Plan es una azotea abierta, no puede ser ese piso. (4) Por tanto falta una planta tipo en el juego de planos o las secciones están desactualizadas. **Sin PDF de secciones y sin cotas rotuladas no se puede resolver.** Las elevaciones (Front/West) se renderizaron pero no se obtuvo un conteo de niveles concluyente.

## D. Deficiencias

1. **El DWG vigente (1,101,624 B, 11:23:57) y su exportación candidata REV02A no se recibieron**; REV02 se guardó casi 8 h antes que ese DWG. Equivalencia comprobada solo entre REV02 y el DWG `_1` (09:56:41).
2. **Los hashes del DXF y del DWG locales no llegaron** (salida vacía de `Get-FileHash`).
3. **Secciones y elevaciones pendientes**: no se adjuntaron; solo hay una lectura preliminar dentro del DXF REV02.
4. **Sin rótulos de recintos ni de uso**: «público/privado» y los códigos de recinto son inferidos.
5. **Duchas, bañeras, bidés y cuartos de aseo sin bloque** → 0 por bloque (NO VERIFICABLE), no 0 reales.
6. **Sin cotas de piso rotuladas** (planta ↔ cota es hipótesis).
7. **Unidades:** `$INSUNITS = 1` (pulgadas; igual en el DWG convertido) pero el dibujo está en metros (E4).
8. La conversión DWG→DXF es de un tercero y compara solo lo indicado en B.4.
9. No se recibieron `.bak`, REV01, `ARTEFACTS.csv` ni material del curso.

## E. Observaciones (clasificadas)

| # | Clase | Observación |
|---|---|---|
| E1 | **CRÍTICA** *(lectura preliminar; secciones pendientes)* | 7 superficies de piso/cubierta en secciones vs 6 plantas; tres bandas tipo (65.38, 68.38, 71.38) vs dos plantas tipo; símbolo de inodoro con tanque en 71.38 sin planta (C.7). Posible planta faltante: añadiría, si fuese igual a la 2.ª/3.ª, 10 INO-1 + 10 LAV-2 + 1 «urinario» CONDICIONAL. **No está en ningún total.** |
| E2 | ALTA *(antes CRÍTICA)* | Faltan el DWG de 11:23:57, **REV02A** y los hashes locales; este informe no es la auditoría final. Baja de CRÍTICA porque el DWG ya es legible y el DWG `_1` coincide con REV02 en 9,145 entidades. |
| E3 | ALTA | Planta baja: 2 inodoros bajo una «X» (CONDICIONAL; C.6). |
| E4 | ALTA | Unidades: cabecera en pulgadas, geometría en metros (inodoro 0.70×0.50; losas separadas 3.00). Inferido, no cambiado. Afecta longitudes y pendientes del Excel. |
| E5 | ALTA | 2.ª y 3.ª **no son idénticas** (F.3), aunque su inventario sanitario sí lo es. Además la gran «X» del atrio está en `SEGMENTED` en la 2.ª y en `FURNITURE` en la 3.ª. |
| E6 | ALTA | 3 bloques «urinario» de función dudosa (C.6). |
| E7 | MEDIA | Duchas/bidés/cuartos de aseo sin bloque; áreas embaldosadas con un círculo pequeño junto a cada baño de habitación (posible ducha), solo como geometría. |
| E8 | MEDIA | Círculos sin bloque: `3156, 315E, 3160` (1.º), `3381/3382` (2.º), `363A/363B` (3.º). No contados. |
| E9 | MEDIA | 8 símbolos de aparatos dentro de las secciones: pertenencia sección → NO VERIFICABLE, no cuentan. |
| E10 | MEDIA | 10 baños de habitación por planta vs 8 camas en la 2.ª y 9 en la 3.ª: relación no 1:1. |
| E11 | BAJA | Duplicados descartados: pares espejo INO-1/LAV-2 (0.15 m) en 2.ª/3.ª; `MAMPARA` en pares espejo (6 bloques: 4 en Ground, 2 en First; símbolo de hoja doble, no ducha); `LAV 2P` vs `LAVADERO` (cajas sin solape). Pares de sanitarios con solape de caja > 0.01 m²: **0**. |
| E12 | BAJA | Capas MEP vacías; capas numéricas sin nombre descriptivo. |
| E13 | BAJA | Ground se trazó a otra escala que los demás PDF. |

### Qué se mantiene, qué cambia y por qué

| Elemento | v1.0 | v2.0 | ¿Cambia? | Por qué |
|---|---|---|---|---|
| Bloques sanitarios en plantas | 69 | 69 | **Se mantiene** | Recalculado sobre DXF `_1`: los 276 INSERT coinciden con la v1.0 en handle, nombre, capa, posición, escala y rotación; el DWG `_1` confirma los 77 sanitarios. |
| CONTABLE / CONDICIONAL | 64 / 5 | 64 / 5 | **Se mantiene** | Nada de lo nuevo resuelve los 5 condicionales; solo se amplió su evidencia. |
| DXF REV02 | `a40c12ab…`, 6,333,881 B | igual | **Se mantiene** | `_1` es byte-idéntico; tamaño = PowerShell. |
| REV02A | — | declarada, **no adjunta** | **Pendiente** | No se pudo abrir ni verificar su hash. |
| Alcance del informe | nombre `…CURRENT_DWG` | solo versión REV02 (`…REV02_DXF0329`) | **Cambia** | REV02 es anterior al DWG de las 11:23; no puede presentarse como auditoría final. |
| PDF (6) | hashes v1.0 | iguales | **Se mantiene** | `_1` byte-idénticos. |
| DWG registrado | `809eb1ae…`, 1,096,461 B | `4673e961…`, 1,101,432 B (subido) / 1,101,624 B (local) | **Cambia** | Hay 3 estados de DWG; la v1.0 usó el más antiguo. |
| Lectura del DWG | no legible | legible por conversión (copia) | **Cambia** | Se consiguió un conversor; geometría igual al DXF. |
| Hora del DXF | 20:29 UTC, 16.5 h *después* de los PDF | 03:29:16 local, *antes* de los PDF | **Cambia (corrección de error)** | Convención de fecha juliana mal aplicada en v1.0; ahora validada contra `LastWriteTime`. |
| PDF de 1.º, 2.º y 3.º | rasterizados, no contrastados | abiertos y contrastados | **Cambia** | Ahora hay evidencia visual. |
| Símbolo cuadrado del sótano | «posible sumidero» | pozo/ducto con «X» | **Cambia** | Visto en el PDF a mayor resolución; no es aparato. |
| Cubículos con «X» | CONDICIONAL | CONDICIONAL | Clase igual; evidencia ampliada | Líneas `2F32`/`2F33` en `SEGMENTED`. |
| «Urinarios» | contados como tipo | bloque y función separados | Presentación cambia; clase igual | Tarea 7. |
| Niveles | 7 vs 6, hipótesis | + bandas 95–98 %, símbolo en 71.38 | **Refinado**, sigue crítico | Comparación de bandas en el DXF. |
| Secciones y elevaciones | render del DXF | igual: **pendientes** | **Se mantiene** | No se adjuntó ningún archivo de secciones/elevaciones. |
| Planta faltante | — | fila nueva «SIN PLANO» (0) | **Nuevo** | Documenta la hipótesis sin sumarla. |
| `MAMPARA` de 1.º | omitido | fila nueva (2 bloques, no sanitario) | **Nuevo** | Completitud. |
| CSV | 15 columnas, 71 filas | 19 columnas, 73 filas | **Cambia** | Columnas nuevas: `Bloque`, `Conteo_bloques`, `Funcion_identificada`, `Clase_criterio`, `Cantidad_contable`, `Handles_en_DWG_convertido`, `PDF_abierto_visualmente`, `Cambio_vs_v1_0`. |
| 2.ª vs 3.ª, unidades, duplicados | — | iguales | **Se mantiene** | Recalculado. |

## F. Comprobaciones matemáticas

**F.1 Conciliación de conteos.** Variable: N(t,p) = bloques tipo t en planta p [piezas]; ecuación N(t) = Σp N(t,p) contra el conteo directo en todo el Model (recalculado sobre el DXF `_1`).

| Bloque | BAS | GRO | FIR | SEC | THI | ROO | Σ plantas | Conteo directo | Δ |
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

Sustitución: 0+14+13+21+21+0 = 69; 64 CONTABLES + 5 CONDICIONALES = 69 ✔. El CSV suma `Cantidad_contable` = 64 ✔.

**F.2 Puertas (corroboración, no prueba).** `P0.6SH`: 5 (Ground) y 4 (First) = inodoros con fluxómetro (5 y 4) ✔. `PUERTA 0.70`: 10 (Second) y 10 (Third) = baños de habitación ✔; 1 en Ground y 1 en First.

**F.3 2.ª vs 3.ª.** Δx = 213.8086 − 171.2211 = 42.5875 (marcas de corte: 211.45 − 168.86 = 42.59). Entidades en ventana: 784 y 775; con par exacto: **732**; sin par: **52** (2.ª) y **43** (3.ª) (incluye el título MTEXT de cada una). Bloques: solo en la 2.ª `silla`×1; solo en la 3.ª `CAMA`×1 y `A$C1E3A252D`×2. Sanitarios: 21 = 21 en posiciones relativas idénticas ✔. Conclusión: no idénticas; inventario sanitario igual.

**F.4 Solapes.** 0 pares de sanitarios de la misma planta con intersección de cajas > 0.01 m².

**F.5 Bandas de sección** (C.7): similitud = entidades con par exacto ÷ entidades de la banda menor, comparando con desplazamiento vertical de 3.00.

**F.6 Equivalencia DWG↔DXF** (B.4): 9,145 entidades comparadas, 0 diferencias.

**F.7 Unidades.** INO-1 = 0.70 × 0.50 y losas separadas 3.00 ⇒ metros; cabecera = pulgadas ⇒ inconsistencia (E4). Sin conversión aplicada.

## G. Referencias normativas

Ninguna aplicada. **NO VERIFICABLE:** `DSTF-01.pdf` y `DSTF-03-04.pdf` no se recibieron. No se asignaron UD ni UA; no se dimensionó ninguna tubería, bajante, pendiente, caudal, bomba ni almacenamiento; no se asumieron seis bajantes.

## H. Correcciones

No se ejecutó ninguna sobre archivos del proyecto. **Corrección a mi propio informe:** la fecha/hora del DXF y su orden respecto a los PDF (B.3). Propuestas pendientes de su autorización, siempre sobre una copia: (1) confirmar/corregir las unidades; (2) rotular recintos en una capa de texto nueva; (3) revisar los 3 bloques «urinario» dudosos; (4) resolver el nivel posiblemente faltante o corregir las secciones; (5) decidir el tratamiento de la «X» de planta baja.

## I. Instrucciones (PowerShell y AutoCAD; solo lectura)

**I.1 Hashes locales (cierra la identidad del DXF y del DWG).** Dónde: PowerShell, en cualquier carpeta. Escriba cada línea y Enter:

```powershell
$root = "$env:USERPROFILE\Downloads\ELECTROMECÁNICA\SEMESTRE 2 2026\thermal and fluid design\DSTF_JOSE_PENALBA_2026"
$dxf  = Join-Path $root "02_EXPORTACIONES\DXF\DSTF_JOSE_PENALBA_REV02.dxf"
$dwg  = Join-Path $root "00_ORIGINALES_NO_MODIFICAR\DSTF José Peñalba.dwg"
Get-FileHash -Algorithm SHA256 -LiteralPath $dxf | Format-List Hash, Path
Get-FileHash -Algorithm SHA256 -LiteralPath $dwg | Format-List Hash, Path
$dxfA = Join-Path $root "02_EXPORTACIONES\DXF\DSTF_JOSE_PENALBA_REV02A.dxf"
Get-Item -LiteralPath $dxfA | Select-Object Length, LastWriteTime
Get-FileHash -Algorithm SHA256 -LiteralPath $dxfA | Format-List Hash, Path
```

Resultado esperado: tres bloques con `Hash : <64 caracteres>`. El de **REV02A** debe ser `D43D2D9A527BD976E921D9AD038CC7225CDD87AA0E40684C05CC0D78FD43C478`. El del DXF REV02 debe ser `a40c12abefe3416c5db53b34c25a04f4a780a0f6cdf876945449e87af1545fb5`. Verificar: compare letra por letra (no distingue mayúsculas). Revertir: no cambia nada. Si la consola vuelve a mostrar salida vacía, use `(Get-FileHash -Algorithm SHA256 -LiteralPath $dxf).Hash`.

**I.2 Enviar el DWG vigente (11:23:57).** Comando: `Copy-Item -LiteralPath $dwg -Destination "$env:USERPROFILE\Desktop\DSTF_vigente_copia.dwg"`. Resultado: una copia en el Escritorio; el original no se toca. Suba esa copia y el resultado de I.1. Verificar: `Get-Item "$env:USERPROFILE\Desktop\DSTF_vigente_copia.dwg"` debe mostrar Length 1101624.

**I.3 Fecha de último guardado dentro de AutoCAD.** Comando `DWGPROPS`, Enter → pestaña *Statistics*. Mire *Modified* y *Last saved by*. Verificar: debe coincidir con 11:23:57 si es el archivo vigente. Revertir: botón **Cancel**.

**I.4 Contar bloques por planta** (sobre una copia). `SELECT`, Enter; `W`, Enter; esquinas `160,10` y `200,48`, Enter, Enter. Luego `QSELECT`, Enter: *Apply to:* Current selection; *Object type:* Block Reference; *Properties:* Name; *Operator:* = Equals; *Value:* `INO-1`; OK. En la paleta *Properties* (`Ctrl+1`) el desplegable debe decir `Block Reference (10)` para la 2.ª planta. Ventanas: Ground `60,10`–`100,48`; First `112,10`–`150,48`; Third `205,10`–`245,48`. Verificar con F.1. Revertir: `Esc`.

**I.5 Comprobar la «X» de los cubículos.** Haga clic sobre una de las dos diagonales de la planta baja y escriba `LIST`, Enter. Debe decir: Layer `SEGMENTED 1 100`, Handle `2F32` (o `2F33`). Si coincide, la «X» está en la misma capa que las de los pozos/vacíos. Revertir: `Esc`, cierre la ventana de texto (F2).

**I.6 Comprobar los niveles de la sección A-A.** Comando `ID`, Enter; active *Object Snap → Endpoint* y haga clic en el extremo de cada losa de la sección: la línea de comandos muestra `X= Y=`. Anote las Y y compárelas con C.7 (59.38, 62.38, 65.38, 68.38, 71.38, 74.38). Para la separación use `DIST` entre dos losas: debe dar 3.0000. Revertir: `Esc`.

## J. Datos pendientes

1. **Adjuntar `DSTF_JOSE_PENALBA_REV02A.dxf`** (debe tener el SHA-256 declarado), la salida de I.1 y la copia del DWG de las 11:23:57 (I.2).
2. **Archivos de las secciones A-A y B-B y de las elevaciones** (PDF o DXF) para investigar la discrepancia de niveles con evidencia visual: hoy están **pendientes**.
3. **¿Existe una planta sobre la 3.ª?** (¿cuarto piso de habitaciones?) o ¿las secciones vienen de un diseño anterior? (E1). Si existe, entregar su plano.
4. Decisión sobre los 2 cubículos con «X» de planta baja (E3).
5. Función real de `3098`, `30CE` y `3588` (E6).
6. ¿Hay duchas, bañeras, bidés o cuartos de aseo no dibujados como bloque? (E7).
7. Uso real de cada recinto (público/privado, personal, cocina) y rótulos oficiales.
8. ¿Qué son los círculos `3156/315E/3160`, `3381/3382` y `363A/363B`? (E8)
9. `.bak`, informe REV01 y `ARTEFACTS.csv` para comparar; `DSTF-01.pdf` y `DSTF-03-04.pdf` para criterios futuros.

## K. Próximas tareas

1. Usted ejecuta I.1–I.2 y aporta lo pendiente de la sección J (prioridad: REV02A).
2. Con REV02A adjunta y verificada: auditoría final con los nombres definitivos (`AUDIT_CLAUDE_REV02_CURRENT_DWG.md`, `INVENTARIO_ARTEFACTOS_REV02.csv`); contrastar REV02A con REV02 y con el DWG de las 11:23.
3. Con las secciones adjuntas y la planta faltante resuelta y los condicionales decididos, emitir el CSV final; solo entonces proponer la copia a `09_ARCHITECTURAL_BASIS/ARTEFACTS.csv` (no antes de su aprobación).
4. Volcar el inventario aprobado a la hoja `INVENTARIO`; UD/UA, ramales, bajantes y agua fría quedan para el paso siguiente.
5. Recomendación: añadir rótulos de recintos y una capa específica de aparatos en la copia de trabajo.

## L. Registro de versiones

| Versión | Fecha | Autor | Cambio |
|---|---|---|---|
| 1.0 | 2026-12-04 | Claude | Primer levantamiento desde el DXF; DWG no legible; CSV de 71 filas. |
| 2.0 | 2026-12-04 | Claude | **Alcance: solo REV02 (DXF 03:29), no final.** REV02A declarada, no adjunta. Reconciliación de archivos; DWG leído en copias; 6 PDF contrastados; condicionales analizados; bloque y función separados; criterio CONTABLE/CONDICIONAL/NO VERIFICABLE; CSV de 73 filas; corrección del error de hora del DXF. |

Archivos de este informe: `AUDIT_CLAUDE_REV02_DXF0329.md`, `INVENTARIO_ARTEFACTOS_REV02_DXF0329.csv`. Los nombres definitivos quedan reservados para la auditoría final basada en REV02A. Ningún archivo original fue modificado.
