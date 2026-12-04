# QA técnico del Excel — memoria de plomería REV00

**Fecha:** 2026-12-04  
**Libro auditoría:** [MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx](../../03_ENGINEERING_CALCULATIONS/00_PLUMBING_MASTER/MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx)  
**Copia sintética:** [QA_COPY_MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx](QA_COPY_MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx)  
**Script:** [test_plumbing_workbook.py](../../06_AUTOMATION/EXCEL/test_plumbing_workbook.py)

## Alcance y limitación

Se auditaron únicamente estructura y lógica. No se completó el inventario arquitectónico ni se modificó el libro maestro. Las cantidades usadas en la copia QA están identificadas como sintéticas.

La inspección estática utilizó `openpyxl 3.1.5`; no se encontró LibreOffice/Excel en el entorno para recalcular fórmulas. `openpyxl` leyó fórmulas y valores almacenados, pero no ejecutó el motor de cálculo. Los resultados independientes se calcularon con Python/pypdf y se indican como tales.

## Resultado ejecutivo

El libro puede servir como plantilla estructurada, pero **no está listo para emitir dimensionamiento final**. La fórmula de Manning de `SAN_RAMAL` usa n, S y Q en posiciones incompatibles con la ecuación transcrita en DSTF-01 p.17. Además, `SAN_RAMAL` y `TUBERIAS_AF` no cuentan con controles completos para puntos Hunter inferiores o fuera del rango tabulado.

No se encontraron referencias a hojas inexistentes en las 1,525 fórmulas revisadas ni errores almacenados detectables con los datos vacíos actuales.

## Hallazgos

| Severidad | Hoja/celda | Evidencia | Efecto potencial | Recomendación |
|---|---|---|---|---|
| CRÍTICO | `SAN_RAMAL!J7:J36` | Fórmula: `=1.548*((I7*(G7/1000))/SQRT(H7))^(3/8)`. La fórmula usa el valor de pendiente de `I7` multiplicando Q, y el Manning `H7` dentro de la raíz. DSTF-01 p.17 expresa `D = 1.548*(N*Q/sqrt(S))^(3/8)`. | Intercambia matemáticamente Manning y pendiente. Puede subdimensionar o sobredimensionar colectoras. | No adoptar el resultado. Autorizar una corrección: Q en unidades compatibles, `N*Q/sqrt(S)`, conversión del resultado según la ecuación y unidades originales de la lámina. |
| ALTO | `SAN_RAMAL!M7:M36` | `M7` compara `E7<D7`, pero no compara `D7` con el máximo tabulado `35 UD`. | UD acumuladas mayores que 35 pueden aparecer como `PUNTO MENOR QUE UD` u otro estado, sin advertencia específica `FUERA DE TABLA HUNTER`. | Agregar primero la prueba `D>35`, luego la prueba del punto mínimo. |
| ALTO | `TUBERIAS_AF!D7:D36` | No existe en las filas una fórmula que compare `UA Hunter tabla` con `UA acumuladas`. `F7` puede devolver una selección o `NO TABULADO`, pero no existe control explícito `D>=C`. | Se podría admitir una UA manual inferior a las UA acumuladas. | Incorporar un control equivalente a `UA tabla >= UA acumuladas`, con estado distinto para fuera de rango. |
| ALTO | `AGUA_FRIA!B7/B9/B10` | `B9` consulta el Hunter ajustado; `B10` solamente verifica `B7>=B5` y no verifica si `B9="NO TABULADO"`. | Para un punto no definido o fuera de rango puede aparecer `OK` si el número manual es mayor que las UA acumuladas. | Hacer que `B10` dependa también de que `B9` sea numérico y esté dentro del rango tabulado. |
| ALTO | `TAB_AF!G4/H4` | Fuente DSTF-03-04 p.9: `4 UA -> 0.46 L/s`, mientras `3 UA -> 0.12 L/s` y `5 UA -> 0.23 L/s`. | La inversión de magnitud puede generar una demanda de diseño errónea exactamente en 4 UA. | Conservar el valor original sin corregirlo; exigir confirmación escrita del profesor/fuente antes de usarlo. |
| ALTO | `SAN_BAJANTES!J7:J26` | Sí detecta `D>35`, punto menor y fuera de rango `r_s`, pero el cálculo depende de Hunter disponible hasta 35 UD. | No puede dimensionar una bajante con más de 35 UD sin una tabla Hunter extendida. | Mantener bloqueo hasta disponer de una fuente académica autorizada. |
| ALTO | `TUBERIAS_AF!N7:AB36` | Las fórmulas gestionan bien datos faltantes (`PENDIENTE`, `SELECCIONAR ARTEFACTO`, `SIN CÁLCULO`) en muchas celdas. Sin embargo, no se encontraron datos de entrada reales ni validaciones en la mayoría de los rangos hidráulicos. | Controles pueden mostrarse como pendientes, pero otros campos hidráulicos pueden aceptar texto o valores negativos. | Validar unidades, rangos positivos y obligatoriedad antes de liberar cálculos. |
| MEDIO | `BOMBEO!B5:B10` | No existen reglas `dataValidation`; `B13` sí queda en `DATOS INCOMPLETOS` si faltan entradas. | La hoja no selecciona bomba definitiva, pero admite datos sin control de tipo/rango. | Agregar validación numérica positiva y `0<η<=1`; mantener estado preliminar hasta datos completos. |
| MEDIO | `TUBERIAS_AF!A7:Z36` | Solo existe una regla de validación: `E7:E36`. No cubre Q, D, L, presión, C, elevación o artefacto terminal. | Datos mal tipados pueden generar cálculos engañosos o estados pendientes ambiguos. | Crear reglas específicas por campo y rangos admisibles. |
| MEDIO | `INVENTARIO`, `SAN_RAMAL`, `SAN_BAJANTES`, `AGUA_FRIA` | La auditoría detectó fórmulas repetitivas consistentes en columnas, pero el motor de cálculo no pudo ejecutarlas con openpyxl. | No se verificó el comportamiento de cálculo en Excel. | Ejecutar la copia QA en LibreOffice/Excel con el complemento habilitado y guardar fórmulas recalculadas. |
| BAJO | `TUBERIAS_AF!AB7:AB36` | El control compara presión mínima y presión máxima/referencia superior cuando existe, pero el mensaje puede no explicar qué campo falta. | Riesgo menor de interpretación incorrecta. | Agregar `PENDIENTE: completar P entrada/P salida/artefacto`. |

