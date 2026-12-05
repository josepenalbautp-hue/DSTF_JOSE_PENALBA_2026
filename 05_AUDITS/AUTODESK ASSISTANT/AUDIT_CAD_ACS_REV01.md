# AUDIT_CAD_ACS_REV01 — AUTODESK ASSISTANT

**Proyecto:** DSTF_JOSE_PENALBA_2026  
**Fecha del informe recibido:** 2026-12-05  
**Archivo reportado:** \`01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg\`  
**Origen:** respuesta de Autodesk Assistant compartida por el proyectista en el chat.  
**Estado de evidencia:** valores reportados por Autodesk Assistant mediante su conexión AutoCAD/MCP. ChatGPT no ejecutó de forma independiente esas consultas en AutoCAD. Esta transcripción normalizada no sustituye logs MCP ni capturas del DWG.

## 1. Resultado ejecutivo

- Archivo activo reportado: \`MCP_TEST.dwg\`.
- Entidades: 9,124; definiciones de bloque: 34; capas: 23.
- Límites declarados: (0,0)–(12,9), pero el propio informe señala geometría aproximada hasta X≈300, Y≈80. Los límites declarados no representan el extent real.
- \`INSUNITS=1\` (Inches) y \`MEASUREMENT=0\` (Imperial), mientras que las dimensiones medidas se interpretan como metros.
- 20 bloques \`LAV-2\` reportados en Segundo y Tercero: 10 por planta.
- El handle \`30F3\` existe una sola vez. La duplicación en REV00 fue un error de transcripción de la lista.
- No se encontraron bloques de ducha en el DWG.
- No existe aún geometría de suministro ACS ni de retorno.
- No hay copia REV03_ACS, planos PDF ACS ni CSV de segmentos generados.
- La correspondencia entre \`MCP_TEST.dwg\` y los PDF arquitectónicos REV02 no quedó demostrada porque Autodesk Assistant indicó que no podía abrir esos PDF desde su sesión.

**Conclusión:** REV01 mejora el inventario y la auditoría del DWG, pero no autoriza todavía el trazado definitivo ni el dimensionamiento.

## 2. Archivo, unidades y metrología reportados

| Parámetro | Resultado reportado |
|---|---|
| Archivo | \`MCP_TEST.dwg\` |
| Ruta | \`01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg\` |
| Entidades | 9,124 |
| Bloques definidos | 34 |
| Capas | 23 |
| Layouts | Model + Projects1200x1100 |
| XREFs | Ninguno |
| Imágenes/PDF underlays | Ninguno |
| Límites declarados | (0,0) a (12,9), obsoletos según el informe |
| INSUNITS / insertionScale | Inches (1) |
| MEASUREMENT | Imperial (0) |
| LUNITS / lengthUnit | Decimal |
| Precisión lineal | 4 |
| Unidad angular | Decimal degrees |

Dimensiones de comprobación reportadas:

| Elemento | Longitud en unidades de dibujo | Interpretación reportada |
|---|---:|---:|
| Muro exterior largo | 17.0000 | 17.00 m |
| Muro interior | 4.2000 | 4.20 m |
| Vano de puerta | 0.9000 | 0.90 m |
| Espesor de muro | 0.2000 | 0.20 m |
| Separación entre inodoros | aprox. 0.95 | aprox. 0.95 m |

El informe interpreta la geometría como métrica: 1 unidad de dibujo ≈ 1 m. Recomienda establecer \`INSUNITS=6\` en una copia de trabajo, sin escalar la geometría. Esto todavía requiere una prueba en copia y verificación de una dimensión conocida antes/después. No ejecutar \`SCALE\` sobre la arquitectura.

## 3. Bloques LAV-2 — listas únicas reportadas

### Segundo piso

| # | Handle | X | Y | Rotación | ScaleX |
|---:|---|---:|---:|---:|---:|
| 1 | 30AC | 181.1027 | 29.2769 | 180° | -1 |
| 2 | 30B1 | 181.2527 | 29.2769 | 180° | +1 |
| 3 | 30BB | 181.1027 | 25.6769 | 0° | +1 |
| 4 | 30C0 | 181.2527 | 25.6769 | 360° | -1 |
| 5 | 30CD | 177.6527 | 21.8269 | 180° | -1 |
| 6 | 30DD | 181.9527 | 21.1769 | 180° | -1 |
| 7 | 30E0 | 182.1027 | 21.1769 | 180° | +1 |
| 8 | 30EB | 174.3027 | 32.1269 | 90° | -1 |
| 9 | 30F0 | 179.7740 | 36.4554 | 273° | -1 |
| 10 | 30F3 | 180.6527 | 34.2267 | 90° | +1 |

### Tercer piso

| # | Handle | X | Y | Rotación | ScaleX |
|---:|---|---:|---:|---:|---:|
| 1 | 3566 | 223.6901 | 29.2769 | 180° | -1 |
| 2 | 356B | 223.8401 | 29.2769 | 180° | +1 |
| 3 | 3575 | 223.6901 | 25.6769 | 0° | +1 |
| 4 | 357A | 223.8401 | 25.6769 | 360° | -1 |
| 5 | 3587 | 220.2401 | 21.8269 | 180° | -1 |
| 6 | 3597 | 224.5401 | 21.1769 | 180° | -1 |
| 7 | 359A | 224.6901 | 21.1769 | 180° | +1 |
| 8 | 35A5 | 216.8901 | 32.1269 | 90° | -1 |
| 9 | 35AA | 222.3615 | 36.4554 | 273° | -1 |
| 10 | 35AD | 223.2401 | 34.2267 | 90° | +1 |

Otras instancias reportadas: \`302C\` en First Floor (X=122.7858, Y=36.1024) y \`330D\` en Ground Floor (X=75.0135, Y=34.5930).

**Resultado informado:** 10 LAV-2 en Segundo y 10 LAV-2 en Tercero. El handle \`30F3\` es una sola entidad y la lista REV00 lo repitió accidentalmente. Esta comprobación resuelve la discrepancia textual de REV00, pero la evidencia deberá conservarse con exportación/captura MCP o consulta reproducible.

## 4. Capas reportadas

Se reportaron 23 capas. Las capas relevantes:

| Capa | Color | Linetype | Estado |
|---|---:|---|---|
| \`gas\` | 211 | GAS_LINE | Vacía |
| \`agua caliente\` | 10 | ACAD_ISO12W100 | Vacía |
| \`agua fría\` | 150 | TRAZO_Y_PUNTO | Vacía |
| \`Layer1\` | 150 | GAS_LINE | Vacía |
| \`SCI\` | 110 | SCILINE | Vacía |

El informe indica que no existen todavía \`ACS-RETORNO\`, \`ACS-DUCHAS-SUPUESTO\`, \`ACS-EQUIPOS\`, \`ACS-VALVULAS\` ni \`ACS-ANOTACIONES\`. La capa de agua fría no debe representar el retorno ACS. La capa \`agua caliente\` existe, pero su linetype necesita revisión gráfica antes de adoptarse.

## 5. Duchas y puntos terminales

No se identificaron bloques de ducha en el dibujo. Las referencias \`P0.6SH\`, \`P0.601\` y \`MAMPARA\` fueron interpretadas por Autodesk Assistant como puertas/mamparas, no como duchas.

Las 20 duchas (10 en Segundo y 10 en Tercero) siguen siendo el supuesto de diseño autorizado \`A-ACS-002\`, no elementos originales verificados en CAD. Autodesk propuso coordenadas aproximadas basadas en proximidad a camas; no deben insertarse como definitivas hasta contrastarlas con los PDF REV02 y validar la ubicación en cada recinto.

## 6. Alternativas de ubicación de equipos — sin decisión

| Alternativa | Planta | Evidencia reportada | Riesgos/validaciones |
|---|---|---|---|
| Alt-A | Basement | Zona libre aproximada X=28–45, Y=19–37 | Confirmar uso del recinto, drenaje, ventilación, mantenimiento |
| Alt-B | Roof Floor | Baja ocupación reportada | Carga estructural, intemperie, acceso, protección y ruta vertical |
| Alt-C | First Floor | Zona cercana a cocina/lavadero X≈121–127 | Espacio reducido, interferencia con uso de cocina |
| Alt-D | Shaft vertical | Posible montante central | No hay shaft confirmado en esta auditoría |

No seleccionar calentador, bomba ni tanque por conveniencia geométrica únicamente. Hace falta verificar arquitectura, programa, disponibilidad de servicio y mantenimiento.

## 7. Correspondencia con REV02

**Estado: PENDIENTE / NO DEMOSTRADA.**

Autodesk Assistant declaró que los seis PDF REV02 no estaban disponibles en su sesión. Por tanto, no comparó \`MCP_TEST.dwg\` con:

- \`02_EXPORTACIONES/PDF/BASEMENT_FLOOR_PLAN_REV02.pdf\`
- \`02_EXPORTACIONES/PDF/GROUND_FLOOR_PLAN_REV02.pdf\`
- \`02_EXPORTACIONES/PDF/FIRST_FLOOR_PLAN_REV02.pdf\`
- \`02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf\`
- \`02_EXPORTACIONES/PDF/THIRD_FLOOR_PLAN_REV02.pdf\`
- \`02_EXPORTACIONES/PDF/ROOF_FLOOR_PLAN_REV02.pdf\`

No afirmar equivalencia DWG–REV02 hasta comparar distribución, ejes, cotas, recintos, orientación y elementos arquitectónicos clave por nivel. Si no existe DWG fuente correspondiente, elevar al proyectista la decisión de utilizar MCP_TEST como base de trabajo con discrepancias documentadas.

## 8. Incidencias y decisiones pendientes

| ID | Asunto | Estado tras REV01 |
|---|---|---|
| I-01 | INSUNITS en pulgadas con geometría interpretada en metros | Abierta; corregir solo en copia y verificar |
| I-02 | Layer1 genérica | Abierta; no renombrar/eliminar sin identificar entidades |
| I-03 | Reutilizar agua fría como retorno ACS | Cerrada: prohibido |
| I-04 | Falta capa independiente ACS-RETORNO | Abierta |
| I-05 | 20 duchas ausentes en CAD original | Abierta; supuesto autorizado, ubicaciones sin verificar |
| I-06 | Ubicación de calentador/bomba/tanque | Abierta; cuatro alternativas no aprobadas |
| I-07 | Diferencia Second vs Third en bloque anónimo | Reportada; causa por investigar |
| I-08 | ACS en lavamanos públicos | Pendiente de confirmar |
| I-09 | Diámetros de tuberías | Fuera de alcance de esta auditoría |
| I-10 | Correspondencia con REV02 | Abierta; no demostrada |
| I-11 | Handle 30F3 repetido en REV00 | Cerrada como error de transcripción |
| I-12 | Once LAV-2 reportados en Segundo | Cerrada: la lista única reportada contiene 10 |
| I-13 | Límites del dibujo obsoletos | Abierta; corregir en copia si se confirma necesario |

## 9. Entregables reales al cierre de REV01

| Entregable | Estado |
|---|---|
| Informe de auditoría REV01 transcrito en este archivo | Registrado aquí por el equipo del proyecto; no fue escrito automáticamente por Autodesk Assistant |
| DWG de trabajo REV03_ACS | No generado |
| PDF de plantas ACS | No generado |
| CSV de segmentos medidos | No generado; no hay recorridos trazados |
| Balance térmico/hidráulico | No iniciado |
| Excel activo e informe final PDF | No generados |

**Conclusión de control:** no aumentar el avance global del proyecto ni declarar completado el paquete ACS. La próxima puerta de control es comparar los PDF REV02 con el DWG activo, conservar evidencia y decidir formalmente la base CAD de REV03_ACS.


## 10. Anexo — coordenadas de duchas propuestas por Autodesk Assistant

**Estado:** estimaciones no verificadas. Autodesk Assistant indicó que las posiciones se estimaron por proximidad a bloques de camas. No se compararon con los PDF REV02; por lo tanto, no utilizar como coordenadas de inserción ni como geometría medida.

### Segundo piso — propuestas

| Referencia de habitación | Handle cama reportado | X cama | Y cama | X ducha propuesta | Y ducha propuesta |
|---|---|---:|---:|---:|---:|
| H-2-01 | 2E1D | 177.78 | 27.55 | ≈177.5 | ≈23.5 |
| H-2-02 | 30AF | 184.62 | 27.55 | ≈184.5 | ≈23.5 |
| H-2-03 | 30BE | 184.63 | 27.40 | ≈184.5 | ≈23.5 |
| H-2-04 | 2E1E | 172.68 | 36.00 | ≈172.5 | ≈32.5 |
| H-2-05 | 30EE | 177.80 | 36.29 | ≈177.5 | ≈32.5 |
| H-2-06 | 30F7 | 181.25 | 34.93 | ≈181.0 | ≈32.5 |
| H-2-07 | 2E1C | 183.45 | 20.24 | ≈183.0 | ≈23.5 |
| H-2-08 | 30CB | 177.80 | 20.58 | ≈177.5 | ≈23.5 |
| H-2-09 | 30AB / 30B0 | 181.10 | 29.88 | ≈181.0 | ≈27.5 |
| H-2-10 | 30BA / 30BF | 181.10 | 25.13 | ≈181.0 | ≈27.5 |

### Tercer piso

No se proporcionó una tabla equivalente de coordenadas propuestas para las duchas del tercer piso en el informe REV01 compartido. No extrapolar automáticamente las coordenadas de Segundo a Tercero.

