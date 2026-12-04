# QA técnico correctivo — memoria de plomería REV00

**Fecha:** 2026-12-04  
**Libro maestro solo lectura:** [MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx](../../03_ENGINEERING_CALCULATIONS/00_PLUMBING_MASTER/MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx)<br>
**Copia sintética:** [QA_COPY_MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx](QA_COPY_MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx)<br>
**Script:** [test_plumbing_workbook.py](../../06_AUTOMATION/EXCEL/test_plumbing_workbook.py)

## Historial de correcciones

| Fecha | Corrección | Resultado |
|---|---|---|
| 2026-12-04 | Se corrigió `hunter_selection_status()` para recibir la tabla completa y aceptar únicamente puntos existentes; se añadieron los seis casos Hunter sanitarios requeridos. | Los seis casos pasaron con `san_tank`; 15 UD devuelve `NO TABULADO`. |
| 2026-12-04 | Se añadió comparación de los valores usados por las pruebas sintéticas con las tablas `TAB_SAN` y `TAB_AF` del libro maestro. | Se compararon 29 valores; no se encontraron diferencias. El libro maestro permaneció sin cambios. |
| 2026-12-04 | Se corrigió el enlace relativo al directorio `03_ENGINEERING_CALCULATIONS`. | El destino corresponde al libro maestro versionado en GitHub. |

## Corrección del informe anterior

El informe inicial contenía un hallazgo crítico incorrecto sobre Manning. Fue retirado tras verificar los encabezados reales del libro.

| Hallazgo previo | Corrección |
|---|---|
| CRÍTICO: `SAN_RAMAL!J7:J36` intercambia pendiente y Manning. | RETIRADO. La fórmula no intercambia columnas. |
| `TAB_AF!G4:H4` tenía la anomalía 4 UA. | CORREGIDO. En la tabla real corresponde a `TAB_AF!G5:H5=3 UA/0.12 L/s`, `G6:H6=4 UA/0.46 L/s` y `G7:H7=5 UA/0.23 L/s`. |
| Manning debía corregirse. | NO SE CORRIGE. La fórmula coincide con la estructura exigida por la lámina. |

## Verificación de Manning

Los encabezados reales de `SAN_RAMAL` son:

- G: `Caudal Hunter (L/s)`
- H: `Pendiente S (m/m)`
- I: `n Manning`
- J: `D calculado (m)`

La fórmula original se conserva sin modificación:

```text
=IF(OR(G7="",H7="",I7=""),"",1.548*((I7*(G7/1000))/SQRT(H7))^(3/8))
```

Corresponde a:

```text
D = 1.548 * (n * Q / sqrt(S))^(3/8)
```

Se verificó que `G7/1000` convierte L/s a m³/s y que `H7` es la pendiente `S`. DSTF-01 p.17 también expresa `D` en pulgadas después de la transformación tabulada. La coherencia dimensional entre el resultado de Manning en metros y la conversión posterior a pulgadas requiere control de unidad, pero no hay intercambio entre Manning y pendiente.

Caso sintético independiente:

- Q = 0.001 m³/s
- n = 0.009
- S = 0.005 m/m
- D calculado = 0.053586454 m

El cálculo utiliza únicamente unidades explícitas; no representa un diseño real.

## Resultado ejecutivo correctivo

No se modificó el libro maestro ni se alteraron tablas académicas. La auditoría estática encontró 1,525 fórmulas y ninguna referencia a hojas inexistentes. Las pruebas mediante motor Excel no fueron ejecutadas porque no se encontró LibreOffice/Excel disponible en el entorno.

Los controles Hunter requieren refuerzo en algunas hojas, pero no se encontró el falso problema crítico de Manning retirado en esta revisión.

## Controles Hunter revalidados

