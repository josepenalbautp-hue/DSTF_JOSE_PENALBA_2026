# CHECKLIST QA — BALANCES TÉRMICOS E HIDRÁULICOS ACS Y RECIRCULACIÓN

> **QA PREPARATORIO — PENDIENTE DE DATOS CAD**
>
> Este documento no contiene resultados de proyecto. No se ha calculado ninguna pérdida térmica, caudal de recirculación, balance de ramales, pérdida de carga, punto crítico ni bomba. Todas las casillas están sin marcar a propósito.

| Campo | Valor |
|---|---|
| Archivo | `05_AUDITS/CLAUDE/CHECKLIST_QA_BALANCES_ACS_REV00.md` |
| Revisión / fecha | REV00 · 2026-12-05 |
| Orden de origen | `ORDEN_CLAUDE_AUX3_QA_BALANCES_REV00.md` |
| Fuente académica | DSTF-03-04, pp.32–52 (la numeración del PDF coincide con las diapositivas impresas) y, donde se indica, pp.4–29 de agua potable |
| Repositorio revisado | commit `89ac68c` (clon superficial) |
| Memoria asociada | Cálculo ACS independiente del agua fría (DD-ACS-001) |
| Próximo paso | Mantener QA preparatorio; el QA numérico requiere CSV medido y nueva instrucción |

---

## Nota de actualización posterior a la emisión del checklist — 2026-12-05

Autodesk Assistant REV01 reportó consulta directa del handle `30F3`, con una sola entidad, y enumeró 10 instancias LAV-2 en Segundo y 10 en Tercero. Por tanto, la repetición de `30F3` en REV00 se trata como **error de transcripción resuelto en el informe REV01**, no como discrepancia abierta del inventario. Esta resolución no demuestra que `MCP_TEST.dwg` corresponda a los seis PDF REV02 ni valida la asignación de cada aparato a un recinto; esa comparación sigue pendiente. Ver `AUDIT_CAD_ACS_REV01.md`, `AUDIT_CAD_ACS_REV02.md` y `COMPARACION_DWG_REV02_REV01.md`.

---

## 0. Estado de los datos y alcance

### 0.1 Estado de los CSV de tramos

| Archivo | Columnas | Registros de tramos | Estado |
|---|---|---|---|
| `CAD_SEGMENTS_AC_REV00.csv` | 17 | **0** (solo encabezado) | Plantilla |
| `CAD_SEGMENTS_AC_REV01.csv` | 17 | **0** (solo encabezado) | Plantilla de estructura; ver `CAD_SEGMENTS_AC_REV01_STATUS.md` |

- Las dos copias recibidas tienen el mismo encabezado. Miden 216 bytes (fin de línea CRLF); las del repositorio miden 215 bytes (LF). La diferencia es solo de fin de línea. Se confirmó en REV01; REV00 muestra la misma diferencia de tamaño.
- No existen longitudes, cotas, nodos, accesorios, diámetros, material ni aislamiento medidos. Las coordenadas de lavamanos o camas no son recorridos de tubería (`CAD_SEGMENTS_AC_REV01_STATUS.md`).
- `BALANCES_RECIRCULACION_REV00.xlsx` aún no existe (README de `05_HOT_WATER`).

### 0.2 Qué se puede y qué no se puede hacer ahora

| Actividad | Estado |
|---|---|
| Revisar esquema CSV y preparar validaciones | Permitido (este documento) |
| Preparar controles dimensionales y matriz QA | Permitido (este documento) |
| Probar importadores con datos sintéticos | Permitido solo en archivos separados rotulados TEST; **no se creó ninguno** |
| Pérdidas térmicas reales, Qrec real, balance de ramales | **BLOQUEADO** |
| Pérdidas hidráulicas, punto crítico, selección de bomba | **BLOQUEADO** |
| Auditar el Excel de balances | **BLOQUEADO** (no existe; esperar instrucción) |

### 0.3 Condición para quitar la marca "PENDIENTE DE DATOS CAD"