## Fórmulas correctas verificadas por inspección

- `INVENTARIO!I7:I206`: UD sanitaria consultada exclusivamente en `TAB_SAN!A:C`.
- `INVENTARIO!K7:K206`: UA AF consultada exclusivamente en `TAB_AF!A:C`.
- `INVENTARIO!J7:J206` y `L7:L206`: cantidad × unidad por artefacto con guardas.
- `SAN_RAMAL!D7:D36` y `SAN_BAJANTES!D7:D26`: `SUMIFS` por `ID ramal` e `ID bajante` asignados en `INVENTARIO`.
- `SAN_BAJANTES!H7:H26`: ecuación `((Q/(27.8*r_s^(5/3)))^(3/8))` y comprobación `6/24 <= r_s <= 7/24`.
- `TUBERIAS_AF!N7:N36`: Hazen-Williams con Q en m³/s y D interior en m.
- `TUBERIAS_AF!P7:P36`: velocidad `Q/A` con el diámetro interior.
- `TUBERIAS_AF!Q7:Q36`: conversión psi/m correcta para la estructura del cálculo.
- `BOMBEO!B11:B13`: guarda datos incompletos y no presenta selección comercial definitiva.

## Casos sintéticos independientes

Los casos siguientes no representan datos del edificio.

| Caso | Procedimiento independiente | Resultado |
|---|---|---|
| Lavamanos privado | DSTF-01 UD=1; DSTF-03-04 UA fría=0.75 | UD=1; UA=0.75 |
| Inodoro de tanque privado | UD=3; UA fría=3 | UD=3; UA=3 |
| Inodoro fluxómetro público | UD=10; UA fría=10 | UD=10; UA=10 |
| Ramal sintético | 1 lavamanos + 1 tanque privado + 1 fluxómetro público | UD acumuladas=14; UA acumuladas=13.75; para 14 UD, primer punto Hunter sanitario tabulado suficiente=14, con 17 gpm / 1.07 L/s. |
| Bajante sintética | 14 UD acumuladas; Hunter 14; ecuación Wyly–Eaton con `r_s=6/24` | Procedimiento: `D=(Q/(27.8*r_s^(5/3)))^(3/8)`, con Q=17 gpm y D en pulgadas. El resultado no se publica como diseño real. |
| Tramo AF completo | Q=0.34 L/s=0.00034 m³/s; D=50.8 mm=0.0508 m; C=150; L=20 m | J=0.000747685 m/m; Hf=0.0149537 m; velocidad=0.167750 m/s |
| Datos incompletos | Faltan datos de entrada | Estado esperado: `PENDIENTE / DATOS INCOMPLETOS`; no emitir definitivo |
| Fuera de rango sanitario | 36 UD acumuladas | `FUERA DE TABLA HUNTER`; límite válido 35 UD |
| Hunter AF 4 UA | Tabla original | 0.46 L/s; marcado como anomalía no monótona y no debe usarse sin confirmar |

