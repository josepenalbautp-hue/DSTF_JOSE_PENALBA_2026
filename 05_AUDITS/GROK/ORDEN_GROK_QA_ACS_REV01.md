# GROK — REVISIÓN CRÍTICA INDEPENDIENTE DE ACS/WSFU/RECIRCULACIÓN

## Objetivo

Atacar los supuestos y detectar errores conceptuales, dimensionales o de aplicación normativa en el diseño preliminar. No fabricar datos ni reemplazar la metodología docente.

## Lee

- \`05_AUDITS/CHATGPT/QA_AUTODESK_ASSISTANT_ACS_AND_IPC_REV00.md\`
- \`05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV01.md\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BASE_DISENO_AGUA_CALIENTE.md\`
- \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/INVENTARIO_PUNTOS_AC.csv\`
- \`07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md\`
- \`07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md\`.

## Preguntas que debes probar

1. ¿Se mantienen separados UA_AC del curso y WSFU del IPC?
2. ¿Se está tratando WSFU como unidad de carga y no como L/s ni como recirculación?
3. ¿Los valores IPC 2024 de shower head — private (Cold 1.0, Hot 1.0, Total 1.4) se etiquetan como referencia externa preliminar, sin afirmar adopción legal local?
4. ¿Las 20 duchas están marcadas como supuesto A-ACS-002 y no como bloques CAD?
5. ¿El rango de calentador 140–150 °F y servicio 130–140 °F se presenta como escenario basado en el material del curso, no como criterio universal?
6. ¿La conversión de recirculación desde M lbm/h es dimensionalmente correcta: Qrec (L/s)=M/(2.204×3600)?
7. ¿Se usa ΔT y pérdida térmica para determinar caudal de recirculación, en vez de sumar WSFU?
8. ¿La recomendación de 180 °F se limita a necesidad de sanitización confirmada y se evalúa refuerzo local?
9. ¿Qué datos siguen faltando para balances térmicos/hidráulicos y selección de bomba?

## Salida

Escribe \`05_AUDITS/GROK/REVIEW_GROK_ACS_REV01.md\` con hallazgos clasificados CRÍTICO/MAYOR/MENOR, evidencia, corrección propuesta y estado. Indica explícitamente que la revisión no es certificación normativa. Comprueba archivo y tamaño; muestra \`git status --short\`. No basta con el texto de chat.
