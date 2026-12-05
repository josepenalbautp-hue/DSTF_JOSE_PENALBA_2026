# AUDIT_CLAUDE_INVENTORY_REV01 — Reconciliación del inventario sanitario entre Segundo y Tercero

**Proyecto:** DSTF_JOSE_PENALBA_2026 · **Orden:** `05_AUDITS/CLAUDE/ORDEN_CLAUDE_AUX1_INVENTARIO_REV01.md` · **Auditor:** Claude (Auxiliar 1) · **Fecha:** 2026-12-05
**Alcance:** comparativo. Sin dimensionamiento, sin UD/UA nuevas, sin cálculos hidráulicos. No se modificó ningún archivo del proyecto; este informe es el único archivo creado.

## 1. Conclusión

1. **Conteo LAV-2 validado en CAD-DXF:** Segundo = 10, Tercero = 10, total del Model = 22 (más 330D en Ground y 302C en First). El handle `30F3` existe una sola vez (`LAV-2`, 180.6527; 34.2267). No existe handle de `INSERT` repetido en todo el DXF.
2. **Los 20 LAV-2 y los 20 inodoros `INO-1` están en 20 baños** (10 por planta). Los 23 handles por planta del inventario están dibujados en los PDF (≥ 27 trazos vectoriales en cada `INO-1`/`LAV-2`).
3. **Hay 10 baños por planta, pero solo 9 espacios de habitación por planta.** El baño `B08` abre al vestíbulo oeste (puerta `PUERTA 0.80`), no a una habitación. En Segundo, la habitación `H-F` no tiene cama; en Tercero sí.
4. **Bloque `A$C1E3A252D`: el reporte «Second=5, Third=4» no coincide con el DXF.** El DXF (REV02 y REV02A, idénticos en contenido) da **Segundo = 4 y Tercero = 6**. La lista de Autodesk repite el handle `3EE9` en ambas plantas y omite `3679` y `367A`. En el DWG `MCP_TEST.dwg` no pude comprobarlo (NO VERIFICABLE aquí).
5. **Duchas (A-ACS-002):** 9 de los 10 baños de cada planta tienen una zona embaldosada con un círculo pequeño (posible sumidero, capa `FURNITURE`). **`B08` no tiene.** Ninguna de las 10 coordenadas de ducha propuestas por Autodesk cae dentro de un baño. No se asignan coordenadas de ducha.
6. **Correcciones propuestas a informes previos** (no aplicadas): `PUERTA 0.70 ×10` no equivale a «10 puertas de baño» (son 9 más una puerta de un cuarto con «X»); el registro `A-ACS-013` quedó desactualizado.

## 2. Evidencia y método

### 2.1 Archivos y hashes

| Archivo | SHA-256 | Observación |
|---|---|---|
| `SECOND_FLOOR_PLAN_REV02.pdf` (283,257 B) | `e42b7528…ad26c` | Idéntico al del repositorio y al de auditorías previas |
| `THIRD_FLOOR_PLAN_REV02.pdf` (287,231 B) | `a5bf82a6…68099` | Idéntico al del repositorio y al de auditorías previas |
| `02_EXPORTACIONES/DXF/DSTF_JOSE_PENALBA_REV02.dxf` (5,689,715 B) | `7e36d788…1d24` | Leído completo con `ezdxf` 1.4.5: 9,124 entidades en Model, 34 bloques, 23 capas |
| `02_EXPORTACIONES/DXF/DSTF_JOSE_PENALBA_REV02A.dxf` (5,689,757 B) | `caa1bfac…4784` | Mismas 9,124 entidades; **0 diferencias** por handle, tipo, capa y geometría clave frente a REV02 |
| `01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg` (1,098,004 B) | `d126c086…c011` | Mismo hash que `00_ORIGINALES_NO_MODIFICAR/DSTF José Peñalba.dwg`. **No legible aquí** (sin conversor DWG): NO VERIFICABLE directamente |

