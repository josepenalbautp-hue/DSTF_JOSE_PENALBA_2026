# ORDEN DE EJECUCIÓN — ACS REV03 / FASE CAD-01

Fecha: 2026-12-05  
Estado: ACTIVA — pasar de auditoría documental a producción CAD  
Responsable de integración: ChatGPT  
Operador CAD: José Peñalba mediante AutoCAD + Autodesk Assistant/MCP  
Alcance: copia MEP controlada, validación metrológica, clasificación gráfica de terminales, alternativas de ruta y exportación de geometría medible. No autoriza modificar originales.

## 1. Objetivo

La fase CAD-01 debe producir archivos CAD comprobables, no otra auditoría general. Primero se convertirá la arquitectura disponible en una base MEP protegida. Después se documentará una topología física de suministro y retorno, y finalmente se exportarán segmentos medidos para los balances.

Un tramo no se acepta solo por aparecer como línea en pantalla. Debe tener geometría conectada, nodo inicial/final, longitud medida con unidades verificadas, nivel y evidencia visual.

## 2. Base técnica y decisiones de alcance

1. MCP_TEST.dwg y DSTF José Peñalba.dwg tienen el mismo objeto Git (blob SHA 9cef473a8b930024f87a4fcf5ce018056480a21a). Esto confirma que ambos archivos almacenados en el repositorio son idénticos entre sí; no demuestra que el DWG coincida integralmente con los seis PDF REV02.
2. Los DXF REV02/REV02A del repositorio coinciden entre sí según la auditoría Auxiliar 2. Auxiliar 1 contrastó terminales y zonas húmedas con los PDF de Segundo y Tercero; no hizo lectura directa del DWG. La conciliación completa de los seis niveles sigue abierta.
3. La base reporta INSUNITS=1 y MEASUREMENT=0, mientras los informes interpretan la geometría como metros. No ejecutar SCALE. No cambiar INSUNITS hasta verificar dos dimensiones conocidas en copia de trabajo.
4. Se mantienen las 20 duchas de A-ACS-002 como SUPUESTO AUTORIZADO, no como bloques CAD. Los dos baños B08 (Second y Third) no muestran zona húmeda; no asignar coordenadas físicas de ducha. Los 20 puntos deben figurar en schedule como supuestos con posición pendiente. En B08 indicar expresamente “sin zona húmeda visible en PDF”.
5. Auxiliar 1 encontró 10 LAV-2 por planta. B08 abre al vestíbulo y no se asocia a habitación. Sus dos LAV-2 pasan a candidatos de uso no privado/pendiente. Los otros 18 LAV-2 quedan como uso privado inferido, no confirmado. El subtotal condicional del curso es 18 × 0.75 = 13.5 UA_AC, no 15.
6. T1 es la alternativa base para estudiar por ser la de menos supuestos; T2 debe compararse cuando existan rutas/longitudes. T3 se difiere hasta que se documente demanda ACS de cocina/Ground/First. S-B, S-C y S-D son posibles pasos verticales, no shafts confirmados.
7. No se selecciona ubicación de calentador, bomba ni tanque. El supuesto “zona libre” del Basement no se sostiene: la zona contiene vehículos y geometría sin identificar.

## 3. CAD-01A — copia de trabajo y metrología

Operador: Autodesk Assistant/MCP en AutoCAD.

1. Confirmar nombre completo y ruta del DWG activo. Si no es MCP_TEST.dwg, detenerse y registrar el archivo abierto.
2. Confirmar git status --short en el workspace local antes de sincronizar. No sobrescribir cambios del usuario.
3. Crear copia independiente mediante SAVEAS en:
   01_CAD/REV03_ACS/DSTF_JOSE_PENALBA_ACS_REV03_WORKING.dwg
   No editar el original de 00_ORIGINALES_NO_MODIFICAR ni MCP_TEST.dwg.