Se cumplen todas:

- [ ] G1. Existe un DWG autorizado REV03_ACS con suministro y retorno ACS trazados y diferenciados.
- [ ] G2. Existe un CSV con al menos un registro por tramo, medido desde la geometría del dibujo, con trazabilidad y estado verificado.
- [ ] G3. Están cerrados o decididos por escrito: ocupación (A-ACS-004), clase hotelera y lavandería (A-ACS-005), topología (A-ACS-011) y ubicación de calentador y bomba (A-ACS-012).
- [ ] G4. Están registradas en `DESIGN_DECISIONS.md` las decisiones de la sección 8.
- [ ] G5. Llega una instrucción nueva para auditar el Excel.

---

## 1. Reglas de uso

1. Un dato de entrada sin fuente (archivo y página, celda o handle CAD) queda **NO CONFORME**.
2. No completar celdas con valores estimados. Un supuesto se rotula como supuesto (ASSUMPTIONS_REGISTER).
3. No sumar ni mezclar UA_AC del curso con WSFU del IPC.
4. WSFU no es L/s ni caudal de recirculación.
5. Estados propuestos para este checklist: `PENDIENTE`, `OK`, `NO CONFORME`, `BLOQUEADO`, `N/A`.
6. Cada resultado futuro lleva prueba de orden de magnitud y comprobación dimensional (sección 3).

---

## 2. Esquema y contenido del CSV de tramos (QA-CSV)

Columnas esperadas (17), en este orden:

| # | Columna | Unidad o tipo esperado | Control principal |
|---|---|---|---|
| 1 | `ID_Tramo` | texto | Único y no vacío |
| 2 | `Planta` | texto | Coherente con inventario (Segundo, Tercero…) |
| 3 | `Loop_ID` | texto | Cada tramo pertenece a un circuito |
| 4 | `Nodo_Inicial` | texto | Existe y conecta |
| 5 | `Nodo_Final` | texto | Existe y conecta |
| 6 | `Sistema` | texto | Suministro y retorno diferenciados; vocabulario no definido en los archivos revisados, registrarlo |
| 7 | `Longitud_real_m` | m, > 0 | Medida desde la geometría del DWG |
| 8 | `Cota_inicial_m` | m | Mismo datum que la cota final |
| 9 | `Cota_final_m` | m | Ídem |
| 10 | `Accesorios` | texto | Formato no definido; registrar tipo, cantidad y diámetro por tramo |
| 11 | `Diametro_nominal_pulg` | pulg | Dentro de pp.21, 22 y 47 |
| 12 | `Diametro_interior_mm` | mm | Coherente con material y nominal |
| 13 | `Material` | texto | Coincide con una columna de p.47 |
| 14 | `Coef_HazenWilliams_C` | adimensional | Coincide con p.25 |
| 15 | `Aislamiento` | texto | Sí o no, tipo y espesor |
| 16 | `Observacion` | texto | Trazabilidad (handle, capa) |
| 17 | `Estado` | texto | Vocabulario no definido; registrarlo antes de usarlo |

Controles:

- [ ] QA-CSV-01. Encabezado idéntico (17 columnas, mismo orden) entre la revisión recibida y REV00/REV01.
- [ ] QA-CSV-02. `ID_Tramo` único, sin vacíos ni duplicados.
- [ ] QA-CSV-03. `Longitud_real_m` numérica y positiva. Medida desde la geometría de tubería, no desde coordenadas de terminales.
- [ ] QA-CSV-04. Unidad del DWG confirmada antes de importar. La geometría reportada es consistente con metros pese a `INSUNITS=1` (QA ChatGPT, §2). No aplicar escala global 39.37 ni 0.0254.
- [ ] QA-CSV-05. Cotas numéricas, mismo datum. Para cada tramo, |Cota_final − Cota_inicial| ≤ `Longitud_real_m` (la diferencia vertical no puede exceder la longitud).
- [ ] QA-CSV-06. Un nodo compartido tiene la misma cota en todos los tramos que lo usan.
- [ ] QA-CSV-07. Conectividad: sin nodos huérfanos. Suministro y retorno cierran en calentador y bomba (ubicación pendiente, A-ACS-012). Cada ramal llega a un punto terminal.
- [ ] QA-CSV-08. `Sistema` separa suministro y retorno. El retorno ACS no va en la capa `agua fría` (QA ChatGPT, §3).
- [ ] QA-CSV-09. Accesorios: cada codo, te, reducción y válvula del tramo está registrado con su diámetro. Los tipos deben mapearse a la tabla p.26 (unión, reducción, codo 90°, codo 45°, te paso recto, te paso a 90°, retención, compuerta, globo). Un accesorio sin fila en p.26 se señala.
- [ ] QA-CSV-10. La tabla p.26 es para accesorios de cobre. No hay tabla para CPVC en el curso; si el material es CPVC, el uso de p.26 es un supuesto que se registra.
- [ ] QA-CSV-11. Nominal dentro de los tamaños de p.47 (½ a 4 pulg). Fuera de rango: BLOQUEADO.
- [ ] QA-CSV-12. Diámetro interior coherente con p.21 (cobre K, L, M: interior = exterior − 2 × pared, en pulgadas) o p.22 (CPVC, I.D. promedio). Conversión 25.4 mm/pulg.
- [ ] QA-CSV-13. `Material` y tipo de cobre coinciden con una columna de p.47 (acero galvanizado, latón o cobre, cobre tipo L, aislado).
- [ ] QA-CSV-14. `Coef_HazenWilliams_C` toma el valor de p.25 para el material (cobre y latón 130; PVC y CPVC 150). Sin valores inventados.
- [ ] QA-CSV-15. Aislamiento: p.47 distingue solo "aislado" y "sin aislamiento" y no da espesor. Registrar el espesor real si se conoce.
- [ ] QA-CSV-16. Trazabilidad a DWG REV03_ACS (handle o capa) en cada registro. Antes de usarlo, se debe resolver la puerta de base arquitectónica: `MCP_TEST.dwg` todavía no está reconciliado con los seis PDF REV02 (ver `AUDIT_CAD_ACS_REV02.md` §3 y `COMPARACION_DWG_REV02_REV01.md`).
- [ ] QA-CSV-17. Puntos terminales del CSV cuadran con `INVENTARIO_PUNTOS_AC.csv` (44 registros de datos más encabezado). Las 20 duchas llevan la nota SUPUESTO A-ACS-002. El conteo preliminar reportado es 10 LAV-2 en Segundo y 10 en Tercero; la duplicación textual de `30F3` se resolvió en Autodesk REV01. No convertir esos conteos en asignación de recintos verificada hasta comparar los PDF REV02.
- [ ] QA-CSV-18. Cada LAV-2 del inventario queda asociado a un baño/habitación específico usando evidencia de PDF REV02 y, si está disponible, handle CAD; no asignar recinto por proximidad a camas.

---

## 3. Unidades y controles dimensionales (QA-DIM)

### 3.1 Ecuaciones y unidades que el Excel debe respetar

| Magnitud | Ecuación | Unidades | Fuente |
|---|---|---|---|
| Flujo de calor del circuito | Qc = M · Cp · (TE − TS) | Qc en Btu/h, M en lbm/h, TE y TS en °F; Cp = 1 (unidad implícita Btu/lbm·°F) | p.46 |
| Caudal de recirculación | **Qrec (L/s) = M / (2.204 × 3600)** | M en lbm/h, 2.204 lbm/L, 3600 s/h | p.46 corregida (DD-ACS-007) |
| Pérdida térmica por tramo | q (Btu/h·ft) × L (ft) | L del CSV en m: 1 m = 3.2808 ft | p.47 |
| Hazen-Williams | Q = 0.28 · C · D^2.63 · S^0.54 | Q en m³/s, D en m, S en m/m | p.24 |
| Diámetro por Hazen-Williams | D = [Q / (0.28 · C · S^0.54)]^(1/2.63) | Ídem | p.24 |
| Pérdida de carga | hf = S × L_eq, con L_eq = L_real + Σ L_accesorios | m; accesorios por diámetro y tipo de p.26 | pp.26–27 |
| Energía | V²/2g + P/γ + Z (inicial) = V²/2g + P/γ + Z (final) + hf | m de columna de agua | p.27 |
| Demanda Hunter ACS | lectura de la curva en gal/min | 1 gal/min = 0.06309 L/s | pp.38–39 |

