# PAQUETE DE PROMPTS — EJECUCIÓN ACS REV03

Repositorio: https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026  
Orden maestra: 05_AUDITS/WORK_ORDERS/01_EJECUCION_CAD_ACS_REV03_STAGE1.md  
Issue de seguimiento: https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026/issues/1  
Commit base inicial de esta fase: f5a3a0d3ac530097d26c7a670253fd0f427cfe72

## 0. Instrucción común para todos

No repitas auditorías generales ya cerradas. Trabaja en la fase de ejecución que te corresponde. Lee la orden maestra y las fuentes directamente desde el repositorio. Conserva el original CAD y los archivos de otros agentes. No inventes coordenadas, dimensiones, cotas, tuberías, diámetros, caudales o equipos. Diferencia CAD_VERIFICADO, FUENTE/PDF, SUPUESTO, INFERENCIA y PENDIENTE.

Antes de editar el workspace:
- informa el commit y la raíz local;
- ejecuta git status --short;
- no hagas reset, clean, checkout forzado ni sobrescribas cambios locales;
- no hagas commits/push concurrentes.
Si no puedes escribir en el workspace, declara literalmente: NO PUDE ESCRIBIR EN EL REPOSITORIO.

## 1. Autodesk Assistant + MCP Autodesk — operador CAD

Pega esta orden en la sesión conectada a AutoCAD/MCP:

“Actúa como operador CAD del proyecto DSTF ACS REV03. Ejecuta las secciones CAD-01A, CAD-01B y CAD-01C de la orden maestra. No me entregues una nueva auditoría descriptiva: realiza operaciones reales en AutoCAD y presenta evidencias.

1) Identifica la ruta completa del DWG activo. Debe ser MCP_TEST.dwg o explica exactamente qué archivo está abierto. No modifiques el original.
2) Crea por SAVEAS una copia separada en 01_CAD/REV03_ACS/DSTF_JOSE_PENALBA_ACS_REV03_WORKING.dwg. Bloquea arquitectura / XREF Overlay.
3) Lee y registra variables de unidades, linetypes, extents, capas y layouts. Ejecuta dos mediciones DIST sobre referencias arquitectónicas identificables y registra handles/puntos, valores y validación. No uses SCALE. No cambies INSUNITS hasta comprobar las mediciones.
4) Implementa en la copia las 11 capas ACS de la orden maestra con sus colores, linetypes y lineweights. No reutilices la capa agua caliente si el linetype no plotea correctamente. No uses azul/cian para retorno. No cambies LTSCALE a ciegas.
5) Verifica por handle los 20 LAV-2 en Second/Third. Los handles 30CD y 3587 son B08 y deben marcarse CANDIDATO, no privado. Los otros 18 son uso privado inferido, no uso confirmado.
6) Conserva las 20 duchas A-ACS-002 como SUPUESTO. No insertes símbolos de ducha en coordenadas estimadas. Crea anotaciones/schedule SH-2-B01…B10 y SH-3-B01…B10; deja la posición física pendiente. En B08 anota que no existe zona húmeda visible en el PDF.
7) Revisa visualmente candidatos S-B, S-C y S-D. No los llames shafts confirmados. No ubiques calentador, bomba ni tanque.
8) Genera PDF de prueba Second y Third a 1:50, con leyenda, textos legibles en blanco y negro y capturas del Layer Manager. Guarda el reporte de metrología y ACS_TERMINAL_COORDS_REV00.csv. El CSV de coordenadas debe tomar X/Y del DWG activo real; duchas sin X/Y.
9) Entrega resumen de cambios, archivos creados, tamaño, ruta y pruebas. No marques CAD-01E ni segmentos medidos como terminados si no existe suministro/retorno continuo trazado y validado.”

Si la medición revela que la interpretación métrica no se sostiene, detén cualquier extracción de longitudes y reporta el bloqueo.

## 2. Claude Auxiliar 1 — QA de inventario post-corrección

“Lee la versión actual de INVENTARIO_PUNTOS_AC.csv, ASSUMPTIONS_REGISTER.md, DESIGN_DECISIONS.md y AUDIT_CLAUDE_INVENTORY_REV01.md. No repitas la auditoría de planos completa. Comprueba exclusivamente:
- 46 registros y unicidad de IDs;
- 20 duchas A-ACS-002, con B08-Second y B08-Third señalados sin zona húmeda visible y sin coordenadas;
- 18 LAV-2 ligados a recintos de habitación, con uso privado todavía inferido;
- 2 LAV-2 B08 (handles 30CD y 3587) como candidatos excluidos;
- subtotal condicional 18 × 0.75 = 13.5 UA_AC;
- seis candidatos adicionales correctamente excluidos;
- coherencia entre CSV, registro de supuestos y decisiones.
Escribe QA_INVENTORY_ACS_REV02_TO_REV03.md con discrepancias concretas y líneas/IDs. No cambies archivos fuente.”

## 3. Claude Auxiliar 2 — cerrar topología y corredores verticales

“Continúa desde AUDIT_CLAUDE_TOPOLOGY_REV01; no repitas el inventario. Tu tarea es pasar de T1/T2 conceptuales a una evaluación espacial con los planos reales. Inspecciona S-B, S-C y S-D en los seis niveles, su continuidad, tamaño, accesibilidad y obstrucciones. Verifica si hay espacios técnicos reales y descarta expresamente el rectángulo ‘libre’ del Basement porque contiene vehículos y un contorno no identificado. Compara T1 y T2 mediante una matriz de criterios geométricos; propone una alternativa preferida solo si tiene evidencia suficiente. No declares que una X es shaft sin comprobar función. No selecciones equipos por conveniencia. Produce DECISION_TOPOLOGY_ACS_REV03.md e incluye capturas/recortes anotados y coordenadas solo cuando se midan desde la base CAD verificada.”