- Los dos DXF del repositorio **no tienen** el hash del DXF auditado antes (`a40c12ab…`, 6,333,881 B) ni el hash declarado para REV02A (`D43D2D9A…`). Aun así, los **46 handles** de Segundo y Tercero del CSV `INVENTARIO_ARTEFACTOS_REV02_DXF0329.csv` existen en el DXF del repositorio con la misma posición (0 discrepancias > 0.006 m).
- Autodesk reporta para `MCP_TEST.dwg` 9,124 entidades, 34 bloques y 23 capas: coincide con los DXF. Sus 20 LAV-2 coinciden con el DXF en handle y XY (diferencia máxima 0.0046 m por redondeo). La equivalencia del DWG completo **no** queda demostrada.

### 2.2 PDF página por página

| PDF | Páginas | Contenido verificado |
|---|---|---|
| `SECOND_FLOOR_PLAN_REV02.pdf`, p. 1 | 1 (A1, rotación 270) | 2,550 trazados vectoriales, 0 imágenes. Capa de texto: solo «Second Floor Plan» y las marcas A, A, B, B. **Sin rótulos de recintos ni de aparatos** |
| `THIRD_FLOOR_PLAN_REV02.pdf`, p. 1 | 1 (A1, rotación 270) | 2,624 trazados vectoriales, 0 imágenes. Misma capa de texto («Third Floor Plan», A, A, B, B) |

Lectura visual en recortes de alta resolución por banda (norte, centro, sur) de ambas plantas, más una superposición de diferencias Segundo/Tercero.

### 2.3 Transformación CAD → PDF

- Escala 62.19 pt/m, de las marcas A–A (23.31 m ↔ 1,449.6 pt; posiciones de las marcas tomadas de `AUDIT_CLAUDE_REV02_CURRENT_DWG.md` §C.1, no re-medidas en el DXF).
- Desplazamiento ajustado por densidad de trazo y comprobado contra las diez circunferencias de radio 0.037 de cada planta (capa `FURNITURE`): el sesgo es constante (+0.147; +0.094 m) con dispersión ≤ 0.01 m. Con ese sesgo corregido se superpusieron los handles sobre los PDF.
- **El PDF no trae cotas.** La escala sale de las marcas de corte, no de cotas del plano. Por eso no se asignan coordenadas CAD de duchas.

### 2.4 Clases de evidencia usadas en las tablas

`CAD-DXF` = verificado en los DXF del repositorio (no en el DWG) · `PDF` = visible en el PDF · `SUPUESTO` = autorizado A-ACS-002, sin geometría · `PENDIENTE` / `NO VERIFICABLE`.
Los códigos de habitación `H-A` a `H-I` son **del auditor** (los PDF no tienen rótulos): A noroeste, B norte-centro, C noreste, D centro-izquierda superior, E centro-derecha superior, F centro-izquierda inferior, G centro-derecha inferior, H suroeste, I sureste.

## 3. Segundo piso (`SECOND_FLOOR_PLAN_REV02.pdf`, p. 1)

| Baño | `INO-1` | `LAV-2` | Puerta (CAD-DXF) | Pared y destino (PDF) | Habitación | Cama en PDF | Círculo `FURNITURE` r 0.037 (CAD-DXF) |
|---|---|---|---|---|---|---|---|
| B01 | `30EA` | `30EB` | `30ED` PUERTA 0.70 | Oeste → NW | H-A | Sí | `30E4` (175.903; 32.777) |
| B02 | `30F6` | `30F0` | `30F2` PUERTA 0.70 | Oeste → norte-centro | H-B | Sí | `3100` (180.653; 34.827) |
| B03 | `30EF` | `30F3` | `30F4` PUERTA 0.70 | Este → NE | H-C | Sí | `310B` (179.703; 32.952) |
| B04 | `30AB` | `30AC` | `30AE` PUERTA 0.70 | Oeste | H-D | Sí | `30B5` (180.503; 28.327) |
| B05 | `30B0` | `30B1` | `30B3` PUERTA 0.70 | Este | H-E | Sí | `30B8` (181.853; 28.327) |
| B06 | `30BA` | `30BB` | `30BD` PUERTA 0.70 | Oeste | H-F | **No** | `30C4` (180.503; 26.627) |
| B07 | `30BF` | `30C0` | `30C2` PUERTA 0.70 | Este | H-G | Sí | `30C7` (181.853; 26.627) |
| B08 | `30CC` (+ `urinario` `30CE`) | `30CD` | `30D1` **PUERTA 0.80** | Oeste → **vestíbulo de escaleras** | **Ninguna** (comparte muro con H-H, sin puerta) | n/a | **Ninguno** |
| B09 | `30DC` | `30DD` | `30D5` PUERTA 0.70 | Oeste → SW | H-H | Sí | `30D7` (181.478; 19.225) |
| B10 | `30DF` | `30E0` | `30DE` PUERTA 0.70 | Este → SE | H-I | Sí | `30D9` (182.703; 19.254) |