### 3.2 Pruebas de unidades (entradas sintéticas de prueba, no son datos del proyecto)

| Prueba | Entrada de prueba | Resultado esperado |
|---|---|---|
| Qrec | M = 1 000 lbm/h | 0.126 L/s. Sin dividir entre 3600 resultan 453.7 L/h, no L/s |
| Caudal por dos rutas | Qc = 1 000 Btu/h, ΔT = 10 °F | Ruta del curso: M = 100 lbm/h, Qrec ≈ 0.0126 L/s. Ruta SI: 0.29307 W por Btu/h, ρ ≈ 1 kg/L, cp ≈ 4 186.8 J/kg·K, ΔT = 5.56 K, resultado ≈ 0.0126 L/s |
| Longitud | 1 m | 3.2808 ft |
| Diferencia de temperatura | 10 °F | 5.56 °C (10 °F no equivale a 10 °C) |
| Potencia térmica | 1 Btu/h | 0.2931 W |
| Carga | 1 psi | 0.703 m de columna de agua |

Nota sobre la densidad: 2.204 lbm/L equivale a ≈ 0.9997 kg/L. El valor del curso se mantiene mientras no haya decisión registrada. La diferencia entre las dos rutas debe explicarse por el redondeo de constantes y quedar documentada.

### 3.3 Controles

- [ ] QA-DIM-01. Toda celda de cálculo del Excel lleva su unidad en el encabezado o en una columna de unidad.
- [ ] QA-DIM-02. `Qrec` se calcula con la división entre 3600 y lleva la nota dimensional (p.46 rotula L/s pero M/ρ da L/h).
- [ ] QA-DIM-03. Las temperaturas de las fórmulas están en °F. Los °C aparecen solo para presentación. Las diferencias de temperatura se convierten con ×5/9, no con −32.
- [ ] QA-DIM-04. Hazen-Williams usa D en m (`Diametro_interior_mm` ÷ 1000) y Q en m³/s (L/s ÷ 1000).
- [ ] QA-DIM-05. Longitud en pies solo para la p.47 y longitud en metros para pp.24–26. Una misma longitud no se convierte dos veces.
- [ ] QA-DIM-06. Presiones y cargas: psi (p.11) y m de columna de agua no se mezclan sin conversión explícita.
- [ ] QA-DIM-07. Se corrió la prueba de las dos rutas de Qrec con entradas de prueba y las diferencias están explicadas.

---

## 4. Controles por etapa

### 4.1 Unidades de artefacto del curso, UA_AC (QA-UA)

- [ ] QA-UA-01. Los valores UA_AC salen solo de la tabla p.37 (agua caliente), con uso privado o público coherente con el recinto.
- [ ] QA-UA-02. La ducha **no** tiene fila en p.37. No se le asigna UA_AC por analogía con "Baño" (A-ACS-009, DD-ACS-006).
- [ ] QA-UA-03. Valor ya registrado para comprobar: 20 lavamanos privados × 0.75 = 15 UA_AC (aritmética correcta; condicional a uso privado, A-ACS-003).
- [ ] QA-UA-04. Hallazgo F-03 resuelto antes de usar lavadoras públicas (ver sección 6).
- [ ] QA-UA-05. La fila "Ducha Sanitaria" de la tabla p.35 no se equipara a las 20 duchas de habitación sin decisión registrada.

### 4.2 WSFU del IPC, criterio externo preliminar (QA-WSFU)

