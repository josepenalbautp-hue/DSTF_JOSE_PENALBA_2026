# QA_INVENTORY_ACS_REV02_TO_REV03 — QA del inventario ACS post-corrección

**Proyecto:** DSTF_JOSE_PENALBA_2026 · **Orden:** `05_AUDITS/WORK_ORDERS/01_EJECUCION_CAD_ACS_REV03_STAGE1.md` §9 (Claude Auxiliar 1) · **Issue:** #1 · **Fecha:** 2026-12-05

## 0. Estado del workspace

- **Commit leído:** `f0e109bc67ef481c6fd0ae06471a18b8be1eda74` (`main`, `origin`). La base inicial de la fase `f5a3a0d` es ancestro; hay dos commits posteriores (`ed8cd22`, `f0e109b`) que solo tocan coordinación y prompts.
- **Raíz local:** `/tmp/repo_qa`, clon fresco hecho para esta tarea.
- **`git status --short` antes de editar:** vacío (árbol limpio). No hubo reset, clean, checkout forzado, commit ni push.
- **NO PUDE ESCRIBIR EN EL REPOSITORIO.** Este archivo se generó en un clon de trabajo aislado, sin credenciales de escritura hacia `origin` ni acceso a su workspace local. Se entrega como archivo para que lo copie a `05_AUDITS/CLAUDE/`.
- **Archivos fuente:** ninguno modificado.

## 1. Alcance y método

Solo las siete comprobaciones de la orden. No se repitió la auditoría de planos.

| Archivo leído (línea = línea del archivo en `f0e109b`) | Último commit de las líneas citadas |
|---|---|
| `03_ENGINEERING_CALCULATIONS/05_HOT_WATER/INVENTARIO_PUNTOS_AC.csv` (47 líneas) | `68aa22c` |
| `07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md` (28 líneas) | `666d841`; l.20 `0899fb3` |
| `07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md` (19 líneas) | l.14 `b681dc1`; l.17 `abe884d`; l.19 `cae0d89` |
| `05_AUDITS/CLAUDE/AUDIT_CLAUDE_INVENTORY_REV01.md` | `6bfaee7`; hash `e5c3c441…2d31a`, idéntico al entregado |

- **Herramientas:** lectura del CSV con el módulo `csv` de Python; comprobación de tablas Markdown con `markdown-it-py`; handles `30CD` y `3587` contra el DXF REV02 del repositorio con `ezdxf` (9,124 entidades; hash `7e36d788…`). No se leyó el DWG.
- **Fuera de la lista, solo para cruces:** `README.md` y `BASE_DISENO_AGUA_CALIENTE.md` de `05_HOT_WATER`, `ACS_TERMINAL_COORDS_REV00.csv`, `AUDIT_CAD_ACS_REV01.md` (Autodesk) y la matriz DSTF-03-04.

## 2. Resultado de las siete comprobaciones

| # | Comprobación | Resultado |
|---|---|---|
| 1 | 46 registros y unicidad de IDs | **PASA** |
| 2 | 20 duchas A-ACS-002; B08 sin zona húmeda y sin coordenadas | **PASA** |
| 3 | 18 LAV-2 en recintos de habitación, uso privado inferido | **PASA con observaciones** (D-QA-05, D-QA-06) |
| 4 | 2 LAV-2 de B08 (`30CD`, `3587`) como candidatos excluidos | **PASA** (observación D-QA-07) |
| 5 | Subtotal 18 × 0.75 = 13.5 UA_AC | **PASA** |
| 6 | Seis candidatos adicionales excluidos | **PASA** (observación D-QA-08) |
| 7 | Coherencia CSV / registro de supuestos / decisiones | **NO PASA**: 4 discrepancias (D-QA-01 a D-QA-04) |

## 3. Detalle por comprobación

### 3.1 Registros e IDs (CSV l.1–47)