- Camas en el DXF (Segundo): `CAMA` ×5, `CAMA1.5` ×2, `CAMA1B` ×1 = **8**; en el PDF se ven 8 camas. La asignación cama ↔ habitación no se usó para asignar baños.
- Cada `INO-1` y cada `LAV-2` tiene ≥ 28 trazos en el PDF a ≤ 0.45 m del handle; el `urinario` `30CE`, 159.

## 4. Tercer piso (`THIRD_FLOOR_PLAN_REV02.pdf`, p. 1)

Los 21 bloques sanitarios están en posiciones relativas idénticas a las de Segundo (Δx = 42.5875 m).

| Baño | `INO-1` | `LAV-2` | Puerta (CAD-DXF) | Habitación | Cama en PDF | Círculo `FURNITURE` |
|---|---|---|---|---|---|---|
| B01 | `35A4` | `35A5` | `35A7` PUERTA 0.70 | H-A | Sí | `359E` |
| B02 | `35B0` | `35AA` | `35AC` PUERTA 0.70 | H-B | Sí | `35BA` |
| B03 | `35A9` | `35AD` | `35AE` PUERTA 0.70 | H-C | Sí | `35C5` |
| B04 | `3565` | `3566` | `3568` PUERTA 0.70 | H-D | Sí | `356F` |
| B05 | `356A` | `356B` | `356D` PUERTA 0.70 | H-E | Sí | `3572` |
| B06 | `3574` | `3575` | `3577` PUERTA 0.70 | H-F | **Sí** (cama `3677`, sin par en Segundo) | `357E` |
| B07 | `3579` | `357A` | `357C` PUERTA 0.70 | H-G | Sí | `3581` |
| B08 | `3586` (+ `urinario` `3588`) | `3587` | `358B` **PUERTA 0.80** | Ninguna (vestíbulo oeste) | n/a | **Ninguno** |
| B09 | `3596` | `3597` | `358F` PUERTA 0.70 | H-H | Sí | `3591` |
| B10 | `3599` | `359A` | `3598` PUERTA 0.70 | H-I | Sí | `3593` |

Camas en el DXF (Tercero): `CAMA` ×6, `CAMA1.5` ×2, `CAMA1B` ×1 = **9**.

## 5. Validación de conteos

| Dato | Autodesk / informes | CAD-DXF | Resultado |
|---|---|---|---|
| LAV-2 Segundo | 10 | 10 | Coincide |
| LAV-2 Tercero | 10 | 10 | Coincide |
| LAV-2 en todo el Model | 22 | 22 (`302C` First, `330D` Ground) | Coincide |
| Handle `30F3` | una entidad | una entidad; `LAV-2`; no hay handles de `INSERT` repetidos | Confirmado |
| Listas de handles LAV-2 (20) | tabla de Autodesk | mismos handles; XY dentro de 0.0046 m | Coincide |
| `INO-1` Segundo | «5 instancias» (REV02 de Autodesk) | **10** | No coincide |
| Camas Segundo / Tercero | 7 / 7 u 8 | **8 / 9** | No coincide |

## 6. Bloque `A$C1E3A252D` (sin inferir función por el nombre)

| Planta | Handles (CAD-DXF) | Posición | Rotación |
|---|---|---|---|
| Segundo (4) | `317B`, `317C`, `317D`, `3EEA` | x = 171.2211; y = 30.4771, 29.7732, 29.0692, 28.3653 | 270° |
| Tercero (6) | `3CD0`, `3CD1`, `3CD2`, `3EE9` | x = 213.8086; mismas y | 270° |
| Tercero (extra) | `367A` (218.1148; 26.0244), `3679` (218.8187; 26.0244) | sin par en Segundo | 180° |