Valores registrados en ASSUMPTIONS_REGISTER (A-ACS-002B) y DESIGN_DECISIONS (DD-ACS-008). **No fueron re-verificados contra el IPC en este QA.**

| Artefacto (uso privado) | Caliente | Fría | Total |
|---|---|---|---|
| Ducha (shower head) | 1.0 | 1.0 | 1.4 |
| Lavamanos | 0.5 | 0.5 | 0.7 |

- [ ] QA-WSFU-01. Aritmética de lo registrado: 20 duchas = 20 caliente, 20 fría, 28 total. 20 lavamanos = 10, 10, 14. Conjunto = 30, 30, 42. (Correcta; el valor de fuente no está verificado.)
- [ ] QA-WSFU-02. Se usa la columna que corresponde a la tubería que se dimensiona (caliente para ACS) y se registra cuál.
- [ ] QA-WSFU-03. WSFU no se convierte directamente a L/s. Requiere el procedimiento o las curvas completas del IPC Appendix E.
- [ ] QA-WSFU-04. WSFU no se usa como caudal de recirculación ni como carga térmica.
- [ ] QA-WSFU-05. Las cifras de caudal de accesorio del IPC (Tablas 604.3 y 604.4: 2.5 gpm a 8 psi, 2.5 gpm a 20 psi con válvula balanceada o termostática, máximo 2.0 gpm a 80 psi) no se intercambian con WSFU ni con Qrec. 2.5 gpm equivale a 9.46 L/min.
- [ ] QA-WSFU-06. No se mezclan en una misma tabla UA_AC y WSFU. Cada cálculo declara su método.
- [ ] QA-WSFU-07. El IPC se rotula "criterio externo preliminar; aplicabilidad local no confirmada". No se llama norma local.

### 4.3 Consumo y almacenamiento (QA-CONS)

- [ ] QA-CONS-01. La dotación p.34 es por persona y por día. Requiere ocupación (A-ACS-004) y clase hotelera (A-ACS-005); ambas **PENDIENTE**, así que no se calcula.
- [ ] QA-CONS-02. No se elige entre hotel con lavandería (120 L), segunda clase (100 L) y tercera clase (80 L) hasta decidir la clase.
- [ ] QA-CONS-03. Los factores hotel de p.35 (demanda 0.25, almacenamiento 0.80) no se usan mientras la cabecera "lts/seg a 60 °C" no se aclare (A-ACS-010).
- [ ] QA-CONS-04. No se mezcla la dotación de agua fría de hotel (p.4: 130 gal por dormitorio) con la de ACS.
- [ ] QA-CONS-05. Cada cantidad indica su unidad y su período (L/persona·día, L/día, L/s).
- [ ] QA-CONS-06. El mínimo instantáneo de regadera de p.10 (18.9 L/min, privado) es del capítulo de agua fría; su aplicación a la rama ACS no está declarada. No se usa como Qrec.

### 4.4 Demanda simultánea (QA-DEM)

- [ ] QA-DEM-01. La demanda de ACS sale de la curva Hunter de pp.38–39 (hoteles y moteles, gal/min contra UA_AC). La entrada es ΣUA_AC (p.37) del tramo servido, no WSFU.
- [ ] QA-DEM-02. Se registra cómo se leyó la curva (digitalización) y su incertidumbre. P.38 usa unidades ×100 y p.39 llega hasta 400 UA.
- [ ] QA-DEM-03. Sin extrapolar fuera del rango de la curva.
- [ ] QA-DEM-04. El coeficiente de simultaneidad f_V = 1/√(n−1) (p.7) es de agua fría y no se aplica al ACS sin decisión. Si se aplicara, n ≥ 2 (n = 1 divide entre cero) y el piso es 0.20.
- [ ] QA-DEM-05. Las duchas no tienen UA_AC (A-ACS-009); queda la brecha de cobertura de la demanda de ACS de habitaciones. Se señala, no se rellena.
- [ ] QA-DEM-06. La demanda de consumo (Hunter) y el caudal de recirculación son magnitudes distintas y se tratan por separado.

