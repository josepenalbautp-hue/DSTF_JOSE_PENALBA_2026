# ORDEN DE TRABAJO — AUTODESK ASSISTANT

## Alcance
Auditar el CAD y preparar dibujo de trabajo para suministro y retorno de ACS. No hacer dimensionamiento ni seleccionar bomba.

## Instrucciones
1. Trabajar en copia independiente; nunca modificar 00_ORIGINALES_NO_MODIFICAR.
2. Revisar unidades, escala, capas, linetypes, layouts y XREFs. Auditoria previa informo conflicto INSUNITS/geom. Medir dimension conocida antes de insertar archivos.
3. Usar planos REV02 actuales; comprobar Segundo y Tercero por separado.
4. Incorporar 20 duchas como supuesto A-ACS-002 (10 por planta), con nota/capa diferenciada. No afirmar que estaban en el CAD.
5. Conectar los 20 lavamanos de habitaciones. Marcar cocina, lavaderos y lavamanos publicos como candidatos a ACS hasta confirmar.
6. Verificar espacios reales para calentador, bomba y tanque. Si no aparecen, informar opciones y pedir decision; no inventar ubicacion.
7. Revisar capas y linetypes de sistemas.pdf y ejemplos 2025; documentar que se tomó de cada referencia.
8. Dibujar suministro y retorno separados, ramales, montantes y valvulas de balance si corresponde. Diametros POR CALCULAR.
9. No borrar geometria ni corregir unidades a ciegas.

## Entregables
- 05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV00.md
- Capturas del estado base y de copia de trabajo.
- DWG de trabajo bajo una nueva revision dentro de 01_CAD.
- PDF de plantas marcadas.
- CSV de segmentos con longitudes/cotas.
- Lista de incidencias y decisiones bloqueantes.

No declarar terminado si solo se crearon capas o se dibujaron lineas sin circuito ni geometria medible.
