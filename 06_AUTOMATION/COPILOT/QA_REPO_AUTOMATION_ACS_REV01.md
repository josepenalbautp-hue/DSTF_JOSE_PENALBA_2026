# QA del repositorio y automatización ACS — REV01

**Fecha:** 2026-12-05  
**Raíz verificada:** `C:\Users\josep\Downloads\ELECTROMECÁNICA\SEMESTRE 2 2026\thermal and fluid design\DSTF_JOSE_PENALBA_2026`  
**Rama:** `main`; `git pull --ff-only` indicó que estaba actualizada. El árbol estaba limpio antes de crear estos entregables.

## Alcance y fuentes revisadas

Se leyeron las instrucciones del workspace, la orden de coordinación, el README ACS, el inventario CSV, las plantillas de segmentos REV00/REV01, el estado REV01, la base de diseño, el registro de supuestos y las decisiones de diseño.

La auditoría verificó existencia y tamaño de **19/19 rutas citadas** en la lista de fuentes del validador: los documentos requeridos, las auditorías Autodesk REV01/REV02 y comparación, y los seis PDF arquitectónicos REV02. La comprobación de los PDF fue solo de existencia/tamaño; no se abrieron ni se compararon geométricamente.

`BALANCES_RECIRCULACION_REV00.xlsx` no existe todavía. Se registra como **no creado esperado**, consistente con el README: se preparará después de disponer de datos de tramos y entradas de diseño.

## Resultados de los CSV existentes

### `INVENTARIO_PUNTOS_AC.csv`

- 44 registros; encabezados requeridos presentes.
- IDs no vacíos y únicos; no se encontraron duplicados.
- Tipos y valores: `Cantidad` es entero positivo; `UA_AC_unidad` y `UA_AC_total`, cuando están presentes, son numéricos no negativos. Las celdas vacías se conservan como “no suministrado”, no como cero.
- Clasificación derivada de la columna `Estado`: 20 `SUPUESTO`, 24 `PENDIENTE`; no hay registros `CAD_VERIFICADO`.
- **A-ACS-002:** 20 registros/cantidad 20; 10 en Segundo y 10 en Tercero. Los 20 conservan `SUPUESTO_AUTORIZADO_NO_CAD`, citan `A-ACS-002` e indican que no hay bloque de ducha verificado. Sus campos UA_AC permanecen vacíos; no se les asignó UA_AC por analogía.
- Los cuatro registros candidatos adicionales siguen como candidatos no incluidos; no se convirtieron en artefactos confirmados.
- No existe columna `Handle`; los handles del DWG no pueden comprobarse a partir de este CSV.

### `CAD_SEGMENTS_AC_REV00.csv` y `CAD_SEGMENTS_AC_REV01.csv`

- Ambos archivos existen, tienen el esquema de 17 columnas esperado y **0 registros**.
- La validación real termina `PENDIENTE`, con una advertencia por cada plantilla vacía y **sin errores**.
- No hay longitudes, cotas, nodos, accesorios, diámetros, materiales ni aislamientos medidos que validar. No se ejecutó ningún cálculo hidráulico o térmico.
- Los encabezados explicitan longitud/cotas en metros, diámetro nominal en pulgadas y diámetro interior en milímetros. `UA_AC` se conserva como unidades del método del curso, no como una unidad física ni como WSFU.
- Ninguno de estos CSV contiene una columna `Handle`. No puede afirmarse que se hayan comprobado duplicados de handles del dibujo. El validador los detectará si se incorpora una columna `Handle`, pero conservará todas las filas y solo emitirá hallazgos.
- No se encontró un catálogo de nodos en el paquete ACS. Para tramos futuros se comprueba que los campos de nodo no estén vacíos; la existencia independiente de cada nodo requiere pasar un catálogo con encabezado `ID_Nodo` mediante `--nodes-csv`.

## Automatización y pruebas

Se añadieron:

- `06_AUTOMATION/COPILOT/validate_acs_csv.py`: revisión de existencia/encabezados, IDs únicos, campos numéricos, longitudes positivas, cotas finitas, clasificaciones, A-ACS-002, handles si están disponibles y nodos contra catálogo opcional. No modifica filas ni ejecuta cálculos.
- `06_AUTOMATION/COPILOT/test_validate_acs_csv.py`: seis pruebas unitarias con registros sintéticos identificados como `TEST`, sin presentarlos como mediciones del proyecto.

**Requisitos:** Python 3.9 o posterior; solo biblioteca estándar.  
**Ejecutar validación real desde la raíz:**

```powershell
python -B .\06_AUTOMATION\COPILOT\validate_acs_csv.py
```

**Ejecutar pruebas sintéticas:**

```powershell
python -B -m unittest discover -s .\06_AUTOMATION\COPILOT -p test_validate_acs_csv.py -v
```

Para validar la existencia de nodos cuando haya un registro autorizado:

```powershell
python -B .\06_AUTOMATION\COPILOT\validate_acs_csv.py --nodes-csv .\ruta\catalogo_nodos.csv
```

El catálogo opcional debe incluir `ID_Nodo`. El programa imprime JSON y devuelve código 1 ante errores; las plantillas vacías producen estado `PENDIENTE`, no resultados de cálculo.

**Pruebas ejecutadas:** 6/6 pasaron. Cubren A-ACS-002, IDs duplicados sin eliminar filas, handles duplicados sin eliminar filas, archivo de segmentos vacío, longitud/elevación inválidas, nodo desconocido y una cota negativa numérica válida. Todos los datos de prueba llevan prefijo o marca `TEST`.

**Resultado de la ejecución sobre el repositorio:** `PENDIENTE`; 0 errores y 2 advertencias (una por cada CSV de segmentos sin mediciones). La auditoría de inventario no generó hallazgos.

## No realizado / límites

- No se verificaron geometría ni cantidades contra DWG, ni correspondencia del DWG con los PDF REV02.
- No se abrió ni modificó ningún DWG o PDF; tampoco se modificó el inventario o las plantillas CSV existentes.
- No se inventaron longitudes, elevaciones, nodos, diámetros, materiales, UA_AC ni datos de proceso.
- No se calcularon demandas, pérdidas, caudales, bomba ni balance térmico.
- No se inspeccionó el contenido del libro de balances, porque aún no existe.

## Archivos resultantes

Los entregables de esta revisión son el presente informe, `validate_acs_csv.py` y `test_validate_acs_csv.py`. No se crearon archivos de datos de ingeniería.


## Addendum de alcance — inventario actualizado después de QA Copilot

La revisión original se ejecutó con 44 registros. Una auditoría de Claude REV02 identificó 2 bloques LAV-2 adicionales fuera de las 20 habitaciones: Ground handle 330D (baño accesible, uso público probable) y First handle 302C (baño pequeño, uso sin determinar). Ambos se añadieron al CSV ACS como CANDIDATO_NO_INCLUIDO, sin UA_AC ni inclusión en demanda.

El CSV actualizado contiene 46 registros. La validación de Copilot y sus pruebas se ejecutaron antes de esta ampliación; el validador no impone un total fijo de filas, pero debe volverse a ejecutar en el workspace actualizado para registrar el nuevo resultado. No interpretar los dos candidatos como consumo ACS confirmado.
