# QA DE INTEGRACIÓN MULTI-IA — ACS REV02

**Fecha de verificación:** 2026-12-05  
**Repositorio:** josepenalbautp-hue/DSTF_JOSE_PENALBA_2026  
**Rama:** main  
**HEAD observado antes de este registro:** d157a00f86b6f188cafb17a6a523c4890287ae0d  
**Responsable de esta revisión:** ChatGPT  
**Estado global:** DSTF 30%; no se recomienda modificar el porcentaje.

> Esta revisión comprueba presencia y coherencia documental en GitHub y contrasta una selección de hallazgos con DSTF-03-04.pdf. No inspecciona el DWG con AutoCAD ni sustituye una medición CAD.

## 1. Estado de archivos verificado en GitHub

| Área | Archivo(s) | Estado |
|---|---|---|
| Autodesk Assistant | AUDIT_CAD_ACS_REV02.md, COMPARACION_DWG_REV02_REV01.md | En main; transcripciones normalizadas por ChatGPT a partir del contenido de chat. La comparación con PDF sigue incompleta. |
| Gemini | 05_AUDITS/GEMINI/auditor_a_literal_dstf_03_04_p_ginas_32_52.md | En main; 31,829 bytes según contenido descargado de GitHub. |
| Grok | 05_AUDITS/GROK/REVIEW_GROK_ACS_REV01.md | En main; 12,570 bytes, 194 líneas incluyendo salto final. |
| Claude Auxiliar 2 | AUDIT_CLAUDE_TOPOLOGY_REV01.md | En main; 27,307 bytes. Topología conceptual, no trazado CAD. |
| Claude Auxiliar 3 | CHECKLIST_QA_BALANCES_ACS_REV00.md | En main; 23,398 bytes. QA preparatorio, sin cálculos del proyecto. |
| Claude — DSTF-02 | Informe técnico DSTF-02 ventilación sanitaria.md | En main; informe de ventilación sanitaria. Es un análisis separado del paquete ACS. |
| Copilot | QA_REPO_AUTOMATION_ACS_REV01.md, validate_acs_csv.py, test_validate_acs_csv.py | En main. Copilot reporta 6/6 pruebas sintéticas aprobadas. |
| Claude Principal | AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md | Aún no está en main. |
| Claude Auxiliar 1 | AUDIT_CLAUDE_INVENTORY_REV01.md | Aún no está en main. |

Los archivos de Gemini, Grok, Claude Auxiliar 2, Claude Auxiliar 3 y Copilot ahora están realmente registrados en GitHub. Sus informes originales no deben confundirse con los resúmenes de sus mensajes.

## 2. Datos de inventario y segmentos

### 2.1 Inventario terminal ACS

Verificación directa del contenido CSV:

| Clase | Registros | Estado |
|---|---:|---|
| Duchas asumidas | 20 | SUPUESTO_AUTORIZADO_NO_CAD |
| Lavamanos de habitaciones | 20 | PRELIMINAR_USO_PRIVADO_INFERIDO |
| Candidatos adicionales | 6 | CANDIDATO_NO_INCLUIDO |
| **Total** | **46** | IDs únicos; sin duplicados |

Las duchas se distribuyen 10 en Segundo y 10 en Tercero, con A-ACS-002 y sin UA_AC de curso. Los 20 lavamanos privados siguen siendo un conteo preliminar, con uso privado inferido. Se añadieron dos candidatos adicionales LAV-2: Ground handle 330D (baño accesible, público probable) y First handle 302C (baño pequeño, uso sin determinar). Permanecen excluidos de la demanda hasta confirmar si requieren ACS y retorno.

### 2.2 CSV de segmentos

CAD_SEGMENTS_AC_REV00.csv y CAD_SEGMENTS_AC_REV01.csv tienen el mismo encabezado de 17 columnas y cero registros de tramos.

No hay longitud real, cotas, nodos, accesorios, diámetros, material o aislamiento medidos. CAD_SEGMENTS_AC_REV01.csv continúa siendo plantilla, no un levantamiento CAD.

### 2.3 Producción CAD y entregables

Comprobado en GitHub:

- 01_CAD/REV03_ACS/ contiene solo .gitkeep.
- 02_EXPORTACIONES/PDF/REV03_ACS/ contiene solo .gitkeep.
- BALANCES_RECIRCULACION_REV00.xlsx no existe.
- INFORME_RECIRCULACION_ACS_REV00.pdf no existe.
- No existe red ACS de suministro/retorno dibujada ni isométrico ACS medible.

## 3. Hallazgos entre auditorías y documentos de control

### 3.1 Duplicación de handle 30F3

Autodesk REV01 informa que la consulta directa de 30F3 devuelve una sola entidad y enumera 10 LAV-2 en Segundo. Grok también trata la repetición como error de transcripción resuelto. En cambio, el ASSUMPTIONS_REGISTER, DESIGN_DECISIONS y checklist Aux3 todavía la clasificaban como discrepancia abierta.

**Corrección documental aplicada en esta revisión:** A-ACS-013 y DD-ACS-010 distinguen ahora dos asuntos:
1. La duplicación textual de 30F3 queda resuelta como error de transcripción reportado en Autodesk REV01.
2. La asociación de cada LAV-2 a habitación/baño y la equivalencia MCP_TEST.dwg–PDF REV02 continúan pendientes.

No se convierte el conteo reportado en una afirmación de correspondencia geométrica del DWG con los planos REV02.

### 3.2 Informe de topología de Claude Auxiliar 2

El informe plantea T1, T2 y T3 como esquemas conceptuales; recomienda T1 solo como base preliminar condicionada y no elige ubicación de equipos. Registra, entre otros puntos:

- Los núcleos públicos de Ground y First no quedan alineados verticalmente con los baños de Segundo y Tercero.
- Los recuadros con X están dibujados y algunos se repiten entre niveles, pero su función no está rotulada; no deben llamarse shafts MEP confirmados.
- La alternativa de “zona libre” en Basement no se sostiene en la geometría observada: el área incluye vehículos, un contorno en L y recuadros con X.
- Las secciones muestran siete superficies de piso/cubierta frente a seis plantas PDF; la discrepancia de niveles sigue abierta.
- Los DXF REV02 y REV02A del repositorio son idénticos entre sí en LINE, INSERT y LWPOLYLINE, pero sus hashes difieren de auditorías anteriores. Su equivalencia con el DWG activo no está demostrada.

El informe de topología se elaboró antes de que se registraran los archivos de auditoría Autodesk REV02; su frase histórica de que esos archivos no existían ya no describe el estado actual de main. La conclusión geométrica principal sigue siendo válida como limitación: la correspondencia con el DWG actual no queda probada.

### 3.3 Gemini — auditoría de la fuente del curso

Se contrastaron visualmente las páginas originales 6, 34–37 y 45–48 de DSTF-03-04.pdf:

- **p.34:** la pareja impresa 32.7 Gal (120 L) no es consistente usando galón estadounidense: 32.7 gal ≈ 123.8 L; 120 L ≈ 31.7 gal. Mantener la anomalía visible y pedir criterio antes de seleccionar el valor de dotación.
- **p.6 frente a p.37:** los valores de agua fría y agua caliente para lavadoras públicas de 8 lb y 16 lb aparecen intercambiados entre las dos tablas, mientras los totales permanecen iguales. No elegir una versión por intuición; requiere aclaración.
- **p.36:** aparecen dos filas con la etiqueta “Hospitales (aseo humano)”, una con 140–150/130–140 °F y otra con 180/180 °F; además, la fila siguiente “Hospitales (lavan. y cocina)” muestra 140/125 °F. Es una anomalía de rotulación en la fuente, no autorización para corregirla silenciosamente.
- **p.45, p.36 y p.47:** son bases de aplicación distintas: 160 °F para aplicaciones domésticas, 140–150 °F para hotel/aseo humano, y tabla de pérdidas para agua a 140 °F con aire a 70 °F. No tratarlas como condiciones idénticas.
- **p.46:** la diapositiva sí define TE como temperatura de entrada y TS como temperatura de salida, pero no identifica con precisión los nodos físicos/límites del circuito ACS a los que se refiere.
- **p.48:** se exige que las pérdidas por fricción de los ramales se aproximen con diferencia ≤2%, pero la lámina no define el denominador o referencia para calcular ese porcentaje.

