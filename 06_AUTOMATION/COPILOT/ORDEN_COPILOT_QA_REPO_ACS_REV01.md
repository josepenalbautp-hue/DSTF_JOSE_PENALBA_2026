# COPILOT — CONTROL DEL REPOSITORIO Y AUTOMATIZACIÓN ACS

## Objetivo

Preparar validaciones reproducibles para el paquete ACS sin inventar datos ni editar la arquitectura. Trabaja en el workspace local con la raíz Git correcta.

## Lee

- \`.github/copilot-instructions.md\`
- \`05_AUDITS/WORK_ORDERS/00_COORDINACION_MULTI_IA_REV01.md\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/README.md\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/INVENTARIO_PUNTOS_AC.csv\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV00.csv\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`
- \`07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md\`.

## Trabajo

1. Audita el árbol del repositorio y verifica que los archivos referenciados existan.
2. Prepara validación CSV: encabezados, IDs únicos, unidades, longitudes positivas, elevaciones, nodos existentes, tipo de dato y clasificación CAD_VERIFICADO/SUPUESTO/PENDIENTE.
3. Revisa que el inventario de 20 duchas mantenga \`A-ACS-002\` y no parezca extraído del CAD.
4. Comprueba duplicados en handles y evita eliminar filas automáticamente.
5. Prepara scripts de QA sin ejecutar cálculos hidráulicos ni térmicos con segmentos vacíos o datos inventados.
6. Si creas scripts, agrega instrucciones de uso, requisitos y casos de prueba pequeños con datos sintéticos claramente identificados como TEST.
7. No modifiques los DWG, los PDF fuente ni los resultados de otras IAs.

## Archivos obligatorios

- \`06_AUTOMATION/COPILOT/QA_REPO_AUTOMATION_ACS_REV01.md\`
- Scripts de validación solo si son útiles y están probados.

Debe constar qué se revisó y qué no. Comprueba que cada archivo existe, tamaño, resultado de pruebas y \`git status --short\`. No basta con contestar en el chat.
