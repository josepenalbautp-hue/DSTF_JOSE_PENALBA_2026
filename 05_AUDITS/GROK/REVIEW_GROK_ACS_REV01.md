# REVIEW_GROK_ACS_REV01 — REVISIÓN CRÍTICA INDEPENDIENTE

**Proyecto:** DSTF_JOSE_PENALBA_2026  
**Fecha:** 2026-12-05  
**Revisor:** Grok (xAI)  
**Alcance:** Control conceptual, dimensional y de aplicación de supuestos sobre ACS, WSFU (IPC) y recirculación.  
**Base revisada:**
- `QA_AUTODESK_ASSISTANT_ACS_AND_IPC_REV00.md`
- `AUDIT_CAD_ACS_REV01.md`
- `BASE_DISENO_AGUA_CALIENTE.md`
- `INVENTARIO_PUNTOS_AC.csv`
- `ASSUMPTIONS_REGISTER.md`
- `DESIGN_DECISIONS.md`

**Aviso explícito:** Esta revisión es un control de coherencia interna y de riesgos de aplicación. **No constituye certificación normativa**, no valida la adopción legal del IPC 2024 en Panamá, ni sustituye la aprobación del profesor o de la autoridad competente. No se ejecutó conexión local a AutoCAD/MCP desde esta sesión.

---

## 1. Resumen ejecutivo

El paquete de documentos muestra un nivel de disciplina metodológica superior al habitual en entregables preliminares. Los riesgos más graves (mezcla de unidades, conversión dimensional errónea de recirculación, sobreconteo de lavamanos y uso indebido de capas) están identificados y controlados en las decisiones DD-ACS-001 a DD-ACS-010 y en el registro de supuestos.

Se detectan, sin embargo, puntos que aún pueden generar error de cálculo o de trazado si se relaja la disciplina actual:

| Severidad | Cantidad | Tema principal |
|-----------|----------|----------------|
| CRÍTICO   | 1        | Correspondencia no demostrada MCP_TEST ↔ PDF REV02 |
| MAYOR     | 3        | Datos faltantes para balance térmico/hidráulico; unidades de p.35; ocupación/clase hotelera |
| MENOR     | 4        | Etiquetado de coordenadas de ducha; Layer1; límites de dibujo; booster local de cocina |

La revisión confirma que las preguntas de control formuladas se responden de forma afirmativa en la documentación actual, con las matizaciones que se detallan a continuación.

---

## 2. Respuestas a las preguntas de control

### 2.1 ¿Se mantienen separados UA_AC del curso y WSFU del IPC?

**Sí.**  
- DD-ACS-001 y DD-ACS-008 establecen memoria de cálculo independiente.  
- A-ACS-002B y A-ACS-003 reiteran explícitamente: “No sumar WSFU con UA_AC” y “Mantener ambas metodologías separadas”.  
- En `INVENTARIO_PUNTOS_AC.csv` las columnas `UA_AC_unidad` / `UA_AC_total` solo se rellenan para lavamanos (0.75); las duchas quedan sin UA_AC (correcto, porque p.37 no tiene fila ducha).  
- El factor IPC se documenta únicamente como referencia externa preliminar.

**Estado:** Correcto y bien documentado. No se detecta mezcla en los archivos revisados.

### 2.2 ¿Se está tratando WSFU como unidad de carga y no como L/s ni como recirculación?

**Sí.**  
- A-ACS-002B: “WSFU no equivale a L/s ni a caudal de recirculación”.  
- QA_REV00 §4: “WSFU es una carga de artefactos… No es directamente L/s ni el caudal térmico de recirculación”.  
- Se indica que la recirculación se determina por balance de pérdida de calor + ΔT, no por suma de WSFU.

**Estado:** Correcto. El riesgo residual es que un colaborador posterior ignore las notas y use WSFU como caudal; por eso debe mantenerse la advertencia en cada hoja de cálculo.

### 2.3 ¿Los valores IPC 2024 de shower head — private (Cold 1.0, Hot 1.0, Total 1.4) se etiquetan como referencia externa preliminar, sin afirmar adopción legal local?

**Sí.**  
- DD-ACS-008 y A-ACS-002B lo declaran explícitamente.  
- QA_REV00 §4: “Condición jurisdiccional: el IPC se adopta aquí como referencia externa preliminar… No se afirma que sea el código legalmente adoptado por Panamá”.  
- Se recomienda confirmar con el profesor/autoridad.

**Estado:** Correcto. La etiqueta es suficiente; no elevar a “código de proyecto” sin confirmación.

### 2.4 ¿Las 20 duchas están marcadas como supuesto A-ACS-002 y no como bloques CAD?

**Sí.**  
- A-ACS-002, DD-ACS-003 e inventario CSV: todas las filas SH-*-B** llevan estado `SUPUESTO_AUTORIZADO_NO_CAD`.  
- AUDIT_CAD_ACS_REV01 confirma: “No se identificaron bloques de ducha en el dibujo”.  
- Las coordenadas del anexo de Autodesk Assistant están etiquetadas como “estimaciones no verificadas”.

