# CLAUDE AUXILIAR 3 — PREPARACIÓN DE QA PARA BALANCES ACS

**Estado:** preparación solamente. No iniciar cálculos finales hasta recibir \`CAD_SEGMENTS_AC_REV01.csv\` o una revisión posterior con longitudes y cotas verificadas.

## Lee

- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BASE_DISENO_AGUA_CALIENTE.md\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV00.csv\`
- \`04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf\`, especialmente pp.32–52.
- \`05_AUDITS/CHATGPT/QA_AUTODESK_ASSISTANT_ACS_AND_IPC_REV00.md\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`
- \`07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md\`.

## Tareas actuales

1. Crear checklist independiente para auditar unidades, caudales de consumo, demanda simultánea, temperatura de suministro/retorno, pérdidas térmicas, caudal de recirculación, balance por ramal, pérdidas de carga, punto crítico y bomba.
2. Incorporar controles dimensionales y conversiones explícitas, especialmente \`Qrec (L/s) = M/(2.204 × 3600)\` cuando M esté expresado en lbm/h.
3. Comprobar que WSFU no se convierta directamente a L/s ni se use como caudal de recirculación.
4. Separar método UA_AC del curso y WSFU del IPC externo; no sumarlos.
5. Preparar plantilla de observaciones: dato de entrada, unidad, fuente, ecuación, resultado, prueba de orden de magnitud y estado.
6. No crear resultados numéricos ficticios ni cerrar el balance antes de recibir CSV medido.

## Archivo obligatorio

Escribe \`05_AUDITS/CLAUDE/CHECKLIST_QA_BALANCES_ACS_REV00.md\`. Debe quedar claramente marcado **PENDIENTE DE DATOS CAD**. Comprueba existencia/tamaño y \`git status --short\`. Cuando llegue el CSV medido, espera una nueva instrucción para auditar el Excel.
