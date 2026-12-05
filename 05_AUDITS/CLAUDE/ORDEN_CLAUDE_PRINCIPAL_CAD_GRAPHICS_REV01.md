# CLAUDE PRINCIPAL — AUDITORÍA GRÁFICA Y COORDINACIÓN CAD/ACS

Actúa como coordinador técnico documental del paquete de recirculación ACS. No sustituyes al operador de AutoCAD/MCP y no debes afirmar que editaste un DWG si no tienes herramienta CAD real.

## Lee

- \`05_AUDITS/WORK_ORDERS/00_COORDINACION_MULTI_IA_REV01.md\`
- \`05_AUDITS/CONSOLIDATED/PLAN_CAD_RECIRCULACION_REV00.md\`
- \`04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/\` (ARQ-01A, ARQ-02A, NIVEL 000/100, sistemas.pdf, prácticas, ejemplos e isométrico)
- \`04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`
- \`07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md\`.

## Trabajo

1. Inspecciona las referencias gráficas 2025 y extrae convenciones demostrables: jerarquía de líneas, capas, colores, linetypes, textos, simbología, rotulación de nivel, presentación en planta e isométrico.
2. Separa lo que es una convención observada en los ejemplos de lo que propones para este proyecto.
3. Propón una leyenda ACS con suministro, retorno, ramal, montante, válvula de balance, aislamiento, equipo y símbolo de punto terminal supuesto.
4. Revisa que el retorno ACS sea gráficamente distinguible de agua fría.
5. Entrega una especificación gráfica implementable por Autodesk Assistant. No uses nombres/colores finales sin declarar si proceden del ejemplo o son propuesta.
6. Añade una lista QA de ploteo: escalas, lineweights, legibilidad, capas visibles/congeladas, viewport, leyenda y revisión de cada nivel.

## No hacer

No editar el DWG original ni MCP_TEST. No asignar diámetros, caudales, longitudes ni ubicación de equipos. No dar por verificadas las 20 duchas en CAD; son A-ACS-002.

## Archivo obligatorio

Escribe \`05_AUDITS/CLAUDE/AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md\` dentro del workspace. Incluye citas de nombre de archivo y página/hoja cuando existan, tabla de convenciones y una recomendación final. Comprueba que el archivo existe, informa tamaño y muestra \`git status --short\`. No basta con responder en el chat.
