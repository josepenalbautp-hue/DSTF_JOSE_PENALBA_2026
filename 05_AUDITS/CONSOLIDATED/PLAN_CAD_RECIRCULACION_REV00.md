# PLAN DE TRABAJO CAD — RECIRCULACION DE AGUA CALIENTE

## Objetivo inmediato
Dibujar primero el esquema fisico de suministro y retorno de ACS en una copia de trabajo. El plano debe entregar geometria medible para el Excel. Este documento no autoriza modificar originales.

## Referencias
- Base de proyecto: DWG de trabajo y seis PDF REV02 en 02_EXPORTACIONES/PDF.
- Material 2025: 04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL.
- ARQ-01A y ARQ-02A: organizacion MEP, cotas, niveles y simbologia; no copiar dimensiones ni calculos.
- NIVEL 000/100: ejemplos de rotulacion de niveles; no asumir que el proyecto actual adopta esos niveles.
- sistemas.pdf, Practica 1/2, ejemplo1, ejemplo 1A, ejemplo2 e isometrico de agua potable: referencias graficas de plantas, splits, derivaciones, linetypes e isometricos.
- Neufert: referencia arquitectonica; no base de demanda hidraulica.
- DSTF-03-04 pp.44-51: fuente academica del sistema de recirculacion.

## Secuencia
### CAD-G0 — copia segura y metrologia
1. Crear una copia DWG independiente para MEP; proteger arquitectura como XREF overlay o capas bloqueadas.
2. Inspeccionar INSUNITS, MEASUREMENT, escala geometrica, capas, linetypes, XREFs y layouts.
3. Medir una dimension conocida antes de corregir unidades o insertar bloques. No convertir a ciegas.
4. Revisar en la copia la capa existente "agua caliente"; auditoria anterior indico linetype posiblemente inadecuado.

### CAD-G1 — puntos terminales
1. Revisar Segundo y Tercero de forma independiente; no son plantas identicas.
2. Ubicar los 20 lavamanos de habitaciones.
3. Insertar 20 duchas como supuesto A-ACS-002 (10 por planta). Usar nota y simbologia/capa diferenciada; no presentarlas como bloques encontrados en el original.
4. Marcar fregadores de cocina, lavaderos y lavamanos publicos como candidatos a ACS, pendientes de confirmacion.
5. Verificar si existe espacio real para calentador, bomba y tanque. Auditoria arquitectonica no identifico esos equipos/cuarto tecnico; no ubicarlos arbitrariamente.

### CAD-G2 — topologia
1. Conectar los puntos terminales a ramales de distribucion de ACS.
2. Definir el circuito principal de suministro y retorno y el punto mas desfavorable.
3. Resolver rutas verticales/shafts a partir de arquitectura comprobada; no asumir cantidad de montantes.
4. Diferenciar suministro, retorno y ramales de recirculacion.
5. Incluir valvulas de balance donde la topologia/calc lo requiera; diametros y ajustes quedan POR CALCULAR.

### CAD-G3 — documentacion geometrica
Entregar:
- DWG de trabajo y PDF de plantas de los niveles que reciben ACS.
- Diagrama vertical/isometrico de ACS y retorno.
- CSV de segmentos: ID, nivel, nodo inicial/final, longitud real, cotas, accesorios, material, aislamiento, diametro provisional/pendiente.
- Inventario de aparatos: tipo, recinto, cantidad y estado (CAD verificado / supuesto / pendiente).
- Capturas de unidades, capas y linetypes.

## No inventar
No fijar diametros, longitudes, presion, caudal de ducha, temperatura final, capacidad de calentador, tanque, bomba o potencia sin base. Las rutas y longitudes proceden del dibujo medido.

## Convencion grafica
Inspeccionar primero la leyenda/linetypes en sistemas.pdf y los ejemplos de 2025. Verificar la capa existente "agua caliente" en copia de trabajo. Proponer capas separadas para suministro ACS, retorno ACS, equipos, valvulas y textos, pero adoptar nombre/color/linetype final solo tras contrastarlo con la convencion del profesor.

## Puerta para dimensionamiento
No dimensionar hasta contar con: (1) DWG copia/unidades validadas; (2) 20 duchas etiquetadas como supuesto; (3) rutas y montantes definidos; (4) longitudes/cotas por tramo; (5) accesorios; (6) ubicacion de calentador/bomba; (7) material y aislamiento.
