# PROTOCOLO DE AUDITORÍA MULTI-IA — DSTF

| Herramienta | Alcance no duplicado | Archivo de salida |
|---|---|---|
| Autodesk Assistant | Estado CAD y preparación del dibujo de trabajo ACS | AUDIT_CAD_ACS_REV00.md |
| Gemini | Extracción literal de DSTF-03-04 pp.32–52 | AUDIT_GEMINI_DSTF0304_ACS.md |
| Claude | Organización CAD a partir de referencias 2025 | AUDIT_CLAUDE_CAD_SUPPORT_2025.md |
| Grok | Revisión crítica independiente de ecuaciones y supuestos | REVIEW_GROK_ACS_REV00.md |
| ChatGPT | Integración, trazabilidad, Excel y reporte | 05_AUDITS/CHATGPT/ |
| Copilot | Automatización, pruebas y control de versiones | 06_AUTOMATION/ |

## Reglas
1. Leer ASSUMPTIONS_REGISTER.md y DESIGN_DECISIONS.md antes de proponer cambios.
2. No modificar originales ni resultados de otra IA sin revisión.
3. Citar archivo y página; separar VERIFICADO EN FUENTE, VERIFICADO EN CAD, SUPUESTO AUTORIZADO, INFERENCIA y PENDIENTE.
4. No inventar longitudes, cotas, caudales, diámetros, temperatura, niveles o localización de equipos.
5. Las salidas de IA son auditorías, no decisiones automáticas. Solo los cambios aceptados se consolidan.