- **Origen del «5 / 4»:** `AUDIT_CAD_ACS_REV02.md` §3.2 y `COMPARACION_DWG_REV02_REV01.md` (carpeta Autodesk del repositorio). Su lista de Segundo es `317B–317D, 3EEA, 3EE9`; la de Tercero, `3CD0–3CD2, 3EE9`. **`3EE9` aparece en ambas.** En el DXF pertenece a Tercero (213.8086 = 171.2211 + 42.5875). Con `3EE9` fuera de Segundo y con `3679` y `367A` incluidos, el resultado es 4 y 6. Es el mismo patrón de error de transcripción que `30F3`.
- **PDF:** en ambos planos hay una columna de 4 símbolos de asiento en el vestíbulo oeste; en Tercero hay además 2 símbolos de asiento junto al borde inferior del vacío central. Coincide con 4 y 6.
- **Función:** no se infiere del nombre. La forma en el PDF es de asiento (sillón o banca); no es aparato sanitario, no tiene punto de agua y no afecta al inventario sanitario ni a los 20 baños.
- **En el DWG `MCP_TEST.dwg`:** NO VERIFICABLE aquí. Si el DWG diera 5 y 4, diferiría del DXF; hay que repetir la consulta en AutoCAD por handle.

## 7. Diferencias reales entre Segundo y Tercero

| # | Diferencia | Evidencia | Efecto en el inventario sanitario |
|---|---|---|---|
| 1 | Cama `3677` (220.3651; 27.4019) solo en Tercero, en `H-F` | CAD-DXF + PDF | Ninguno directo; `B06` sirve a una habitación sin cama en Segundo |
| 2 | 2 bloques `A$C1E3A252D` solo en Tercero (`3679`, `367A`) | CAD-DXF + PDF | Ninguno |
| 3 | `silla` `3CB5` (176.7527; 25.6144) solo en Segundo | CAD-DXF + PDF | Ninguno; función solo por nombre: NO VERIFICABLE |
| 4 | La «X» del vacío central se dibuja gruesa en Segundo y fina en Tercero | PDF (coincide con E5 de auditorías previas) | Ninguno |
| 5 | Arcos concéntricos junto al vacío central con tinta solo en Segundo | PDF; entidad no identificada | NO VERIFICABLE |
| 6 | Sanitarios: 21 = 21 en posiciones relativas idénticas | CAD-DXF + PDF | Sin diferencia |

## 8. Duchas (A-ACS-002: 20 supuestas)

Estado de cada una de las 20: **SUPUESTO** (sin bloque de ducha en el DXF). Lo que muestra el PDF:

| Baño | Espacio sanitario apropiado en PDF |
|---|---|
| B01 a B07, B09 y B10 (en ambas plantas, 18 baños) | **Sí, indicio:** zona embaldosada dentro del mismo recinto del baño con un círculo pequeño (r = 0.037, capa `FURNITURE`). Función de sumidero: NO VERIFICABLE (solo geometría) |
| B08 (2 baños) | **No hay indicio:** lavamanos, un aparato de pared con grifería (el bloque `urinario`) e inodoro, sin círculo ni zona húmeda distinguible. La ducha `SH-2-B08` / `SH-3-B08` queda sin soporte visible |
| Recinto aparte al sur (`3381`/`3382`, `363A`/`363B`) | Recinto embaldosado independiente, con puerta `PUERTA 0.80` (`3384` / `363D`) desde el corredor norte y un símbolo circular (r = 0.25 y 0.23) con círculo interior `3383` / `363C`. No pertenece a `B09` ni `B10`. Función: NO VERIFICABLE |

- **Dimensiones de las zonas húmedas:** NO VERIFICABLES (el PDF no tiene cotas; la escala se derivó de las marcas de corte). No se evalúa suficiencia y no se asigna ninguna coordenada de ducha.
- Las dos circunferencias de capa `WALL` (`401F` y `4025` en Segundo; `4075` y `407B` en Tercero) son columnas redondas del borde sureste, no aparatos.

### 8.1 Coordenadas de ducha propuestas por Autodesk (anexo de `AUDIT_CAD_ACS_REV01.md`), superpuestas en el PDF de Segundo

