# REVISIÓN DE EVIDENCIA CAD-01 Y RECONCILIACIÓN MCP — REV00

Fecha de corte: 2026-12-05 (Panamá)  
Base GitHub inspeccionada: `main`, commit `171fb1b0173d169ade69bdd58935b3bade12391c`  
Estado: revisión de evidencia; no autoriza todavía trazado definitivo ni balances.

## 1. Alcance del archivo RAR del MCP

El archivo adjunto `autocad-mcp.rar` contiene el código del proyecto AutoCAD MCP (archivos fuente, README y pruebas), no el repositorio DSTF ni el DWG del edificio. Los archivos fuente examinados incluyen `server.py`, `server_readonly.py`, `README.md`, `README_READONLY.md` y `MCP_READONLY_QA.md`.

### 1.1 Servidor `server.py`

El servidor principal registra herramientas de consulta y modificación, entre ellas:
- consulta del dibujo y entidades;
- creación/obtención de capas y selección de capa activa;
- creación de líneas, círculos, rectángulos, textos y arcos;
- eliminación por handle, tipo, capa o color; eliminación masiva; deshacer; cambio de color y zoom.

**Riesgo:** el servidor expone operaciones destructivas generales y no restringe el dibujo activo a la copia REV03. No se debe conectar sin una política de seguridad específica para ACS.

**Límites relevantes:** la herramienta de capa admite nombre, color y descripción; no define directamente linetype ni lineweight. No se encontraron herramientas dedicadas para `INSUNITS`, `MEASUREMENT`, `SAVEAS`, publicación PDF ni exportación de segmentos hidráulicos.

### 1.2 Servidor `server_readonly.py`

Es independiente y estrictamente de lectura respecto al DWG. Registra seis herramientas:
`get_document_info`, `get_drawing_variables`, `get_layers`, `get_entity_counts`, `get_block_reference_inventory` y `export_inventory`.

Su código fija como documento autorizado:
`01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg`.

La única escritura permitida es un CSV/JSON nuevo dentro de:
`01_CAD/99_MCP_SANDBOX/MCP_EXPORTS`.

No permite modificar capas, variables, geometría, guardar o publicar PDF. Su exportación no debe usarse como mecanismo para guardar entregables ACS de REV03: el propio servidor la confina al sandbox de MCP_TEST.

### 1.3 Decisión de coordinación

No cambiar a `server.py` sin aislar las herramientas destructivas y restringir el documento activo. Para automatizar CAD-01B/E de forma controlada, la solución adecuada es un servidor ACS dedicado con lista blanca de operaciones y ruta REV03 explícita, o ejecutar las operaciones no soportadas mediante AutoCAD manual. No afirmar que el MCP ha creado o guardado elementos si solo devolvió tablas en el chat.

## 2. Corrección crítica de variables de unidades

Para el objetivo métrico del proyecto:
- `INSUNITS = 6` corresponde a metros.
- `MEASUREMENT = 1` corresponde a métrico.
- `MEASUREMENT = 0` corresponde a imperial.

Por tanto, la respuesta de Autodesk Assistant que indicó `MEASUREMENT = 0 (metric)` es incorrecta. **No ejecutar ese valor como ajuste métrico.**

La geometría reportada como 1 unidad = 1 m es plausible por las dimensiones 17.0000, 4.2000, 0.9000 y 1.1000, pero las medidas deben contrastarse con dimensiones arquitectónicas conocidas o acotadas. Los valores plausibles no sustituyen una referencia dimensional independiente.

El cambio de `INSUNITS`/`MEASUREMENT` debe ejecutarse únicamente en el DWG de trabajo, sin `SCALE`, y luego se deben repetir mediciones de control. Un cambio de variables de inserción no es una orden para reescalar la arquitectura.

## 3. Protección de la arquitectura — CAD-01A incompleto

El usuario informa que bloqueó las capas `SCI`, `gas`, `agua fría` y `agua caliente`. El informe de Autodesk confirma que esas capas MEP están bloqueadas, pero las capas arquitectónicas principales —por ejemplo `WALL 1 100`, `DOOR WINDOW 1 100`, `FURNITURE F 1 100`, `TREE I 1 100`, `SEGMENTED 1 100`, `HATCH F 1 100`, `CUT 1 100` y `01-Text 1 100`— aparecen desbloqueadas.

Bloquear cuatro capas MEP vacías no equivale a proteger la arquitectura. Antes de trazar tuberías, identificar y bloquear las capas arquitectónicas verificadas; no bloquear capas numéricas o genéricas sin revisar primero su contenido. Mantener las capas ACS nuevas desbloqueadas.

## 4. Conflicto de identificación de LAV-2 por handle

Hay una discrepancia no resuelta entre la auditoría de Claude Auxiliar 1 y el último reporte de Autodesk Assistant.

| Evidencia | Handles que asigna a B08 / candidatos | Observación |
|---|---|---|
| Claude Auxiliar 1, QA_INVENTORY_ACS_REV02_TO_REV03.md | Second `30CD`; Third `3587` como B08 | Basado en la asignación de recinto del informe de inventario y DXF; no leyó el DWG |
| Autodesk Assistant, último reporte CAD-01A/B/C | B08: Second `30EB`; Third `35A5`. Además clasifica `30CD`/`3587` como candidatos B05 | Reporta coincidencia de coordenada Y con urinales `30CE`/`3588` para `30CD`/`3587` |

La revisión actual del repositorio todavía conserva `30CD`/`3587` como B08 y calcula 18 LAV-2 privados inferidos = 13.5 UA_AC. El CSV de Autodesk más reciente presenta cuatro puntos candidatos (`30CD`, `30EB`, `3587`, `35A5`), no dos.