La interpretación de p.35 como una posible unidad horaria no se demuestra en la diapositiva. Su cabecera impresa dice lts/seg; los valores no se usarán como L/s hasta aclararlo. Cualquier explicación alternativa debe etiquetarse como hipótesis externa, no como transcripción literal.

## 4. Revisión del validador de Copilot

Archivos presentes:
- 06_AUTOMATION/COPILOT/validate_acs_csv.py
- 06_AUTOMATION/COPILOT/test_validate_acs_csv.py
- 06_AUTOMATION/COPILOT/QA_REPO_AUTOMATION_ACS_REV01.md

El código es de lectura/validación: no modifica los CSV ni ejecuta balances. Implementa controles de encabezados, IDs, flags, clasificación, cantidad, UA_AC, supuesto A-ACS-002, longitud positiva, cotas numéricas, diámetros numéricos, handles cuando existe columna y presencia de nodos cuando se proporciona catálogo.

Copilot informa:
- 19/19 rutas referenciadas existentes al momento de su ejecución.
- Inventario: 44 registros; IDs únicos; 20 duchas correctamente clasificadas como supuesto.
- Segmentos REV00/REV01 vacíos.
- Validación real PENDIENTE, 0 errores y 2 advertencias (una por cada CSV vacío).
- 6/6 pruebas sintéticas aprobadas.

**Mejoras pendientes observadas en revisión de código:**

1. El validador no implementa el control dimensional del checklist |cota_final − cota_inicial| ≤ longitud_real; solo valida que las cotas sean numéricas y finitas.
2. La presencia de un catálogo de nodos puede dejar node_status="VERIFICADO" aunque el bucle posterior detecte nodos desconocidos; el resumen de nodos debería indicar error cuando ocurra.
3. No comprueba conectividad completa, nodos huérfanos, cierre de lazos ni continuidad hidráulica entre suministro, retorno, calentador y bomba. Solo puede comprobar que los IDs de nodo existan en el catálogo suministrado.
4. No valida todavía consistencia entre diámetro nominal, diámetro interior, material, accesorios e aislamiento.

Estas mejoras no cambian el resultado de hoy porque no hay segmentos. Antes de usarlo como QA integral del CSV medido, deben agregarse y probarse en una revisión nueva.

## 5. Correcciones documentales ejecutadas

- A-ACS-013 actualizado: duplicación 30F3 resuelta como error de transcripción reportado en Autodesk REV01; mapeo a recintos y reconciliación DWG–PDF siguen pendientes.
- DD-ACS-010 actualizado con la misma distinción.
- Checklist de Claude Auxiliar 3 corregido para retirar la discrepancia abierta de 30F3, añadir QA-CSV-18 para mapeo por recinto, y precisar los hallazgos F-03 y F-05.
- 05_AUDITS/README.md y 00_COORDINACION_MULTI_IA_REV01.md actualizados para reflejar los archivos realmente presentes y las tareas todavía pendientes.

## 6. Estado de ingeniería y avance

| Actividad | Estado |
|---|---|
| Documentación y estructura de proyecto | Completada |
| Auditoría documental ACS | Completada a nivel preliminar |
| Inventario preliminar | 46 registros; 20 duchas como supuesto, 20 lavamanos de habitación y 6 candidatos excluidos |
| Auditoría de topología | Conceptual; sin decisión final |
| Reconciliación DWG–PDF REV02 | Pendiente |
| Decisión de base CAD para REV03 | Pendiente |
| Dibujo de suministro/retorno ACS | No iniciado |
| CSV de segmentos medidos | No disponible |
| Balances térmicos/hidráulicos | No iniciados |
| Excel activo de balances | No generado |
| Informe PDF de entrega | No generado |

**Avance global DSTF: 30%.** La incorporación de informes, scripts y listas de control mejora la trazabilidad y reduce incertidumbre documental, pero no equivale a una instalación dibujada, medida ni calculada.

## 7. Siguiente secuencia