| Referencia | Punto propuesto | Qué hay en ese punto (PDF) |
|---|---|---|
| H-2-01 y H-2-08 (mismo punto) | (177.5; 23.5) | Vestíbulo/corredor al norte de `B08` y de `H-H`; fuera de todo baño |
| H-2-02 y H-2-03 (mismo punto) | (184.5; 23.5) | Corredor; fuera de todo baño |
| H-2-04 | (172.5; 32.5) | Umbral de la puerta `30EC` de `H-A`; fuera de `B01` |
| H-2-05 | (177.5; 32.5) | Muro corredor de `H-B`, cerca de la puerta `30F5`; fuera de `B02` |
| H-2-06 | (181.0; 32.5) | Borde sur de `B03`, a 0.18 m del inodoro `30EF`; el círculo de `B03` es `310B` (179.703; 32.952) |
| H-2-07 | (183.0; 23.5) | Corredor, al norte del recinto aparte; fuera de todo baño |
| H-2-09 y H-2-10 (mismo punto) | (181.0; 27.5) | Dentro del ducto con «X» entre `B04/B05` y `B06/B07` |

**Ninguno cae en un baño ni en una zona húmeda.** Además, las filas H-2-09 y H-2-10 citan como «handle cama» `30AB`/`30B0` y `30BA`/`30BF`, que en el DXF son los inodoros `INO-1` de `B04`/`B05` y `B06`/`B07`, no camas. Para Tercero no hay tabla equivalente: no se extrapola.

## 9. Candidatos (no demanda confirmada)

| Candidato | Fuente | Estado |
|---|---|---|
| Lavamanos de `B08` (`30CD` / `3587`) | CAD-DXF + PDF | **Candidato a uso no privado:** `B08` abre al vestíbulo, no a una habitación. En `INVENTARIO_PUNTOS_AC.csv` figura como «privado inferido» (`LV-2-B08`, `LV-3-B08`) |
| `G-OVALIN` ×5 (Planta baja), `F-OVALIN` ×4 (Primer) | CSV de puntos AC; el DXF cuenta 5 y 4 `LAVA-OVALIN` | CANDIDATO. No están en los PDF de Segundo y Tercero; los PDF de Ground y First no se revisaron en esta tarea (NO VERIFICABLE aquí) |
| `F-SINK-2P` (`LAV 2P`) y `F-LAVADERO` (`LAVADERO`) en cocina de First | CSV de puntos AC; el DXF cuenta 1 y 1 | CANDIDATO. No implica servicio de lavandería hotelera |
| `LAV-2` `330D` (Ground, baño accesible) y `LAV-2` `302C` (First, WC-A) | DXF | **No están en `INVENTARIO_PUNTOS_AC.csv`**; clasificación público/privado pendiente |

## 10. Discrepancias

| ID | Hallazgo | Estado |
|---|---|---|
| D-01 | `A$C1E3A252D`: 5/4 (Autodesk) frente a 4/6 (DXF) | Resuelta en DXF; DWG pendiente de consulta por handle |
| D-02 | `3EE9` repetido en dos listas de Autodesk (igual que `30F3` en REV00) | Error de transcripción; `3EE9` es de Tercero |
| D-03 | Autodesk REV02: `INO-1` Segundo «5» (real 10); camas Segundo 7 (real 8); desglose de Tercero incoherente (real 9) | Resuelta con el DXF; se propone cerrar I-14 de Autodesk (el cierre lo decide el proyectista) |
| D-04 | Anexo de duchas de Autodesk: puntos duplicados, ninguno en baño, filas 09/10 citan inodoros como camas | No usar como coordenadas |
| D-05 | 10 baños por planta frente a 9 espacios de habitación: `B08` abre al vestíbulo; `H-F` sin cama en Segundo | Abierta: confirmar uso de `B08` y de `H-F` |
| D-06 | `PUERTA 0.70` ×10 no son 10 puertas de baño: 9 lo son; la décima (`336F` / `3628`) abre un cuarto pequeño con «X» al oeste de `B08`. La puerta de `B08` es `PUERTA 0.80` (`30D1` / `358B`) | Corrige la corroboración F.2 de `AUDIT_CLAUDE_REV02_CURRENT_DWG.md` y de `AUDIT_CLAUDE_REV02_DXF0329.md` |
| D-07 | `B08` no tiene círculo ni zona húmeda; las auditorías previas decían «cada baño tiene un área embaldosada con un círculo» | Corregida: 9 de 10 por planta |
| D-08 | Los hashes de los DXF del repositorio difieren de los auditados antes y del declarado para REV02A; el contenido de REV02 y REV02A es idéntico y coincide con el CSV DXF0329 en Segundo y Tercero | Registrar los hashes reales; el DWG vigente sigue sin leerse aquí |
| D-09 | `ASSUMPTIONS_REGISTER.md` `A-ACS-013` sigue «DISCREPANCIA ABIERTA» (11 frente a 10), pero REV01 y REV02 de Autodesk la cierran y el DXF da 10 con `30F3` único | Registro desactualizado (propuesta: cerrar con esta evidencia) |
| D-10 | `INVENTARIO_PUNTOS_AC.csv`: faltan `330D` y `302C` entre los candidatos; `LV-x-B08` como «privado inferido» sin soporte; `SH-x-B08` sin zona húmeda | Propuesto; el CSV no se tocó |
| D-11 | `urinario` `30CE` / `3588`: en el PDF es un aparato de pared con grifería (bloque `urinario`); su función en un baño de habitación no se determina | CONDICIONAL, sin cambio |
| D-12 | Recinto aparte al sur con símbolo circular | NO VERIFICABLE |

