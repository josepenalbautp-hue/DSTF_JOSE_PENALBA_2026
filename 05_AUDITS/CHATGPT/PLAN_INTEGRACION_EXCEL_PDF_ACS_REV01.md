# PLAN DE INTEGRACIÓN — EXCEL ACTIVO E INFORME PDF ACS

**Responsable de integración:** ChatGPT  
**Estado:** PREPARACIÓN. No generar balances definitivos sin CAD medido.

## Entradas bloqueantes

- DWG de trabajo REV03_ACS abierto y validado.
- PDF de plantas ACS finales.
- \`CAD_SEGMENTS_AC_REV01.csv\` con longitud, elevación, nodos, accesorios y unidad por tramo.
- Inventario terminal reconciliado.
- Criterios del curso DSTF-03-04 pp.32–52 auditados por Gemini.
- Auditoría independiente de supuestos por Grok y checklist de Claude Auxiliar 3.

## Excel activo previsto

Hojas mínimas:
1. README_CONTROL — alcance, revisión, fecha, unidades y semáforo de datos pendientes.
2. INPUTS — temperaturas, propiedades, material, aislamiento y condiciones ambiente, todos con fuente/estado.
3. FIXTURE_INVENTORY — aparatos, planta, recinto, cantidad, CAD verificado/supuesto/pendiente.
4. DEMAND_WSFU — método externo IPC en hoja separada.
5. DEMAND_UA_AC — método del curso en hoja separada.
6. CAD_SEGMENTS — importación sin alterar del CSV medido.
7. HEAT_LOSS — pérdida de cada segmento a partir de longitud/aislamiento/temperaturas.
8. RECIRC_FLOW — caudal de recirculación y ΔT con conversión de unidades explícita.
9. HYDRAULIC_BALANCE — pérdidas por tramo/ramal, balance y punto crítico.
10. PUMP_SELECTION — carga dinámica y selección condicionada por curvas/equipo real.
11. QA_CHECKS — unidades, rangos, datos ausentes, método de origen y pruebas.

## Reglas

- No tratar WSFU como L/s.
- No sumar WSFU y UA_AC.
- No calcular caudal de recirculación a partir de la suma de WSFU.
- Corregir/mostrar unidades y conversiones en celdas auditables.
- No inventar longitud, elevación, accesorios, caudal, rugosidad ni equipo.
- Datos sintéticos solo para probar fórmulas y claramente etiquetados TEST.
- Conservar fórmulas activas; distinguir entradas manuales de salidas calculadas.

## Informe PDF

Estructura prevista: portada, alcance, fuentes, supuestos, inventario, esquema del sistema, metodología térmica, balances, metodología hidráulica, bomba, resultados, limitaciones, conclusiones y anexos CAD. Cada cifra debe trazar a una celda o fuente.

No exportar un PDF como “informe final” hasta que los balances y el trazado estén validados. Mientras falten datos, producir solo memoria preliminar de auditoría marcada NO APTA PARA CONSTRUCCIÓN.
