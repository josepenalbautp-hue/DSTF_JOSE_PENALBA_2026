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
| Gemini | Auditar literalmente DSTF-03-04 páginas 32–52 | `05_AUDITS/GEMINI/auditor_a_literal_dstf_03_04_p_ginas_32_52.md` |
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


## Actualización de ejecución — verificada en GitHub, 2026-12-05

### Archivos ya registrados en `main`

- Autodesk Assistant: auditoría REV02 y matriz DWG–PDF parcial (transcripciones creadas por ChatGPT a partir del contenido entregado; no fueron escritas por la sesión Autodesk).
- Claude Auxiliar 2: `AUDIT_CLAUDE_TOPOLOGY_REV01.md` — topología conceptual, sin trazado ni equipos definitivos.
- Claude Auxiliar 3: `CHECKLIST_QA_BALANCES_ACS_REV00.md` — checklist preparatorio; no hay balance numérico.
- Gemini: `GEMINI/auditor_a_literal_dstf_03_04_p_ginas_32_52.md`.
- Grok: `GROK/REVIEW_GROK_ACS_REV01.md`.
- Copilot: informe QA, validador y pruebas unitarias en `06_AUTOMATION/COPILOT/`.
- CSV `CAD_SEGMENTS_AC_REV01.csv` existe como plantilla con encabezado y 0 registros.

### Archivos que siguen pendientes en el repositorio

- Claude Principal: `AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md`.
- Claude Auxiliar 1: `AUDIT_CLAUDE_INVENTORY_REV01.md`.

El usuario reporta que Principal y Auxiliar 1 estarán temporalmente disponibles a partir de las 4:10 p. m.; no se consideran entregados hasta que sus archivos aparezcan en `main`.

### Hallazgos de control actualizados

- La repetición de `30F3` quedó resuelta como error de transcripción en Autodesk REV01: el informe reporta una entidad para ese handle y 10 LAV-2 en Second y 10 en Third. La asignación de cada LAV-2 a recinto/habitación sigue pendiente.
- El informe de Claude Auxiliar 2 indica que sus DXF REV02/REV02A no tienen los hashes de auditorías previas; aunque sus entidades LINE, INSERT y LWPOLYLINE son idénticas entre sí, su equivalencia con el DWG vigente no está demostrada.
- Los seis PDF REV02 existen, pero la comparación geométrica MCP_TEST–PDF no está completada.
- Los directorios REV03 CAD/PDF contienen solo `.gitkeep`; no hay red ACS trazada ni segmentos medidos.
- No existe aún Excel activo de balances ni informe PDF final.

No elevar el avance global del 30% por la incorporación de auditorías documentales. No inventar datos ni tratar topología conceptual como trazado CAD.

## Addendum de auditoría CAD e inventario — 2026-12-05

Se detectaron auditorías Claude previas que deben considerarse en la secuencia:
- AUDIT_CLAUDE_REV02_CURRENT_DWG.md + INVENTARIO_ARTEFACTOS_REV02.csv: 71 registros y mapeo B01–B10 por planta; incluye 22 LAV-2 en todo el edificio (Ground 1, First 1, Second 10, Third 10). El informe se basa en DXF, no en lectura directa del DWG, y declara PDF First/Second/Third no contrastados visualmente en esa pasada.
- AUDIT_CLAUDE_REV02_DXF0329.md + INVENTARIO_ARTEFACTOS_REV02_DXF0329.csv: informe anterior para DXF de las 03:29, 73 registros. Reporta superposición visual de seis PDF y concordancia de bloques 21/21 en Second y Third; no cubre DWG de las 11:23 ni REV02A.
- Ambos informes atribuyen el mismo SHA DXF a40c12ab…5fb5 y tamaño 6,333,881 B, pero informan horas 03:29 y 20:29. La fecha/hora debe reconciliarse con Get-FileHash y Get-Item en la copia local.
- Los PDFs montados en el entorno ChatGPT difieren en tamaño de los PDFs en GitHub. No deben mezclarse como si fueran la misma exportación.

El inventario ACS se amplió a 46 registros, añadiendo Ground LAV-2 handle 330D y First LAV-2 handle 302C como candidatos excluidos. No se asigna demanda ni UA_AC a dichos puntos.

## Addendum de ejecución CAD-01 — 2026-12-05

La fase de auditorías generales se considera suficientemente madura para iniciar producción CAD controlada. Las órdenes iniciales quedan subordinadas a estos dos documentos operativos:

- 01_EJECUCION_CAD_ACS_REV03_STAGE1.md — pasos de CAD-01A a CAD-01E, entregables y criterios de aceptación.
- 02_PROMPTS_EJECUCION_MULTI_IA_REV03.md — prompts individuales y secuencia de trabajo para Autodesk MCP, Claude Principal/Auxiliares 1–3, Gemini, Grok, Copilot y ChatGPT.

Cambios integrados en el registro del proyecto:
- Inventario ACS permanece en 46 registros.
- 20 duchas A-ACS-002 se mantienen como supuestos autorizados; B08 de Second y Third no tiene zona húmeda visible y no recibe coordenada física inventada.
- LAV-2 B08 (handles 30CD y 3587) se reclasifican como candidatos excluidos del subtotal privado.
- 18 LAV-2 ligados a recintos de habitación mantienen uso privado inferido; subtotal condicional = 13.5 UA_AC.
- Se creó ACS_TERMINAL_COORDS_REV00.csv como plantilla vacía para coordenadas leídas directamente del DWG.
- CAD_SEGMENTS_AC_REV01.csv sigue con 0 tramos medidos; no hay todavía red ACS trazada ni balances reales.

Issue de seguimiento: https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026/issues/1

**Estado de ejecución:** órdenes y controles publicados; CAD-01A/B/C pendientes de operación real en AutoCAD/MCP. No afirmar que REV03 está dibujado ni aumentar el porcentaje global DSTF hasta recibir DWG, mediciones y QA aceptados.
