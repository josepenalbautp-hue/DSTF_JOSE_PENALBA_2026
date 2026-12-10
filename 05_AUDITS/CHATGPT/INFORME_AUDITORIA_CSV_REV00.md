# DSTF — FASE 1 / PASO 4
## Auditoría computacional del paquete de exportaciones REV00

**Fecha de auditoría:** 10-dic-2026  
**Paquete recibido:** `FASE_1_PASO_3_REV00.zip`  
**Avance global conservado:** **36 %**  
**Resultado:** auditoría parcial; extracción completa y geometría aún no verificables.

## 1. Alcance y método

Se inspeccionó el contenido del ZIP, se identificaron los 17 archivos, se decodificaron como texto y se analizaron sus filas mediante el lector CSV de Python. Se revisaron encabezados, número de filas, consistencia de columnas, sumas de conteos, handles repetidos visibles, tablas por planta y propiedades geométricas reportadas. Además, se recalcularon los extremos de una selección de arcos a partir de centro, radio y ángulos.

**Limitación material:** el ZIP no contiene el DXF/DWG de trabajo ni los inventarios RAW completos. Por tanto, no fue posible ejecutar una auditoría directa con `ezdxf` ni certificar los datos de Autodesk Assistant contra la base de datos CAD. Los resultados siguientes distinguen la aritmética verificable de la geometría todavía pendiente.

## 2. Inventario recibido

El ZIP contiene 17 archivos; todos presentan estructura tabular separada por comas, pero los nombres no llevan extensión `.csv`. Se incluye `INVENTARIO_ARCHIVOS_REV00.csv` con bytes, filas y SHA-256 por archivo.

Archivos relevantes identificados:

- `Total de entidades en el dibujo_9124`
- `EXTRACCIÓN COMPLETA — PAGINACIÓN`
- `DOOR WINDOW 1 100 — 1,076 entidades totales`
- `DOOR WINDOW 1 100 — Basement / Ground / First / Second`
- `WALL 1 100 — First / Ground / Second / Third`
- `PLANTA 1 — BASEMENT FLOOR PLAN`
- `Conteo Third — WALL 1 100`
- `SEPARACIÓN POR PLANTA`
- `VERIFICACIÓN DE HANDLES INCONSISTENTES`
- `ESQUEMAS DESCUBIERTOS`
- `COMRL-Hsptlty-Htl_AM.bak` (en realidad, tabla de metadatos en texto)

No se encontraron los nombres RAW completos pedidos previamente, tampoco `UNASSIGNED_ENTITIES_RAW_REV00.csv`, ni un DXF/DWG en el ZIP. Hay equivalentes parciales de los resúmenes y de la lista de discrepancias, pero no equivalentes completos a nivel de entidad.

## 3. Verificaciones aritméticas

### Conteo general

| Tipo | Cantidad |
|---|---:|
| LINE | 6,270 |
| POLYLINE | 1,644 |
| ARC | 504 |
| BLOCKREFERENCE | 276 |
| HATCH | 219 |
| CIRCLE | 173 |
| MTEXT | 34 |
| ELLIPSE | 2 |
| SPLINE | 2 |
| **Total** | **9,124** |

La suma fue recalculada y coincide exactamente con 9,124.

### Subtotales de capas declarados

- WALL 1 100: 2,150 LINE + 103 ARC + 11 CIRCLE = **2,264**.
- DOOR WINDOW 1 100: 744 LINE + 217 ARC + 115 POLYLINE = **1,076**.

Ambos subtotales son aritméticamente correctos. **No se consideran extracciones verificadas**, porque faltan los registros RAW individuales que permitirían repetir el conteo y comprobar handles únicos.

## 4. Hallazgos técnicos

### 4.1 Inventarios RAW ausentes — bloqueo principal

No existe en el ZIP el listado de cada una de las 2,264 entidades WALL ni de cada una de las 1,076 entidades DOOR WINDOW. Los archivos por planta son selecciones resumidas y agrupan handles como `2EA1–2EA8`, `3148–314F` o `35DA–35DD`. Una fila agrupada no permite validar cada entidad por separado.

Además, no se adjuntó la consulta de entidades sin asignación. El 100 % declarado en el resumen de paginación queda, por ahora, como afirmación no reproducible desde los adjuntos.

### 4.2 Clasificación de arcos: posible confusión fachada/apertura

Hay arcos descritos como aperturas de puerta con radios de 24.46 m, 25.89 m y 35.79 m, y longitudes de hasta 8.49 m según los datos exportados. Se recalcularon puntos extremos con:

`x = cx + r cos(θ)`  
`y = cy + r sin(θ)`

Ejemplos:

- `2C46`: centro (28.96, -0.77), radio 35.79, 76°–89°. Extremos calculados ≈ (37.62, 33.96) y (29.58, 35.01). Su centro coincide con el arco `2C0A`, que el inventario de Basement clasifica como muro curvo de fachada.
- `2E8F`: centro (74.96, -1.04), radio 35.79, 70°–83°. Extremos ≈ (87.20, 32.59) y (79.32, 34.48). El mismo centro aparece en arcos que las tablas WALL describen como fachada curva.
- `2BFC`: extremos calculados ≈ (30.23, 19.06) y (37.88, 19.33), próximos a la línea perimetral sur del plano Basement.

