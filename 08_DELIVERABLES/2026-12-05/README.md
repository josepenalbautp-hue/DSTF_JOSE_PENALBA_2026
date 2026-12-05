# ENTREGA — SISTEMA DE RECIRCULACIÓN DE AGUA CALIENTE

Carpeta de entrega solicitada en Teams: `08_DELIVERABLES/2026-12-05/`.

## Entregables de esta revisión

| Archivo | Propósito | Estado al 2026-12-05 |
|---|---|---|
| `BALANCES_RECIRCULACION_ACS_REV00_INTEGRADO.xlsx` | Libro activo de 11 hojas con fórmulas, captura CAD y QA | Generado como preliminar fuera del repositorio; pendiente de copiar al workspace y commit. Sin segmentos medidos ni balances del edificio |
| `INFORME_RECIRCULACION_ACS_REV00_PRELIMINAR.pdf` | Memoria preliminar de auditoría, criterios y preparación de cálculo (13 páginas) | Generado como preliminar fuera del repositorio; pendiente de copiar al workspace y commit. Marcado PRELIMINAR / NO APTA PARA CONSTRUCCIÓN |
| Planos PDF ACS por nivel | Plantas e isométrico de suministro y retorno | Pendiente de DWG REV03_ACS |

El estado y la QA de integración se documentan en `05_AUDITS/CHATGPT/INTEGRACION_EXCEL_PDF_ACS_REV00.md`.

## Criterio de no fabricación

No tratar el Excel como balance final. El libro tiene fórmulas y pruebas unitarias sintéticas separadas, pero no tiene datos medidos del circuito. No presentar resultados TEST como resultados del edificio. No retirar el rótulo PRELIMINAR / NO APTA PARA CONSTRUCCIÓN.

## Bloqueos actuales

1. Correspondencia de MCP_TEST.dwg con los seis PDF REV02 no demostrada; los DXF locales y los objetos de GitHub presentan tamaños distintos.
2. Copia CAD REV03_ACS y red ACS de suministro/retorno no producidas.
3. CSV `CAD_SEGMENTS_AC_REV01.csv` mantiene solo su encabezado: 0 tramos medidos.
4. Inventario de 46 registros todavía preliminar; falta reconciliación PDF/DWG y asociación de terminales con recintos.
5. `AUDIT_CLAUDE_INVENTORY_REV01.md` de Auxiliar 1 no aparece en `main`; el checklist existente es de Auxiliar 3.
6. Balances térmicos e hidráulicos del edificio pendientes; ΔT de diseño, alcance de Qc, topología y criterio del 2 % aún no definidos.
7. Selección de bomba pendiente de Qrec, pérdida de carga de retorno y curva de fabricante.

## Fuente de control

- `05_AUDITS/CHATGPT/PLAN_INTEGRACION_EXCEL_PDF_ACS_REV01.md`
- `05_AUDITS/CHATGPT/INTEGRACION_EXCEL_PDF_ACS_REV00.md`
- `05_AUDITS/WORK_ORDERS/00_COORDINACION_MULTI_IA_REV01.md`
- `05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV02.md`

**Avance global DSTF: 30%.** La preparación del Excel y la memoria preliminar no equivale a geometría MEP dibujada, medida ni calculada.
