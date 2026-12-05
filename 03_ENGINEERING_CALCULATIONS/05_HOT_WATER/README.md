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

El inventario contiene **46 registros**: 20 duchas asumidas A-ACS-002; 18 LAV-2 asociados a recintos de habitación, con uso privado inferido y subtotal condicional de 13.5 UA_AC; 2 LAV-2 B08 (handles 30CD y 3587) reclasificados como candidatos por abrir al vestíbulo; y 6 candidatos previos excluidos. Los B08 no se incluyen en UA_AC privado. Las 20 duchas permanecen como supuesto; B08 no tiene zona húmeda visible y no se asigna ubicación física. Ningún candidato entra en demanda ACS hasta confirmar uso, necesidad de ACS y retorno.


## Orden de ejecución CAD

La fase de producción está regida por `05_AUDITS/WORK_ORDERS/01_EJECUCION_CAD_ACS_REV03_STAGE1.md`. El CSV de segmentos continúa vacío hasta que el operador CAD haya trazado y medido la geometría real.