4. Bloquear capas arquitectónicas o adjuntar arquitectura como XREF Overlay. No explotar, mover, escalar ni modificar arquitectura.
5. Registrar INSUNITS, MEASUREMENT, LUNITS, LUPREC, LTSCALE, CELTSCALE, PSLTSCALE, EXTMIN, EXTMAX, capas, linetypes y layouts.
6. Ejecutar DIST sobre dos referencias de dimensión contrastable (por ejemplo, vano de puerta reportado ≈0.90 y muro exterior reportado ≈17.00 unidades, si los extremos son identificables). Registrar valor, puntos/handles y evidencia de contraste.
7. Solo si dos controles concuerdan con la interpretación métrica, cambiar INSUNITS=6 en la copia. No ejecutar SCALE. Volver a medir los controles. Si no concuerdan, conservar valores iniciales y declarar bloqueo; no generar longitudes de diseño.

Entregable CAD-01A: DWG de trabajo, reporte de metrología y capturas de variables/mediciones. Si no se demuestra la unidad, entregar copia protegida más reporte de bloqueo.

## 4. CAD-01B — capas y leyenda ACS

Implementar en la copia de trabajo la propuesta gráfica de Claude Principal:

| Capa | Contenido | ACI | Linetype | Grosor |
|---|---|---:|---|---:|
| ACS-SUMINISTRO | Troncal de suministro | 1 | CONTINUOUS | 0.35 mm |
| ACS-RETORNO | Retorno | 12 | HIDDEN | 0.25 mm |
| ACS-RAMALES | Derivaciones terminales | 1 | CONTINUOUS | 0.25 mm |
| ACS-MONTANTES | Montantes S/R | 1 | CONTINUOUS | 0.35 mm |
| ACS-VALVULAS | Corte y balance | 1 | CONTINUOUS | 0.25 mm |
| ACS-EQUIPOS | Símbolos de calentador/bomba/tanque, sin ubicar | 6 | CONTINUOUS | 0.35 mm |
| ACS-AISLAMIENTO | Indicación de aislamiento | 8 | CONTINUOUS | 0.13 mm |
| ACS-PUNTOS-CAD | Terminales CAD verificados | 190 | CONTINUOUS | 0.25 mm |
| ACS-DUCHAS-SUPUESTO | Supuestos A-ACS-002 | 190 | HIDDEN | 0.25 mm |
| ACS-CANDIDATOS | Terminales candidatos | 190 | CONTINUOUS | 0.25 mm |
| ACS-ANOTACIONES | Textos, nodos, IDs y leyenda | 250 | CONTINUOUS | 0.18 mm |

Leyenda mínima: suministro continuo rojo con flecha rellena S; retorno rojo oscuro discontinuo con flecha hueca R; montantes en círculo magenta MS/MR+n; válvula de balance VB-n; terminal CAD con círculo y punto; ducha supuesta con círculo discontinuo y texto “SUPUESTO A-ACS-002”; candidato con triángulo y “?”. Nunca usar azul/cian para retorno, para no confundirlo con agua fría.

Cargar HIDDEN si falta. Probar LTSCALE y PSLTSCALE=1 a 1:50. Confirmar impresión legible en color y escala de grises. Si 0.35 mm domina sobre muros de 0.30 mm, reducir a 0.30 mm y registrar. Las capas son propuesta de proyecto, no convención oficial confirmada por el profesor.

## 5. CAD-01C — terminales e incertidumbre

