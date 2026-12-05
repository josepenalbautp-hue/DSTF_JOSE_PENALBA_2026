# AUDIT_CAD_ACS_REV00 — AUTODESK ASSISTANT

Fecha del informe recibido: 2026-12-05
Proyecto: DSTF José Peñalba
Archivo analizado según el informe: `01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg`
Original protegido indicado: `00_ORIGINALES_NO_MODIFICAR/DSTF José Peñalba.dwg`
Origen: respuesta de Autodesk Assistant compartida por el diseñador en la conversación. La extracción se atribuye a la conexión AutoCAD/MCP, pero en este registro no se adjuntó un log bruto exportado por la herramienta.

> **Estado de evidencia:** los valores siguientes son resultados REPORTADOS POR AUTODESK ASSISTANT. No equivalen a una comprobación independiente realizada desde esta sesión de ChatGPT. Ninguna entidad fue modificada según el informe.

## 1. Estado del archivo

| Campo | Resultado reportado |
|---|---|
| Archivo activo | `MCP_TEST.dwg` |
| Ruta | `01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg` |
| Original protegido | `00_ORIGINALES_NO_MODIFICAR/DSTF José Peñalba.dwg` |
| Entidades totales | 9,124 |
| Bloques definidos | 34 |
| Capas | 23 |
| Layouts | `Model` + `Projects1200x1100` |
| XREFs | Ninguno |
| Imágenes/PDF underlay | Ninguno |

El informe indica que se trabajó sobre la copia `MCP_TEST.dwg` y que el DWG original no fue modificado.

## 2. Unidades y escala

### Variables reportadas

| Variable | Resultado |
|---|---|
| `INSUNITS` / insertionScale | Inches |
| `MEASUREMENT` | Imperial |
| `LUNITS` / lengthUnit | Decimal |
| Precisión lineal | 4 decimales |
| Unidad angular | Decimal degrees |
| Drawing limits | min (0,0), max (12,9) |

### Geometría medida reportada

| Elemento | Longitud del dibujo | Interpretación métrica reportada |
|---|---:|---:|
| Muro exterior largo | 17.0000 | 17.00 m |
| Muro interior | 4.2000 | 4.20 m |
| Vano de puerta | 0.9000 | 0.90 m |
| Espesor de muro | 0.2000 | 0.20 m |
| Separación entre inodoros | aprox. 0.95 | aprox. 0.95 m |
| Altura de texto de títulos | 0.4000 | 0.40 m |

**Diagnóstico del asistente:** geometría dibujada en metros con cabecera de inserción en pulgadas y configuración imperial.

**Recomendación recibida:** en la copia de trabajo establecer `INSUNITS=6` (Meters), o controlar expresamente la escala de inserción. El propio informe condiciona el cambio a decisión del proyectista.

## 3. Capas

El informe reportó 23 capas. Resumen de las capas de instalaciones y algunas capas de arquitectura:

| Capa | Color reportado | Linetype reportado | Entidades |
|---|---|---|---|
| `gas` | 211 | `GAS_LINE` | Vacía |
| `agua caliente` | 10 (rojo) | `ACAD_ISO12W100` | Vacía |
| `agua fría` | 150 (cian) | `TRAZO_Y_PUNTO` | Vacía |
| `Layer1` | 150 | `GAS_LINE` | Vacía |
| `SCI` | 110 | `SCILINE` | Vacía |
| `WALL 1 100` | 250 | Continuous | En uso |
| `DOOR WINDOW 1 100` | RGB 102,102,102 | Continuous | En uso |
| `FURNITURE F 1 100` | RGB 147,151,154 | Continuous | En uso |
| `CUT 1 100` | RGB 46,46,46 | `ACAD_ISO12W100` | En uso |

Observaciones reportadas:
- Las capas de instalaciones están creadas pero no contienen redes.
- `Layer1` es genérica y comparte `GAS_LINE` con la capa gas; revisar antes de renombrar/eliminar.
- `agua caliente` tiene el mismo linetype `ACAD_ISO12W100` de la capa de corte; requiere revisión gráfica.
- No existe capa de retorno ACS independiente.
- La capa `agua fría` no debe reutilizarse para representar retorno de agua caliente.

## 4. Puntos terminales reportados

### Lavamanos de habitaciones

El informe presenta esta lista de handles del segundo piso:

`30AC, 30B1, 30BB, 30C0, 30CD, 30DD, 30E0, 30EB, 30F0, 30F3, 30F3`

Afirma 11 instancias de `LAV-2`.