### 4.5 Temperaturas (QA-TEM)

- [ ] QA-TEM-01. Escenario base: hotel para aseo humano, calentador 140–150 °F y servicio mínimo 130–140 °F (p.36; A-ACS-006).
- [ ] QA-TEM-02. 180 °F (hotel con lavandería y cocina) no se adopta sin lavandería hotelera confirmada. Un equipo local que lo exija se estudia como booster local.
- [ ] QA-TEM-03. Se define la base de temperatura de cada cálculo, porque aparecen tres: 160 °F de suministro doméstico (p.45), 140–150 °F de calentador del escenario base (p.36) y 140 °F de la tabla de pérdidas (p.47).
- [ ] QA-TEM-04. La p.46 define TE como temperatura de entrada y TS como temperatura de salida, pero no identifica con precisión los nodos físicos/límites del circuito ACS a los que se refiere. Registrar los nodos, sentido del flujo y convención de signo para que Qc resulte positiva.
- [ ] QA-TEM-05. Caída de temperatura del circuito ≤ 10 °F (p.49; A-ACS-007), verificada en cada circuito.
- [ ] QA-TEM-06. (T calentador − caída del circuito) ≥ T mínima de servicio (130–140 °F) en el último consumo del lazo.

### 4.6 Pérdidas térmicas (QA-PT)

- [ ] QA-PT-01. q se toma de p.47 según diámetro nominal, columna de material y aislamiento (rango de la tabla: 15 a 163 Btu/h·ft). Un valor fuera de ese rango es un error.
- [ ] QA-PT-02. La tabla p.47 vale para agua a 140 °F y aire a 70 °F. Si el circuito opera a otra temperatura, se señala y no se inventa una corrección.
- [ ] QA-PT-03. Qc = Σ(q_i × L_i) con L en pies, por tramo, con el material y el aislamiento reales de cada uno.
- [ ] QA-PT-04. Se decide y registra si Qc incluye la línea de suministro y la de retorno (p.46 no lo aclara).
- [ ] QA-PT-05. Prueba de orden de magnitud: Qc positivo y de escala coherente con la longitud total medida.

### 4.7 Caudal de recirculación (QA-REC)

- [ ] QA-REC-01. M = Qc / (Cp × ΔT) con ΔT ≤ 10 °F (p.49). Unidades: lbm/h.
- [ ] QA-REC-02. Qrec (L/s) = M / (2.204 × 3600).
- [ ] QA-REC-03. Verificación independiente por la ruta SI (sección 3.2).
- [ ] QA-REC-04. Qrec no se obtiene de WSFU ni de la demanda Hunter.
- [ ] QA-REC-05. El reparto de Qrec entre ramales es un paso distinto y se documenta (la lámina no define el criterio).

### 4.8 Balance por ramal (QA-BAL)

- [ ] QA-BAL-01. Pérdidas por fricción de cada ramal con Hazen-Williams (p.48): S = [Q / (0.28·C·D^2.63)]^(1/0.54), hf = S × L_eq.
- [ ] QA-BAL-02. L_eq suma los accesorios por diámetro y tipo (p.26). Un accesorio con diámetro distinto al del tramo se señala.
- [ ] QA-BAL-03. Criterio de equilibrio: diferencia entre las pérdidas por fricción de los ramales ≤ 2 % (p.48). La lámina no define el denominador; se registra la fórmula elegida antes de calcular.
- [ ] QA-BAL-04. Se comparan todos los ramales del mismo circuito. Se indica el uso de unidad de balance y válvula de balance (figura p.45).
- [ ] QA-BAL-05. Topología declarada (retorno directo o invertido, figura p.51; A-ACS-011).
- [ ] QA-BAL-06. Velocidad: los límites de pp.12–13 (0.6 a 3 m/s y límite por diámetro) son de agua potable. Su aplicación a ACS no está declarada en pp.44–49; se decide y se registra. Si se usa, v = Q/A con el diámetro interior.
- [ ] QA-BAL-07. No se transfiere automáticamente el límite de 6 m entre artefactos y circuito (p.45, aplicaciones domésticas) al hotel.