| Hoja | Comportamiento observado | Evaluación |
|---|---|---|
| `SAN_RAMAL` | `M7:M36` verifica si el punto seleccionado es menor que las UD acumuladas. `D7:D36` acumula por `INVENTARIO!F7:F206`. | Detecta punto inferior. No se encontró control específico de demanda superior a 35 UD en `SAN_RAMAL`; agregar bloque antes del cálculo. |
| `SAN_BAJANTES` | `J7:J26` contiene `D7>MAX(TAB_SAN!G5:G22)`, control de punto menor y control `r_s`. | El bloqueo principal existe para >35 UD. No extrapola Hunter ni Wyly–Eaton. |
| `AGUA_FRIA` | `B9` obtiene el caudal ajustado; `B10` compara `B7>=B5`. | Si `B9` devuelve `NO TABULADO`, `B10` no contempla expresamente que no sea numérico. Debe incorporar una guarda numérica. |
| `TUBERIAS_AF` | `C7:C36` acumula UA por tramo y `F7:F36` selecciona Hunter. | No existe una comparación explícita `UA Hunter tabla >= UA acumuladas` en las filas. Debe agregarla. |

Las fórmulas que reciben `NO TABULADO` deben guardarse contra operaciones aritméticas. En particular, la velocidad y Hazen-Williams deben depender de que el caudal sea numérico.

## Hallazgos vigentes

| Severidad | Hoja/celda | Evidencia | Efecto potencial | Recomendación |
|---|---|---|---|---|
| ALTO | `SAN_RAMAL!M7:M36` | Controla `E7<D7`, pero no contiene en `M7` una prueba explícita `D7>35`. | Una demanda superior al máximo puede no etiquetarse específicamente como fuera de tabla. | Agregar estado `FUERA DE TABLA HUNTER` previo al cálculo; no extrapolar. |
| ALTO | `SAN_BAJANTES!J7:J26` | Primero controla `D>MAX(TAB_SAN!G5:G22)`, después punto y diámetro. | Depende de la tabla sanitaria limitada a 35 UD. | Mantener bloqueo hasta disponer de tabla extendida autorizada. |
| ALTO | `AGUA_FRIA!B9:B10` | `B10=IF(B5=0,"PENDIENTE DE INVENTARIO",IF(B7="","SELECCIONAR PUNTO HUNTER",IF(B7>=B5,"OK","PUNTO TABLA INFERIOR A UA")))`. No incluye `ISNUMBER(B9)` ni `B9="NO TABULADO"`. | Puede producir estados engañosos si el punto devuelve texto o el resultado no es numérico. | Usar `AND(ISNUMBER(B9),B7>=B5)` y estado `NO TABULADO`. |
| ALTO | `TUBERIAS_AF!C7:F36` | No existe comparación explícita entre `D7` y `C7`, ni guarda antes de usar `F7`. | La selección manual puede ser inferior a las UA acumuladas o `NO TABULADO` puede entrar en cálculos posteriores. | Agregar control `D>=C` y guardas `IF(NOT(ISNUMBER(F7)),...)`. |
| ALTO | `TAB_AF!G5:H7` | 3 UA=0.12 L/s; 4 UA=0.46 L/s; 5 UA=0.23 L/s. Fuente DSTF-03-04 p.9. | El cambio entre 3, 4 y 5 UA no es monótono. | Conservar los datos originales; confirmar académicamente antes de usar exactamente 4 UA. |
| ALTO | `TUBERIAS_AF!N7:AB36` | Algunos cálculos pueden recibir `NO TABULADO`, texto o datos incompletos. | Riesgo de `#VALUE!` o cálculo con entradas parciales. | Encerrar cálculos por `IF(NOT(ISNUMBER(...)))` y validar datos numéricos positivos. |
| MEDIO | `TUBERIAS_AF!E7:E36` | Solo se encontró validación explícita en `E7:E36` entre las entradas hidráulicas. | Pueden introducirse texto, negativos o unidades incorrectas en otros campos. | Agregar validación numérica por rango y unidad. |
| MEDIO | `BOMBEO!B5:B10` | No existen reglas `dataValidation`. `B13` mantiene estado incompleto. | No selecciona bomba comercial con datos incompletos, pero admite entradas sin control de tipo/rango. | Agregar rangos positivos y `0<η<=1`; conservar estado preliminar. |
| MEDIO | Motor de cálculo | No se encontró LibreOffice/Excel. `openpyxl` solo lee fórmulas y valores almacenados. | No se verificó la ejecución real de fórmulas. | Ejecutar la copia QA con LibreOffice o Excel y registrar el motor utilizado. |