## 4. Claude Auxiliar 3 — protocolo y QA de segmentos

“Lee CAD_SEGMENTS_AC_REV01.csv, validate_acs_csv.py, test_validate_acs_csv.py y CHECKLIST_QA_BALANCES_ACS_REV00.md. No inventes filas de tuberías ni uses datos TEST como construcción. Define el protocolo de extracción CAD: identificador único, sentido del sistema, nodo inicial/final, longitud, cotas, accesorios, campos bloqueantes y criterios de conectividad. Prepara pruebas que detecten ID duplicado, nodo huérfano, longitud nula/negativa, sistema inválido, unidades no documentadas y campos críticos ausentes. Guarda QA_PROTOCOL_SEGMENTS_ACS_REV01.md. Cuando Autodesk entregue el CSV real, audita ese archivo concreto y no una muestra sintética.”

## 5. Claude Principal — revisión gráfica después de 21:20

“Usa AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md como especificación ya elaborada. No repitas el estudio de referencias 2025. Abre la copia real DSTF_JOSE_PENALBA_ACS_REV03_WORKING.dwg y revisa la implementación: capas ACS, linetypes, LTSCALE, lineweights, legibilidad, layouts y prueba PDF 1:50. Comprueba que el retorno se distinga del agua fría y de proyecciones arquitectónicas también en escala de grises. Comprueba que supuestos y candidatos no se representen como instalaciones verificadas. Devuelve cambios concretos y QA_GRAPHICS_REV03_ACS.md. No dibujes ni dimensione tuberías por tu cuenta sin coordinar con Autodesk MCP.”

## 6. Gemini — trazabilidad método del curso a Excel

“Usa el archivo real DSTF-03-04.pdf y la matriz literal de las páginas 32–52 que ya auditaste. Construye una matriz input → fuente/página → unidad → fórmula → variable de salida → datos requeridos → estado. Prioriza pp.34–37 y 44–49. Debes distinguir demanda diaria, UA_AC, WSFU externo, pérdida térmica Qc, caudal de recirculación Qrec, pérdida hidráulica y bomba. Verifica dimensionalmente M/rho y el factor 3600. No uses WSFU como L/s o Qrec. Señala la ambigüedad de la tabla p.35 y el denominador del balance del 2% en p.48. Guarda MATRIX_INPUTS_EQUATIONS_ACS_REV01.md; no edites el Excel.”

## 7. Grok — red-team técnico post-topología

“Revisa la topología T1/T2 seleccionada y los datos CAD que entregue Autodesk. Busca contradicciones, circuitos incompletos, retorno mal conectado, cargas excluidas, confusión entre WSFU y UA_AC, unidades inconsistentes, pérdida térmica por segmento sin aislamiento/material, uso incorrecto del límite ΔT≤10°F y selección de bomba que no corresponda al retorno. No repitas conclusiones de REV01 si no hay nueva evidencia. Devuelve REDTEAM_TOPOLOGY_BALANCES_ACS_REV01.md con cada hallazgo clasificado como bloqueante, mayor o menor.”

## 8. Copilot — validación del repositorio y workbook

“Lee QA_REPO_AUTOMATION_ACS_REV01.md y el validador/test actuales. Revisa que los CSV de terminales y segmentos tengan columnas y tipos consistentes, que el libro Excel tenga 11 hojas separadas, fórmulas activas y métodos WSFU/UA_AC independientes. Ejecuta las pruebas reales y adjunta salida. No completes celdas con datos de diseño no confirmados, no cambies fuentes y no hagas commit.”

## 9. ChatGPT — integración

ChatGPT integra únicamente cuando:
- el DWG de trabajo existe y se puede abrir;
- las unidades están verificadas;
- hay salida de CAD con puntos terminales y/o segmentos reales;
- Auxiliar 3 valida estructura y conectividad;
- Gemini confirma la trazabilidad metodológica;
- Grok revisa el diseño con los datos nuevos;
- Claude Principal cierra QA gráfica.

El Excel de 11 hojas debe separar INPUTS, INVENTORY, WSFU, UA_AC, CAD_SEGMENTS, HEAT_LOSS, RECIRC_FLOW, HYDRAULIC_BALANCE, PUMP_SELECTION y QA. El PDF se actualiza solo con resultados trazables y conserva PRELIMINAR / NO APTA PARA CONSTRUCCIÓN mientras existan datos bloqueantes.

## 10. Orden temporal de ejecución

1. Ahora: sincronizar la orden maestra; Autodesk MCP ejecuta CAD-01A/B/C; Auxiliares 1 y 2 trabajan en paralelo sobre sus revisiones focalizadas; Auxiliar 3 prepara QA.
2. A continuación: revisar los productos CAD y seleccionar T1/T2 con evidencia; iniciar CAD-01E solo tras aceptar base, ruta vertical y terminales.
3. Desde 21:20: Claude Principal revisa el DWG y el PDF de prueba reales.
4. Después de recibir segmentos: Gemini verifica mapeo de cálculo; Grok hace red-team; Auxiliar 3 y Copilot ejecutan QA; ChatGPT integra Excel/PDF.
