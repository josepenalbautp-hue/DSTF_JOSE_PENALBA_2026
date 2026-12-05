# DESIGN DECISIONS — DSTF 2026

| ID | Fecha | Decisión | Motivo | Estado / restricciones |
|---|---|---|---|---|
| DD-ACS-001 | 2026-12-05 | ACS y recirculación tendrán memoria de cálculo independiente | Evitar mezclar UD, UA de AF y unidades de ACS | Aprobada |
| DD-ACS-002 | 2026-12-05 | Edificio modelado funcionalmente como hotel | Instrucción del diseñador | Aprobada; clase/ocupación por definir |
| DD-ACS-003 | 2026-12-05 | Incorporar 20 duchas (10 en Segundo, 10 en Tercero) | Decisión de alcance del diseñador por CAD base incompleto | Aprobada como supuesto; no verificada en CAD |
| DD-ACS-004 | 2026-12-05 | Dibujar suministro y retorno en copia CAD antes de dimensionar | Se necesitan longitudes, cotas, accesorios y topología | Aprobada |
| DD-ACS-005 | 2026-12-05 | CAD 2025 y ejemplo Aldo se usan como referencias gráficas | Organización, niveles, capas, linetypes e isométricos | No copiar geometría ni valores de diseño |
| DD-ACS-006 | 2026-12-05 | No asignar UA_AC de DSTF-03-04 a duchas por analogía | DSTF-03-04 p.37 no incluye una fila ducha | Aprobada |
| DD-ACS-007 | 2026-12-05 | Convertir M/rho de L/h a L/s dividiendo entre 3600 | M está en lbm/h y rho en lbm/L, aunque la diapositiva rotula L/s | Aplicar en Excel y dejar nota dimensional |
| DD-ACS-008 | 2026-12-05 | Adoptar IPC 2024 Appendix E Table E103.3(2) como referencia externa preliminar para WSFU de ramales | Distingue cargas hot/cold/total: ducha privada 1.0/1.0/1.4; lavamanos privado 0.5/0.5/0.7 | Solo método preliminar de dimensionamiento; no declarar código adoptado en Panamá. No mezclar con UA_AC del profesor ni usar WSFU como L/s o Qrec |
| DD-ACS-009 | 2026-12-05 | Escenario térmico base: hotel para aseo humano, calentador 140–150 °F y servicio 130–140 °F | Escenario de DSTF-03-04 p.36 mientras no se compruebe lavandería hotelera o requerimiento de sanitización a 180 °F | Base preliminar; evaluar booster local si se documenta carga de cocina que requiera temperatura superior |
| DD-ACS-010 | 2026-12-05 | Adoptar 10 LAV-2 en Second como conteo preliminar reportado por Autodesk REV01; 30F3 es una sola entidad | La consulta directa por handle reportada en REV01 resuelve el falso conteo de 11 como error de transcripción | Cerrado solo para la duplicación 30F3; la asignación de aparatos a recintos y la reconciliación MCP_TEST–PDF REV02 siguen pendientes |


| DD-ACS-011 | 2026-12-05 | Registrar los LAV-2 de Ground (330D) y First (302C) como candidatos ACS excluidos, no como demanda incluida | Auditoría Claude REV02 identifica 22 LAV-2 en el edificio: 20 en baños de habitaciones y 2 adicionales; el uso de los dos adicionales no está confirmado | Aprobada como clasificación de inventario solamente; no asignar UA_AC, caudal ni retorno hasta confirmar uso y servicio |

| DD-ACS-012 | 2026-12-05 | Reclasificar los LAV-2 de B08 (Second handle 30CD; Third handle 3587) como candidatos excluidos del subtotal privado; mantener 18 LAV-2 de recintos de habitación como uso privado inferido (13.5 UA_AC condicionales). Mantener las 20 duchas A-ACS-002 como supuesto, sin coordenadas de ducha en B08. | Auditoría Claude Auxiliar 1 REV01: B08 abre al vestíbulo y no presenta zona húmeda visible. Evitar contabilizar automáticamente B08 como baño privado y evitar ubicar duchas por inferencia. | Aplicada al inventario; pendiente confirmar uso de B08, uso privado de los otros 18 y ubicaciones físicas de las 20 duchas |
