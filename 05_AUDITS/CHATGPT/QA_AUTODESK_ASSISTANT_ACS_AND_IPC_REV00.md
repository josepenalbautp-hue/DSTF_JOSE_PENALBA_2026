# REVISION CRITICA — AUDIT_CAD_ACS_REV00 Y FACTOR EXTERNO PARA DUCHAS

Fecha: 2026-12-05
Revisor: ChatGPT
Base: informe de Autodesk Assistant recibido del diseñador; auditorias Claude REV02 del repositorio; IPC 2024 Appendix E.
Alcance: control cruzado de datos y definición de criterio preliminar. No se ejecutó conexión local con AutoCAD desde esta sesión.

## 1. Hallazgo crítico: conteo de lavamanos Second

Autodesk Assistant reporta 11 instancias LAV-2 en Second y presenta estos handles:

`30AC, 30B1, 30BB, 30C0, 30CD, 30DD, 30E0, 30EB, 30F0, 30F3, 30F3`

El handle `30F3` aparece dos veces. La lista tiene 10 handles unicos, por lo que **no demuestra 11 bloques**. El conteo correcto queda PENDIENTE de verificacion en el DWG.

La auditoria Claude REV02 y su inventario anterior reflejan 10 lavamanos por planta en Second/Third. No se debe cambiar el inventario maestro a 11 basandose solamente en esta lista duplicada.

Accion de cierre: consultar el bloque/handle de forma dirigida con MCP/AutoCAD y devolver la lista sin duplicados, incluyendo handle, nombre de bloque, capa, punto de insercion y nivel.

## 2. Alcance del archivo auditado

El informe analiza `MCP_TEST.dwg`, no demuestra que sea identico a la revision arquitectonica PDF REV02. De hecho, la incidencia I-10 reconoce que no tenia los seis PDF REV02 cargados y que trabajo sobre una copia del original.

Por tanto:
- 9,124 entidades, 34 bloques definidos, 23 capas y dos layouts son datos REPORTADOS por Autodesk Assistant, no verificados independientemente en esta revision.
- La geometria medida es consistente con metros (vano 0.90, muro 0.20, muro exterior 17.00), pese a `INSUNITS=1` (inches).
- No hacer escala global 39.37 o 0.0254. El conflicto parece ser de metadatos de insercion; corregir INSUNITS solo en copia y sin escalar la geometria existente, despues de confirmar la base.
- No trazar REV03 sobre MCP_TEST como si ya estuviera reconciliado con REV02.

## 3. Capas y topologia

| Hallazgo | Decisión de revisión |
|---|---|
| `agua caliente` usa `ACAD_ISO12W100`, mismo linetype reportado para `CUT 1 100` | Corregir/definir linetype solo en copia MEP y contrastar contra sistemas.pdf y Aldo |
| `agua fría` usa `TRAZO_Y_PUNTO` | Reservar para AF; no representar retorno ACS en esta capa |
| No hay capa retorno ACS | Crear una capa independiente, por ejemplo `ACS-RETORNO` |
| `Layer1` comparte GAS_LINE/color cian | Mantener intacta hasta identificar entidades/dependencias; no borrar a ciegas |
| Las capas de sistemas estan vacias | No existe red ACS dibujada; el informe es solo auditoria |

Convencion MEP de trabajo sugerida, sujeta a revision grafica:
- Capa existente `agua caliente`: suministro ACS, tras verificar tipo de linea.
- `ACS-RETORNO`: retorno de recirculacion.
- `ACS-DUCHAS-SUPUESTO`: solo puntos asumidos A-ACS-002.
- `ACS-EQUIPOS`: calentador, tanque, bomba, intercambiador.
- `ACS-VALVULAS`: valvulas de corte, retencion y balance.
- `ACS-ANOTACIONES`: IDs, temperaturas, notas y referencias.
No asignar colores/linetypes definitivos hasta cotejarlos con la convencion academica 2025.

## 4. Duchas: factor externo A-ACS-002B

Se necesita un factor para dimensionar preliminarmente los ramales de ACS sin fingir que el valor procede del DSTF-03-04.

### IPC 2024 — Appendix E, Table E103.3(2)

La tabla separa explicitamente WSFU para agua fria, caliente y total:

| Artefacto / ocupacion | Fria | Caliente | Total |
|---|---:|---:|---:|
| Shower head — Private | 1.0 | 1.0 | 1.4 |
| Shower head — Public | 3.0 | 3.0 | 4.0 |
| Lavatory — Private | 0.5 | 0.5 | 0.7 |
| Lavatory — Public | 1.5 | 1.5 | 2.0 |

Para los 20 baños de habitaciones, al tratarlos como uso privado a efectos del escenario preliminar:
- 20 duchas: 20 WSFU hot, 20 WSFU cold, 28 WSFU total.
- 20 lavamanos privados: 10 WSFU hot, 10 WSFU cold, 14 WSFU total.
- Conjunto de 20 baños: 30 WSFU hot, 30 WSFU cold, 42 WSFU total.

