# COORDINACIÓN MULTI-IA — ACS REV01

Repositorio: https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026  
Rama objetivo: `main`  
Prioridad: reconciliar REV02 y preparar documentación trazable para el dibujo CAD de ACS.

## Regla de ejecución obligatoria

Cada asistente debe trabajar con la carpeta local del repositorio abierta como workspace en VS Code. No basta con contestar en el chat. Debe escribir físicamente sus entregables en la ruta indicada y comprobar que existen.

Antes de editar:
1. Confirmar la raíz con `git rev-parse --show-toplevel`.
2. Ejecutar `git status --short`. No sobrescribir cambios locales del usuario.
3. Sincronizar con `git pull --ff-only` solo si el árbol está limpio.
4. Leer `07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md` y `07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md`.

Después:
1. Guardar los archivos solicitados en sus rutas.
2. Comprobarlos con `Test-Path` y `Get-Item` (PowerShell), o equivalente.
3. Informar ruta, tamaño, fecha y resumen.
4. Mostrar `git status --short`.
5. No hacer commits ni push concurrentes. Los archivos de cada agente se revisarán e integrarán en un solo commit coordinado. No sobrescribir archivos que ya existan sin leerlos y conservar su historial.

Si el asistente no tiene permiso de escritura en el workspace, debe declarar literalmente **NO PUDE ESCRIBIR EN EL REPOSITORIO** y entregar el contenido listo para guardar. Está prohibido afirmar que un archivo fue creado si no se comprobó su existencia.

## Estado técnico conocido

- REV01 reporta 10 bloques LAV-2 en Segundo y 10 en Tercero; 30F3 es único. Ver `05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV01.md`.
- La equivalencia entre MCP_TEST.dwg y los seis PDF REV02 continúa sin demostrarse.
- INSUNITS reportado = Inches; geometría interpretada como metros. No escalar geometría.
- Las 20 duchas son supuesto autorizado A-ACS-002, no geometría del DWG.
- WSFU (método IPC externo preliminar) y UA_AC (método del curso) deben mantenerse como métodos separados.
- Recirculación se calcula a partir de pérdidas térmicas y ΔT, no sumando WSFU.
- No seleccionar diámetros, bomba, calentador ni longitudes hasta tener trazado y datos medidos.
- No elevar el avance global desde 30% hasta verificar producción MEP.

## Asignación de tareas

| Herramienta | Orden | Archivo requerido |
|---|---|---|
| Autodesk Assistant | Reconciliar DWG/PDF y crear copia de trabajo solo tras superar la puerta REV02 | `05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV02.md`, DWG/PDF/CSV según alcance |
| Claude Principal | Coordinar revisión de criterios gráficos 2025 y elaborar especificación gráfica MEP/ACS | `05_AUDITS/CLAUDE/AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md` |
| Claude Auxiliar 1 | Comparar inventario y diferencias arquitectónicas Segundo/Tercero | `05_AUDITS/CLAUDE/AUDIT_CLAUDE_INVENTORY_REV01.md` |
| Claude Auxiliar 2 | Revisar topología preliminar y opciones de cuartos técnicos con planos; sin dibujar ni dimensionar | `05_AUDITS/CLAUDE/AUDIT_CLAUDE_TOPOLOGY_REV01.md` |
| Claude Auxiliar 3 | Preparar checklist de QA para balances; esperar CSV de segmentos para auditar números | `05_AUDITS/CLAUDE/CHECKLIST_QA_BALANCES_ACS_REV00.md` |
| Gemini | Auditar literalmente DSTF-03-04 páginas 32–52 | `05_AUDITS/GEMINI/AUDIT_GEMINI_DSTF0304_ACS_REV01.md` |
| Grok | Revisar WSFU, hipótesis, unidades y ecuaciones sin sustituir el método del profesor | `05_AUDITS/GROK/REVIEW_GROK_ACS_REV01.md` |
| Copilot | Verificar estructura, CSV, validaciones y automatización; no fabricar longitudes | `06_AUTOMATION/COPILOT/QA_REPO_AUTOMATION_ACS_REV01.md` |
| ChatGPT | Integrar fuentes; construir Excel/PDF cuando reciba CAD medido y auditorías | `05_AUDITS/CHATGPT/PLAN_INTEGRACION_EXCEL_PDF_ACS_REV01.md` |

## Secuencia y puertas de control

**Puerta 1 — REV02:** Autodesk Assistant y Claude Auxiliar 1 comparan niveles, geometría y conteos con los seis PDF. El proyectista decide si MCP_TEST es base válida. No crear REV03 definitiva sin decisión registrada.

**Puerta 2 — CAD medible:** copia de trabajo, unidades probadas, puntos terminales diferenciados, recorridos de ida y retorno, nodos, cotas y accesorios; PDF por nivel y CSV de segmentos.

**Puerta 3 — balances:** obtener cargas, demanda, pérdidas térmicas, caudal de recirculación, pérdidas hidráulicas y bomba según DSTF-03-04. Claude Auxiliar 3 audita los cálculos independientes.

**Puerta 4 — entrega:** Excel con celdas de entrada y fórmulas, memoria PDF con fuentes/hipótesis/resultados y control de revisión.

## Criterio de aceptación común

Un trabajo solo cuenta como terminado si: (a) el archivo existe en la ruta indicada; (b) se puede abrir; (c) contiene datos trazables a fuente/CAD/supuesto; (d) no contiene magnitudes inventadas; y (e) el agente presenta una lista de comprobación. Chat output, capas vacías, capturas aisladas o archivos vacíos no son entregables técnicos.


## Actualización de ejecución — 2026-12-05

### Hecho y registrado en GitHub

- `05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV02.md`
- `05_AUDITS/AUTODESK ASSISTANT/COMPARACION_DWG_REV02_REV01.md`
- `03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01.csv` — solo encabezado, 0 filas de segmentos medidos.
- `03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01_STATUS.md` — explica el estado de plantilla.
- Orden de Claude Auxiliar 3 actualizada: preparar checklist ahora, esperar CSV con registros medidos para QA numérico.

### Salidas que siguen pendientes de importación

- Gemini: archivo local del usuario `05_AUDITS/GEMINI/auditor_a_literal_dstf_03_04_p_ginas_32_52.md`. No está todavía en este repositorio.
- Grok: archivo local del usuario `05_AUDITS/GROK/REVIEW_GROK_ACS_REV01.md`. No está todavía en este repositorio.

Para registrar estos dos resultados se requiere importar los archivos originales; no reconstruirlos a partir de resúmenes del chat.

### Estado CAD

La matriz DWG–PDF sigue con 0 filas comparadas contra PDF dentro del informe Autodesk Assistant. No declarar REV02 reconciliada. No crear geometría ficticia ni completar el CSV de segmentos con valores estimados.
