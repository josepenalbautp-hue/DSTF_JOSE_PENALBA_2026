# PROTOCOLO DE AUDITORÍA MULTI-IA — DSTF / ACS

Repositorio: https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026

## Órdenes y salidas

| Herramienta | Alcance | Orden | Archivo de salida |
|---|---|---|---|
| Autodesk Assistant | Reconciliación DWG–PDF REV02; copia de trabajo y geometría solo tras autorización | `AUTODESK ASSISTANT/ORDEN_AUTODESK_REV02_RECONCILIACION_Y_ARCHIVOS.md` | `AUDIT_CAD_ACS_REV02.md`, matriz de comparación y, si se autoriza, DWG/PDF/CSV |
| Claude Principal | Referencias gráficas 2025 y estándar gráfico MEP/ACS | `CLAUDE/ORDEN_CLAUDE_PRINCIPAL_CAD_GRAPHICS_REV01.md` | `CLAUDE/AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md` |
| Claude Auxiliar 1 | Inventario y diferencias entre Segundo/Tercero | `CLAUDE/ORDEN_CLAUDE_AUX1_INVENTARIO_REV01.md` | `CLAUDE/AUDIT_CLAUDE_INVENTORY_REV01.md` |
| Claude Auxiliar 2 | Topología conceptual y alternativas de equipos | `CLAUDE/ORDEN_CLAUDE_AUX2_TOPOLOGIA_REV01.md` | `CLAUDE/AUDIT_CLAUDE_TOPOLOGY_REV01.md` |
| Claude Auxiliar 3 | Preparar QA independiente y esperar segmentos CAD | `CLAUDE/ORDEN_CLAUDE_AUX3_QA_BALANCES_REV00.md` | `CLAUDE/CHECKLIST_QA_BALANCES_ACS_REV00.md` |
| Gemini | Extracción literal DSTF-03-04 pp.32–52 | `GEMINI/ORDEN_GEMINI_DSTF0304_ACS_REV01.md` | `GEMINI/auditor_a_literal_dstf_03_04_p_ginas_32_52.md` |
| Grok | QA de supuestos, WSFU y ecuaciones | `GROK/ORDEN_GROK_QA_ACS_REV01.md` | `GROK/REVIEW_GROK_ACS_REV01.md` |
| Copilot | QA de repositorio/CSV y automatización | `../06_AUTOMATION/COPILOT/ORDEN_COPILOT_QA_REPO_ACS_REV01.md` | `../06_AUTOMATION/COPILOT/QA_REPO_AUTOMATION_ACS_REV01.md` |
| ChatGPT | Integración, Excel activo e informe PDF cuando existan datos CAD medidos | `CHATGPT/PLAN_INTEGRACION_EXCEL_PDF_ACS_REV01.md` | Excel y memoria final, condicionados a CSV/planos validados |

## Regla de entrega obligatoria

Las órdenes exigen crear los archivos físicamente en el workspace local. Una respuesta en el chat no equivale a un entregable. Cada agente debe comprobar ruta, tamaño y `git status --short`. Si no tiene capacidad de escritura, debe declararlo; no debe afirmar que creó archivos.

No hacer commits/push simultáneos desde varios agentes. Revisar los cambios y consolidarlos en un solo commit.

## Reglas técnicas

1. Leer `07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md` y `DESIGN_DECISIONS.md` antes de proponer cambios.
2. No modificar originales ni resultados de otra IA sin revisión.
3. Citar archivo y página; distinguir VERIFICADO EN FUENTE, VERIFICADO EN CAD, SUPUESTO AUTORIZADO, INFERENCIA y PENDIENTE.
4. No inventar longitudes, cotas, caudales, diámetros, temperaturas, niveles ni localización de equipos.
5. WSFU e UA_AC son métodos diferentes: no se suman. WSFU no es L/s ni caudal de recirculación.
6. Las 20 duchas están autorizadas como supuesto A-ACS-002, no como geometría CAD original.
7. Autodesk Assistant REV01 reportó 10 LAV-2 en Segundo y 10 en Tercero; 30F3 es una sola entidad. La comparación con los PDF REV02 sigue PENDIENTE.
8. No seleccionar bomba ni diámetros hasta recibir segmentos CAD medidos, cotas, accesorios, material, aislamiento y condiciones de diseño.
9. Las salidas de IA son auditorías; las decisiones se consolidan después de revisión del proyectista.


## Estado de las entregas — verificación GitHub, 2026-12-05

