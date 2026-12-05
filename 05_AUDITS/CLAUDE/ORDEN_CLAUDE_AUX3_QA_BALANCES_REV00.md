# CLAUDE AUXILIAR 3 — QA DE BALANCES ACS

## Estado del trabajo

El archivo \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01.csv\` existe como **plantilla header-only con 0 tramos medidos**. Su estado está explicado en \`CAD_SEGMENTS_AC_REV01_STATUS.md\`.

Esto permite iniciar ahora la preparación del checklist, pero **no** permite auditar balances numéricos ni calcular pérdidas reales.

## Lee

- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BASE_DISENO_AGUA_CALIENTE.md\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV00.csv\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01.csv\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01_STATUS.md\`
- \`04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf\`, especialmente pp.32–52.
- \`05_AUDITS/CHATGPT/QA_AUTODESK_ASSISTANT_ACS_AND_IPC_REV00.md\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`
- \`07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md\`.

## Tarea inmediata — puede ejecutarse ahora

1. Preparar checklist independiente para auditar unidades, caudales de consumo, demanda simultánea, temperaturas de suministro/retorno, pérdidas térmicas, caudal de recirculación, balance por ramal, pérdidas de carga, punto crítico y bomba.
2. Incorporar controles dimensionales y conversiones explícitas. En particular, si M está en lbm/h y rho=2.204 lbm/L:
   \`Qrec (L/s) = M / (2.204 × 3600)\`.
3. Verificar que WSFU no se convierta directamente a L/s ni se use como caudal de recirculación.
4. Mantener separado el método UA_AC del curso y el método externo IPC WSFU. No sumarlos.
5. Preparar una matriz QA: entrada, unidad, fuente, ecuación, resultado, prueba de orden de magnitud, estado y observación.
6. Revisar el esquema CSV, IDs únicos, longitud positiva, cotas, nodos, accesorios, propiedades de tubería y estados de verificación.
7. No crear resultados numéricos de proyecto ni completar las filas de segmentos.

## Tarea bloqueada — esperar datos CAD reales

No ejecutar balances térmicos/hidráulicos finales, selección de bomba ni optimización de balance hasta recibir una revisión del CSV con registros medidos, nodos, accesorios, cotas, material y aislamiento verificados.

Se permiten datos sintéticos solo para probar fórmulas/importadores en archivos de prueba separados, identificados inequívocamente como TEST. No mezclar pruebas con el archivo de ingeniería.

## Archivo obligatorio

Escribe \`05_AUDITS/CLAUDE/CHECKLIST_QA_BALANCES_ACS_REV00.md\`. Debe estar marcado **QA PREPARATORIO — PENDIENTE DE DATOS CAD**.

Comprueba que el archivo existe, informa tamaño y muestra \`git status --short\`. No basta con responder en el chat.