- 1 cabecera + **46 filas de datos**; las 47 líneas tienen 12 campos. Sin BOM ni CRLF.
- **46 IDs únicos**, sin duplicados y sin espacios sobrantes.
- Estados: 20 `SUPUESTO_AUTORIZADO_NO_CAD`, 18 `PRELIMINAR_USO_PRIVADO_INFERIDO`, 2 `CANDIDATO_USO_NO_PRIVADO_NO_CONFIRMADO`, 6 `CANDIDATO_NO_INCLUIDO`. Suma = 46.
- Suma de `Cantidad` = 53 puntos físicos (20 + 20 + 13): los seis candidatos son 6 registros pero 13 puntos (`G-OVALIN` ×5 y `F-OVALIN` ×4).

### 3.2 Duchas A-ACS-002 (CSV l.2–21)

- 20 filas `SH-2-B01…B10` (l.2–11) y `SH-3-B01…B10` (l.12–21), todas con `Cantidad` 1 y estado `SUPUESTO_AUTORIZADO_NO_CAD`.
- `UA_AC_unidad` y `UA_AC_total` vacíos en las 20, coherente con A-ACS-009 (registro l.16) y DD-ACS-006 (decisiones l.10).
- **`SH-2-B08` (l.9) y `SH-3-B08` (l.19)** contienen «B08 sin zona húmeda visible en PDF; no asignar coordenada física de ducha».
- El CSV no tiene columnas de coordenadas, y `ACS_TERMINAL_COORDS_REV00.csv` solo tiene cabecera (0 filas): no hay coordenadas de ducha en ningún sitio.
- Las otras 18 duchas no mencionan zona húmeda. No es discrepancia.
- Coherencia: `A-ACS-002` (registro l.8) y `DD-ACS-003` (decisiones l.7) mantienen las 20 como supuesto; el registro cita B08 en ambas plantas.

### 3.3 18 LAV-2 en recintos de habitación (CSV l.22–41 sin l.29 y l.39)

- 9 por planta, recintos B01–B07, B09 y B10. Ninguno con recinto B08.
- Estado `PRELIMINAR_USO_PRIVADO_INFERIDO` en las 18; `UA_AC_unidad` 0.75.
- La nota repite «DSTF-03-04 p.37; confirmar uso privado y conexión a retorno». Coherente con `A-ACS-003` (registro l.10) y `DD-ACS-012` (decisiones l.19).
- Observaciones sobre la trazabilidad y sobre B06 de Segundo: D-QA-05 y D-QA-06.

### 3.4 LAV-2 de B08 (CSV l.29 y l.39)

- `LV-2-B08` (l.29) con «Handle 30CD» y `LV-3-B08` (l.39) con «Handle 3587».
- Estado `CANDIDATO_USO_NO_PRIVADO_NO_CONFIRMADO`; `UA_AC_unidad` y `UA_AC_total` vacíos; `AC` y `Recirculacion` = `PENDIENTE`. La nota ordena excluirlos del subtotal privado.
- **Contra el DXF REV02:** `30CD` es `LAV-2` en (177.6527; 21.8269) y `3587` es `LAV-2` en (220.2401; 21.8269). Sus inodoros son `30CC` y `3586`; los `urinario`, `30CE` y `3588`.
- Coherente con `A-ACS-003` (l.10, «2 LAV-2 B08 excluidos») y `DD-ACS-012` (l.19, handles correctos).

### 3.5 Subtotal condicional

- 18 filas con `UA_AC_total` = 0.75 → **suma 13.5** = 18 × 0.75. Ninguna otra fila tiene `UA_AC_total`.
- La unidad 0.75 coincide con «Lavamanos, Priv. AC = 0.75» de la matriz DSTF-03-04 (p.6; la matriz indica que p.37 coincide en esta fila).
- El CSV no tiene fila de subtotal: el 13.5 es derivado.
- Aparece 13.5 en `A-ACS-003` (l.10), `DD-ACS-012` (l.19), `README.md` l.23, `BASE_DISENO_AGUA_CALIENTE.md` l.22, `00_COORDINACION` l.116, la orden maestra l.21 y `02_PROMPTS` l.44. No queda ningún «15 UA_AC» en documentos vigentes.