1. En Second y Third, verificar los 20 LAV-2 por handle contra las auditorías Auxiliar 1 y Autodesk. No recrear bloques existentes; añadir solo marca/ID de coordinación.
2. Los LAV-2 de B08 (Second 30CD, Third 3587) se marcan CANDIDATO, fuera del subtotal privado. Los otros 18 se marcan USO PRIVADO INFERIDO, pendiente de confirmación funcional.
3. Mantener las 20 duchas como A-ACS-002. No colocar símbolos de ducha en coordenadas inventadas. Añadir una etiqueta de supuesto por recinto y un schedule SH-2-B01…B10 / SH-3-B01…B10 con estado “posición pendiente”. En B08 anotar “sin zona húmeda visible en PDF”.
4. Mantener los seis registros candidatos del inventario, sin incluirlos en demanda ni conectarlos a la red hasta confirmar servicio ACS.
5. Generar 03_ENGINEERING_CALCULATIONS/05_HOT_WATER/ACS_TERMINAL_COORDS_REV00.csv con columnas: ID, planta, recinto, artefacto, handle fuente, X, Y, evidencia, clase (CAD_VERIFICADO / SUPUESTO / CANDIDATO), nota. X/Y solo para entidades cuya coordenada sea realmente leída del DWG de trabajo; dejar vacío para duchas.

## 6. CAD-01D — corredores verticales y topología

Claude Auxiliar 2 + Autodesk MCP:

1. Revisar continuidad gráfica de S-B, S-C y S-D en los seis niveles, con especial atención a vacíos, escaleras, elevador y recintos no rotulados. No llamar “shaft” a un recuadro X hasta confirmar función y dimensiones.
2. Por candidato registrar niveles donde aparece, posición relativa, dimensiones medidas, obstrucciones, accesibilidad y continuidad física con niveles superiores/inferiores.
3. Comparar T1 (montantes únicos y lazos por planta) frente a T2 (dos zonas) con criterios: número de montantes, rutas posibles, distancia geométrica por corredor, número de retornos, conflictos arquitectónicos y necesidad de shaft aún no identificado. No asignar pérdidas ni diámetros.
4. Evaluar ubicaciones de equipos (Basement, First, Roof u otra zona real) como matriz de factibilidad. Excluir el rectángulo del Basement como “zona libre”. No insertar equipos; solo marcador “UBICACIÓN POR DECIDIR”.
5. Si no se puede establecer un recorrido físico, entregar planos de alternativas conceptuales y decisiones bloqueantes. No dibujar una ruta final para forzar el hito.

## 7. CAD-01E — red y medición

Solo después de cerrar metrología, terminales, corredor vertical y selección documentada de alternativa:

1. Trazar suministro y retorno en capas separadas. Crear nodos numerados en derivaciones, cambios de dirección, accesorios, montantes y conexiones terminales.
2. Dibujar el recorrido desde el punto de equipo (solo una vez aprobada su ubicación) hasta el punto más desfavorable y de vuelta al equipo. Si el equipo no tiene ubicación, limitarse a redes horizontales parciales y marcarlas “SIN CIERRE DE CIRCUITO”.
3. Documentar Second y Third por separado; no copiar uno sobre otro.
4. Exportar longitudes geométricas reales por tramo, centro de nodo a centro de nodo, con convención uniforme.
5. Registrar cotas solo cuando se verifiquen elevaciones de pisos/secciones. No usar 0.00 para una cota desconocida.
6. Registrar accesorios contados por tramo. Diámetro, diámetro interior, material, coeficiente C y aislamiento quedan POR_CALCULAR/PENDIENTE hasta selección documentada.

## 8. Exportación CAD → Excel

Actualizar CAD_SEGMENTS_AC_REV01.csv solo cuando exista geometría trazada y revisada. Mantener exactamente estas columnas:

ID_Tramo,Planta,Loop_ID,Nodo_Inicial,Nodo_Final,Sistema,Longitud_real_m,Cota_inicial_m,Cota_final_m,Accesorios,Diametro_nominal_pulg,Diametro_interior_mm,Material,Coef_HazenWilliams_C,Aislamiento,Observacion,Estado

Una fila por segmento entre dos nodos. Sistema = SUMINISTRO o RETORNO (la alimentación AF no es el retorno). Longitud_real_m medida del DWG con unidad validada. Cotizaciones y accesorios desconocidos quedan vacíos/PENDIENTE, nunca cero. Diámetros POR_CALCULAR. Estado inicial MEDIDO_PENDIENTE_QA; no usar VALIDADO antes de revisión independiente. Adjuntar PDF por nivel, DXF exportado y tabla de nodos.