Para el tercer piso presenta:

`3566, 356B, 3575, 357A, 3587, 3597, 359A, 35A5, 35AA, 35AD`

Afirma 10 instancias.

**La lista del segundo piso contiene el handle `30F3` dos veces.** Por lo tanto, la lista textual solo demuestra 10 handles únicos, no 11. Esta discrepancia queda abierta y requiere una consulta real a AutoCAD/MCP antes de corregir el inventario del proyecto.

### Otros puntos candidatos a ACS

| Bloque | Handle reportado | Planta | Interpretación |
|---|---|---|---|
| `cocina-2` | `305D` | First | Fregadero de cocina, candidato a ACS |
| `LAVADERO` | `2C83` | First | Lavadero, candidato a ACS |
| `LAV 2P` | `304A` | First | Fregador doble, candidato a ACS |
| `LAVA-OVALIN` (×9) | varios | Ground + First | Lavamanos públicos, candidatos |
| `LAV-2` | `302C` | First | Lavamanos, candidato |
| `LAV-2` | `330D` | Ground | Lavamanos, candidato |

La conexión a ACS de estos aparatos no queda aprobada por la auditoría; corresponde al proyectista confirmar el uso.

### Duchas

El informe no encontró bloques de ducha en el dibujo. Señala que `P0.6SH`, `P0.601` y `MAMPARA` representan puertas/mamparas y no duchas.

Las 20 duchas (10 en Segundo y 10 en Tercero) se mantienen como supuesto de alcance `A-ACS-002`, autorizado por el diseñador, y deben representarse en una copia de trabajo con simbología/capa diferenciada.

## 5. Ubicación de equipos

El informe no identificó área reservada, bloque ni recinto inequívoco para:
- calentador;
- bomba de recirculación;
- tanque acumulador.

Se enumeraron como posibilidades para estudiar, no como ubicaciones verificadas:
- Basement / área libre;
- Roof Floor / cuarto técnico;
- shaft vertical / equipos distribuidos;
- equipos externos al edificio.

La ubicación sigue siendo una decisión bloqueante para cerrar la topología. No seleccionar una alternativa sin comprobación arquitectónica y del usuario.

## 6. Incidencias reportadas

| ID original | Incidencia | Severidad reportada | Estado |
|---|---|---|---|
| I-01 | INSUNITS Inches vs geometría métrica | Crítica | Pendiente |
| I-02 | `Layer1` genérica con linetype GAS_LINE | Media | Pendiente |
| I-03 | Uso de capa `agua fría` respecto al retorno ACS | Media | Aclarar; no reutilizar |
| I-04 | Falta capa diferenciada de retorno ACS | Media | Pendiente |
| I-05 | 20 duchas asumidas sin bloque CAD | Alta | Supuesto autorizado; insertar en copia |
| I-06 | Sin ubicación definida para calentador/bomba/tanque | Crítica | Pendiente |
| I-07 | Segundo piso reportado con 11 LAV-2, pero la lista repite 30F3 | Alta | Discrepancia detectada; contar handles únicos |
| I-08 | Lavamanos públicos: conexión a ACS sin confirmar | Media | Pendiente |
| I-09 | Diámetros | Alta | Por calcular |
| I-10 | MCP_TEST.dwg no confirmado como REV02 | Alta | Pendiente |

## 7. Alcance realmente completado según el informe

- Auditoría de metrología, variables, capas, bloques y puntos terminales.
- No hay trazado de suministro ACS ni retorno.
- No hay ramales o montantes dibujados.
- No hay longitudes de tubería medidas.
- No hay CSV de segmentos calculado.
- No hay PDF de plantas MEP.
- No hay selección de calentador, tanque o bomba.
- No se verificó correspondencia entre `MCP_TEST.dwg` y los seis planos PDF REV02 del proyecto.

**Conclusión:** este archivo es una auditoría base del estado CAD, no un diseño ni un informe de recirculación terminado. La etapa siguiente es resolver metrología en una copia, reconciliar los handles y preparar el dibujo de trabajo.

## 8. Archivos relacionados
- Orden de trabajo: `ORDEN_CAD_RECIRCULACION.md`
- Base de diseño: `03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BASE_DISENO_AGUA_CALIENTE.md`
- Inventario ACS: `03_ENGINEERING_CALCULATIONS/05_HOT_WATER/INVENTARIO_PUNTOS_AC.csv`
- Plan consolidado: `05_AUDITS/CONSOLIDATED/PLAN_CAD_RECIRCULACION_REV00.md`