### 3.6 Seis candidatos adicionales (CSV l.42–47)

- `F-SINK-2P` (l.42), `F-LAVADERO` (l.43), `G-OVALIN` ×5 (l.44), `F-OVALIN` ×4 (l.45), `G-LAV2-330D` (l.46) y `F-LAV2-302C` (l.47).
- Los seis están en `CANDIDATO_NO_INCLUIDO`, con `UA_AC_*` vacíos y `AC` y `Recirculacion` = `PENDIENTE`. Sin contribución al subtotal.
- Coincide con `A-ACS-014` (registro l.21) y `DD-ACS-011` (decisiones l.17) para `330D` y `302C`, y con el DXF (Ground: 5 `LAVA-OVALIN` y 1 `LAV-2`; First: 4 `LAVA-OVALIN`, 1 `LAV-2`, 1 `LAV 2P` y 1 `LAVADERO`).
- El README l.23 resume 46 registros (20 / 18 / 2 / 6), igual que el CSV.

## 4. Discrepancias concretas

Las correcciones son **propuestas**; no se aplicó ninguna.

| ID | Dónde | Hallazgo | Gravedad | Corrección propuesta |
|---|---|---|---|---|
| D-QA-01 | `DESIGN_DECISIONS.md` l.15, 16 y 18 (en blanco) | Las líneas en blanco cortan la tabla. Con `markdown-it-py` hay 12 IDs `DD-ACS-*` en el texto y solo 10 dentro de la tabla: **`DD-ACS-011` (l.17) y `DD-ACS-012` (l.19) quedan fuera**. `DD-ACS-012`, que sustenta B08 y el 13.5, no se ve como fila | Alta | Quitar las líneas en blanco 15, 16 y 18 |
| D-QA-02 | `DESIGN_DECISIONS.md` l.17 (DD-ACS-011) | Dice «22 LAV-2 … 20 en baños de habitaciones y 2 adicionales». Contradice `DD-ACS-012` (l.19) y `A-ACS-003` (l.10): son 18 en recintos de habitación, 2 en B08 y 2 adicionales (`330D`, `302C`) | Media | Reformular a «20 en baños de Segundo y Tercero (18 de habitación y 2 en B08, ver DD-ACS-012)» |
| D-QA-03 | `ASSUMPTIONS_REGISTER.md` l.20 (A-ACS-013) y `DESIGN_DECISIONS.md` l.14 (DD-ACS-010) | Ambas dicen que la asignación recinto–habitación «sigue pendiente», pero `A-ACS-003` (l.10), `DD-ACS-012` (l.19) y el CSV (l.22–41) ya la usan, sobre `AUDIT_CLAUDE_INVENTORY_REV01` §3–4 (DXF y PDF). Pendiente real: equivalencia con el DWG vigente y confirmación funcional | Media | Reescribir como «asignación hecha en Aux1 REV01 sobre DXF/PDF; equivalencia DWG y uso funcional pendientes» |
| D-QA-04 | `ASSUMPTIONS_REGISTER.md` l.20 | Cita «AUDIT_CAD_ACS_REV01 §§1.4–1.5», pero `AUDIT_CAD_ACS_REV01.md` no tiene subsecciones numeradas: §1 es una lista de viñetas. El dato sale de las viñetas de las líneas 15–16, de §3 y de I-11 e I-12 en §8 | Baja | Citar «§1 (viñetas LAV-2 y 30F3), §3 e I-11/I-12 (§8)» |
| D-QA-05 | CSV l.27 (`LV-2-B06`); registro l.10; decisiones l.19 | El recinto de `B06` en Segundo es una habitación **sin cama** en el PDF (REV01 §3 y D-05); en Tercero sí tiene cama. Entra en las 18 «ligadas a recintos de habitación» con la misma nota genérica, y D-05 no llegó al registro ni a las decisiones | Media | Añadir una nota en l.27 («habitación sin cama en PDF Segundo; uso privado inferido por puerta y recinto») y mencionarlo en `A-ACS-003` |
| D-QA-06 | CSV l.22–41 y l.2–21; registro l.10 | Las 18 `LV-*` no llevan handle ni código de habitación; los códigos B01–B10 son **códigos del auditor** (sin rótulo en CAD/PDF) y ningún archivo lo dice. La evidencia de `A-ACS-003` cita solo DSTF-03-04 p.37. La orden CAD-01C pide verificar los 20 LAV-2 por handle; el mapeo está solo en REV01 §3–4 | Media | Referenciar `AUDIT_CLAUDE_INVENTORY_REV01` §3–4 en `A-ACS-003` o añadir una columna de handle (decisión del integrador) |
| D-QA-07 | CSV `Estado` (l.29, 39 frente a l.42–47) y columna `Recirculacion` (l.22–41) | Hay tres usos de «candidato»: `CANDIDATO_USO_NO_PRIVADO_NO_CONFIRMADO` (2), `CANDIDATO_NO_INCLUIDO` (6) y `Recirculacion = CANDIDATO` en las 18 privadas. La plantilla `ACS_TERMINAL_COORDS_REV00.csv` usa una sola clase `CANDIDATO`. Un filtro por «CANDIDATO» mezclaría las 18 privadas con las 8 candidatas | Baja | Tabla de correspondencia Estado → Clase en el README |
| D-QA-08 | CSV l.44–45 frente a l.46 | `G-OVALIN` dice «Baños públicos» y `F-SINK-2P`, «Cocina», como hecho; l.46 dice «público probable sin rótulo». No hay rótulos y los PDF de Ground y First no se revisaron en REV01 | Baja | Marcar «(inferido)» en el recinto de l.42–45 |