## Anomalía Hunter ajustado

La referencia correcta en `TAB_AF` es:

- `TAB_AF!G5:H5`: 3 UA → 0.12 L/s.
- `TAB_AF!G6:H6`: 4 UA → 0.46 L/s.
- `TAB_AF!G7:H7`: 5 UA → 0.23 L/s.

Se conserva sin corrección porque no existe autorización para modificar la tabla académica. El caso 4 UA queda pendiente de confirmación con el profesor.

## Casos sintéticos independientes

| Caso | Resultado independiente |
|---|---|
| Lavamanos privado | UD=1; UA fría=0.75. |
| Inodoro de tanque privado | UD=3; UA fría=3. |
| Inodoro fluxómetro público | UD=10; UA fría=10. |
| Ramal sintético | UD acumuladas=14; UA acumuladas=13.75. Punto Hunter sanitario=14 UD; 17 gpm; 1.07 L/s según `TAB_SAN!G14:I14`. |
| Bajante sintética | 14 UD dentro del Hunter tabulado. Ecuación de Wyly–Eaton; sin cantidad real adoptada. |
| Tramo AF completo | Q=0.34 L/s=0.00034 m³/s; D=50.8 mm; C=150; L=20 m; J=0.000747685 m/m; Hf=0.0149537 m; velocidad=0.167750 m/s. |
| Datos incompletos | Estado esperado `PENDIENTE` o `DATOS INCOMPLETOS`; nunca definitivo. |
| Demanda superior a Hunter sanitario | 36 UD → `FUERA DE TABLA HUNTER`; máximo disponible=35 UD. |
| Hunter AF 4 UA | 0.46 L/s; anomalía pendiente de confirmación académica. |

## Pruebas automatizadas agregadas

`test_plumbing_workbook.py` ahora contiene aserciones independientes para:

- acumulado 14 UD y punto 14 UD: `OK`;
- acumulado 14 UD y punto 12 UD: `PUNTO TABLA INFERIOR A UNIDADES`;
- acumulado 14 UD y punto 15 UD: `NO TABULADO` porque no existe en la tabla;
- acumulado 36 UD: `FUERA DE TABLA HUNTER`;
- punto seleccionado no numérico: `NO TABULADO`;
- punto seleccionado vacío: `DATOS INCOMPLETOS`;
- anomalía 3/4/5 UA;
- Manning sintético con Q en m³/s, n adimensional, S en m/m y D en metros.

La comparación de datos abre el libro maestro en modo de solo lectura y coteja 29 valores utilizados por los casos independientes y sus aserciones: UD/UA sintéticas, puntos y caudales Hunter sanitarios, y puntos y caudales Hunter de agua fría. El resultado fue cero diferencias.

El script distingue explícitamente:

1. inspección estática con `openpyxl`;
2. cálculo independiente con Python;
3. pruebas mediante motor compatible con Excel, registradas como no ejecutadas si no existe LibreOffice/Excel.

## Verificación del motor

Se verificó el motor compatible mediante detección de ejecutables `soffice`/`LibreOffice`. No se encontró uno disponible en el entorno. Por tanto:

- las pruebas automatizadas independientes finalizaron correctamente: 9/9 aserciones; además, la comparación de 29 valores de `TAB_SAN` y `TAB_AF` no encontró diferencias;
- no se ejecutaron fórmulas en un motor Excel;
- no se afirma que una fórmula haya sido recalculada;
- no se simularon resultados de LibreOffice o Excel.

## Condición final

El Excel puede recibir inventario real una vez verificado, pero no está autorizado para emitir una memoria hidráulica definitiva hasta resolver los controles Hunter indicados y completar datos de presión, elevaciones, diámetros interiores, longitudes y bombeo.
