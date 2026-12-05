# CLAUDE AUXILIAR 1 — RECONCILIACIÓN DEL INVENTARIO ENTRE PLANTAS

## Objetivo

Auditar el inventario sanitario de Segundo y Tercero, identificar diferencias reales y resolver si las 20 habitaciones/baños y los supuestos puntos terminales están correctamente asociados. Esta tarea es comparativa, no de dimensionamiento.

## Lee primero

- \`05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV01.md\`
- Los PDF \`SECOND_FLOOR_PLAN_REV02.pdf\` y \`THIRD_FLOOR_PLAN_REV02.pdf\` en \`02_EXPORTACIONES/PDF/\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/INVENTARIO_PUNTOS_AC.csv\`
- Las auditorías previas de Claude en \`05_AUDITS/CLAUDE/\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`.

## Tareas

1. Inspecciona ambos PDF página por página y compáralos con las listas de handles reportadas.
2. Verifica la asignación de cada LAV-2 a recinto/baño, habitación y planta. No uses proximidad a camas como sustituto de lectura de recintos.
3. Valida el conteo reportado: Segundo 10 LAV-2; Tercero 10 LAV-2. Handle 30F3 una sola vez.
4. Investiga la diferencia reportada del bloque anónimo \`A$C1E3A252D\` (Second=5, Third=4), sin inferir su función por el nombre anónimo.
5. Distingue en tablas: bloque CAD verificado, elemento visible en PDF, supuesto autorizado A-ACS-002, elemento pendiente.
6. Para las 20 duchas, confirma si cada habitación tiene espacio sanitario apropiado en PDF; no asignes coordenadas CAD definitivas si no existe escala/cota suficiente.
7. Señala lavamanos públicos y puntos de cocina/lavadero como candidatos, no como demanda confirmada.

## Archivo obligatorio

Escribe \`05_AUDITS/CLAUDE/AUDIT_CLAUDE_INVENTORY_REV01.md\`.

Debe incluir tabla por nivel, discrepancias, evidencia por PDF/página y conclusión. Si no puede comprobarse un dato, escribe NO VERIFICABLE. No alteres el CSV maestro ni otras auditorías. Verifica existencia/tamaño y entrega \`git status --short\`. No basta con una respuesta de chat.