## 11. Resumen por clase de evidencia (por planta; las dos plantas son iguales)

| Elemento | CAD-DXF | PDF | SUPUESTO | PENDIENTE |
|---|---|---|---|---|
| `INO-1` | 10 | 10 | — | — |
| `LAV-2` | 10 | 10 | — | asignación público/privado de `B08` |
| `urinario` | 1 | 1 | — | función (condicional) |
| Baños (recintos) | 10 | 10 | — | uso de `B08` |
| Duchas | 0 | 9 con zona húmeda, 1 sin | 10 | ubicación y tipo |
| Zona húmeda (círculo) | 10 (9 en baños + 1 en recinto aparte) | 10 | — | función de sumidero |
| Habitaciones (espacios) | — | 9 (Tercero 9 con cama; Segundo 8 con cama) | — | ocupación (A-ACS-004) |

## 12. Conclusión

El inventario sanitario de Segundo y Tercero es **consistente entre plantas y entre CAD-DXF y PDF**: 10 `INO-1`, 10 `LAV-2` y 1 `urinario` por planta, en posiciones relativas idénticas. El conteo de 10 y 10 LAV-2 y el handle `30F3` único quedan validados. La diferencia del bloque anónimo es real pero distinta de la reportada: **4 en Segundo y 6 en Tercero**, y no afecta a lo sanitario.

**No está resuelto:**

- Qué es `B08` (abre al vestíbulo, sin zona húmeda) y qué es el recinto aparte con símbolo circular.
- La existencia física de las 20 duchas: 18 baños tienen indicio de zona húmeda; los 2 `B08` no.
- La lectura en el DWG `MCP_TEST.dwg` (solo se verificaron los DXF).
- Ocupación y uso público/privado: sin rótulos en los PDF.

**Antes de trazar ACS** conviene que el proyectista decida: (1) el uso de `B08` y si su lavamanos recibe ACS; (2) si `A-ACS-002` se mantiene en 20 duchas o pasa a 18 con soporte visible; (3) cerrar `A-ACS-013`; (4) pedir a Autodesk una consulta por handle de `A$C1E3A252D`. Ninguna de estas decisiones se aplicó.

## 13. Archivos

- **Creado:** `05_AUDITS/CLAUDE/AUDIT_CLAUDE_INVENTORY_REV01.md`.
- **Consultados sin modificar:** `INVENTARIO_PUNTOS_AC.csv`, `ASSUMPTIONS_REGISTER.md`, `AUDIT_CAD_ACS_REV01.md`, auditorías y CSV de Claude, `AUDIT_CAD_ACS_REV02.md` y `COMPARACION_DWG_REV02_REV01.md` de Autodesk (no estaban en la lista de lectura de la orden, pero sí en el repositorio y definen el origen del «5 / 4»), DXF REV02 y REV02A, PDF de Segundo y Tercero.
- Herramientas: `ezdxf` 1.4.5, PyMuPDF, poppler. No se usó AutoCAD.