### 4.9 Pérdidas de carga y punto crítico (QA-HID)

- [ ] QA-HID-01. Definición de punto crítico declarada. En pp.44–49 no aparece explícita; la figura p.50 marca "Last HW Load on loop" (último consumo del lazo). Se confirma ese criterio o se registra otro.
- [ ] QA-HID-02. Pérdida de carga del circuito de retorno con el mismo Qrec, longitudes equivalentes y diámetros interiores de cada tramo del retorno.
- [ ] QA-HID-03. Tratamiento de las cotas: p.49 compensa solo la pérdida de carga. Se registra si se incluye algún término de elevación (pregunta abierta, sección 8).
- [ ] QA-HID-04. Si se verifica presión en el artefacto, se usa la presión mínima de p.11 con unidades psi convertidas.
- [ ] QA-HID-05. Los términos de la ecuación de energía (p.27) usados se listan con su unidad.

### 4.10 Bomba de recirculación (QA-BOM)

- [ ] QA-BOM-01. Punto de diseño: Q = Qrec y H = pérdida de carga del circuito de retorno (p.49). Sin margen adicional salvo decisión registrada.
- [ ] QA-BOM-02. Selección contra catálogo real (curva Q–H del fabricante). No se inventa modelo ni potencia.
- [ ] QA-BOM-03. El punto de diseño está dentro de la curva del catálogo y se convierten las unidades del fabricante (gpm, ft, m).
- [ ] QA-BOM-04. La bomba admite la temperatura del agua del calentador según su ficha técnica.
- [ ] QA-BOM-05. Diámetro de conexión de la bomba coherente con la línea de retorno.
- [ ] QA-BOM-06. No se selecciona bomba hasta cerrar el balance con datos medidos.

**Fuera de este checklist:** dimensionamiento del calentador y del almacenamiento (pp.40–43 y factores de p.35), bloqueado por ocupación, clase hotelera y unidades de p.35.

---

## 5. Matriz de observaciones QA (plantilla vacía)

Una fila por dato de entrada o resultado auditado cuando haya datos medidos. No rellenar con datos ficticios.

| ID | Dato de entrada | Unidad | Fuente (archivo, pág. o celda) | Ecuación | Resultado | Prueba de orden de magnitud | Estado | Observación |
|---|---|---|---|---|---|---|---|---|
| OBS-001 | — | — | — | — | — | — | PENDIENTE | — |
| OBS-002 | — | — | — | — | — | — | PENDIENTE | — |
| OBS-003 | — | — | — | — | — | — | PENDIENTE | — |

---

## 6. Hallazgos documentales ya detectados en la fuente

Son comprobaciones de la fuente, no resultados de proyecto. Las conversiones son aritmética mía.

| ID | Página | Hallazgo | Acción |
|---|---|---|---|
| F-01 | 34 | "32.7 gal (120 L)": 32.7 gal equivalen a 123.8 L, y 120 L a 31.7 gal. Las demás filas de la tabla son consistentes con 3.785 L/gal dentro del redondeo | Decidir qué unidad rige antes de usar la dotación (diferencia ≈ 3 %) |
| F-02 | 35 | Cabecera "lts/seg calculado a 60 °C" con valores como 8 y 850; no pueden ser L/s | Bloqueo A-ACS-010 |
| F-03 | 6 y 37 | Lavadoras de uso público. P.6: 8 lb → 3 / 2.25 / 2.25; 16 lb → 4 / 3 / 3. P.37: 8 lb → 3 / 3 / 3; 16 lb → 4 / 2.25 / 2.25 (total / fría / caliente). Los valores de **agua fría y agua caliente** para las filas de 8 lb y 16 lb aparecen intercambiados entre ambas diapositivas; los totales no cambian. | No usar lavadoras públicas hasta aclarar (lavandería no verificada) |
| F-04 | 46 | Qrec rotulado L/s, pero M/ρ da L/h | Aplicada la corrección con ÷3600 (DD-ACS-007) |
| F-05 | 46 | TE y TS se rotulan como temperaturas de entrada y salida, respectivamente, pero no se identifica el límite físico/nodos concretos del circuito ACS ni el sentido de referencia | QA-TEM-04 |
| F-06 | 45, 36, 47 | Tres bases de temperatura: 160 °F, 140–150 °F y 140 °F | QA-TEM-03 |
| F-07 | 48 | Equilibrio ≤ 2 % sin definir la referencia | QA-BAL-03 |
| F-08 | 45 | Límite de 6 m para aplicaciones domésticas | No transferir a hotel |

