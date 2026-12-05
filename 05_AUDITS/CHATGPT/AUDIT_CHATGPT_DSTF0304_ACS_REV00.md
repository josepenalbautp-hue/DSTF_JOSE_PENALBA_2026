# AUDITORIA CHATGPT — DSTF-03-04 / ACS Y RECIRCULACION

Fecha: 2026-12-05
Fuente: 04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf, paginas impresas 34–37 y 44–49.
Esta auditoria transcribe/analiza la fuente academica y no sustituye confirmacion del docente.

## Hallazgos
- p.34 — dotacion diaria: hotel con lavanderia 120 L/persona.dia; hotel segunda clase 100 L/persona.dia; hotel tercera clase 80 L/persona.dia. Falta ocupacion y categoria.
- p.35 — demanda por artefactos: cabecera impresa "Demanda de agua caliente sanitaria en lts/seg calculado a 60 °C". Muestra, entre otros, lavamanos privado 8, lavamanos publico 23, bano hotel 850 y fregador hotel 75; factor demanda hotel 0.25 y factor capacidad almacenamiento 0.80. La unidad/periodo no es inequívoca para tratarlos como caudal L/s. Mantener cifras literales; no calcular con ellas hasta aclaracion.
- p.36 — temperaturas: hotel aseo humano: calentador 140–150 °F y minima de servicio 130–140 °F. Hotel lavanderia y cocina: 180 °F en calentador y minima de servicio. Debe elegirse el escenario que corresponde al uso real.
- p.37 — unidades ACS: privado: lavamanos 0.75; bano 1.50; bidet 0.75; fregador 1.50; tina de lavar 1.50; lavadora 8 lb 1.50. Publico: lavamanos 1.50; bano 3.00; fregador 3.00; tina de lavar 3.00; lavadora 8 lb 3.00; lavadora 16 lb 2.25. No aparece fila "ducha".
- p.44 — esquema horizontal: identifica suministro, retorno, ramales de distribucion, calentador, bomba de recirculacion y alimentacion de agua fria.
- p.45 — esquema vertical y aplicacion domestica: suministro 160 °F, diferencia 10 °F y distancia maxima de 6 m al circuito. El rotulo es "Aplicaciones domesticas"; no trasladar automaticamente el limite de 6 m al hotel.
- p.46 — calor y caudal: Qc = M*Cp*(TE-TS), Qc Btu/h, M lbm/h, Cp=1 y T en °F. La lamina presenta Qrec=M/rho con rho=2.204 lbm/L y rotula Qrec L/s. Dimensionalmente entrega L/h; para L/s dividir entre 3600.
- p.47 — perdidas termicas: valores Btu/h.ft para agua 140 °F y aire 70 °F.
- p.48 — equilibrio: usar tablas Hazen-Williams para obtener perdidas de friccion de cada ramal; diferencia entre perdidas de los ramales <=2%.
- p.49 — bomba: caudal considerando caida maxima de temperatura de 10 °F; la bomba compensa unicamente la perdida de carga del circuito de retorno.

## Decisiones para el modelo
1. Incluir 20 duchas (10 en Segundo, 10 en Tercero) como supuesto escrito del disenador; no afirmarlas como aparatos CAD verificados.
2. Incluir 20 lavamanos de habitaciones como puntos candidatos de ACS. Si se confirma uso privado, subtotal p.37 = 20*0.75 = 15 UA_AC.
3. No asignar UA_AC a la ducha por falta de fila p.37. Registrar flujo de diseno pendiente.
4. No usar cifras de p.35 como L/s hasta aclarar unidad/periodo.
5. No fijar temperatura de diseno hasta decidir si aplica hotel aseo humano o hotel lavanderia/cocina.
6. No cerrar Qrec/bomba sin geometria, longitudes, accesorios, material, aislamiento y ubicacion del calentador/bomba.

## Observaciones CAD
- Dibujar cada ducha con marca SUPUESTO A-ACS-002 y capa/simbologia diferenciada.
- Mantener suministro ACS y retorno separados.
- Revisar valvulas de balance y ramales segun topologia.
- Emitir plantas separadas de Segundo y Tercero: son similares, no identicos.
- Producir diagrama de montantes/isometrico y cuadro de tramos.
