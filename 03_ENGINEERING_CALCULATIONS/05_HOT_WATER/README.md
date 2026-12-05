# 05_HOT_WATER

Sistema independiente de agua caliente sanitaria y recirculacion.

Archivos base:
- BASE_DISENO_AGUA_CALIENTE.md: criterios, fuentes y limitaciones.
- INVENTARIO_PUNTOS_AC.csv: inventario preliminar de puntos terminales, incluidos los 20 showers autorizados como supuesto.
- CAD_SEGMENTS_AC_REV00.csv: plantilla para importar longitudes/cotas/accesorios medidos en la copia CAD.
- BALANCES_RECIRCULACION_REV00.xlsx: se creara cuando se definan datos de tramos y los inputs de diseno.

No introducir demandas finales ni dimensionar bomba antes de cerrar el trazado CAD.


## Estado REV01 del CSV CAD

- \`CAD_SEGMENTS_AC_REV01.csv\`: plantilla de estructura con encabezado y **0 tramos medidos**.
- \`CAD_SEGMENTS_AC_REV01_STATUS.md\`: explica el estado y los bloqueos.
- No usar para pérdidas térmicas/hidráulicas hasta recibir registros medidos desde el DWG autorizado.


## Inventario de puntos ACS — actualización REV01

El inventario contiene ahora **46 registros**: 20 duchas asumidas A-ACS-002, 20 lavamanos de habitaciones preliminares y 6 registros candidatos excluidos (2 fregaderos/lavadero, 2 grupos de ovalines y 2 LAV-2 adicionales: Ground handle 330D y First handle 302C). Los candidatos no se incluyen en la demanda ACS hasta confirmar uso, necesidad de agua caliente y conexión al retorno.