| Agente | Estado en `main` |
|---|---|
| Autodesk Assistant | Se registraron `AUDIT_CAD_ACS_REV02.md` y `COMPARACION_DWG_REV02_REV01.md` a partir del contenido de chat entregado por el proyectista. Son transcripciones normalizadas, no archivos escritos por Autodesk Assistant. Fase PDF–DWG incompleta; no hay DWG REV03, planos ACS ni CSV medido. |
| Claude Principal | Informe `AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md` todavía no está en `main`. El usuario reporta indisponibilidad temporal hasta las 4:10 p. m. |
| Claude Auxiliar 1 | `AUDIT_CLAUDE_INVENTORY_REV01.md` todavía no está en `main`. Ya existen inventarios sanitarios Claude REV02 con mapeo B01–B10 derivado de DXF; falta la salida Aux1 que contraste explícitamente los PDF y las versiones DWG/REV02A. El usuario reporta disponibilidad a partir de las 4:10 p. m. |
| Claude Auxiliar 2 | `AUDIT_CLAUDE_TOPOLOGY_REV01.md` está en `main`. Es conceptual/preliminar; trabaja sobre DXF y PDF, declara discrepancias de hash en los DXF y no demuestra equivalencia del DWG MCP_TEST con REV02. No selecciona equipo ni autoriza trazado definitivo. |
| Claude Auxiliar 3 | `CHECKLIST_QA_BALANCES_ACS_REV00.md` está en `main` (23,398 bytes; 320 líneas con salto final). Es QA preparatorio, no balance numérico. También existe un informe separado de extracción DSTF-02 sobre ventilación sanitaria; no es un entregable ACS. |
| Gemini | `GEMINI/auditor_a_literal_dstf_03_04_p_ginas_32_52.md` está en `main` (31,829 bytes). Auditoría de fuente de curso; la sección externa debe mantenerse diferenciada del contenido literal. |
| Grok | `GROK/REVIEW_GROK_ACS_REV01.md` está en `main` (12,570 bytes). Revisión conceptual; declara expresamente que no es certificación normativa. |
| Copilot | Informe, `validate_acs_csv.py` y `test_validate_acs_csv.py` están en `main`. Copilot reporta 6/6 pruebas sintéticas y validación real PENDIENTE, 0 errores y 2 advertencias por CSV vacíos. ChatGPT revisó el código y anotó mejoras pendientes de conectividad y control de cotas. |
| ChatGPT | QA de integración documental y corrección de estados inconsistentes en curso. El Excel de balances y PDF final permanecen condicionados a datos CAD medidos y decisiones de diseño. |

### Estado CAD y datos

- `INVENTARIO_PUNTOS_AC.csv`: 46 registros de datos; 20 duchas como supuesto A-ACS-002, 20 lavamanos preliminares y 6 candidatos excluidos (incluye Ground LAV-2 handle 330D y First LAV-2 handle 302C); IDs únicos.
- `CAD_SEGMENTS_AC_REV00.csv` y `CAD_SEGMENTS_AC_REV01.csv`: solo encabezados, 0 tramos.
- `01_CAD/REV03_ACS/` y `02_EXPORTACIONES/PDF/REV03_ACS/`: solo `.gitkeep`.
- `BALANCES_RECIRCULACION_REV00.xlsx` y `INFORME_RECIRCULACION_ACS_REV00.pdf`: no creados.
- La duplicación textual de `30F3` quedó resuelta como error de transcripción en Autodesk REV01. Esto no cierra la comparación DWG–PDF ni el mapeo recinto–habitación.

## Auditorías sanitarias Claude REV02 previas — alcance y límites

- AUDIT_CLAUDE_REV02_CURRENT_DWG.md e INVENTARIO_ARTEFACTOS_REV02.csv: inventario asociado a DXF posterior, con 71 filas y 22 LAV-2 reportados (Ground 1, First 1, Second 10, Third 10). El informe indica que el DWG no fue legible en esa sesión y que First/Second/Third PDF no fueron contrastados visualmente en esa pasada.
- AUDIT_CLAUDE_REV02_DXF0329.md e INVENTARIO_ARTEFACTOS_REV02_DXF0329.csv: inventario anterior de DXF 03:29, 73 filas; reporta superposición visual de los seis PDF y concordancia de bloques de Second/Third. El propio informe excluye DWG de las 11:23 y REV02A.
- Ambos informes declaran el mismo SHA DXF a40c12ab…5fb5, pero informan tiempos de guardado distintos (03:29 y 20:29). Resolver con SHA-256 y metadatos locales.
- Los PDF montados en el entorno ChatGPT tienen tamaños distintos de los PDF que se encuentran en GitHub. No mezclar ambos juegos en la comparación.