**Estado:** Correcto. Mantener la etiqueta en cualquier inserción CAD futura.

### 2.5 ¿El rango de calentador 140–150 °F y servicio 130–140 °F se presenta como escenario basado en el material del curso, no como criterio universal?

**Sí.**  
- DD-ACS-009 y A-ACS-006 lo presentan como “escenario base preliminar” tomado de DSTF-03-04 p.36 (hotel para aseo humano).  
- Se excluye expresamente 180 °F mientras no se confirme lavandería hotelera o sanitización.

**Estado:** Correcto.

### 2.6 ¿La conversión de recirculación desde M lbm/h es dimensionalmente correcta: Qrec (L/s) = M / (2.204 × 3600)?

**Sí.**  
- BASE_DISENO_AGUA_CALIENTE.md p.46 y QA_REV00 §6 documentan la corrección.  
- M/rho produce L/h; la división adicional por 3600 es obligatoria para obtener L/s.  
- DD-ACS-007 registra la decisión.

**Estado:** Correcto. Debe aparecer como fórmula controlada en el Excel de cálculo, con nota dimensional visible.

### 2.7 ¿Se usa ΔT y pérdida térmica para determinar caudal de recirculación, en vez de sumar WSFU?

**Sí, conceptualmente.**  
- El curso (p.46–p.49) y los supuestos A-ACS-007 / A-ACS-008 lo establecen: Qc = M·Cp·ΔT → M → Qrec; pérdidas tabuladas a 140 °F / 70 °F; ΔT máximo 10 °F.  
- WSFU se limita al dimensionamiento de tuberías de suministro (método IPC Appendix E).

**Estado:** Correcto en la documentación. Aún no hay longitudes reales ni tabla de tramos, por lo que el cálculo numérico no puede ejecutarse.

### 2.8 ¿La recomendación de 180 °F se limita a necesidad de sanitización confirmada y se evalúa refuerzo local?

**Sí.**  
- DD-ACS-009 y A-ACS-006: no adoptar 180 °F sin confirmación de lavandería/cocina; evaluar booster dedicado si un equipo local lo exige.

**Estado:** Correcto.

### 2.9 ¿Qué datos siguen faltantes para balances térmicos/hidráulicos y selección de bomba?

Datos críticos aún no disponibles (estado “PENDIENTE” o “NO DISPONIBLES”):

1. **Correspondencia MCP_TEST.dwg ↔ PDF REV02** (I-10). Sin ella no hay base geométrica confiable.  
2. **Longitudes reales de suministro y retorno** (no existe red dibujada).  
3. **Ubicación definitiva de calentador, tanque y bomba** (cuatro alternativas sin decisión).  
4. **Material, diámetro nominal y aislamiento** de cada tramo (necesarios para pérdidas térmicas y Hazen-Williams).  
5. **Ocupación de diseño y clase hotelera** (A-ACS-004, A-ACS-005).  
6. **Confirmación de uso privado de los 20 lavamanos** y de conexión a recirculación.  
7. **Criterio de unidades de la tabla p.35** (¿L/s o L/día? ¿periodo?).  
8. **Topología de montantes y ramales** (isométrico y nodos).  
9. **Caudal real del cabezal de ducha** (ficha del accesorio; IPC Table 604.3/604.4 como referencia de capacidad, no intercambiable con WSFU).

Sin estos datos no es posible cerrar Qrec, seleccionar bomba ni dimensionar diámetros finales.

---

## 3. Hallazgos clasificados

### CRÍTICO

| ID | Hallazgo | Evidencia | Corrección propuesta | Estado |
|----|----------|-----------|----------------------|--------|
| G-C01 | Correspondencia entre `MCP_TEST.dwg` y los seis PDF arquitectónicos REV02 **no demostrada**. Autodesk Assistant declaró que los PDF no estaban disponibles en su sesión. | AUDIT_CAD_ACS_REV01 §7; QA_REV00 §2; I-10 | Antes de cualquier trazado REV03_ACS: comparar planta por planta (ejes, cotas, recintos, orientación). Si no existe DWG fuente equivalente, documentar discrepancias y decidir formalmente la base de trabajo. No trazar como si ya estuviera reconciliado. | ABIERTO |

### MAYOR