## 9. Asignación de agentes

| Agente | Trabajo nuevo | Producto |
|---|---|---|
| Autodesk Assistant + MCP | Ejecutar CAD-01A/B/C; consultar handles, crear copia, capas, terminales anotados, prueba de ploteo; apoyar CAD-01D/E. | DWG REV03 working, metrología, capturas, PDF de prueba y CSV de coordenadas |
| Claude Auxiliar 1 | QA focalizado del inventario corregido: 18 lavamanos en recintos, B08 candidato, 20 duchas supuestas con B08 sin soporte gráfico. No repetir conteos globales. | QA_INVENTORY_ACS_REV02_TO_REV03.md |
| Claude Auxiliar 2 | Resolver factibilidad S-B/S-C/S-D y comparar T1/T2 con geometría real; buscar ruta vertical y cuarto técnico. | DECISION_TOPOLOGY_ACS_REV03.md |
| Claude Auxiliar 3 | Preparar QA de conectividad, duplicados, unidades, longitud positiva y campos obligatorios; auditar CSV real después de CAD-01E. | QA_PROTOCOL_SEGMENTS_ACS_REV01.md y reporte al recibir CSV |
| Claude Principal (desde 21:20) | Revisar copia REV03 real y primera prueba de ploteo; corregir capas, grosores, escalas y legibilidad. No rehacer auditoría 2025. | QA_GRAPHICS_REV03_ACS.md |
| Gemini | Matriz de trazabilidad de inputs y fórmulas del Excel hacia DSTF-03-04 pp.34–49; indicar qué es calculable y qué datos bloquean. | MATRIX_INPUTS_EQUATIONS_ACS_REV01.md |
| Grok | Red-team de topología elegida y supuestos de demanda, temperaturas, Qc, Qrec, pérdidas y bomba después de recibir CAD. No repetir revisión WSFU sin novedad. | REDTEAM_TOPOLOGY_BALANCES_ACS_REV01.md |
| Copilot | Ejecutar pruebas del validador CSV y workbook; no editar datos fuente ni inventar registros. | QA_CAD_SEGMENTS_ACS_REV01.md |
| ChatGPT | Integrar decisiones, CSV, Excel activo de 11 hojas y memoria PDF con trazabilidad. | Excel REV01 y memoria PDF REV01 según madurez de datos |

## 10. Control de integración

Todos los agentes reciben el mismo commit base y trabajan en rutas separadas. Ningún agente hace commits/push concurrentes ni sobrescribe archivos de otro. El operador CAD es la única persona que guarda el DWG de ejecución. ChatGPT integra artefactos verificados en un solo commit. Si un agente no tiene acceso al workspace debe decir literalmente “NO PUDE ESCRIBIR EN EL REPOSITORIO”. No registrar inferencias como hechos.

## 11. Hitos y avance

| Hito | Evidencia de aceptación |
|---|---|
| H1 — Copia y metrología | DWG de trabajo abre; fuente registrada; dos medidas verificadas; original intacto |
| H2 — Leyenda y terminales | 11 capas configuradas; PDF de prueba 1:50 legible; 20 LAV-2 clasificados; 20 duchas en schedule como supuestos sin coordenadas inventadas |
| H3 — Topología | T1/T2 comparadas; pasos verticales y ubicación de equipo sustentados o bloqueados |
| H4 — Red medida | DWG con suministro/retorno conectados, nodos, longitudes/cotas/accesorios trazables, CSV con filas y QA |
| H5 — Excel/PDF | 11 hojas activas, balances trazables, QA independiente y memoria concordante |

El porcentaje global DSTF no aumenta por crear capas vacías, emitir prompts o copiar archivos. Se recalcula al aceptar H1–H5 y contrastarlos con la matriz de ponderación global del proyecto. Hasta entonces, registrar avance ACS por hito, separado del porcentaje global.