---

## 7. Dependencias abiertas (ASSUMPTIONS_REGISTER)

| ID | Tema | Estado | Bloquea |
|---|---|---|---|
| A-ACS-004 | Ocupación | PENDIENTE | QA-CONS-01 |
| A-ACS-005 | Clase hotelera y lavandería | PENDIENTE | QA-CONS-02, QA-TEM-02 |
| A-ACS-009 | UA_AC de ducha | PENDIENTE en el curso | QA-UA-02, QA-DEM-05 |
| A-ACS-010 | Unidades de p.35 | BLOQUEO | QA-CONS-03 |
| A-ACS-011 | Topología de recirculación | PENDIENTE DE CAD | QA-BAL-05 |
| A-ACS-012 | Ubicación de calentador y bomba | PENDIENTE | QA-CSV-07, QA-BOM-06 |
| A-ACS-013 | Duplicación textual de `30F3` en el conteo LAV-2 de Segundo | RESUELTA EN AUDIT_CAD_ACS_REV01; asignación a recintos sigue pendiente | No bloquea el conteo preliminar; ver QA-CSV-18 para la reconciliación por recinto |

---

## 8. Preguntas abiertas para el profesor o el diseñador

Cada respuesta debe quedar en `DESIGN_DECISIONS.md` antes de calcular.

1. ¿Qué nodo es TE y cuál es TS en Qc = M·Cp·(TE − TS)?
2. ¿Qc incluye las pérdidas de la línea de suministro y la de retorno, o solo una?
3. ¿Qué temperatura base se usa para la tabla de pérdidas de p.47 (140 °F) frente al escenario de calentador 140–150 °F?
4. ¿Cómo se reparte Qrec entre ramales?
5. ¿Con qué referencia se calcula la diferencia del 2 % de p.48?
6. ¿Se aplican a ACS los límites de velocidad de pp.12–13?
7. ¿La altura de la bomba incluye algún término de elevación, o solo la pérdida de carga del retorno (p.49)?
8. ¿Qué UA_AC o método se usa para duchas en hotel, dado que p.37 no las incluye?
9. ¿Qué unidad rige en p.34 para la dotación de 32.7 gal / 120 L?
10. ¿Es válida la tabla p.26 de accesorios de cobre si el material es CPVC?

---

## 9. Trazabilidad de lo revisado

- `BASE_DISENO_AGUA_CALIENTE.md`, `CAD_SEGMENTS_AC_REV00.csv`, `CAD_SEGMENTS_AC_REV01.csv`, `CAD_SEGMENTS_AC_REV01_STATUS.md`, `README.md` e `INVENTARIO_PUNTOS_AC.csv` (solo encabezado y número de líneas) de `03_ENGINEERING_CALCULATIONS/05_HOT_WATER/`.
- `DSTF-03-04.pdf`, pp.32–52, y pp.4–29 donde se indica.
- `QA_AUTODESK_ASSISTANT_ACS_AND_IPC_REV00.md`, `ASSUMPTIONS_REGISTER.md`, `DESIGN_DECISIONS.md`.
- No se verificó el IPC 2024 contra su fuente original. No se abrió AutoCAD ni ningún DWG.
- No se modificó ningún archivo existente.
