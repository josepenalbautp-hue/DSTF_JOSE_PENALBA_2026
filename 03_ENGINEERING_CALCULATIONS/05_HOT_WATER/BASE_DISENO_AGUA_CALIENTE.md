# BASE DE DISENO — AGUA CALIENTE Y RECIRCULACION

Fecha: 2026-12-05
Fuente academica principal: DSTF-03-04, diapositivas impresas 34–37 y 44–49.

## Estado
El edificio se modela funcionalmente como hotel por decision del disenador. Se autorizan 20 duchas como supuesto de alcance: 10 en Segundo y 10 en Tercero. No son aparatos verificados en el CAD base. Se deben dibujar en una copia de trabajo y rotular como SUPUESTO A-ACS-002.

## Referencias del curso
- p.34: Hotel con lavanderia: 120 L/persona.dia; segunda clase: 100 L/persona.dia; tercera clase: 80 L/persona.dia. No se ha definido ocupacion ni clase hotelera.
- p.35: La tabla de demanda por artefacto lleva la cabecera "lts/seg calculado a 60 °C". Incluye lavamanos privado 8, bano hotel 850, fregador hotel 75; factor de demanda hotel 0.25 y factor de capacidad de almacenamiento 0.80. No usar como caudales L/s hasta confirmar unidad y periodo.
- p.36: Hotel (aseo humano): calentador 140–150 °F y minima de servicio 130–140 °F. Hotel (lavanderia y cocina): 180 °F en ambas columnas. El edificio contiene cocina, pero no esta verificada una lavanderia hotelera; no elegir escenario todavia.
- p.37: Unidades ACS: lavamanos privado 0.75; publico 1.50; bano privado 1.50/publico 3.00; bidet privado 0.75; fregador privado 1.50/publico 3.00; tina de lavar privado 1.50/publico 3.00; lavadora 8 lb privado 1.50/publico 3.00; lavadora 16 lb publico 2.25. No hay fila explicita de ducha.
- p.44: El sistema incluye suministro, retorno, ramales de distribucion, calentador, bomba y alimentacion de agua fria.
- p.45: Para aplicaciones domesticas se indica suministro a 160 °F, diferencia de 10 °F y distancia maxima de 6 m entre artefactos y circuito. No transferir automaticamente el limite de 6 m a hotel.
- p.46: Qc = M Cp (TE - TS), Qc en Btu/h, M en lbm/h, Cp = 1 y temperaturas en °F. La lamina presenta Qrec = M/rho, con rho = 2.204 lbm/L, pero M/rho produce L/h. Para L/s: Qrec = M/(2.204*3600).
- p.47: Tabla de perdida termica en Btu/h.ft, para agua a 140 °F y aire a 70 °F. La seleccion depende de diametro nominal, material y aislamiento.
- p.48: Usar tablas Hazen-Williams para perdidas por friccion de cada ramal. El equilibrio se logra cuando la diferencia entre perdidas por friccion de los ramales es menor o igual a 2%.
- p.49: La seleccion de bomba considera caida de temperatura maxima de 10 °F y compensa unicamente la perdida de carga del circuito de retorno.

## Valor preliminar verificable
18 LAV-2 asociados a habitaciones * 0.75 = 13.5 UA_AC, subtotal condicional a confirmar que esos 18 sean de uso privado. Los dos LAV-2 de B08 (handles 30CD y 3587) abren a vestíbulo y se reclasifican como candidatos excluidos del subtotal privado. Las 20 duchas se mantienen por decisión del diseñador, pero son supuestos sin bloque CAD; los dos B08 no tienen zona húmeda visible y no reciben coordenada de ducha. No se asignan unidades UA_AC a duchas porque p.37 no contiene una fila explícita.

## Puerta CAD antes del dimensionamiento final
Dibujar suministro y retorno en copia de trabajo. Obtener longitud real, cotas, accesorios, nodos, ramales, montantes, ubicacion de calentador/bomba, material y aislamiento. No seleccionar diametros, bomba o capacidad final sin esos datos.

## Material academico de apoyo 2025
ARQ-01A, ARQ-02A, NIVEL 000/100, sistemas.pdf, practicas e isometricos se usan para estudiar presentacion, capas, linetypes, niveles y simbologia. No copiar dimensiones, longitudes, caudales, diametros ni equipos. Neufert es referencia arquitectonica, no base de demanda hidraulica.