La coincidencia de centros con arcos de fachada y la ubicación de los extremos hacen que la etiqueta “apertura de puerta” sea altamente sospechosa. No se cambia la clasificación sin consultar el DXF, pero estos arcos deben revisarse prioritariamente.

### 4.3 Handle repetido con geometría distinta

En `PLANTA 1 — BASEMENT FLOOR PLAN`, el handle `2C0F` aparece dos veces:

- Una vez con radio 37.36 y longitud 0.35.
- Otra vez incluido en el grupo `32E7, 2C0F`, con radio 37.21 y longitud 0.63.

Un mismo handle no debe corresponder a dos geometrías incompatibles dentro de un inventario de entidades. Puede tratarse de un error al agrupar/exportar datos o de una respuesta inconsistente. Se requiere resolverlo contra el DXF.

### 4.4 Tabla de Third Floor truncada

`Conteo Third — WALL 1 100` contiene una fila `34F7, 34F8` que termina en `216.74, 30.` y carece de los demás campos. La fila `35DA–35DD` también tiene columnas X/Y desalineadas: el extremo aparece como `22.68` sin coordenada pareja. Estas filas no sirven para reconstruir geometría ni para contabilizar entidades individualizadas.

### 4.5 Cobertura por planta incompleta

Las tablas DOOR WINDOW presentes cubren Basement, Ground, First y Second; faltan Third y Roof. Las tablas WALL presentes cubren First, Ground, Second y Third; Basement dispone de una selección distinta y Roof no aparece. La tabla `SEPARACIÓN POR PLANTA` solo define rangos X y una regla de Y>50; no lista handles asignados individualmente por planta.

### 4.6 Capa no equivale a clasificación semántica

El propio inventario DOOR WINDOW identifica `2C0C` y `2C8A` como líneas de sección/límite de 18.00 unidades y `370A, 370B` como línea de fachada de 18.27 unidades. Por ello, no se debe clasificar todo objeto de la capa DOOR WINDOW como puerta o ventana únicamente por su nombre de capa.

La tabla de discrepancias también reporta que `2EDD` es una polilínea en `FURNITURE F 1 100`, no DOOR WINDOW. Esa corrección debe conservarse como hallazgo reportado y confirmarse directamente en el DXF.

### 4.7 ACADVER mal interpretado

La tabla de metadatos dice que `26.0s (LMS Tech)` corresponde a AutoCAD 2022 y que 2027 sería 31.x. La documentación oficial de Autodesk indica lo contrario: `26.0s (LMS Tech)` = AutoCAD 2027 y `24.1s (LMS Tech)` = AutoCAD 2022. También distingue `ACADVER` del producto de `$ACADVER` en la cabecera DXF.

Fuente oficial: https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-Core/files/GUID-793238B6-F8B8-4D20-BB3A-001700AECD75.htm
Fuente oficial complementaria: https://www.autodesk.com/es/support/technical/article/caas/sfdcarticles/sfdcarticles/ESP/Release-numbers-differ-from-version-year-numbers-in-AutoCAD-products.html

El archivo `COMRL-Hsptlty-Htl_AM.bak` no es un respaldo CAD: es una tabla tabular de 370 bytes y debe renombrarse para evitar confusión.

## 5. Conclusión de auditoría

El paquete permite verificar que las sumas de conteo general y subtotales están bien calculadas. También permite detectar inconsistencias concretas de clasificación y de handles. Sin embargo, no demuestra que se hayan exportado y clasificado todas las entidades ni permite confirmar la geometría en el dibujo fuente.

**Estado del Paso 4:** auditoría parcial ejecutada; bloqueada la validación CAD directa.  
**Avance global DSTF:** se conserva en **36 %**. No hay incremento porque todavía no se ha incorporado una reconstrucción geométrica verificada al inventario/Excel ni se han contrastado los datos con el DXF.

## 6. Paquete requerido para cerrar el Paso 4

1. El DXF de trabajo `DSTF_JOSE_PENALBA_ACS_REV03_GEOMETRY_EXPORT.dxf`.
2. `WALL_ENTITIES_RAW_REV00.csv`: una fila por entidad de la capa, con handle, tipo, coordenadas/propiedades geométricas y capa.
3. `DOOR_WINDOW_ENTITIES_RAW_REV00.csv`: igual, incluyendo todas las plantas y todos los tipos.
4. `FLOOR_CLASSIFICATION_REV00.csv`: una fila por handle con la planta asignada y el criterio usado.
5. `UNASSIGNED_ENTITIES_RAW_REV00.csv`: entidades no asignadas; si es cero, exportar resultado vacío con encabezados y conteo cero.
6. `EXTRACTION_LOG_REV00.csv`: consultas y páginas con `skip`, `take`, cantidad devuelta y total final.

No sobrescribir REV00 ni el DWG original. La siguiente validación debe comparar cada handle exportado contra el DXF y registrar discrepancias antes de editar la clasificación.
