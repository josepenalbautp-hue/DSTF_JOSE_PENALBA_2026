# ORDEN AUTODESK ASSISTANT — TAREA REV02: RECONCILIACIÓN Y ARCHIVOS

Proyecto: DSTF_JOSE_PENALBA_2026  
Workspace local: raíz del repositorio abierta en VS Code.  
DWG a auditar: \`01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg\`.

## Objetivo

No entregar otro informe solamente conversacional. Debes crear los archivos en el workspace y verificar físicamente que existen. Tu primera tarea es comparar el DWG con los seis PDF REV02. No dibujes ni dimensionas hasta resolver esa puerta.

## Archivos de lectura obligatoria

- \`05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV00.md\`
- \`05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV01.md\`
- \`05_AUDITS/CHATGPT/QA_AUTODESK_ASSISTANT_ACS_AND_IPC_REV00.md\`
- \`05_AUDITS/CONSOLIDATED/PLAN_CAD_RECIRCULACION_REV00.md\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`
- \`07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md\`
- Los seis archivos en \`02_EXPORTACIONES/PDF/*_FLOOR_PLAN_REV02.pdf\`.

## Fase A — confirmar el workspace y la evidencia

1. Confirma raíz, estado Git y acceso real a los archivos. No declares que un PDF no está disponible sin comprobar la ruta local.
2. Confirma documento activo y ruta mediante MCP \`get_document_info\`.
3. Lee variables y capas mediante \`get_drawing_variables\` y \`get_layers\`.
4. La lista LAV-2 ya reporta 10 en Segundo y 10 en Tercero. No repitas el escaneo global sin causa. Conserva el query/resultado que sustenta conteo y coordenadas.
5. El handle 30F3 es una instancia; la repetición en REV00 fue transcripción. No reintroduzcas 11.

## Fase B — comparación DWG–PDF REV02

Para cada nivel, compara al menos: orientación, distribución de habitaciones/recintos, muros principales, escaleras/elevadores, núcleos sanitarios, puertas, ejes/cotas disponibles y cambios visibles. Genera una matriz con columnas:
\`Nivel | característica comparada | PDF REV02 | DWG | coincide/no coincide/no verificable | evidencia/página | observación\`.

No afirmes identidad binaria entre PDF y DWG: establece correspondencia arquitectónica y sus límites. Si no puedes abrir los PDF, registra la limitación exacta y detente. No digas que Fase B está completa.

Crea:
- \`05_AUDITS/AUTODESK ASSISTANT/COMPARACION_DWG_REV02_REV01.md\`

## Fase C — decisión de base

Emite una recomendación explícita entre:
A) MCP_TEST corresponde suficientemente a REV02 para copia de trabajo;
B) existe otro DWG que debe localizarse;
C) no existe DWG equivalente y se requiere autorización expresa para usar MCP_TEST con discrepancias registradas.

No avances automáticamente a Fases D/E si la comparación no es concluyente. Deja una casilla de decisión del proyectista; no la respondas en su nombre.

## Fase D — solo si el proyectista ha autorizado la base

1. Crear copia independiente en \`01_CAD/REV03_ACS/DSTF_JOSE_PENALBA_REV03_ACS.dwg\`. Nunca modificar original ni MCP_TEST.
2. Antes de cambiar variables, guardar copia de seguridad y registrar valor inicial.
3. En la copia solamente, establecer INSUNITS=6 si se confirma que 1 unidad de dibujo equivale a 1 m. No ejecutar SCALE. Verificar una puerta de 0.9000 antes y después.
4. Crear capas separadas para suministro ACS, ACS-RETORNO, duchas supuesto, equipos, válvulas y anotaciones; no reutilizar agua fría.
5. No insertar ducha en coordenadas estimadas sin revisar el PDF y validar el recinto. Rotular cada una \`SUPUESTO A-ACS-002 — NO EN CAD ORIGINAL\`.
6. No seleccionar ubicación definitiva del calentador/bomba/tanque sin evidencia. Mostrar alternativas y conflictos.
7. Mantener Segundo y Tercero diferenciados.

## Entregables exigidos

- \`05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV02.md\`
- \`05_AUDITS/AUTODESK ASSISTANT/COMPARACION_DWG_REV02_REV01.md\`
- Si Fase D es autorizada: DWG REV03_ACS, PDFs de las plantas intervenidas y \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01.csv\`.
- Capturas o logs de unidades, capas, conteos y mediciones.
- Registro de incidencias sin resolver.

## Verificación de escritura

Al terminar, muestra:
- rutas completas;
- resultado de Test-Path y tamaño de cada archivo;
- \`git status --short\`;
- resumen de qué fases se ejecutaron y cuáles siguen bloqueadas.

No marques como creado ningún DWG/PDF/CSV que no puedas abrir desde el workspace. Si no tienes permisos de escritura, dilo literalmente y no simules entregables.