Estos subtotales solo son validos si la clasificacion privada es adecuada y se utiliza de forma consistente el metodo IPC Appendix E para todo el circuito. No sumar WSFU IPC a las UA_AC de DSTF-03-04.

### Diferencia entre WSFU y caudal

WSFU es una carga de artefactos para estimar demanda de diseño y dimensionar tuberias mediante el procedimiento/curvas correspondientes. No es directamente L/s ni el caudal termico de recirculacion.

La recirculacion requiere el balance de perdida de calor de la red y el salto de temperatura adoptado. El caudal instantaneo del cabezal de ducha debe comprobarse con la ficha del accesorio/valvula y criterio de diseno. El IPC 2024 Table 604.3 incluye capacidad requerida de 2.5 gpm a 8 psi para shower; la version con valvula balanceada/termostatica especifica 2.5 gpm a 20 psi. Table 604.4 fija un maximo de 2.0 gpm a 80 psi para shower head. Esas cifras no son intercambiables con WSFU ni con caudal de recirculacion.

### UPC como alternativa, no acumulable

UPC Table 610.3 usa otra tabla/método y no debe combinarse con IPC. El valor de 2.0 WSFU por shower-head aparece en documentación de desarrollo del UPC; las notas de separación de ramales requieren revisar la edición final aplicable. Para este avance se recomienda IPC 2024 Appendix E porque entrega columnas separadas Hot/Cold/Total para la ducha privada.

**Condición jurisdiccional:** el IPC se adopta aquí como referencia externa preliminar del diseñador. No se afirma que sea el código legalmente adoptado por Panama o por la autoridad del proyecto. Confirmar con el profesor/autoridad antes de llamarlo criterio normativo local.

## 5. Temperatura base

Se registra para la corrida preliminar el escenario de DSTF-03-04 p.36:
- calentador 140–150 °F;
- temperatura minima de servicio 130–140 °F.

La condicion de 180 °F para hotel con lavanderia y cocina no se adopta mientras no se confirme lavanderia hotelera o equipo de sanitizacion que la requiera. Una eventual exigencia localizada de lavavajillas se estudiaria como booster heater local; no elevar toda la red por inferencia.

## 6. Correccion dimensional de caudal de recirculacion

Se mantiene la correccion de la p.46:
`Qrec (L/s) = M (lbm/h) / [2.204 (lbm/L) * 3600 (s/h)]`
El resultado de M/rho sin dividir entre 3600 es L/h, no L/s.

## 7. Acciones inmediatas de CAD / MCP

1. No editar `MCP_TEST.dwg` ni el original arquitectonico.
2. Confirmar si MCP_TEST representa la misma revision que los seis PDF REV02; si no, identificar la fuente DWG correcta.
3. En MCP_TEST, ejecutar la comprobacion de handles del AutoLISP existente solo como prueba de existencia. El LISP se generó a partir del DXF candidato y su resultado no demuestra por si solo que los objetos estén clasificados correctamente ni que el dibujo sea REV02.
4. Corregir mediante consulta dirigida la duplicacion del handle `30F3`; no afirmar 11 lavamanos en Second hasta tener handles unicos.
5. Resolver la metrologia en una copia nueva REV03_ACS, sin escalar geometria. Revisar INSUNITS, MEASUREMENT, tipos de linea y layout.
6. Proponer ubicaciones de equipos con evidencia arquitectonica; no colocar calentador/bomba como hechos en Basement o Roof si el plano no reserva esos espacios.
7. Dibujar suministro y retorno diferenciados, duchas con nota A-ACS-002 y sin diametros hasta completar mediciones.

## 8. Estado de verificacion

| Elemento | Estado |
|---|---|
| Informe de Autodesk Assistant almacenado en GitHub | REGISTRADO |
| 9,124 entidades / 34 bloques / 23 capas | REPORTADO POR AUTODESK; falta verificacion independiente |
| Unidades geometricas metricas | Evidencia consistente; revisar en copia |
| 11 lavamanos en Second | NO ACEPTADO; lista contiene 10 handles unicos |
| 20 duchas | SUPUESTO AUTORIZADO; no CAD verificado |
| Ubicacion calentador/bomba | PENDIENTE |
| Red suministro/retorno | NO DIBUJADA |
| Longitudes y balance | NO DISPONIBLES |

## Fuentes externas para el criterio IPC
- 2024 International Plumbing Code, Appendix E, Table E103.3(2), pp. 162–163, tabla de cargas para shower head y lavatory con columnas cold/hot/total: https://www.uaemepengineers.com/wp-content/uploads/2025/07/ICC-IPC-2024-2024-International-Plumbing-Code-IPC.pdf
- ICC, 2024 IPC, Section 604 (criterios de capacidad en salida de artefactos): https://codes.iccsafe.org/content/IPC2024P1/chapter-6-water-supply-and-distribution