**Observación sin número:** las 18 `LV-*` privadas llevan `AC = SI` (l.22–41 sin B08), un valor firme, mientras su estado dice «uso privado inferido». Las filas de B08 tienen `AC = PENDIENTE`. Conviene aclarar en el README que `SI` es intención de diseño.

## 5. Cierres de REV01 confirmados

| Recomendación de REV01 | Estado en `f0e109b` |
|---|---|
| D-09: actualizar `A-ACS-013` | Aplicada en registro l.20 (con las observaciones D-QA-03 y D-QA-04) |
| D-10: añadir `330D` y `302C` | Aplicada en CSV l.46–47, registro l.21 y decisiones l.17 |
| D-10: `LV-x-B08` como no privado | Aplicada en CSV l.29 y l.39, y en decisiones l.19 |
| D-10: `SH-x-B08` sin soporte visible | Aplicada en CSV l.9 y l.19 |
| Mantener 20 duchas o pasar a 18 | Decidido: se mantienen 20 como supuesto (decisiones l.19) |

REV01 no se editó: sus D-09 y D-10 son históricos y ya están resueltos.

**Hallazgos de REV01 que no están en CSV, registro ni decisiones** (informativo, no es discrepancia interna): la habitación sin cama (D-QA-05), el `urinario` de B08 (`30CE`, `3588`) y el recinto aparte con símbolo circular al sur.

## 6. Límites

- Se verificó contra los DXF del repositorio. El DWG vigente no se leyó, y la equivalencia DWG–PDF sigue abierta, igual que en la orden maestra §2.
- Los PDF no se volvieron a leer. Las afirmaciones sobre B08, las habitaciones y las zonas húmedas se toman de `AUDIT_CLAUDE_INVENTORY_REV01.md`, que se verificó en esta sesión.
- La gravedad de cada discrepancia es una valoración mía, no un criterio del proyecto.