| ID | Hallazgo | Evidencia | Corrección propuesta | Estado |
|----|----------|-----------|----------------------|--------|
| G-M01 | Falta de longitudes, cotas, accesorios y topología real impide el balance térmico/hidráulico y la selección de bomba. | AUDIT §8–9; A-ACS-011; A-ACS-012 | Dibujar suministro + retorno en copia de trabajo (`REV03_ACS`) con capas diferenciadas; generar CSV de tramos; solo entonces calcular pérdidas y Qrec. | ABIERTO |
| G-M02 | Ocupación y clase hotelera no definidas → demanda diaria y volumen de almacenamiento bloqueados. | A-ACS-004, A-ACS-005; BASE_DISENO p.34 | Solicitar al diseñador/profesor la ocupación de diseño y la clase de hotel (con/sin lavandería). | ABIERTO |
| G-M03 | Tabla de demanda DSTF-03-04 p.35 sigue con unidades ambiguas (“lts/seg calculado a 60 °C”). Riesgo de usar cifras como caudales instantáneos. | BASE_DISENO p.35; A-ACS-010 | No utilizar las cifras numéricas hasta aclarar significado y periodo con el material del curso. Mantener bloqueo. | ABIERTO |

### MENOR

| ID | Hallazgo | Evidencia | Corrección propuesta | Estado |
|----|----------|-----------|----------------------|--------|
| G-m01 | Coordenadas de duchas del anexo Autodesk Assistant son estimaciones por proximidad a camas; no verificadas contra PDF REV02. | AUDIT_CAD_ACS_REV01 §10 | Etiquetar en CAD como `ACS-DUCHAS-SUPUESTO` y nota A-ACS-002. No usar como geometría medida. | CONTROLADO (documentado) |
| G-m02 | Capa `Layer1` comparte linetype GAS_LINE/color cian; estado desconocido. | AUDIT §4; I-02 | Identificar entidades antes de renombrar o eliminar. | ABIERTO |
| G-m03 | Límites del dibujo declarados (0,0)–(12,9) obsoletos respecto a la geometría real (~300 × 80). | AUDIT §2; I-13 | Corregir en copia de trabajo si se confirma necesario; no afecta geometría. | ABIERTO |
| G-m04 | Posible necesidad de booster local para equipos de cocina (si requieren >140 °F) no evaluada aún. | DD-ACS-009 | Documentar cuando se confirme el programa de cocina. | PENDIENTE |

### Hallazgos cerrados / resueltos en REV01

| ID origen | Asunto | Resolución |
|-----------|--------|------------|
| I-11 / I-12 | Handle `30F3` repetido → falso conteo de 11 LAV-2 | Cerrado: lista única de 10 handles en Second y 10 en Third. |
| I-03 | Reutilizar capa agua fría como retorno ACS | Cerrado: prohibido. Crear capa independiente. |
| Conversión Qrec | M/rho sin /3600 | Corregido y registrado (DD-ACS-007). |

---

## 4. Verificación de coherencia entre documentos

| Documento | Coherencia con el resto | Observación |
|-----------|-------------------------|-------------|
| QA_REV00 | Alta | Identificó correctamente el duplicado 30F3 y la separación WSFU/UA_AC. |
| AUDIT_CAD_ACS_REV01 | Alta | Corrige el conteo a 10+10 y cierra I-11/I-12. Refuerza que no hay bloques de ducha. |
| BASE_DISENO_AGUA_CALIENTE | Alta | Mantiene la corrección dimensional y el escenario térmico del curso. |
| INVENTARIO_PUNTOS_AC.csv | Alta | Duchas sin UA_AC; lavamanos con 0.75 y estado preliminar. |
| ASSUMPTIONS_REGISTER | Alta | Todos los supuestos críticos están listados y no se transforman en hechos. |
| DESIGN_DECISIONS | Alta | DD-ACS-001 a 010 cubren las decisiones clave sin contradicciones. |

No se detectan contradicciones internas entre los seis archivos.

---

## 5. Acciones recomendadas (prioridad)

1. **Inmediata (bloqueo de trazado):** Confirmar o descartar equivalencia MCP_TEST ↔ PDF REV02.  
2. **Antes de dimensionar:** Dibujar red de suministro/retorno en copia `REV03_ACS` con capas propuestas (`agua caliente`, `ACS-RETORNO`, `ACS-DUCHAS-SUPUESTO`, etc.).  
3. **Datos de entrada:** Definir ocupación, clase hotelera y uso privado de lavamanos.  
4. **Cálculo:** Solo después de longitudes reales → pérdidas térmicas → M → Qrec (fórmula controlada) → selección de bomba.  
5. **Documentación:** Mantener WSFU y UA_AC en columnas/hojas separadas; nunca sumar.

---

## 6. Conclusión

La documentación actual protege correctamente los puntos de mayor riesgo conceptual (separación de metodologías, conversión dimensional, estatus de supuesto de las duchas y escenario térmico). El cuello de botella real es geométrico y de datos de entrada: sin reconciliación CAD–PDF y sin longitudes de red no es posible avanzar al dimensionamiento ni a la selección de equipos.

Esta revisión no certifica el cumplimiento de ninguna norma local ni la idoneidad del diseño final. Su único objetivo es reducir el riesgo de error metodológico antes de la siguiente puerta de control.

---

**Archivo generado:** `05_AUDITS/GROK/REVIEW_GROK_ACS_REV01.md`  
**Repositorio de referencia:** https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026.git