**No reconciliar esta discrepancia por coordenadas únicamente.** Se requiere overlay visual del Second/Third PDF REV02 contra el DWG REV03 y lectura directa de cada handle, incluyendo el bloque de urinario y la puerta/recinto. Hasta ese cierre:
- conservar el inventario de 46 filas sin elevar las clasificaciones a definitivas;
- mantener las 20 duchas A-ACS-002 como supuesto, sin coordenadas;
- no considerar 13.5 UA_AC como subtotal validado para el libro;
- mantener los handles conflictivos como `CLASIFICACIÓN PENDIENTE` en la tabla de coordinación.

El valor 12 UA_AC (16 × 0.75) puede utilizarse únicamente como sensibilidad aritmética si cuatro puntos resultan excluidos, no como nuevo subtotal aprobado.

## 5. Tratamiento de los CSV de Autodesk Assistant

El CSV generado en el chat por Autodesk Assistant es una **tabla derivada por el asistente** (contiene LAV-2 y filas de duchas supuestas); no debe denominarse exportación bruta del servidor MCP si no procede de la herramienta `export_inventory`.

Guardar una copia íntegra y sin modificar de ese CSV en:
`05_AUDITS/AUTODESK ASSISTANT/ACS_TERMINAL_COORDS_AUTODESK_REV00_RAW.csv`

Guardar, si se entrega por separado, el reporte de ejecución en:
`05_AUDITS/AUTODESK ASSISTANT/REPORT_CAD01A_01B_01C_AUTODESK_REV00.md`

El archivo de ingeniería:
`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/ACS_TERMINAL_COORDS_REV00.csv`
se mantiene como plantilla vacía hasta resolver los handles. Después se normaliza al encabezado del proyecto:
`ID,Planta,Recinto,Artefacto,Handle_fuente,X,Y,Evidencia,Clase,Nota`

No sobrescribir el archivo canónico con las nueve columnas del CSV de Autodesk sin mapear primero los campos y resolver la discrepancia de B05/B08.

## 6. Inconsistencias de QA y archivos del repositorio

1. El QA de Auxiliar 1 detecta que líneas vacías interrumpen la tabla de `DESIGN_DECISIONS.md`, dejando DD-ACS-011 y DD-ACS-012 fuera de la tabla Markdown.
2. DD-ACS-011 describe incorrectamente 20 LAV-2 como ubicados en baños de habitaciones; la descripción debe distinguir 18 de habitación, 2 B08 y 2 candidatos adicionales de Ground/First.
3. A-ACS-013 y DD-ACS-010 aún dicen que la asignación recinto–habitación está pendiente, aunque se hizo una asignación preliminar basada en DXF/PDF. La limitación real es la equivalencia DWG vigente y la confirmación funcional.
4. El archivo Gemini está guardado como `MATRIX_INPUTS_EQUATIONS_ACS_REV01.md.md`; corregir el doble sufijo a `.md` conservando el contenido.
5. El commit `171fb1b` incorporó archivos temporales de AutoCAD: `.dwl`, `.dwl2` y `.bak`. Los archivos `.dwl`/`.dwl2` son bloqueos temporales y no deben quedar versionados. Cuando AutoCAD esté cerrado, retirar esos sidecars del control de versiones y añadir patrones de exclusión; no eliminar DWG fuente ni backups deliberados sin revisar.

## 7. Estado de hitos después de la evidencia recibida

| Hito | Estado corregido | Motivo |
|---|---|---|
| H1 — Copia REV03 y metrología | PARCIAL | El DWG de trabajo existe; hay mediciones plausibles. INSUNITS sigue 1 y MEASUREMENT sigue 0; el segundo valor debe pasar a 1 para métrico. La arquitectura principal sigue desbloqueada |
| H2 — Capas y terminales | PENDIENTE | No existen todavía las capas ACS completas ni PDF de prueba 1:50; clasificación de handles B05/B08 discrepante |
| H3 — Topología | PRELIMINAR | T1 fue elegida como base de estudio, pero S-B/S-C/S-D y ubicación de equipos no están verificados |
| H4 — Red medida | PENDIENTE | No hay tuberías ACS trazadas y CAD_SEGMENTS_AC_REV01.csv mantiene 0 registros |
| H5 — Excel/PDF | PENDIENTE | El workbook de entrega sigue con 8 hojas; el inventario del libro no concuerda con el CSV corregido y no hay balances reales del edificio |

**Avance global DSTF: se mantiene en 30% provisional.** No declarar CAD-01A cerrado ni elevar el porcentaje hasta corregir variables, proteger arquitectura y verificar las referencias del dibujo. No declarar H4/H5 sin geometría medida y QA.

## 8. Próxima secuencia de trabajo

1. Preservar el CSV de Autodesk Assistant como raw en la ruta indicada.
2. Overlay visual/por handle de los cuatro handles en conflicto contra Second/Third REV02 y el DWG REV03.
3. Corregir y confirmar el inventario, A-ACS-003, DD-ACS-011/DD-ACS-012 y el subtotal condicional de UA_AC.
4. En AutoCAD, corregir las variables métricas en la copia y proteger capas arquitectónicas verificadas.
5. Implementar capas ACS con la especificación gráfica del Claude Principal, no con una segunda leyenda contradictoria.
6. Exportar PDF de prueba 1:50 de Second y Third; solo entonces cerrar H2.
7. Resolver corredores y equipo para T1; comparar T2 después de tener rutas geométricas suficientes.
8. Dibujar y medir suministro/retorno; exportar segmentos con una fila por tramo y pasar QA independiente.
9. Actualizar el Excel de 11 hojas y la memoria PDF con los datos medidos.

