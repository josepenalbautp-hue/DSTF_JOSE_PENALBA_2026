# COMPARACION_DWG_REV02_REV01 — MATRIZ PARCIAL

**Proyecto:** DSTF_JOSE_PENALBA_2026  
**Fecha del informe fuente:** 2026-12-05  
**Elaborado originalmente por:** Autodesk Assistant  
**Registrado en GitHub:** transcripción normalizada por ChatGPT a partir del informe pegado por el proyectista.  
**Estado:** INCOMPLETO — PDF REV02 no comparados por Autodesk Assistant.

## 1. Propósito

Comparar el DWG activo \`MCP_TEST.dwg\` con los seis planos arquitectónicos REV02 para determinar si el DWG es una base razonable para el desarrollo MEP.

## 2. Limitación de acceso reportada

Autodesk Assistant declaró que su sesión permitía consultar el DWG activo en AutoCAD, pero no abrir archivos locales, leer PDF, acceder a GitHub ni ejecutar comandos de shell.

Por esa limitación:
- no llenó la columna PDF REV02;
- no pudo demostrar coincidencia entre DWG y PDF;
- no pudo marcar ninguna fila como coincidente;
- no creó DWG REV03, PDF ni CSV.

La limitación describe la sesión de Autodesk Assistant. No prueba que los PDF no existan en el repositorio local.

## 3. Matriz de comparación — datos DWG

| Nivel | Característica | PDF REV02 | DWG MCP_TEST | ¿Coincide? | Evidencia DWG reportada | Observación |
|---|---|---|---|---|---|---|
| Basement | Título de planta | Pendiente de inspección | Basement Floor Plan | No verificable | MTEXT X≈25.4 | No hay comparación PDF |
| Basement | Orientación/norte | Pendiente | No determinable | No verificable | No se identificó bloque de norte | La orientación debe leerse en lámina |
| Basement | Muros exteriores | Pendiente | Muro largo 17.00 u; espesor reportado 0.20 u | No verificable | Capa WALL 1 100 | 1 u = 1 m según mediciones reportadas |
| Basement | Núcleo sanitario | Pendiente | Núcleo X≈28–38, Y≈59–72 | No verificable | 6C-ACADEMY, 1C-TOPPIECE×3, ovalin, 7C-TOPPIECEFLUX×2 | La función de todos los bloques no está demostrada |
| Basement | Parking/vehículos | Pendiente | AUTO 3×3 y Mercd1_p×1 | No verificable | Handles 2C49, 2C4A, 2C5C, 3140 | Sugiere estacionamiento |
| Basement | Escaleras/elevadores | Pendiente | No identificados como bloques en el reporte | No verificable | No se identificó bloque específico | No equivale a demostrar ausencia de geometría |
| Basement | Puertas | Pendiente | P0.601×2 en X≈28–29 | No verificable | Handles 2C87, 2C88 | Comparar con PDF |
| Ground | Título de planta | Pendiente | Ground Floor Plan | No verificable | MTEXT X≈71.8 | — |
| Ground | Orientación/norte | Pendiente | No determinable | No verificable | Sin bloque identificado | — |
| Ground | Muros exteriores | Pendiente | Muro largo 17.00 u | No verificable | Capa WALL 1 100 | — |
| Ground | SS.HH. masculino | Pendiente | INODORO-FLUX×3, urinario×2, LAVA-OVALIN×5 | No verificable | Handles 2EFC, 2F2B, 2F2C, 2F49, 2F4C, 2F0D, 2F36, 2F4D, 2F52, 2F53 | Conteos reportados |
| Ground | SS.HH. femenino/accesible | Pendiente | INODORO-FLUX×2, MINUSVALIDO×1, LAV-2×1 | No verificable | Handles 2F37, 2F40, 331F, 330D | Verificar distribución y nombres |
| Ground | Puertas | Pendiente | PUERTA 0.90×4, PUERTA 0.70×1 | No verificable | Handles 2F1B, 2F1E, 307D, 307E, 334B | — |
| Ground | Escaleras/elevadores | Pendiente | No identificados como bloques en el reporte | No verificable | — | No equivale a demostrar ausencia de geometría |
| First | Título de planta | Pendiente | First Floor Plan | No verificable | MTEXT X≈123.9 | — |
| First | Programa residencial | Pendiente | Camas, cocina y SS.HH. reportados | No verificable | CAMA×3, cocina-2, LAVADERO, LAV 2P, REFRI 2P | “Programa mixto” es interpretación |
| First | Fregadero cocina | Pendiente | cocina-2 en X=121.39, Y=29.38 | No verificable | Handle 305D | Candidato ACS, no conexión confirmada |
| First | Lavadero | Pendiente | LAVADERO en X=124.39, Y=30.88 | No verificable | Handle 2C83 | Candidato ACS |
| First | SS.HH. | Pendiente | INODORO-FLUX×4, INO-1×2, urinario×1 reportados | No verificable | Handles 307F, 3080, 308E, 308F, 302B y “124.24” | “124.24” no debe aceptarse como handle sin query |
| First | Puertas | Pendiente | PUERTA 0.90×4, PUERTA 0.80×2 | No verificable | Handles 307D, 307E, 30AA, 3C95 | La lista de handles parece parcial |
| Second | Título de planta | Pendiente | Second Floor Plan | No verificable | MTEXT X≈174.3 | — |
| Second | LAV-2 habitaciones | Pendiente | 10 instancias | No verificable | Handles en AUDIT_CAD_ACS_REV01 §3 y REV02 §2.4 | Conteo reportado |
| Second | INO-1 | Pendiente | 5 instancias | No verificable | 30AB, 30B0, 30BA, 30BF, 30CC | — |
| Second | Urinales | Pendiente | 1 urinario | No verificable | Handle 30CE | — |
| Second | Camas | Pendiente | 7 reportadas | No verificable | CAMA×4 + CAMA1.5×2 + CAMA1B×1 = 7 | Desglose consistente |
| Second | A$C1E3A252D | Pendiente | 5 instancias | No verificable | 317B–317D, 3EEA, 3EE9 | Función del bloque anónimo no identificada |
| Second | Puertas | Pendiente | PUERTA 0.90×7, 0.70×7, 0.80×2 | No verificable | Varios handles | Lista no detallada |
| Third | Título de planta | Pendiente | Third Floor Plan | No verificable | MTEXT X≈216.7 | — |
| Third | LAV-2 habitaciones | Pendiente | 10 instancias | No verificable | Handles en AUDIT_CAD_ACS_REV01 §3 y REV02 §2.4 | Conteo reportado |
| Third | INO-1 | Pendiente | 5 instancias | No verificable | Se mencionan 3565, 356A, 3574, 3579, 3586 en otro apartado; REV02 resumen indica 3565–35B0 | Reconciliar lista de handles |
| Third | Urinales | Pendiente | 1 urinario | No verificable | Handle 3588 | — |
| Third | Camas | Pendiente | 7 declaradas, desglose suma 8 | No verificable | CAMA×5 + CAMA1.5×2 + CAMA1B×1 = 8 | Inconsistencia interna |
| Third | A$C1E3A252D | Pendiente | 4 instancias | No verificable | 3CD0–3CD2, 3EE9 | Función del bloque anónimo no identificada |
| Roof | Título de planta | Pendiente | Roof Floor Plan | No verificable | MTEXT X≈265.8 | — |
| Roof | Contenido | Pendiente | Dos puertas; sin sanitarios reportados | No verificable | Handles 36EB, 36B8 | Comparar con PDF |
| Roof | Escaleras/elevadores | Pendiente | No identificados como bloques | No verificable | — | No equivale a demostrar ausencia de geometría |

## 4. Resumen de estado según Autodesk Assistant

| Indicador | Estado reportado |
|---|---:|
| Filas con información de DWG | 34 (cifra declarada por el asistente; conteo no reproducido aquí) |
| Filas con dato extraído de PDF | 0 |
| Filas con coincidencia verificada | 0 |
| Conclusión | Comparación no concluyente; Fase C bloqueada |

## 5. Acciones para cerrar la comparación

El responsable del proyecto o una herramienta con acceso simultáneo al PDF y al DWG debe completar por nivel:

1. Abrir el PDF REV02 correspondiente y registrar la característica realmente visible.
2. Comparar orientación, geometría exterior, muros interiores, núcleos sanitarios, puertas, escaleras/elevadores, cotas y ejes.
3. Marcar cada fila como COINCIDE, NO COINCIDE, PARCIAL o NO VERIFICABLE.
4. Anotar página/hoja y evidencia específica.
5. Registrar cambios entre Segundo y Tercero sin asumir que sean plantas idénticas.
6. Resolver la inconsistencia del conteo de camas en Third y la entrada “124.24”.
7. Emitir recomendación A/B/C para que el proyectista tome la decisión de base CAD.

## 6. Decisión del proyectista — pendiente

- [ ] **A:** MCP_TEST.dwg corresponde suficientemente a REV02; se autoriza crear copia de trabajo.
- [ ] **B:** existe otro DWG correspondiente a REV02. Ruta: ______________________________.
- [ ] **C:** no existe DWG equivalente; se autoriza usar MCP_TEST.dwg con discrepancias registradas.

**No marcar ninguna opción sin completar la revisión de los PDF.**

## 7. Estado de entregables

| Entregable | Estado |
|---|---|
| Matriz DWG–PDF | Parcial: DWG reportado, PDF sin comparar |
| DWG REV03_ACS | No creado |
| PDF de plantas ACS | No creado |
| CSV de segmentos medidos | No creado |
| Balance térmico/hidráulico | No iniciado |

**Conclusión:** la comparación continúa pendiente. No aumentar el avance global por esta matriz parcial ni iniciar trazado definitivo sobre una base no reconciliada.
