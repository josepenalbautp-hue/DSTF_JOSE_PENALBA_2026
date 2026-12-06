# REDTEAM_TOPOLOGY_BALANCES_ACS_REV01 — Grok red-team técnico post-topología

**Proyecto:** DSTF_JOSE_PENALBA_2026  
**Fecha:** 2026-12-05  
**Revisor:** Grok (xAI)  
**Orden maestra:** `05_AUDITS/WORK_ORDERS/01_EJECUCION_CAD_ACS_REV03_STAGE1.md`  
**Issue de seguimiento:** [#1](https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026/issues/1)  
**Commit base de referencia:** f5a3a0d3ac530097d26c7a670253fd0f427cfe72  
**Alcance de esta revisión:** Red-team de la topología T1/T2 seleccionada (o recomendada) y de los datos CAD entregados por Autodesk. Buscar contradicciones, circuitos incompletos, retorno mal conectado, cargas excluidas, confusión WSFU/UA_AC, unidades inconsistentes, pérdida térmica por segmento sin aislamiento/material, uso incorrecto de ΔT≤10 °F y selección de bomba que no corresponda al retorno.

**Aviso:** Esta revisión no es certificación normativa ni de cálculo. No inventa coordenadas, longitudes, diámetros, caudales ni equipos. Diferencia explícitamente CAD_VERIFICADO / FUENTE-PDF / SUPUESTO / INFERENCIA / PENDIENTE. No repite conclusiones de REVIEW_GROK_ACS_REV01 salvo cuando la nueva evidencia de topología las modifica.

---

## 0. Estado real de la evidencia en el momento de esta revisión

| Elemento | Estado verificado en repositorio | Clasificación |
|---|---|---|
| Red de suministro ACS dibujada | No existe en DWG de trabajo ni en CSV | PENDIENTE |
| Red de retorno ACS dibujada | No existe | PENDIENTE |
| CSV de segmentos medidos | `CAD_SEGMENTS_AC_REV01.csv` es plantilla con **0 registros** | PENDIENTE |
| Topología T1 / T2 | Conceptual; Claude recomienda T1 como base de trabajo CAD y comparar T2 cuando existan longitudes | INFERENCIA / PRELIMINAR |
| Ubicación de calentador / bomba / tanque | Cuatro alternativas (A–D) sin decisión; Alt-A Basement cuestionada por Claude (vehículos dibujados) | PENDIENTE |
| Correspondencia MCP_TEST ↔ PDF REV02 | Sigue incompleta (COMPARACION_DWG_REV02_REV01: 0 filas PDF verificadas) | PENDIENTE (bloqueante de H3/H4) |
| 20 duchas | SUPUESTO A-ACS-002; B08 sin zona húmeda visible en PDF | SUPUESTO AUTORIZADO |
| 20 LAV-2 | 10+10 reportados; B08 reclasificado a candidato no privado (18 × 0.75 = 13.5 UA_AC condicional) | CAD reportado + INFERENCIA de uso |

**Consecuencia directa:** no hay topología física medible sobre la que realizar un red-team de circuitos conectados, longitudes, pérdidas por segmento o bomba. El análisis se limita a la coherencia de los esquemas conceptuales T1/T2, a los riesgos que aparecerán en cuanto se dibuje, y a los datos que siguen bloqueando cualquier balance térmico/hidráulico.

---

## 1. Hallazgos clasificados

### BLOQUEANTES

| ID | Hallazgo | Evidencia | Impacto | Acción requerida |
|----|----------|-----------|---------|------------------|
| RT-B01 | **No existe red dibujada ni segmentos medidos.** El CSV de segmentos es plantilla vacía. No hay nodos, longitudes, conectividad ni accesorios. | `CAD_SEGMENTS_AC_REV01_STATUS.md`; orden Stage1 H4 | Imposible calcular pérdidas térmicas, Qrec, balance hidráulico o seleccionar bomba. Cualquier cifra numérica de caudal o potencia sería inventada. | Operador CAD debe completar H1–H4 (copia REV03_ACS, trazado de suministro/retorno con nodos, exportación CSV con longitudes medidas). No avanzar a balances hasta tener ≥1 registro real por tramo. |
| RT-B02 | **Correspondencia DWG–PDF REV02 sigue abierta.** Autodesk Assistant no pudo comparar los seis PDF. Claude confirma que MCP_TEST no se contrastó integralmente. | `COMPARACION_DWG_REV02_REV01.md`; AUDIT_CLAUDE_TOPOLOGY_REV01 §0 | La base geométrica de T1/T2 puede no coincidir con la arquitectura oficial. Trazar sobre una base no reconciliada propaga error a todo el circuito. | Cerrar Puerta 1 (comparación planta por planta) antes de aceptar H3. |
| RT-B03 | **Ubicación de equipo ACS (calentador/bomba/tanque) no decidida y Alt-A (Basement) debilitada.** Claude documenta cuatro vehículos y contorno en L dentro del “zona libre” reportada en REV01. | AUDIT_CLAUDE_TOPOLOGY_REV01 §3.1; AUDIT_CAD_ACS_REV01 §6 | Sin punto de arranque/fin del circuito no se puede cerrar el lazo de retorno ni definir la altura manométrica de la bomba. | Decidir formalmente ubicación con evidencia arquitectónica (no por conveniencia geométrica). Documentar en DESIGN_DECISIONS. |

### MAYORES

| ID | Hallazgo | Evidencia | Impacto | Acción requerida |
|----|----------|-----------|---------|------------------|
| RT-M01 | **T1 asume montantes únicos y lazos horizontales por planta, pero las rutas verticales (S-B, S-C, S-D) no tienen función MEP confirmada.** Son recuadros con “X” sin rótulo. | AUDIT_CLAUDE_TOPOLOGY_REV01 §2.2, §5 T1 | El esquema conceptual puede requerir ductos inexistentes o de tamaño insuficiente. Riesgo de circuito incompleto o de rutas imposibles. | Antes de trazar: verificar en PDF/sección si S-B/S-C/S-D son shafts disponibles; dimensionar y rotular. Si no, documentar ruta alternativa o bloquear T1. |
| RT-M02 | **Conjunto sur (B08–B10) depende de S-D (candidato no confirmado).** B08 además no muestra zona húmeda en PDF; ducha y posible LAV-2 de uso no privado. | Topología §5 T1/T2; orden Stage1 §2.4–2.5 | Carga del sur puede quedar mal conectada o excluida; retorno de la zona sur puede no cerrar. | En T1: confirmar ruta a B08–B10 o declarar esos puntos fuera de alcance temporal. En schedule marcar B08 expresamente “sin zona húmeda visible”. |
| RT-M03 | **No hay material, diámetro ni aislamiento por tramo.** Las tablas de pérdida térmica del curso (p.47) y Hazen-Williams requieren esos datos. | BASE_DISENO_AGUA_CALIENTE.md p.47–48; A-ACS-008 | Pérdida térmica por segmento no calculable → M y Qrec no calculables. | Una vez dibujados los tramos, asignar material/aislamiento (o valor de diseño documentado) antes de cualquier balance. |
| RT-M04 | **ΔT ≤ 10 °F es criterio del curso para la selección de bomba (p.49), no un valor medido.** Mientras no existan longitudes y pérdidas reales, usarlo como “dato de entrada fijo” sin verificar el ΔT real del circuito es uso incorrecto. | DSTF-03-04 p.49; A-ACS-007 | Bomba sobredimensionada o subdimensionada; recirculación que no mantiene temperatura de servicio. | Calcular primero pérdidas térmicas reales → M → Qrec; luego verificar que el ΔT resultante ≤ 10 °F (o ajustar caudal/aislamiento). No invertir el orden. |
| RT-M05 | **Cargas de First/Ground (cocina, ovalines públicos) siguen fuera del circuito de habitaciones.** I-08 (ACS en lavamanos públicos) pendiente; T3 diferido. | Topología T3; I-08; DD-ACS-009 | Si se decide incluirlas después, el balance de T1 queda incompleto y puede requerir booster o segundo circuito. | Mantener exclusión explícita hasta decisión; no sumar WSFU/UA_AC de públicos al circuito de habitaciones sin autorizarlo. |
| RT-M06 | **Subtotal UA_AC de lavamanos actualizado a 13.5 (18 × 0.75) por reclasificación de B08.** Documentación anterior usaba 15. | Orden Stage1 §2.5; INVENTARIO | Riesgo de usar el valor antiguo en Excel o memoria. | Actualizar inventario, Excel y supuestos; mantener WSFU IPC separado. |

### MENORES

| ID | Hallazgo | Evidencia | Impacto | Acción requerida |
|----|----------|-----------|---------|------------------|
| RT-m01 | T2 (dos zonas) requiere ruta vertical propia para zona B (S-D no confirmado) y más nodos de balance. | Topología §5 T2 | Mayor complejidad; solo justifica si longitudes de T1 resultan excesivas. | Comparar longitudes reales T1 vs T2 cuando existan; no adoptar T2 por defecto. |
| RT-m02 | INSUNITS=1 (inches) vs geometría interpretada en metros persiste. | AUDIT_CAD_ACS_REV02; orden Stage1 §2.3 | Error de escala si se mide sin control. | En copia REV03: verificar dos cotas conocidas, corregir INSUNITS solo en copia, nunca SCALE. |
| RT-m03 | Coordenadas de duchas del anexo Autodesk siguen siendo estimaciones por proximidad a camas; no verificadas. | AUDIT_CAD_ACS_REV01 §10 | Si se insertan como hechos, se contaminan longitudes de ramales. | Insertar solo como SUPUESTO A-ACS-002 en capa dedicada; no usar para medir tramos. |
| RT-m04 | Posible inconsistencia de conteo de camas en Third (declarado 7, desglose suma 8) en informe Autodesk. | COMPARACION_DWG_REV02_REV01 | Bajo impacto en ACS si no se usa para ocupación. | Verificar si se necesita para demanda diaria; si no, ignorar. |

---

## 2. Chequeos específicos solicitados (resultado)

| Chequeo | Resultado | Nota |
|---------|-----------|------|
| Contradicciones en topología T1/T2 | Ninguna interna grave; ambos esquemas son coherentes como conceptos. La contradicción está con la realidad dibujada (ductos sin función, B08 sin zona húmeda, equipo sin ubicación). | — |
| Circuitos incompletos | Sí (conceptual): retorno depende de rutas verticales no confirmadas y de punto de equipo inexistente. | RT-B01, RT-B03, RT-M01 |
| Retorno mal conectado | No evaluable (no dibujado). Riesgo alto si se traza retorno por capa `agua fría` (ya prohibido). | Mantener capa `ACS-RETORNO` independiente |
| Cargas excluidas | Sí: B08 (zona húmeda dudosa), lavamanos públicos, cocina. Correcto mientras se documente. | RT-M05 |
| Confusión WSFU ↔ UA_AC | No detectada en documentos actuales. Separación sigue vigente (DD-ACS-001/008). | No repetir revisión WSFU |
| Unidades inconsistentes | Persistente (INSUNITS vs metros). | RT-m02 |
| Pérdida térmica por segmento sin aislamiento/material | Inevitable hoy: no hay segmentos. | RT-M03 |
| Uso incorrecto de ΔT ≤ 10 °F | Riesgo futuro: usarlo como dato de entrada fijo antes de calcular pérdidas reales. | RT-M04 |
| Selección de bomba que no corresponda al retorno | Imposible hoy. Cuando se calcule, la bomba debe compensar únicamente la pérdida de carga del circuito de retorno (p.49), no del suministro. | Recordatorio de curso |

---

## 3. Qué NO se debe hacer todavía

1. Inventar longitudes a partir de coordenadas de lavamanos o camas.  
2. Rellenar el CSV de segmentos con datos sintéticos presentados como medidos.  
3. Seleccionar diámetro, bomba o capacidad de calentador.  
4. Declarar T1 “aprobada” como topología definitiva sin longitudes ni rutas verticales confirmadas.  
5. Mezclar WSFU IPC con UA_AC del curso en un mismo total.  
6. Usar 180 °F o booster sin documentar la carga de cocina que lo exige.

---

## 4. Condiciones de desbloqueo para la siguiente iteración de red-team

Para que un REDTEAM posterior pueda atacar circuitos reales se requiere:

1. DWG `REV03_ACS` con suministro y retorno conectados, nodos etiquetados, capas diferenciadas.  
2. CSV de segmentos con ≥1 fila real por tramo (longitud medida, nivel, material/aislamiento o valor de diseño documentado).  
3. Decisión formal de ubicación de equipo.  
4. Confirmación o descarte de función MEP de S-B / S-C / S-D.  
5. Actualización del inventario de B08 y del subtotal UA_AC a 13.5 (o el valor que se decida).

Hasta entonces, cualquier balance numérico es prematuro.

---

## 5. Conclusión

La topología T1 es la opción de menor supuesto y está correctamente propuesta como base de trabajo CAD. T2 es alternativa de comparación cuando existan longitudes. No hay, sin embargo, topología física ni datos CAD de segmentos sobre los que realizar un red-team de conectividad, pérdidas o bomba. Los hallazgos bloqueantes (red inexistente, correspondencia DWG–PDF abierta, ubicación de equipo no decidida) impiden el avance a H4/H5.

Esta revisión no certifica el diseño ni la adopción de ninguna norma. Su único propósito es impedir que se avancen cálculos o trazados sobre evidencias aún insuficientes.

**Archivo:** `05_AUDITS/GROK/REDTEAM_TOPOLOGY_BALANCES_ACS_REV01.md`  
**Repositorio:** https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026
