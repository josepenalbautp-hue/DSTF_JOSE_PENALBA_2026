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
| Gemini | Extracción literal DSTF-03-04 pp.32–52 | `GEMINI/ORDEN_GEMINI_DSTF0304_ACS_REV01.md` | `GEMINI/AUDIT_GEMINI_DSTF0304_ACS_REV01.md` |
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


## Estado de las entregas recibidas — 2026-12-05

| Agente | Estado actual |
|---|---|
| Autodesk Assistant | `AUDIT_CAD_ACS_REV02.md` y `COMPARACION_DWG_REV02_REV01.md` ya están registrados. La comparación PDF sigue incompleta; no hay DWG REV03 ni CSV medido. |
| Gemini | El usuario descargó el informe en su equipo. El archivo fuente todavía no fue importado a este repositorio; se requiere recibir el archivo para incorporarlo sin reconstruirlo desde un resumen. |
| Grok | El usuario descargó `REVIEW_GROK_ACS_REV01.md` en su equipo. El archivo fuente todavía no fue importado a este repositorio; se requiere recibir el archivo para incorporarlo sin reconstruirlo desde un resumen. |
| Claude Auxiliar 3 | Puede preparar checklist QA ahora usando `CAD_SEGMENTS_AC_REV01.csv` (plantilla de encabezado con 0 tramos). La auditoría numérica permanece bloqueada hasta recibir mediciones reales. |
| Claude Principal y Auxiliares 1–2 | Según el usuario, temporalmente indisponibles hasta las 10:30 a. m. |
| Copilot | Su auditoría del repositorio/CSV es independiente y puede ejecutarse ahora. |
| ChatGPT | Integración final y Excel/PDF definitivos pendientes de CAD medido y auditorías fuente. |

Los informes locales de Gemini y Grok no deben marcarse como importados hasta recibir sus archivos originales y verificar su contenido.