1. Claude Auxiliar 1: contrastar el mapeo B01–B10 y los handles del inventario Claude contra los seis PDF exactos de GitHub y aclarar si el DXF de SHA a40c12ab…5fb5 corresponde al DWG/REV02A vigente. No volver a inventariar como nuevos los 20 LAV-2 de habitaciones.
2. Claude Principal: cerrar especificación gráfica de ACS y lista de QA de ploteo.
3. Autodesk Assistant/operador CAD: resolver la correspondencia DWG–PDF y decisión formal A/B/C; luego copia REV03_ACS, dibujo de suministro/retorno, PDFs por planta e isométrico.
4. Copilot: ampliar el validador de segmentos con controles de cotas y conectividad antes de recibir datos medidos.
5. ChatGPT: construir el Excel activo y la memoria de cálculo cuando exista un CSV medido con trazabilidad y estén decididas las entradas de diseño.

## Addendum REV02 — inventarios Claude y control de versiones CAD/PDF

### Inventarios sanitarios Claude existentes

Se encontraron dos inventarios sanitarios más amplios en 05_AUDITS/CLAUDE/:

| Archivo | Registros | Alcance / limitación |
|---|---:|---|
| INVENTARIO_ARTEFACTOS_REV02.csv | 71 | Inventario asociado al DXF REV02 posterior; reporta 22 LAV-2: Ground 1 (330D), First 1 (302C), Second 10 y Third 10. |
| INVENTARIO_ARTEFACTOS_REV02_DXF0329.csv | 73 | Inventario anterior asociado expresamente al DXF de las 03:29; 64 contables + 5 condicionales en plantas, más filas de secciones/no verificables. |

El informe AUDIT_CLAUDE_REV02_CURRENT_DWG.md mapea 10 baños B01–B10 por piso y asocia un LAV-2 a cada baño. Para Third, indica que la posición se obtuvo por el desplazamiento relativo Δx=42.59 y se verificó bloque a bloque. Sin embargo, los PDF First/Second/Third no fueron contrastados visualmente en esa pasada; además, el propio informe declara que el DWG no pudo interpretarse y que todos los conteos proceden del DXF.

El informe AUDIT_CLAUDE_REV02_DXF0329.md describe un procedimiento más fuerte para la versión DXF temprana: superposición de handles y transformación PDF↔DXF en los seis planos, con residuo reportado ≤0.3 pt, y conteos visuales 21/21 bloques en Second y 21/21 en Third. Ese informe limita expresamente sus conclusiones al DXF de las 03:29 y a un DWG de las 09:56; no cubre el DWG local de las 11:23:57 ni la REV02A declarada.

### Cronología DXF y consistencia de hashes

Ambos informes asignan al DXF el mismo SHA-256 a40c12ab…5fb5 y tamaño 6,333,881 B, pero uno informa 03:29:16 y el otro 20:29:16 como hora de guardado. El contenido puede ser idéntico si ambos hashes están bien calculados, pero las marcas de tiempo reportadas no están reconciliadas. No usar esas horas como prueba de cuál exportación refleja el DWG de las 11:23.

### Conjunto PDF

Los seis PDF en GitHub tienen los tamaños informados por el inventario Claude (por ejemplo, Basement 253,489 B y Second 283,257 B). Los seis PDF montados en el entorno de esta conversación tienen otros tamaños (Basement 278,707 B y Second 308,463 B, entre otros), así que no son byte-idénticos a las copias de GitHub. No mezclar geometría, hashes o capturas de ambos conjuntos. Antes de cerrar la comparación, calcular SHA-256 de los archivos locales y registrar explícitamente cuál conjunto se autoriza como REV02 de referencia.

### Ampliación del inventario ACS

La matriz INVENTARIO_PUNTOS_AC.csv ahora contiene 46 registros: 20 duchas asumidas, 20 lavamanos de habitaciones preliminares y 6 candidatos excluidos. Se añadieron los LAV-2 330D (Ground) y 302C (First), que aparecen en el inventario sanitario Claude pero no figuraban entre los candidatos ACS anteriores. Ninguno se incorpora a la demanda hasta confirmar uso y requisito de ACS. No se asignaron UA_AC, caudales ni recirculación a estos dos puntos.

El informe Copilot REV01 y las pruebas reportadas se ejecutaron antes de esta ampliación. El validador no impone un total fijo de registros, pero se debe volver a ejecutar con el CSV de 46 filas y guardar la nueva salida.