## Casos especiales

### Manning

- DSTF-01 p.9: colectora horizontal con pendiente mínima de 2% (0.02).
- DSTF-01 p.17: tabla 0.005 (0.5%) para diámetros ≤12 pulgadas.
- La hoja no adopta una pendiente por defecto, lo cual evita una corrección silenciosa, pero `J7:J36` contiene una fórmula que requiere autorización antes de corregirse.

### Hunter sanitario

- La tabla disponible llega a 35 UD.
- El límite está reconocido por texto y parcialmente controlado en `SAN_BAJANTES`.
- `SAN_RAMAL` requiere control específico de la celda máxima.

### Hunter ajustado agua potable

- Se conservó la tabla original, incluida la anomalía de 4 UA.
- La simultaneidad de DSTF-03-04 p.7 permanece separada y no se multiplica automáticamente.

### Presiones y velocidades

- TUBERIAS_AF usa diámetro interior, Q en L/s y conversiones psi/m compatibles.
- Los controles pendientes son consistentes cuando faltan datos.
- El alcance real requiere presión disponible, presión mínima terminal, elevaciones, longitudes y diámetro interior verificadas.

### Almacenamiento y bombeo

- `AGUA_FRIA` contiene consumo y almacenamiento solo con valores parciales.
- `BOMBEO` no presenta bomba comercial ni selección definitiva.
- Faltan caudal de diseño, cotas, pérdidas críticas, presión disponible, presión terminal y eficiencia confirmada.

## Discrepancias de tabla académica

| Hoja/celda | Valor actual | Fuente | Página PDF | Efecto | Recomendación |
|---|---|---|---|---|---|
| `AGUA_FRIA!B3`, `TAB_AF` | UA privadas/públicas transcritas | DSTF-03-04 | p.6 | Referencia para inventario futura | Conservar hasta verificación; no mezclar con UD |
| `TAB_AF!G4:H4` | 4 UA = 0.46 L/s | DSTF-03-04 | p.9 | Resultado no monótono | Confirmar errata |
| `TAB_AF!P11/Q11` | Inodoro válvula 15 @ 20 psi | DSTF-03-04 | p.11 | Interpretación de presión superior | Confirmar si “@ 20” significa máximo/referencia o requisito compuesto |
| `FUENTES`, `SAN_RAMAL` | Pendiente 2% vs 0.005 | DSTF-01 | pp.9 y 17 | Cambio relevante de Manning | Decisión del profesor antes de dimensionar |
| `TAB_SAN!G5:G22` | Hunter sanitario limitado a 35 UD | DSTF-01 | p.13 | Bloqueo de acumulados mayores | Solicitar tabla complementaria autorizada |

## Automatización

El script abierto genera:

- inventario de hojas y dimensiones;
- conteo y listado de fórmulas;
- detección de hojas referenciadas inexistentes;
- detección de errores almacenados;
- comprobación de variantes repetitivas por columna;
- cobertura básica de validaciones;
- casos independientes documentados;
- copia QA cuando se solicita.

Motor utilizado: no se ejecutó motor compatible de Excel. Resultado: auditoría estática + cálculo independiente Python. No se concluye cálculo aprobado.

## Condición final

**El Excel puede recibir inventario real, siempre que se integren cantidades verificadas, pero no puede emitirse como memoria calculada aprobada hasta corregir o autorizar el control de Manning, los controles Hunter y completar las entradas hidráulicas.**
