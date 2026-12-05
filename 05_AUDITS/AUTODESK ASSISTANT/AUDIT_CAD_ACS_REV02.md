# AUDIT_CAD_ACS_REV02 — AUTODESK ASSISTANT

**Proyecto:** DSTF_JOSE_PENALBA_2026  
**Archivo auditado reportado:** \`01_CAD/99_MCP_SANDBOX/MCP_TEST.dwg\`  
**Fecha del informe recibido:** 2026-12-05  
**Revisión:** REV02  
**Elaborado originalmente por:** Autodesk Assistant  
**Registro en GitHub:** transcripción normalizada incorporada por ChatGPT a partir del contenido pegado por el proyectista.  
**Estado de evidencia:** datos de AutoCAD/MCP reportados por Autodesk Assistant; no son una inspección independiente ejecutada por ChatGPT en AutoCAD.

> **Conclusión ejecutiva:** El informe REV02 no presenta cambios respecto al estado del DWG reportado en REV01. La fase A (consulta del DWG) se declara completada por Autodesk Assistant. La fase B (comparación contra los PDF REV02) sigue incompleta; por tanto, la equivalencia DWG–REV02 no está demostrada y no se autoriza todavía la creación de REV03 ni el trazado ACS definitivo.

---

## 1. Resumen de resultados

| Elemento | Resultado reportado | Estado de control |
|---|---|---|
| Archivo activo | MCP_TEST.dwg | Reportado por Autodesk |
| Entidades | 9,124 | Reportado por Autodesk |
| Bloques definidos | 34 | Reportado por Autodesk |
| Capas | 23 | Reportado por Autodesk |
| Límites | (0,0)–(12,9) | Obsoletos según el propio informe |
| INSUNITS | Inches (1) | Conflicto con geometría interpretada en metros |
| MEASUREMENT | Imperial | Conflicto con geometría métrica |
| LAV-2 Second Floor | 10 | Conteo único reportado |
| LAV-2 Third Floor | 10 | Conteo único reportado |
| Handle 30F3 | Una entidad | Duplicación previa fue error de transcripción |
| Duchas en CAD original | Ninguna encontrada | Las 20 duchas permanecen como supuesto A-ACS-002 |
| Correspondencia con seis PDF REV02 | No demostrada | Fase B incompleta |
| Copia REV03_ACS | No creada | Bloqueada |
| PDF de plantas ACS | No creado | Bloqueado |
| CSV de segmentos medidos | No creado | No hay recorridos dibujados |

## 2. Fase A — Verificación del DWG por MCP

### 2.1 Documento activo

| Campo | Resultado reportado |
|---|---|
| Nombre | \`MCP_TEST.dwg\` |
| Ruta | \`C:\\Users\\josep\\Downloads\\ELECTROMECÁNICA\\SEMESTRE 2 2026\\thermal and fluid design\\DSTF_JOSE_PENALBA_2026\\01_CAD\\99_MCP_SANDBOX\\MCP_TEST.dwg\` |
| Entidades | 9,124 |
| Bloques definidos | 34 |
| Capas | 23 |
| Límites declarados | (0,0) → (12,9) |

El propio informe indica que la geometría llega aproximadamente a X≈300, Y≈80. Los límites declarados no representan el extent real y deben revisarse en la copia de trabajo, no en el original.

### 2.2 Unidades y metrología

| Variable | Valor reportado | Diagnóstico |
|---|---|---|
| \`MEASUREMENT\` / measurement | Imperial (0) | Conflicto con geometría métrica |
| \`LUNITS\` / lengthUnit | Decimal | — |
| \`INSUNITS\` / insertionScale | Inches (1) | Conflicto con geometría interpretada como metros |
| \`LUPREC\` / lengthPrecision | 4 | — |
| Unidad angular | Decimal degrees | Correcta según informe |

Dimensiones que Autodesk Assistant declara medidas:

| Elemento | Longitud en unidades de dibujo | Interpretación métrica reportada |
|---|---:|---:|
| Muro exterior largo (Basement) | 17.0000 | 17.00 m |
| Muro interior | 4.2000 | 4.20 m |
| Vano de puerta | 0.9000 | 0.90 m |
| Espesor de muro | 0.2000 | 0.20 m |
| Separación entre inodoros | ≈0.95 | ≈0.95 m |

Autodesk Assistant concluye que 1 unidad de dibujo equivale a 1 m. Recomienda cambiar \`INSUNITS\` a 6 (Meters) únicamente en una copia de trabajo y sin escalar geometría.

**Control obligatorio antes de insertar referencias externas:** crear copia independiente, registrar las variables iniciales, corregir INSUNITS solo en la copia y medir una dimensión conocida antes/después. El vano de 0.9000 debe conservarse en 0.9000. No ejecutar \`SCALE\` ni utilizar una opción que reescale objetos.

### 2.3 Capas

El informe reporta 23 capas. Las capas de instalaciones y algunas capas arquitectónicas relevantes son:

| Capa | Color | Linetype | Lineweight | Estado |
|---|---|---|---:|---|
| \`0\` | 7 | Continuous | 0.25 mm | En uso |
| \`Defpoints\` | 7 | Continuous | 0.25 mm | En uso |
| \`5\` | 252 | Continuous | 0.25 mm | En uso |
| \`0.1\` | 1 | Continuous | 0.25 mm | En uso |
| \`0.2\` | 2 | Continuous | 0.25 mm | En uso |
| \`0.25\` | 171 | Continuous | 0.25 mm | En uso |
| \`0.5\` | 5 | Continuous | 0.25 mm | En uso |
| \`1\` | 2 | Continuous | 0.25 mm | En uso |
| \`2\` | 2 | Continuous | 0.25 mm | En uso |
| \`4\` | 21 | Continuous | 0.25 mm | En uso |
| \`DOOR WINDOW 1 100\` | RGB 102,102,102 | Continuous | 0.15 mm | En uso |
| \`FURNITURE F 1 100\` | RGB 147,151,154 | Continuous | 0.13 mm | En uso |
| \`WALL 1 100\` | 250 | Continuous | 0.30 mm | En uso |
| \`TREE I 1 100\` | RGB 175,180,207 | Continuous | 0.09 mm | En uso |
| \`SEGMENTED 1 100\` | 253 | Continuous | 0.35 mm | En uso |
| \`HATCH F 1 100\` | RGB 201,201,201 | Continuous | 0.00 mm | En uso |
| \`CUT 1 100\` | RGB 46,46,46 | ACAD_ISO12W100 | 0.05 mm | En uso |
| \`01-Text 1 100\` | 250 | Continuous | 0.25 mm | En uso |
| \`gas\` | 211 | GAS_LINE | 0.25 mm | Vacía |
| \`agua caliente\` | 10 | ACAD_ISO12W100 | 0.25 mm | Vacía |
| \`agua fría\` | 150 | TRAZO_Y_PUNTO | 0.25 mm | Vacía |
| \`Layer1\` | 150 | GAS_LINE | 0.25 mm | Vacía |
| \`SCI\` | 110 | SCILINE | 0.25 mm | Vacía |

Capas ACS que el informe indica que todavía no existen en el archivo activo:

- \`ACS-RETORNO\`
- \`ACS-DUCHAS-SUPUESTO\`
- \`ACS-EQUIPOS\`
- \`ACS-VALVULAS\`
- \`ACS-ANOTACIONES\`

**Criterio de proyecto:** no reutilizar \`agua fría\` para retorno de ACS. La capa \`agua caliente\` existente requiere revisión gráfica de linetype y ploteo antes de adoptarse.

### 2.4 Conteo y handles LAV-2

Autodesk Assistant reporta 22 instancias LAV-2 en todo el dibujo: 10 en Second, 10 en Third y dos adicionales en First/Ground.

**Second Floor — 10 instancias**

| # | Handle | X | Y | Rotación | ScaleX |
|---:|---|---:|---:|---:|---:|
| 1 | 30AC | 181.1027 | 29.2769 | 180° | −1 |
| 2 | 30B1 | 181.2527 | 29.2769 | 180° | +1 |
| 3 | 30BB | 181.1027 | 25.6769 | 0° | +1 |
| 4 | 30C0 | 181.2527 | 25.6769 | 360° | −1 |
| 5 | 30CD | 177.6527 | 21.8269 | 180° | −1 |
| 6 | 30DD | 181.9527 | 21.1769 | 180° | −1 |
| 7 | 30E0 | 182.1027 | 21.1769 | 180° | +1 |
| 8 | 30EB | 174.3027 | 32.1269 | 90° | −1 |
| 9 | 30F0 | 179.7740 | 36.4554 | 273° | −1 |
| 10 | 30F3 | 180.6527 | 34.2267 | 90° | +1 |

**Third Floor — 10 instancias**

| # | Handle | X | Y | Rotación | ScaleX |
|---:|---|---:|---:|---:|---:|
| 1 | 3566 | 223.6901 | 29.2769 | 180° | −1 |
| 2 | 356B | 223.8401 | 29.2769 | 180° | +1 |
| 3 | 3575 | 223.6901 | 25.6769 | 0° | +1 |
| 4 | 357A | 223.8401 | 25.6769 | 360° | −1 |
| 5 | 3587 | 220.2401 | 21.8269 | 180° | −1 |
| 6 | 3597 | 224.5401 | 21.1769 | 180° | −1 |
| 7 | 359A | 224.6901 | 21.1769 | 180° | +1 |
| 8 | 35A5 | 216.8901 | 32.1269 | 90° | −1 |
| 9 | 35AA | 222.3615 | 36.4554 | 273° | −1 |
| 10 | 35AD | 223.2401 | 34.2267 | 90° | +1 |

Otras instancias reportadas:

| Handle | Planta | X | Y |
|---|---|---:|---:|
| 302C | First Floor | 122.7858 | 36.1024 |
| 330D | Ground Floor | 75.0135 | 34.5930 |

**Resolución de 30F3:** el informe confirma una sola entidad con ese handle. La repetición en REV00 fue un error de transcripción; no existe undécimo lavamanos en Second Floor.

## 3. Fase B — Comparación DWG–PDF REV02

### 3.1 Limitación exacta reportada por Autodesk Assistant

Autodesk Assistant declara que su sesión dispone de herramientas para consultar el DWG activo en AutoCAD, pero no de lectura de archivos locales, acceso a GitHub, apertura de PDF ni ejecución de shell. Por ello no pudo abrir los seis PDF REV02.

**La Fase B no está completa.** La matriz que sigue tiene datos en la columna DWG, pero no tiene datos comprobados de la columna PDF REV02. Los renglones no demuestran coincidencia.

### 3.2 Matriz parcial de elementos observados en el DWG

| Nivel | Característica | Dato reportado en DWG MCP_TEST | Estado frente a REV02 | Evidencia/observación reportada |
|---|---|---|---|---|
| Basement | Título | Basement Floor Plan | No verificable | MTEXT en X≈25.4, capa 01-Text 1 100 |
| Basement | Núcleo sanitario | Un núcleo X≈28–38, Y≈59–72 | No verificable | Bloques 6C-ACADEMY, 1C-TOPPIECE×3, ovalin, 7C-TOPPIECEFLUX×2; función exacta no confirmada |
| Basement | Parking/vehículos | AUTO 3×3 + Mercd1_p×1 | No verificable | Handles 2C49, 2C4A, 2C5C, 3140 |
| Basement | Muro exterior | 17.00 unidades | No verificable | Capa WALL 1 100; interpretación 1 unidad = 1 m |
| Ground | Título | Ground Floor Plan | No verificable | MTEXT X≈71.8 |
| Ground | SS.HH. públicos | Dos núcleos X≈69–76 | No verificable | INODORO-FLUX×5, urinario×2, LAVA-OVALIN×5, MINUSVALIDO×1 |
| Ground | Accesibilidad | Un sanitario accesible reportado | No verificable | Handle 331F, X=75.13, Y=36.33 |
| First | Título | First Floor Plan | No verificable | MTEXT X≈123.9 |
| First | Programa | Residencial mixto reportado | No verificable | CAMA×3, cocina-2, LAVADERO, LAV 2P, REFRI 2P |
| First | Fregadero | cocina-2 en X=121.39, Y=29.38 | No verificable | Handle 305D |
| Second | Título | Second Floor Plan | No verificable | MTEXT X≈174.3 |
| Second | LAV-2 habitaciones | 10 instancias, X≈174–182 | No verificable | Ver tabla de handles §2.4 |
| Second | INO-1 | 5 instancias | No verificable | Handles 30AB, 30B0, 30BA, 30BF, 30CC |
| Second | Urinales | 1 urinario | No verificable | Handle 30CE, X=177.65 |
| Second | Camas | 7 reportadas | No verificable | CAMA×4 + CAMA1.5×2 + CAMA1B×1 |
| Second | Bloque anónimo | 5 × A$C1E3A252D | No verificable | Handles 317B–317D, 3EEA, 3EE9 |
| Third | Título | Third Floor Plan | No verificable | MTEXT X≈216.7 |
| Third | LAV-2 habitaciones | 10 instancias, X≈216–224 | No verificable | Ver tabla de handles §2.4 |
| Third | INO-1 | 5 instancias reportadas | No verificable | El informe menciona handles 3565–35B0 sin detallar la lista completa en esta fila |
| Third | Urinales | 1 urinario | No verificable | Handle 3588, X=220.24 |
| Third | Camas | 7 reportadas en un renglón, pero desglose suma 8 | No verificable | CAMA×5 + CAMA1.5×2 + CAMA1B×1; inconsistencia aritmética por resolver |
| Third | Bloque anónimo | 4 × A$C1E3A252D | No verificable | Handles 3CD0–3CD2, 3EE9 |
| Roof | Título | Roof Floor Plan | No verificable | MTEXT X≈265.8 |
| Roof | Contenido | Dos puertas reportadas; sin sanitarios/camas reportados | No verificable | Handles 36EB, 36B8 |

**Nota:** “No verificable” significa que el dato del DWG no se comparó contra la lámina PDF correspondiente. No significa que el dato del DWG sea falso.

## 4. Fase C — Recomendación de base

La Fase B no es concluyente por falta de acceso de Autodesk Assistant a los PDF.

Opciones que el informe deja al proyectista:

- **A:** MCP_TEST.dwg corresponde suficientemente a REV02 y se autoriza usarlo como base.
- **B:** existe otro DWG que debe usarse; se debe indicar su ruta.
- **C:** REV02 solo existe en PDF, no hay DWG equivalente y se autoriza utilizar MCP_TEST con las discrepancias documentadas.

**Decisión del proyectista: PENDIENTE.** No seleccionar automáticamente A, B ni C.

## 5. Fases D/E — Preparación y dibujo

**Estado: BLOQUEADAS.**

No se ha creado:
- \`01_CAD/REV03_ACS/DSTF_JOSE_PENALBA_REV03_ACS.dwg\`
- PDF de plantas ACS.
- CSV con segmentos de tubería medidos.
- Geometría de suministro y retorno.
- Inventario gráfico de las 20 duchas.

La ubicación de calentador, bomba y tanque no fue definida. Las alternativas Basement, Roof, First y shaft permanecen como opciones por analizar, no decisiones.

## 6. Incidencias y observaciones añadidas a REV02

| ID | Incidencia | Severidad | Estado |
|---|---|---|---|
| I-01 | INSUNITS=Inches y geometría interpretada en metros | Crítica | Abierta; corregir solo en copia autorizada |
| I-02 | Layer1 tiene nombre genérico | Media | Abierta; no renombrar/eliminar sin revisar entidades |
| I-04 | No existen capas ACS diferenciadas | Media | Abierta |
| I-05 | 20 duchas no existen en el CAD original | Alta | Supuesto A-ACS-002; no insertadas |
| I-06 | Ubicación de equipos sin resolver | Crítica | Abierta |
| I-07 | A$C1E3A252D: Second=5, Third=4 | Alta | Diferencia reportada; función desconocida |
| I-10 | MCP_TEST no comparado con PDF REV02 | Alta | Abierta |
| I-13 | Límites (0,0)–(12,9) no reflejan extent real | Media | Abierta |
| I-14 | Desglose de camas en Third suma 8 aunque el informe declara 7 | Media | Inconsistencia interna del informe; verificar |
| I-15 | Handle “124.24” aparece en una lista de INO-1 de First Floor | Media | Posible error de transcripción/coordenada; verificar antes de usar |

### 6.1 Otras incidencias de calidad de datos

- En el informe se reporta que Second tiene 7 camas y se desglosa CAMA×4 + CAMA1.5×2 + CAMA1B×1 = 7.
- Para Third se reporta “7 instancias” en la matriz de fase B, pero el desglose CAMA×5 + CAMA1.5×2 + CAMA1B×1 suma 8. No corregir el conteo sin volver a consultar los bloques.
- En el resumen de First Floor, “124.24” aparece en la lista de handles para INO-1; dado el formato, podría tratarse de una coordenada o error de captura. No tratarlo como handle válido sin comprobarlo.
- La ausencia de bloques de escalera/ascensor no demuestra ausencia de geometría arquitectónica de escaleras o ascensores; la geometría puede estar dibujada con líneas/polilíneas.

## 7. Estado real de entregables según el informe recibido

| Entregable | Estado |
|---|---|
| Contenido de AUDIT_CAD_ACS_REV02 | Proporcionado en el chat; registrado en GitHub por ChatGPT |
| COMPARACION_DWG_REV02_REV01 | Proporcionado parcialmente en el chat; registrado en GitHub por ChatGPT |
| DWG REV03_ACS | No creado |
| PDF de plantas verificadas | No creado |
| CSV de segmentos medidos | No creado |
| Balances térmicos e hidráulicos | No iniciados |
| Excel activo e informe PDF final | No generados |

**La creación de este documento en GitHub no significa que Autodesk Assistant haya escrito en el workspace ni que se haya modificado el DWG.**

## 8. Próximas acciones

1. Completar la comparación de los seis PDF REV02 con el DWG por una herramienta que sí pueda abrir ambos tipos de archivo.
2. Resolver la decisión A/B/C de la Fase C.
3. Solo tras esa decisión, preparar copia REV03_ACS protegida y validar unidades.
4. Confirmar puntos terminales y ubicación de equipos.
5. Dibujar suministro y retorno en la copia de trabajo.
6. Exportar longitudes, cotas, nodos y accesorios reales a CSV.
7. Iniciar balances térmicos/hidráulicos solo con esos datos medidos.

**Avance global del proyecto: se mantiene en 30%.**
