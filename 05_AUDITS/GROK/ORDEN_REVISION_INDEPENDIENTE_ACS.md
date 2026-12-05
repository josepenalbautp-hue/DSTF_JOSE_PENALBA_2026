# ORDEN DE REVISION INDEPENDIENTE — GROK

## Alcance
Revision adversarial de:
- 03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BASE_DISENO_AGUA_CALIENTE.md
- 05_AUDITS/CHATGPT/AUDIT_CHATGPT_DSTF0304_ACS_REV00.md
- 07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md

No repetir extraccion de DSTF-03-04 ni dibujar CAD. Buscar errores y supuestos ocultos.

## Pruebas
1. Dimensionalidad de ecuaciones y conversiones p.46.
2. Consistencia de unidades ACS y tratamiento de 20 duchas.
3. Compatibilidad de dotacion p.34, demanda p.35, temperaturas p.36 y unidades p.37.
4. Justificacion del escenario 180 °F o posible mezcla de cocina con lavanderia.
5. Aplicabilidad de la tabla p.47 al material/aislamiento propuesto.
6. Balance de perdidas hidraulicas de ramales y criterio del 2%.
7. Bomba: caudal requerido y carga del retorno, sin sumar por error altura estatica a un circuito cerrado.
8. Datos que deben obtenerse en CAD antes de la seleccion final.

Entregar 05_AUDITS/GROK/REVIEW_GROK_ACS_REV00.md con hallazgo, severidad, evidencia/pagina, efecto y accion. No inventar valores ausentes.
