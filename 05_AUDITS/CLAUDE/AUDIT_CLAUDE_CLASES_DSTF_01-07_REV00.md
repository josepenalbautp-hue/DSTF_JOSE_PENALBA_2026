# AUDITORÍA DE LAS CLASES — Diseño de Sistemas Térmicos y Fluídicos (DSTF-01 a DSTF-07)

| Campo | Valor |
|---|---|
| Documento | `AUDIT_CLAUDE_CLASES_DSTF_01-07_REV00.md` |
| Fecha | 2026-12-10 |
| Auditor | Claude (auditor operativo; se recomienda contraste técnico independiente) |
| Estudiante | José Peñalba — Universidad Tecnológica de Panamá |
| Curso / profesor | Sistemas Térmicos y Fluídicos — Facultad de Ing. Mecánica — Prof. Marcelo Coronado, Ph.D. |
| Alcance | Contenido de las 177 diapositivas de los 6 PDF de clase. **No** incluye el DWG ni cálculos del proyecto. |
| Estado | BORRADOR REV00 — pendiente de contraste con el profesor |
| Ubicación sugerida | `05_AUDITS/CLAUDE/` |

**Leyenda de severidad**

| Nivel | Criterio |
|---|---|
| CRÍTICA | Puede llevar a un diseño inseguro o a un resultado inválido sin advertencia. |
| ALTA | Error de ecuación, unidades o dato que cambia un resultado de diseño. |
| MEDIA | Ambigüedad o incoherencia que exige aclaración antes de usar el criterio. |
| BAJA | Forma, ortografía, duplicados, rótulos. |

**Estados de verificación:** ✅ VERIFICADO · ❌ DISCREPANCIA · ⚠️ PARCIAL · **NO VERIFICABLE** (falta dato; no se inventa).

**Nota de método.** Se leyó la capa de texto de los 6 PDF y se inspeccionaron visualmente las diapositivas con tablas, fórmulas o gráficas (DSTF-01 p.13 y 19; DSTF-03-04 p.4, 7, 9, 34–37, 46, 50–51; DSTF-05 p.25–32 y 34; DSTF-07 p.25; el resto vino con su imagen incluida). Todos los cálculos se reprodujeron con un script (Python). Los valores "corregidos" de la sección H son **hipótesis del auditor**, no datos del curso: requieren confirmación. Ningún ejemplo numérico de este documento usa datos del proyecto; los valores de entrada vienen de las propias diapositivas o se marcan como ilustrativos.

---

## A. ESTADO GENERAL

**Veredicto:** el material es una buena guía de criterios y de método, pero **no debe copiarse sin contrastar**: contiene errores técnicos, de unidades y de transcripción que afectarían cálculos reales.

| Severidad | Cantidad |
|---|---|
| CRÍTICA | 4 |
| ALTA | 12 |
| MEDIA | 15 |
| BAJA | 9 |
| **Total** | **40** |

**Los 4 hallazgos que conviene aclarar primero con el profesor**

1. **O-01** (DSTF-05 p.9): el fuego Clase D (metales) se asigna a "espumas".
2. **O-02** (DSTF-07 p.26): se afirma que en GLP la presión *aumenta* con la altura; la propia fórmula da lo contrario.
3. **O-03** (DSTF-07 p.25): Renouard de baja presión escrito con presiones al cuadrado y coeficiente 23 200 (inconsistente).
4. **O-04** (DSTF-05 p.25 vs p.33): presión mínima de mangueras 30 psi en una diapositiva y 65 psi en otra.

**Lo que sí resultó consistente (✅)**

- Intensidad de lluvia (294/(36+Tc)) y su conversión a m/s; las 6 curvas coinciden con la gráfica.
- Coeficiente 1.548 de la ecuación de Manning despejada en D (reproducido por derivación) e ida y vuelta Q↔D exacta.
- Tabla de pendientes mínimas por diámetro (da ≈ 3 ft/s a sección llena con N = 0.013).
- Conversiones gpm↔L/s de la tabla de Hunter no ajustada (desviación máx. 0.005 L/s).
- Tablas de consumo de aparatos a gas: las 24 filas cumplen Qn = GC/PCS.
- Factor K de los rociadores (≈ 5.6 y ≈ 8.0), conversiones de la tabla de tubería de SCI, factor de temperatura de vaporización (lineal), geometría de recipientes ASME y de tabla CPVC.

**Cobertura:** no se pudieron cuantificar las gráficas de Hunter de agua caliente (DSTF-03-04 p.38–39) ni leer valores exactos de la curva densidad/área (DSTF-05 p.26): ver sección J.

---

## B. ARCHIVOS EXAMINADOS

| Archivo | Tema | Diapositivas | Lectura |
|---|---|---|---|
| DSTF-01.pdf | Introducción, planos, simbología, desagüe sanitario (Hunter, Manning, Wyly-Eaton, ventilaciones, artefactos) | 25 | Texto + imagen |
| DSTF-02.pdf | Tipos de ventilaciones y pozo de bombeo sanitario | 13 | Texto + imagen |
| DSTF-03-04.pdf | Agua potable (dotación, UA, Hunter, Hazen-Williams, tuberías) y agua caliente (demanda, temperaturas, recirculación) | 53 | Texto + imagen (parcial) |
| DSTF-05.pdf | Sistema contra incendio (fuego, riesgos, rociadores, mangueras, reserva, bombas) | 35 | Texto + imagen |
| DSTF-06.pdf | Desagüe pluvial (método racional, intensidad, Manning, bajantes, drenaje subterráneo) | 19 | Texto + imagen |
| DSTF-07.pdf | Suministro de gas (GN/GLP, propiedades, caudal, simultaneidad, Renouard, tanques) | 32 | Texto + imagen |
| **Total** | | **177** | |

---

## C. ELEMENTOS IDENTIFICADOS

### C.1 Ecuaciones y modelos

| ID | Ecuación / modelo | Ubicación | Estado |
|---|---|---|---|
| EQ-01 | Intensidad de lluvia (MOP) I = a/(b+Tc), 6 periodos de retorno | DSTF-06 p.4–6 | ✅ |
| EQ-02 | Método racional Q = C·I·A | DSTF-06 p.3 | ❌ unidad de Q (O-13) |
| EQ-03 | Manning (Q y D despejado, D = 1.548·(N·Q/S^½)^(3/8)) | DSTF-01 p.15–17; DSTF-06 p.10 | ⚠️ solo sección llena (O-16) |
| EQ-04 | Wyly-Eaton Q = 27.8·rs^(5/3)·D^(8/3) | DSTF-01 p.18; DSTF-06 p.12 | ✅ (coeficiente estándar) |
| EQ-05 | Pozo de bombeo Vp = Qs·Tc | DSTF-06 p.17 | ⚠️ equivalencia de entrada (O-14) |
| EQ-06 | Dotación VD = G·TA; reparto 40 % elevado / 60 % bajo | DSTF-03-04 p.3, 5 | ✅ aritmética |
| EQ-07 | Simultaneidad fV = 1/√(n−1); f = (19+N)/(10(N+1)) ≥ 0.20 | DSTF-03-04 p.7 | ✅ |
| EQ-08 | Hazen-Williams Q = 0.28·C·D^2.63·S^0.54 | DSTF-03-04 p.24 | ✅ (0.5 % vs 0.2785) |
| EQ-09 | Continuidad Q = 2.448·D²·V (gpm, pulg, ft/s) | DSTF-03-04 p.28 | ✅ |
| EQ-10 | Recirculación Qc = M·Cp·(TE−TS); Qrec = M/ρ | DSTF-03-04 p.46 | ❌ unidades (O-08) |
| EQ-11 | SCI: QTR = Ad·ρ; N = QTR/QR; Qnec = 1.15·QTR + Qmang; V = Qnec·t | DSTF-05 p.27–30 | ⚠️ (O-10, O-19) |
| EQ-12 | Gas: Qn = GC/PCS; QSI = A+B+(C+…+N)/2; QSI = ΣQ·SN; PNSI = QSI·PCS | DSTF-07 p.16–23 | ⚠️ (O-12, O-21) |
| EQ-13 | Renouard (casos 1 y 2), ph = 1.293(1−S), V = 354·Q/(P·D²) | DSTF-07 p.25–27 | ❌ casos 2 y vertical (O-02, O-03); V ✅ |
| EQ-14 | Tanque GLP: Rv = K·D·L; MR = (Pt/Rv)·M/1.25 | DSTF-07 p.29–30 | NO VERIFICABLE (O-11) |

### C.2 Tablas de diseño

| Tabla | Ubicación | Estado |
|---|---|---|
| Unidades artefacto (desagüe, uso privado/público) | DSTF-01 p.12 | ✅ consistente con DSTF-03-04 salvo tina (3 vs 2: sistemas distintos) |
| Hunter no ajustada (tanque / fluxómetro) | DSTF-01 p.13 | ✅ conversiones; rótulo L/s ausente (O-34) |
| Ventilaciones: longitud máx. por diámetro de bajante y UA | DSTF-01 p.19–20 | ❌ valor atípico (O-06) |
| Hunter ajustada (gasto probable L/s) | DSTF-03-04 p.9 | ❌ 4 UA no monótono (O-05, O-27) |
| Dotaciones de agua potable (m², dormitorios, hoteles) | DSTF-03-04 p.4 | ⚠️ cuadro sin título (O-15) |
| UA agua fría/caliente | DSTF-03-04 p.6, 37 | ❌ lavadoras intercambiadas (O-09) |
| Caudal instantáneo mínimo / presión mínima / velocidades | DSTF-03-04 p.10–13 | ✅ conversiones |
| CPVC Sch 40/80 (ASTM F441) | DSTF-03-04 p.22 | ✅ geometría; ⚠️ nota ** (O-25) |
| Longitud equivalente de accesorios (cobre, m) | DSTF-03-04 p.26 | ✅ consistente en sentido (no contrastada con fuente) |
| Demanda ACS por artefacto | DSTF-03-04 p.35 | ❌ unidad (O-07) |
| Temperaturas requeridas ACS | DSTF-03-04 p.36 | ⚠️ fila duplicada (O-26) |
| Pérdida de calor en tuberías ACS | DSTF-03-04 p.47 | ⚠️ base 140 °F (O-26) |
| Riesgo vs área/separación de rociadores | DSTF-05 p.17 | ⚠️ (O-17) |
| Manguera/duración por riesgo; caudal y presión mínima | DSTF-05 p.25 | ❌ (O-04, O-10) |
| Tuberías de rociadores por nº de rociadores | DSTF-05 p.31 | ⚠️ (O-18) |
| Tubería principal por caudal y distancia | DSTF-05 p.32 | ✅ conversiones |
| Coeficiente de escorrentía; Manning N; pendientes mínimas | DSTF-06 p.8–9, 11 | ✅ |
| PCS/PCI, densidad, densidad relativa | DSTF-07 p.4–6 | ⚠️ (O-12) |
| Recipientes DOT / ASME | DSTF-07 p.14 | ✅ geometría; ⚠️ falta cilindro 100 lb (O-24) |
| Consumo de aparatos GN / GLP | DSTF-07 p.17–18 | ✅ aritmética; PCS ⚠️ (O-12) |
| Factor de simultaneidad SN (gas) | DSTF-07 p.21 | ⚠️ vacíos (O-21) |
| Longitud equivalente (acero, pies) | DSTF-07 p.24 | ⚠️ unidades (O-22) |

---

## D. DEFICIENCIAS GENERALES DEL MATERIAL

- **D-1 Sin ejemplos resueltos.** Ninguna clase incluye un cálculo completo; no hay un resultado de referencia contra el cual validar el procedimiento.
- **D-2 Unidades mezcladas dentro de un mismo método.** Ejemplos: Q en gpm y L/s (SCI); pies y metros (gas); lbm/h y L/s (recirculación); m/s y pies/s (agua potable vs pluvial); kcal y Btu (gas).
- **D-3 Fuentes y ediciones sin citar.** Las tablas de Hunter, de rociadores y de tuberías de SCI tienen origen en códigos o manuales que no se identifican ni con edición.
- **D-4 Errores de transcripción en tablas** (4 UA, 90.0 m, "2.200", "12.013", etc.).
- **D-5 Variables incompletas:** unidades de D y L en vaporización, definición de M, nota `**` del CPVC, asterisco `20*` de SCI, "Tc" usado con dos significados.
- **D-6 Condiciones de aplicabilidad no declaradas:** clase de riesgo de la tabla de tuberías de rociadores, temperatura de la tabla de pérdidas de calor (140 °F) y rango de la tabla de vaporización (−15 a 20 °F).
- **D-7 Diapositivas incompletas o solo imagen:** "firecycle" y "espuma" sin definición (DSTF-05 p.20); cálculo y selección de bomba sin método (DSTF-03-04 p.30, 49; DSTF-06 p.18); diagramas sin leyenda (DSTF-03-04 p.50–51).
- **D-8 Duplicados** entre DSTF-01 y DSTF-02 (4 diapositivas).
- **D-9 Criterios en conflicto entre diapositivas:** 30 vs 65 psi; 1 h vs 30–120 min; 140 vs 160 °F; pendiente 2 % vs 0.5 %.

---

## E. OBSERVACIONES CLASIFICADAS

Formato: **ID · severidad · ubicación** → Observación / Evidencia / Acción.

### E.1 CRÍTICAS

**O-01 · CRÍTICA · DSTF-05 p.9 (Fuego Tipo D)**
- Observación: para metales combustibles (magnesio, titanio, potasio, sodio) se indica "el agente extintor utilizado es espumas".
- Evidencia: la misma diapositiva dice que esos metales "pueden reaccionar violentamente con el agua"; la espuma es un agente a base de agua. Para Clase D se usan agentes secos específicos para metales.
- Acción: corregir a "polvo químico seco especial para metales (Clase D)" y confirmarlo con el profesor.

**O-02 · CRÍTICA · DSTF-07 p.26 (tuberías verticales de gas)**
- Observación: "para el gas licuado de petróleo, su presión aumenta a medida que se va ganando altura".
- Evidencia: con la fórmula de la propia diapositiva, ph = 1.293·(1−S) mm c.a. por metro: gas natural (S = 0.629) → **+0.480**; propano (S = 1.525) → **−0.679**; butano (S = 1.907) → **−1.173**. El GLP es más denso que el aire: su presión *disminuye* al subir. La afirmación solo es cierta para gas natural.
- Acción: corregir el texto (ver H). Un sentido de signo equivocado subdimensiona la presión disponible en bajantes de GLP.

**O-03 · CRÍTICA · DSTF-07 p.25 (Renouard, caso 2 ≤ 100 mbar)**
- Observación: el caso 2 se escribe PA² − PB² = 23 200·S·LE·Q^1.82·D^−4.82 con P en mbar.
- Evidencia: el caso 1 (P en bar) usa 48.60. Si el caso 2 elevara mbar al cuadrado, el coeficiente equivalente sería 48.6 × 10⁶ = 4.86 × 10⁷, no 23 200. El coeficiente 23 200 es coherente con la **forma lineal** PA − PB = 23 200·S·LE·Q^1.82·D^−4.82 (en mbar): ambos casos coinciden para P ≈ 1.047 bar abs (48.6·1000 / (2·23 200)). Una instalación doméstica de GLP trabaja a 11 pulg c.a. ≈ 27.4 mbar (DSTF-07 p.28), es decir, en el caso 2.
- Acción: corregir a la forma lineal y confirmar con la fuente del profesor. Mientras tanto, **no usar** el caso 2 tal como está impreso.

**O-04 · CRÍTICA · DSTF-05 p.25 vs p.33 (presión mínima de mangueras)**
- Observación: la tabla de p.25 da 30 psi para proyección con mangueras (8 L/s); la p.33 dice que la presión necesaria "según norma será como mínimo de 65 psi para las mangueras".
- Evidencia: ninguna diapositiva aclara si 30 psi es presión en la boquilla y 65 psi presión de bomba. Según NFPA 14 (verificar §7.8 en la edición 2007 de su carpeta), 65 psi corresponde al racor de manguera de 1½" más lejano y 100 psi al de 2½"; 30 psi no coincide con ninguno.
- Acción: pedir al profesor que fije cuál aplica y en qué punto del sistema se mide.

### E.2 ALTAS

**O-05 · ALTA · DSTF-03-04 p.9 (Hunter ajustado, 4 UA)**
- Observación: para 4 UA (tanque) la tabla da 0.46 L/s; para 5 UA da 0.23 L/s.
- Evidencia: la función debe ser creciente; 4 UA > 5 UA es imposible. Verificado en la imagen de la diapositiva.
- Acción: confirmar el valor en la tabla original (hipótesis: 0.16; ver H). Hasta entonces, no usar 4 UA.

**O-06 · ALTA · DSTF-01 p.19 (ventilaciones)**
- Observación: bajante de 5", 500 UA, vent. de 2½" → 90.0 m.
- Evidencia: la misma columna da 11.0 m a 200 UA y 6.0 m a 1 100 UA; 90.0 rompe la tendencia (probable 9.0 con punto decimal desplazado). Además, 4", 100 UA, vent. de 2½" → 60.0 m (serie 60.0 → 27.0 → 21.0 para 100/200/500 UA) es sospechoso.
- Acción: contrastar la tabla con el Decreto 323, art. 75 (NO VERIFICABLE aquí: el texto del artículo no se suministró).

**O-07 · ALTA · DSTF-03-04 p.35 (demanda de agua caliente por artefacto)**
- Observación: el encabezado dice "lts/seg calculado a 60 °C" pero los valores son 8, 15, 300, 550, 850…
- Evidencia: 300 L/s para un baño es físicamente absurdo; los órdenes de magnitud (8 para lavamanos privado, 38 para fregador) corresponden a **L/h**. Verificado en la imagen.
- Acción: corregir el rótulo a L/h y confirmar con el profesor.

**O-08 · ALTA · DSTF-03-04 p.46 (caudal de recirculación)**
- Observación: Qrec = M/ρ, con M en lbm/h y ρ = 2.204 lbm/L, pero el resultado se declara en L/s.
- Evidencia: (lbm/h)/(lbm/L) = **L/h**. Falta dividir entre 3 600. Ejemplo ilustrativo: M = 1 000 lbm/h → 453.7 L/h = 0.126 L/s. Además Cp = 1 sin unidades (Btu/lbm·°F) y la densidad 2.204 lbm/L corresponde a ≈ 4 °C (a 140–160 °F es ≈ 2.16).
- Acción: escribir Qrec [L/s] = M / (ρ·3 600), o expresar el resultado en L/h.

**O-09 · ALTA · DSTF-03-04 p.37 vs p.6 (UA de lavadoras, uso público)**
- Observación: en p.37 la lavadora de 8 lb figura con 3 / 3 / 3 y la de 16 lb con 4 / 2.25 / 2.25; en p.6 la de 8 lb es 3 / 2.25 / 2.25 y la de 16 lb 4 / 3 / 3.
- Evidencia: los factores 0.75 por UA total (3 × 0.75 = 2.25) respaldan la versión de p.6. Verificado en imagen.
- Acción: corregir p.37 (ver H).

**O-10 · ALTA · DSTF-05 p.22, 25, 30 (volumen de reserva)**
- Observación: dos criterios incompatibles. Por un lado: "dos mangueras y 12 rociadores", **una hora** para todos los riesgos (p.22 y 30). Por otro: p.25 da duraciones de 30 min (leve), 60–90 min (ordinario) y 90–120 min (extra), y caudales de cálculo de 5 L/s (rociadores) y 8 L/s (mangueras) sin aclarar si son por unidad o por grupo.
- Evidencia (ilustrativa; valores tomados de las diapositivas): Escenario A, lectura literal de p.25: Qtotal = 1.15·5 + 8 = 13.75 L/s → V(1 h) = **49.5 m³**. Escenario B, 12 rociadores con K = 5.6 a 20 psi (≈ 18.96 L/s) y 2 mangueras de 8 L/s: Qtotal = 1.15·18.96 + 16 = 37.8 L/s → V(1 h) = **136.1 m³**. La diferencia es de 2.7×; en riesgo extra con 120 min se duplicaría de nuevo.
- Acción: pedir una lectura única (por rociador o por grupo; duración por riesgo o fija).

**O-11 · ALTA · DSTF-07 p.29–30 (capacidad del tanque estacionario)**
- Observación: faltan definiciones para aplicar MR = (Pt/Rv)·M/1.25.
- Evidencia: (a) "M = capacidad de los tanques distribuidos en Panamá" no tiene lista de capacidades; (b) D y L en Rv = K·D·L no tienen unidades; (c) dividir entre 1.25 equivale a usar 80 % de llenado (capacidad útil); si el objetivo es hallar el tamaño nominal necesario, la corrección sería ×1.25: sentido NO VERIFICABLE sin ejemplo; (d) la tabla de temperatura llega a 20 °F (factor 2.00); extrapolar a 80 °F daría 5.0, pero la diapositiva no lo autoriza y no fija temperatura de diseño para Panamá.
- Acción: pedir un ejemplo resuelto y la temperatura de diseño.

**O-12 · ALTA · DSTF-07 p.4, 17, 18 (poder calorífico)**
- Observación: p.4 da PCS del gas natural = 10 000 kcal/m³ (PCI = 9 000, p.5), pero la tabla de aparatos de p.17 usa **PCS = 9 500**, que no es ni PCS ni PCI. En GLP, p.18 usa PCS = 26 695 kcal/m³, valor ausente en p.4 (propano 22 380; butano 27 842).
- Evidencia: 26 695 equivale a ≈ 79 % de butano en volumen si fuera mezcla propano-butano; la composición no se declara. La aritmética de las 24 filas es correcta con esos PCS (ver F-14).
- Acción: aclarar con qué PCS se calcula y qué gas representa cada tabla.

**O-13 · ALTA · DSTF-06 p.3 (método racional)**
- Observación: "Q = caudal superficial; m²/seg".
- Evidencia: con I en m/s y A en m², Q = C·I·A tiene unidad **m³/s**. (La conversión de I a m/s en p.4 sí es correcta.)
- Acción: corregir la unidad.

**O-14 · ALTA · DSTF-06 p.17 (pozo de bombeo)**
- Observación: "por cada 0.64 m² de área a drenar equivalen aproximadamente a dos unidades artefacto (intensidad 182 mm/h)".
- Evidencia: 0.64 m² × 182 mm/h = 1.94 L/min (0.0324 L/s); 2 UA con 1 UA ≈ 28.3 L/min (DSTF-01 p.11) = 56.6 L/min. Razón = **29.2**. El área que daría 2 UA a 182 mm/h sería ≈ 18.7 m². (182 mm/h = 7.165 pulg/h sí coincide con p.4.)
- Acción: pedir la fuente de la equivalencia. NO VERIFICABLE como está.

**O-15 · ALTA · DSTF-03-04 p.4 (último cuadro de dotación)**
- Observación: el cuadro "Área; m²" (≤ 40: 530; 41–100: 15 por m²; ≥ 100: 10 por m²) no tiene título (¿tipo de edificación?) ni unidad para "por m²".
- Evidencia: discontinuidad en 100 m²: 15·100 = 1 500 gal/día en el rango 41–100, pero 10·100 = 1 000 gal/día en ≥ 100. Además 40 m² → 530 y 41 m² → 615.
- Acción: no usar hasta que el profesor aclare el uso.

**O-16 · ALTA · DSTF-01 p.14–17; DSTF-06 p.10 (Manning a sección llena)**
- Observación: p.14 indica diseñar tuberías "parcialmente llenas (½, ¾)", pero la ecuación y la fórmula de D de p.15–17 usan R = D/4 (sección llena) sin corrección.
- Evidencia (geometría del círculo, n constante): a ½ de llenado Q = 0.500·Qlleno y V = 1.000·Vlleno; a ¾, Q = 0.912·Qlleno y V = 1.133·Vlleno. Si se diseña a ½, el diámetro requerido es 2^(3/8) = **1.30×** el D de sección llena; a ¾, 1.035×.
- Acción: aclarar qué relación de llenado se debe usar y agregar el factor.

### E.3 MEDIAS

**O-17 · MEDIA · DSTF-05 p.17 (alcance de rociadores)**
- Observación: ligero 21 m² / 4.6 m; ordinario 12 m² / **4.0 m**; extraordinario 9 a 7.5 m² / 2.5 a 3.7 m.
- Evidencia: en NFPA 13 (rociadores spray estándar, según fuentes consultadas) ligero = 225 ft² (20.9 m²) y 15 ft (4.6 m) ✅; ordinario = 130 ft² (12.1 m²) y 15 ft (4.6 m) → la diapositiva da 4.0 m; extra = 100 ft² (9.3 m²) o 90 ft² (8.4 m²) y 12 ft (3.7 m): no se encontró 7.5 m² ni 2.5 m. Además, una malla de 2.5 m de separación solo cubre 6.25 m².
- Acción: comprobar en NFPA 13 (2007), sección de áreas de protección máximas (8.6.2.2.1 en las ediciones consultadas; confirmar numeración en su copia).

**O-18 · MEDIA · DSTF-05 p.31 (tuberías de rociadores)**
- Observación: la tabla (acero: 1"→2, 1¼"→3, 1½"→5, 2"→10, 2½"→30, 3"→60, 3½"→100; cobre: 2"→12, 2½"→40, 3"→65, 3½"→115) coincide, según mi lectura, con el esquema de tuberías de **riesgo ligero** de NFPA 13, pero la diapositiva no dice a qué riesgo aplica.
- Evidencia: "no se bebe superar los 12 m de largo" no indica qué tramo; "4" → Ver sección 4.2" es una referencia suelta.
- Acción: rotular la clase de riesgo y aclarar la restricción de 12 m.

**O-19 · MEDIA · DSTF-05 p.25–29, 33 (cálculo hidráulico)**
- Observación: (a) mezcla de gpm, L/s, ft², m²; (b) factor 1.15 en Qnec sin referencia; (c) "12 rociadores" fijos (p.22) vs N = QTR/QR (p.29); (d) `20*` sin nota; (e) QR se da solo con gráfica, sin Q = K·√P (verificado K ≈ 5.6 y ≈ 8.0, F-20).
- Acción: pedir las notas y las unidades de trabajo.

**O-20 · MEDIA · DSTF-05 p.12, 20**
- Observación: "Sistema firecycle: utilizados durante el incendio" y "Sistema de espuma:" quedan sin definición; "red seca … ya no se instala en Panamá" no cita norma (NO VERIFICABLE).
- Acción: completar con la tarea de investigación de rociadores y citar la norma panameña.

**O-21 · MEDIA · DSTF-07 p.20–21 (simultaneidad, multifamiliar)**
- Observación: la ecuación se escribe QSI = Σ QSI·SN (mismo símbolo a ambos lados; debería ser QSC según la definición). No se aclara si SN multiplica cada término o la suma.
- Evidencia: la tabla SN define 1–10, 15, 25, 40 y > 50; **no hay valor para N = 11–14, 16–24, 26–39 y 41–50**.
- Acción: aclarar notación y criterio de interpolación; NO VERIFICABLE para esos N.

**O-22 · MEDIA · DSTF-07 p.24–25 (longitud equivalente)**
- Observación: la tabla de accesorios está en **pies** y la ecuación de Renouard pide LE en **metros**; D en mm, pero no se entrega tabla de diámetros interiores del acero (solo CPVC en DSTF-03-04).
- Acción: indicar la conversión (1 ft = 0.3048 m) y aportar diámetros interiores; mientras tanto, ejemplo de pérdida de carga NO VERIFICABLE.

**O-23 · MEDIA · DSTF-07 p.28 (pérdida admitida 5 %)**
- Observación: "máximo 5 % de la presión inicial" con operación óptima a 11 pulg c.a.
- Evidencia: si es manométrica, 5 % de 27.4 mbar = **1.37 mbar** (0.55 pulg c.a.); si fuera absoluta, 5 % de ≈ 1 040 mbar ≈ **52 mbar**, 38 veces mayor.
- Acción: aclarar la base. NO VERIFICABLE hasta entonces.

**O-24 · MEDIA · DSTF-07 p.9 y 14 (recipientes)**
- Observación: el isométrico unifamiliar usa cilindros de 100 lb, que no están en la tabla de p.14 (DOT 130–150 gal de agua; ASME 325–2 000 gal). Además PCI se da en kcal/m³ para GN y en kcal/kg para GLP, por lo que no se puede comparar en m³.
- Acción: agregar el cilindro de 100 lb o indicar de dónde se toma su capacidad.

**O-25 · MEDIA · DSTF-03-04 p.22 (CPVC)**
- Observación: la columna "Max. W.P. PSI**" no tiene nota `**` visible; la temperatura de referencia de la presión no se declara.
- Evidencia: p.20 propone CPVC para edificaciones pequeñas, y las presiones de estas tablas suelen estar dadas a temperatura ambiente (73 °F, a confirmar en ASTM F441); a 140–160 °F (agua caliente) la presión admisible baja.
- Acción: pedir la nota y las tablas de derating antes de usar CPVC en agua caliente.

**O-26 · MEDIA · DSTF-03-04 p.36, 45, 47 (temperaturas)**
- Observación: (a) "Hospitales (aseo humano)" aparece dos veces con valores distintos (140–150 °F y 180 °F); (b) la tabla da 140 °F de calentador para residencia, pero p.45 supone 160 °F de suministro; (c) la tabla de pérdidas de calor (p.47) está a 140 °F de agua y 70 °F de aire.
- Evidencia: pérdidas ∝ ΔT: (160−70)/(140−70) = **1.29**.
- Acción: aclarar la temperatura de diseño y corregir pérdidas si se usa 160 °F.

**O-27 · MEDIA · DSTF-03-04 p.9 (Hunter ajustado, otros saltos)**
- Observación: incrementos atípicos frente a vecinos (tanque): 290→300 UA (+0.17); 320→340 (+0.15); 380→390 (+0.16); 600→650 (+0.51). Válvula: 110→120 (+0.12); 380→390 (+0.14). Columna final: 3 100→3 200 (+0.72) con incrementos 0.31, 0.72, 0.62, 0.22 en 3 000–3 400.
- Acción: contrastar con la tabla original (pueden ser valores reales; el patrón sugiere errores de transcripción).

**O-28 · MEDIA · DSTF-03-04 p.34 (dotación de agua caliente)**
- Observación: "32.7 gal (120 L)" aparece en residencia, hospital y hotel.
- Evidencia: 32.7 gal = 123.8 L (+3.2 %); 120 L = 31.7 gal. Las otras 10 conversiones cuadran (±0.3 %).
- Acción: confirmar cuál de los dos valores es el original.

**O-29 · MEDIA · DSTF-01 p.9, 17; DSTF-06 p.7–8 (pendientes)**
- Observación: la colectora sanitaria tiene "pendiente mínima de 2 %" (DSTF-01 p.9; DSTF-06 p.7: "recomendada 2 %"), pero la tabla de pendientes mínimas da 0.5 % para "≤ 12"" (DSTF-01) o 12" (DSTF-06).
- Evidencia: no hay criterio para diámetros intermedios. A 2 % y N = 0.009, una tubería de 4" tiene V = 1.36 m/s (4.45 ft/s) a sección llena; la de 12", 2.82 m/s (9.27 ft/s): ambas dentro de 3–12 ft/s.
- Acción: confirmar con Decreto 323, art. 30 (pendientes). NO VERIFICABLE aquí.

**O-30 · MEDIA · DSTF-01 p.13 y 19; DSTF-06 p.17 (rango de la tabla de Hunter)**
- Observación: la tabla no ajustada llega solo a 35 UA, mientras la tabla de ventilación va hasta 5 600 UA y la de pozo de bombeo remite a esa tabla.
- Acción: pedir la tabla para > 35 UA o el método (NO VERIFICABLE).

**O-31 · MEDIA · DSTF-03-04 p.38–39, 50–51**
- Observación: las gráficas de Hunter de agua caliente (p.38–39) son solo imagen y no se pueden cuantificar. p.50 (circulación tradicional, en inglés) y p.51 (retorno directo/invertido, de un esquema de radiadores) no tienen leyenda ni conexión explícita con el cálculo.
- Acción: pedir las gráficas con valores y explicar el uso de los dos esquemas.

### E.4 BAJAS

- **O-32 Erratas:** "no se bebe" (DSTF-05 p.31); "Caudad" (p.30); "30.5 M" (p.32); "balante pluvial" (DSTF-06 p.13); "Cuarto de aceo" (DSTF-01 p.12); "ARTÍCULO N° 30 (pendientes" sin cierre de paréntesis (DSTF-02 p.12); "Gastos probable" (DSTF-03-04 p.9).
- **O-33 Duplicados:** DSTF-02 p.2 = DSTF-01 p.10; DSTF-02 p.12 ≈ DSTF-01 p.24; "Fregador" repetido (DSTF-01 p.22–23).
- **O-34** DSTF-01 p.13: la segunda columna de demanda no tiene rótulo (corresponde a L/s; conversión verificada).
- **O-35** DSTF-01 p.11: lavamanos "28.5 L/min" vs "28.32 L = 1 pie³" (0.6 %).
- **O-36** Símbolo "Tc" con dos significados: tiempo de concentración en min (DSTF-06 p.4) y tiempo de almacenamiento en h (p.17).
- **O-37** DSTF-07 p.6: S = 0.629 con 0.770 kg/m³ implica aire de 1.225 kg/m³ (15 °C), pero ph usa 1.293 (0 °C); diferencia ≈ 5.6 %; no se declara la condición de referencia.
- **O-38** Formato/terminología: "Escala 40" por "Cédula 40" (DSTF-07 p.15); "12.013" y "11.878" con punto decimal-miles distinto al resto (p.4); "15 @ 20" psi (DSTF-03-04 p.11); "2.200" por 2 200 (DSTF-01 p.19).
- **O-39** DSTF-02 p.9: la nota "máximo 8 / 16 artefactos" aparece junto a "ventilación de alivio", pero corresponde a la de circuito.
- **O-40** Idioma mixto y créditos: "Introduction" (DSTF-01 p.1), figura en inglés (DSTF-03-04 p.50), imágenes con marca de sitios web ajenos sin crédito (DSTF-01 p.3; DSTF-03-04 p.51).

---

## F. COMPROBACIONES MATEMÁTICAS

Formato: datos → variables/unidades → ecuación → sustitución → resultado → verificación → conclusión. Los valores marcados *ilustrativo* los elegí yo dentro del rango de las diapositivas; **no son datos del proyecto**.

| ID | Tema | Fuente | Resultado |
|---|---|---|---|
| F-01 | Intensidad de lluvia | DSTF-06 p.4–6 | ✅ |
| F-02 | Manning: coeficiente 1.548 e ida y vuelta | DSTF-01 p.15–17 | ✅ (sección llena) |
| F-03 | Pendientes mínimas vs velocidad | DSTF-06 p.7–8, 11 | ✅ (36" marginal) |
| F-04 | Wyly-Eaton | DSTF-01 p.18 | ✅ forma; sin ejemplo del curso |
| F-05 | Hunter no ajustada: gpm ↔ L/s | DSTF-01 p.13 | ✅ |
| F-06 | Hunter ajustada: monotonía | DSTF-03-04 p.9 | ❌ |
| F-07 | Simultaneidad | DSTF-03-04 p.7 | ✅ |
| F-08 | Dotación de ACS: gal ↔ L | DSTF-03-04 p.34 | ⚠️ |
| F-09 | Hazen-Williams | DSTF-03-04 p.24–25 | ✅ |
| F-10 | Llenado de tanque y reparto 40/60 | DSTF-03-04 p.5, 28 | ✅ |
| F-11 | CPVC: OD, ID, pared | DSTF-03-04 p.22 | ✅ |
| F-12 | Caudal instantáneo mínimo | DSTF-03-04 p.10 | ✅ |
| F-13 | Recirculación (unidades) | DSTF-03-04 p.46–47 | ❌ |
| F-14 | Gas: Qn = GC/PCS, PCI/PCS, densidades | DSTF-07 p.4–6, 16–18 | ✅ aritmética; ⚠️ PCS |
| F-15 | Gas: presión en vertical | DSTF-07 p.26 | ❌ (GLP) |
| F-16 | Renouard, velocidad, 5 % | DSTF-07 p.25–28 | ❌ caso 2; V ✅ |
| F-17 | Potencia simultánea unifamiliar (GLP) | DSTF-07 p.9, 18–19, 23 | ✅ aritmética |
| F-18 | Vaporización y tanque | DSTF-07 p.29–30 | NO VERIFICABLE (parcial ✅) |
| F-19 | Recipientes DOT / ASME | DSTF-07 p.14 | ✅ geometría |
| F-20 | SCI: K, conversiones, tabla de mangueras | DSTF-05 p.25, 28, 32 | ✅ |
| F-21 | Pozo: 0.64 m² ↔ 2 UA | DSTF-06 p.17 | ❌ |
| F-22 | Rociadores: área vs separación | DSTF-05 p.17 | ⚠️ |

### F-01 Intensidad de lluvia
- **Datos:** Tc = 5 min, periodo de retorno 5 años (DSTF-06 p.4).
- **Variables/unidades:** I [pulg/h → m/s]; Tc [min].
- **Ecuación:** I = 294 / (36 + Tc).
- **Sustitución:** I = 294 / 41.
- **Resultado:** 7.1707 pulg/h = 5.0593 × 10⁻⁵ m/s.
- **Verificación:** la diapositiva da 7.17 pulg/h y 5.060 × 10⁻⁵ m/s (dif. 0.01 %). 182 mm/h = 7.165 pulg/h (coincide con el dato de p.17). Las 6 curvas a Tc = 5 y 65 min dan: 2 a 6.68/2.41; 5 a 7.17/2.91; 10 a 7.88/3.20; 20 a 8.50/3.50; 25 a 8.81/3.63; 30 a 9.74/3.78 pulg/h: coinciden con la gráfica de p.6.
- **Conclusión:** ✅ VERIFICADO.

### F-02 Manning: coeficiente e ida y vuelta
- **Datos:** ecuación de la diapositiva; ejemplo con D = 4 pulg (0.1016 m), N = 0.009 (PVC, p.11), S = 0.02 (2 %, DSTF-06 p.7).
- **Variables/unidades:** Q [m³/s]; D [m]; S [m/m]; N [adim.].
- **Ecuación:** Q = (1/N)·(D/4)^(2/3)·S^½·(πD²/4) ⇒ D = k·(N·Q/S^½)^(3/8), con k = (4^(5/3)/π)^(3/8).
- **Sustitución:** 4^(5/3) = 10.079; 10.079/π = 3.208; 3.208^0.375 = 1.5483.
- **Resultado:** k = 1.548 (diapositiva: 1.548). Ida: Q = 0.01101 m³/s = 11.0 L/s = 174.5 gpm. Vuelta: D = 4.000 pulg.
- **Verificación:** la ida y vuelta es exacta.
- **Conclusión:** ✅ VERIFICADO a sección llena. ⚠️ ver O-16 (diseño a ½ o ¾ de llenado).

### F-03 Pendientes mínimas vs velocidad
- **Datos:** pendientes de DSTF-06 p.8 (0.5 %, 0.25 %, 0.13 %, 0.10 % para 12", 24", 30", 36"); N = 0.013 (concreto reforzado, p.11); límites 3–12 ft/s (p.7).
- **Ecuación:** V = (1/N)·(D/4)^(2/3)·S^½ (sección llena).
- **Resultado (N = 0.013):** 12": 0.978 m/s (3.21 ft/s); 24": 1.097 (3.60); 30": 0.918 (3.01); 36": 0.909 (**2.98**). Con N = 0.009: 4.63, 5.20, 4.35 y 4.31 ft/s.
- **Verificación:** la tabla corresponde a ≈ 3 ft/s a sección llena; 36" queda 0.7 % por debajo del mínimo.
- **Conclusión:** ✅ VERIFICADO (36" marginal; BAJA).

### F-04 Wyly-Eaton
- **Datos:** 6/24 ≤ rs ≤ 7/24 (DSTF-01 p.18; DSTF-06 p.12).
- **Variables/unidades:** Q [gpm]; D [pulg]; rs [adim.].
- **Ecuación:** Q = 27.8·rs^(5/3)·D^(8/3).

| D (pulg) | Q con rs = 6/24 (gpm) | Q con rs = 7/24 (gpm) |
|---|---|---|
| 2 | 17.5 | 22.6 |
| 3 | 51.6 | 66.8 |
| 4 | 111.2 | 143.8 |
| 6 | 327.9 | 423.9 |

- **Verificación:** el coeficiente y los exponentes coinciden con la forma estándar. Las diapositivas no dan un ejemplo de bajante para contrastar.
- **Conclusión:** ✅ VERIFICADO en forma; sin ejemplo de referencia.

### F-05 Hunter no ajustada: conversión de unidades
- **Datos:** 32 pares (18 de tanque y 14 de fluxómetro), DSTF-01 p.13.
- **Ecuación:** L/s = gpm × 0.0630902.
- **Resultado:** desviación máxima 0.005 L/s; ningún par fuera de tolerancia (0.011 L/s).
- **Conclusión:** ✅ VERIFICADO. (El rótulo de la segunda columna falta: O-34.)

### F-06 Hunter ajustada: monotonía y saltos
- **Datos:** 108 filas de DSTF-03-04 p.9 (columnas tanque, válvula y "indiferente"), transcritas de la imagen.
- **Criterio:** la columna debe ser estrictamente creciente y con pendiente decreciente (curva cóncava).
- **Resultado:** 1 violación de monotonía (4 UA: 0.46 > 5 UA: 0.23); 6 saltos con incremento > 1.8× el de sus vecinos (tanque 300, 340, 390, 650 UA; válvula 120 y 390 UA) y una irregularidad en 3 100–3 400 UA.
- **Conclusión:** ❌ DISCREPANCIA (O-05, O-27). Valor correcto: NO VERIFICABLE sin la tabla original.

### F-07 Simultaneidad
- **Ecuaciones:** fV = 1/√(n−1); f = (19+N)/(10·(N+1)) con mínimo de 0.20.
- **Resultado fV:** n = 2 → 1.000; 3 → 0.707; 5 → 0.500; 10 → 0.333; 26 → 0.200. n = 1 → división por cero (no definido).
- **Resultado f:** N = 1 → 1.000; 2 → 0.700; 5 → 0.400; 10 → 0.264; 17 → 0.200; 18 → 0.195; 50 → 0.135; 100 → 0.118 (límite 0.10).
- **Verificación:** el piso de 0.20 gobierna desde N = 18 (fV, desde n = 26).
- **Conclusión:** ✅ VERIFICADO (definir fV para n = 1).

### F-08 Dotación de agua caliente: galones ↔ litros
- **Ecuación:** L = gal × 3.785412.
- **Resultado:** 11 pares comprobados; 10 coinciden (±0.3 %). **32.7 gal = 123.8 L** (la diapositiva dice 120 L: +3.2 %); 120 L = 31.7 gal.
- **Conclusión:** ⚠️ PARCIAL (O-28).

### F-09 Hazen-Williams
- **Datos:** CPVC Sch 40 (p.22): ID 0.602", 0.804", 1.029"; límites de velocidad 1.90, 2.20, 2.48 m/s (p.13); C = 150 (p.25).
- **Ecuación:** Q = 0.28·C·D^2.63·S^0.54 [m³/s, m, m/m]; continuidad Q = V·πD²/4.

| Diámetro | ID (mm) | V (m/s) | Q (L/s) | S con 0.28 (m/m) | S con 0.2785 (m/m) |
|---|---|---|---|---|---|
| ½" | 15.29 | 1.90 | 0.349 (5.53 gpm) | 0.272 | 0.274 |
| ¾" | 20.42 | 2.20 | 0.721 (11.4 gpm) | 0.254 | 0.257 |
| 1" | 26.14 | 2.48 | 1.331 (21.1 gpm) | 0.238 | 0.240 |

- **Verificación:** el redondeo 0.28 frente a 0.2785 cambia S en ≈ 0.7 %. Es un chequeo de orden de magnitud, no un caso de proyecto.
- **Conclusión:** ✅ VERIFICADO.

### F-10 Llenado de tanque y reparto 40/60
- **Ecuaciones:** Q = VD/TB; Q [gpm] = 2.448·D²·V (D en pulg, V en ft/s).
- **Verificación del coeficiente:** 448.83 gpm/(ft³/s) × π/4 / 144 = 2.448 ✅. 8 ft/s = 2.44 m/s (dentro del máximo de 3 m/s).
- **Ejemplo *ilustrativo*:** VD = 450 gal (valor dentro del rango "201–300 m²" de p.4) = 1.703 m³; elevado 40 % = 180 gal (0.681 m³); bajo 60 % = 270 gal (1.022 m³). TB = 1 h → Q = 7.50 gpm → D = 0.619 pulg. TB = 4 h → Q = 1.88 gpm → D = 0.309 pulg.
- **Observación:** diámetros < ½" no son comerciales y el curso no fija un mínimo: NO VERIFICABLE qué diámetro se adopta.
- **Conclusión:** ✅ VERIFICADO (ecuación).

### F-11 CPVC: geometría
- **Datos:** 42 filas (Sch 40 y Sch 80), OD, ID promedio, pared mínima.
- **Criterio:** (OD − ID)/2 ≥ pared mínima.
- **Resultado:** se cumple en las 42 filas.
- **Conclusión:** ✅ VERIFICADO. (La temperatura de referencia de la presión máxima: O-25.)

### F-12 Caudal instantáneo mínimo
- **Resultado:** 11.3, 18.9, 37.8, 15.1, 22.7, 60.6 y 30.3 L/min equivalen a 3, 5, 10, 4, 6, 16 y 8 gpm (error ≤ 0.01 gpm).
- **Conclusión:** ✅ VERIFICADO.

### F-13 Recirculación: unidades
- **Datos:** M = 1 000 lbm/h (*ilustrativo*); ρ = 2.204 lbm/L (p.46).
- **Ecuación de la diapositiva:** Qrec = M/ρ.
- **Resultado:** 453.7 **L/h** = 0.126 L/s (÷ 3 600).
- **Verificación:** la diapositiva declara L/s; el cociente da L/h. Corrección térmica de pérdidas de calor de 140 a 160 °F con aire a 70 °F: ×1.29.
- **Ejemplo completo:** NO VERIFICABLE (faltan longitudes, aislamiento y diámetros; el curso no da ejemplo).
- **Conclusión:** ❌ DISCREPANCIA (O-08, O-26).

### F-14 Gas: Qn = GC/PCS, PCI/PCS y densidades
- **Datos:** tablas de DSTF-07 p.17 (PCS = 9 500 kcal/m³) y p.18 (PCS = 26 695 kcal/m³), 12 filas cada una.
- **Ecuación:** Qn = GC/PCS [m³/h = (kcal/h)/(kcal/m³)].
- **Resultado:** desviación máxima 0.0001 m³/h (gas natural) y 0.0000 (GLP): las 24 filas cumplen.
- **Verificación cruzada:** PCI/PCS = 0.900 (GN), 0.916 (propano), 0.918 (butano). Densidad de vapor de PCS(kcal/m³)/PCS(kcal/kg): propano 1.863 kg/m³ frente a S·1.225 = 1.868; butano 2.344 frente a 2.336; GN 0.770/0.629 = 1.224 kg/m³ de aire. El gasto calorífico GLP/GN para el mismo aparato varía 1.025–1.082 sin justificación en las diapositivas.
- **Conclusión:** ✅ VERIFICADO en aritmética; ⚠️ los PCS usados difieren de los de p.4 (O-12).

### F-15 Gas: presión en tuberías verticales
- **Ecuación:** ph = 1.293·(1 − S) [mm c.a. por metro de altura].
- **Resultado:** GN (S = 0.629): +0.480 mm c.a./m (+4.7 Pa/m); propano (S = 1.525): −0.679 (−6.7 Pa/m); butano (S = 1.907): −1.173 (−11.5 Pa/m).
- **Conclusión:** ❌ DISCREPANCIA con el texto de p.26 (O-02).

### F-16 Renouard, velocidad y pérdida admitida
- **Equivalencia de casos:** P²A − P²B ≈ 2·P·ΔP ⇒ ΔP[mbar] = 24 300·X / P[bar], con X = S·LE·Q^1.82·D^−4.82. Igualar a 23 200·X da P = 1.047 bar abs (≈ 34 mbar sobre la atmosférica): coherente con la **forma lineal**. Con mbar² el coeficiente sería 4.86 × 10⁷.
- **Velocidad:** V = 354·Q/(P·D²); 4 × 10⁶/(3 600·π) = 353.7 ✅.
- **Pérdida admitida:** 11 pulg c.a. = 279.4 mm c.a. = 27.40 mbar; 5 % = 1.37 mbar (0.55 pulg c.a.) si es manométrica; ≈ 52 mbar si fuera absoluta.
- **Ejemplo de caída de presión:** NO VERIFICABLE (faltan caudal, longitud equivalente y diámetro interior del acero).
- **Conclusión:** ❌ caso 2 (O-03); ✅ velocidad; ⚠️ base del 5 % (O-23).

### F-17 Potencia simultánea, vivienda unifamiliar con GLP (*ilustrativo*)
- **Datos:** isométrico de DSTF-07 p.9 (estufa + calentador; tipo de calentador **no especificado**) y valores de p.18.
- **Ecuaciones:** QSI = A + B (solo dos aparatos; C…N no existen); PNSI = QSI·PCS; 1 kcal = 3.96567 Btu.

| Calentador (p.18) | Qn calentador (m³/h) | QSI (m³/h) | PNSI (kcal/h) | PNSI (Btu/h) |
|---|---|---|---|---|
| < 110 L | 0.239 | 0.657 | 17 539 | 69 552 |
| > 110 L | 0.480 | 0.898 | 23 972 | 95 065 |
| Instantáneo | 0.930 | 1.348 | 35 985 | 142 704 |

(Estufa de 4 quemadores y horno doméstica: 0.418 m³/h.)
- **Conclusión:** ✅ aritmética correcta; cuál fila aplica es NO VERIFICABLE.

### F-18 Vaporización y capacidad del tanque
- **Factor de temperatura:** 1 + 0.05·T(°F) reproduce las 8 filas (−15 a 20 °F) ✅. Extrapolado a 80 °F daría 5.0: NO VERIFICABLE.
- **Rv = K·D·L:** K = 100, 90, 80, 70, 60, 45 para 60–10 %; unidades de D y L no declaradas: NO VERIFICABLE.
- **MR = (Pt/Rv)·M/1.25:** sentido del factor y definición de M: NO VERIFICABLE (O-11).
- **Conclusión:** NO VERIFICABLE (parcial ✅).

### F-19 Recipientes DOT / ASME
- **Datos:** DSTF-07 p.14.
- **Resultado:** altura total − diámetro = 12.5 pulg en las 5 filas ASME; altura total − cuerpo = 10 pulg en las 3 filas DOT. Capacidad nominal / volumen del cilindro (L total, D): 0.912, 0.909, 0.924, 0.941, 0.948; peso 2.50–2.70 lb por galón de agua.
- **Conclusión:** ✅ geometría coherente; contraste con ASME NO VERIFICABLE (la norma no se suministró).

### F-20 SCI: K, conversiones y tabla de mangueras
- **K de rociadores (p.28):** Q = K·√P. ½": 5.54–5.69 (media 5.62); 17/32": 7.91–8.06 (media 8.0) ✅.
- **Tabla de p.32:** 100 gpm = 379 L/min; 101–500 = 382–1 893; 501–750 = 1 896–2 839; 751–1 250 = 2 843–4 732; 50 ft = 15.2 m; 100 ft = 30.5 m ✅ (diferencias de 1 L/min por redondeo).
- **Conversiones de p.25:** 8 L/s = 126.8 gpm; 5 L/s = 79.3 gpm.
- **Asignación de mangueras (p.25):** ordinario 250 gpm / 60–90 min coincide con fuentes consultadas; ligero y extra no se contrastaron una a una.
- **Conclusión:** ✅ VERIFICADO (la ecuación Q = K·√P no figura en la diapositiva).

### F-21 Pozo: 0.64 m² ↔ 2 UA
- **Datos:** 0.64 m²; 182 mm/h; 1 UA ≈ 28.3 L/min (DSTF-01 p.11).
- **Sustitución:** 0.64 m² × 182 mm/h = 1.94 L/min; 2 UA = 56.6 L/min.
- **Resultado:** razón 29.2; área que daría 2 UA: 18.7 m².
- **Conclusión:** ❌ DISCREPANCIA (O-14). NO VERIFICABLE hasta conocer la fuente.

### F-22 Rociadores: área frente a separación
- **Criterio:** Amax ≤ Smax².
- **Resultado:** ligero: 21 m² ≤ 4.6² = 21.2 ✅; ordinario: 12 ≤ 16 (gobierna el área); extra: 9 ≤ 3.7² = 13.7 ✅, pero 7.5 m² con 2.5 m (máx. 6.25 m²) sería imposible en malla cuadrada si ese fuera el par.
- **Conclusión:** ⚠️ PARCIAL (O-17).

---

## G. REFERENCIAS NORMATIVAS

| Norma / fuente | Citada en | Qué se cita | Observación |
|---|---|---|---|
| Decreto 323 del 4 de mayo de 1971 (Ministerio de Salud) | DSTF-01 p.21, 24; DSTF-02 p.12; DSTF-03-04 p.31, 52 | Art. 30 (pendientes), 44 (sifones), 46 (trampas de grasa), 51 (diámetro de tuberías), 52 (válvula de control), 74 (diámetro mínimo de desagües), 75 (ventilación), 77 (desagües de hospitales, plantas químicas, lavanderías, mataderos e industria); inodoro ≥ 4 pulg | Solo se enumera el tema de cada artículo. Los valores de pendiente, ventilación y 4" no se vinculan a un artículo concreto y el texto no fue suministrado: **NO VERIFICABLE**. |
| NFPA 13, NFPA 14, NFPA 20 | DSTF-05 p.24, 26, 32, 34 | Curvas densidad/área, tabla de tubería de suministro, equipo de bombeo | Sin edición ni sección en las diapositivas. Hay discrepancias con NFPA 13/14 que deben resolverse en la edición del curso (O-04, O-17, O-18). |
| Cuerpo de Bomberos — Cap. IX "Gases comprimidos" | DSTF-07 p.31; tiempo de 1 h en DSTF-05 p.30 | Solo portada; "de acuerdo al Cuerpo de Bomberos" | Sin artículos citados: **NO VERIFICABLE**. |
| ASME, DOT, AWS | DSTF-07 p.13 | Diseño y fabricación de recipientes de GLP | Sin códigos ni ediciones. |
| ASTM B88 / ISO 1635; ASTM A53 / ISO 65 | DSTF-07 p.15; ASTM B88 en DSTF-03-04 p.21 | Cobre (tipos K, L, M) y acero al carbono | Corregir "Escala 40" por "Cédula 40" (O-38). |
| ASTM F441/F441M-13e1 | DSTF-03-04 p.22 | CPVC Sch 40 y 80 | Geometría ✅ (F-11); falta nota `**` (O-25). |
| MOP (fórmula de intensidad) | DSTF-06 p.4 | "la expresión que utiliza el MOP para sus diseños" | Sin documento ni año; consistente con la gráfica de p.6. |
| Hunter, Manning, Hazen-Williams, Wyly-Eaton, Renouard | varias | Métodos clásicos | Sin cita bibliográfica; ver O-03, O-05, O-16, O-27, O-30. |

**Normas que el tema podría requerir y que las diapositivas no citan** (sugerencia a confirmar con el profesor, **no** es un hallazgo): la norma de instalación de gas combustible y GLP que rige el trabajo (familia NFPA 54/58 u otra), y el código de plomería que respalda las tablas de UA. Mantenga separados el método de UA del curso y cualquier método de WSFU de un código internacional: no mezclar tablas.

---

## H. CORRECCIONES PROPUESTAS

Certeza: **Alta** = el error es demostrable con la propia diapositiva; **Media** = coherente con la fuente estándar; **Confirmar** = hipótesis que requiere la fuente original.

| Obs. | Ubicación | Actual | Propuesta | Certeza |
|---|---|---|---|---|
| O-01 | DSTF-05 p.9 | "El agente extintor utilizado es espumas" | "Polvo químico seco especial para metales (Clase D); no usar agua ni espuma" | Alta |
| O-02 | DSTF-07 p.26 | "su presión aumenta a medida que se va ganando altura" (GLP) | "Δp = 1.293·(1−S) mm c.a. por metro: si S < 1 (GN) la presión aumenta al subir; si S > 1 (GLP) disminuye" | Alta |
| O-03 | DSTF-07 p.25 | Caso 2: PA² − PB² = 23 200·S·LE·Q^1.82·D^−4.82 | PA − PB = 23 200·S·LE·Q^1.82·D^−4.82 (P en mbar) | Media |
| O-04 | DSTF-05 p.25 y 33 | 30 psi vs 65 psi | Fijar presión residual en el punto más desfavorable y presión de bomba; contrastar con NFPA 14 de la edición del curso | Confirmar |
| O-05 | DSTF-03-04 p.9 | 4 UA (tanque) = 0.46 | Debe estar entre 0.12 (3 UA) y 0.23 (5 UA); hipótesis 0.16 | Confirmar |
| O-06 | DSTF-01 p.19 | 5", 500 UA, 2½": 90.0 m | Probable 9.0 m; verificar también 4"/100 UA/2½" = 60.0 | Confirmar |
| O-07 | DSTF-03-04 p.35 | "lts/seg" | "L/h" | Alta |
| O-08 | DSTF-03-04 p.46 | Qrec = M/ρ en L/s | Qrec [L/s] = M / (3 600·ρ), o expresar en L/h | Alta |
| O-09 | DSTF-03-04 p.37 | Lavadora 8 lb público 3/3/3; 16 lb 4/2.25/2.25 | 8 lb: 3/2.25/2.25; 16 lb: 4/3/3 (según p.6) | Alta |
| O-10 | DSTF-05 p.22, 25, 30 | 1 h fija vs 30–120 min; 5 y 8 L/s sin base | Un criterio único de duración y de caudal (por rociador o por grupo) | Confirmar |
| O-12 | DSTF-07 p.17 y 18 | PCS = 9 500 (GN); PCS = 26 695 (GLP) | Indicar a qué gas y composición corresponde cada PCS, o usar los de p.4 | Confirmar |
| O-13 | DSTF-06 p.3 | Q [m²/seg] | Q [m³/s] | Alta |
| O-16 | DSTF-01 p.14–17; DSTF-06 p.10 | D con R = D/4 sin relación de llenado | Agregar factor: a ½ de llenado D ≈ 1.30·D(lleno); a ¾, ≈ 1.035·D(lleno) | Alta |
| O-17 | DSTF-05 p.17 | Ordinario: separación 4.0 m | 4.6 m (15 ft) y revisar extra (7.5 m², 2.5 m) | Media |
| O-21 | DSTF-07 p.20 | QSI = Σ QSI·SN | QSI = SN·Σ QSC (aclarar si SN multiplica la suma) | Media |
| O-23 | DSTF-07 p.28 | "5 % de la presión inicial" | Indicar "manométrica": 1.37 mbar sobre 27.4 mbar | Confirmar |
| O-28 | DSTF-03-04 p.34 | 32.7 gal (120 L) | 32.7 gal (123.8 L) o 31.7 gal (120 L) | Confirmar |
| O-32/38 | varias | "no se bebe"; "Caudad"; "30.5 M"; "balante"; "aceo"; "2.200"; "Escala 40" | "no se debe"; "Caudal"; "30.5 m"; "bajante"; "aseo"; "2 200"; "Cédula 40" | Alta |

---

## I. INSTRUCCIONES DE AUTOCAD

Son recomendaciones del auditor derivadas de DSTF-01 p.4 (simbología), p.5 (tipos de dibujo) y de los datos de las secciones F y E. **No son instrucciones del curso.** No asignan unidades de artefacto, caudales ni diámetros. Trabaje siempre sobre una **copia** del DWG; el original no se toca.

### I-1 Crear una copia de trabajo
- **Comando:** `SAVEAS` (Guardar como).
- **Dónde:** menú de la aplicación (A roja, arriba a la izquierda) > Guardar como, o escribir `SAVEAS` en la línea de comandos.
- **Qué seleccionar:** formato DWG; nombre nuevo con sufijo de revisión (el nombre es de su elección).
- **Resultado esperado:** la barra de título muestra el nombre nuevo.
- **Cómo verificar:** abra el explorador de archivos y confirme que existen dos archivos con fecha y hora distintas.
- **Cómo revertir:** cierre sin guardar y vuelva a abrir el original.

### I-2 Capas y tipos de línea según la simbología (DSTF-01 p.4)
- **Comando:** `LAYER` (alias `LA`).
- **Dónde:** pestaña Inicio > panel Capas > Propiedades de capa.
- **Qué hacer:** botón "Nueva capa" (o `Alt+N`) para cada sistema: aguas negras (línea continua), aguas pluviales (símbolo P), ventilación (discontinua), agua fría (línea-punto), agua caliente (trazos), gas (GA) y SCI (S.C.I.). El curso no define los nombres de capa: use su estándar (**NO VERIFICABLE** aquí).
- **Tipo de línea:** clic en la columna "Tipo de línea" > "Cargar…". Propuesta: `CONTINUOUS` (aguas negras), `DASHED` (ventilación), `DASHDOT` (agua fría), `HOT_WATER_SUPPLY` y `GAS_LINE` si aparecen en su lista. Las líneas con letras "P", "GA" o "S.C.I." de la simbología requieren un tipo de línea personalizado: no está en la lista estándar.
- **Resultado esperado:** cada capa muestra su tipo de línea en la lista.
- **Cómo verificar:** dibuje con `LINE` un trazo de prueba en cada capa. Si un trazo discontinuo se ve continuo, pruebe `LTSCALE` con valores como 1, 10 o 50 y ejecute `REGEN` (el valor correcto depende de las unidades de su dibujo: NO VERIFICABLE sin el DWG).
- **Cómo revertir:** `Ctrl+Z` para deshacer, o seleccione la capa de prueba (vacía) en `LAYER` y pulse el ícono de la papelera.

### I-3 Activar el modo isométrico 30°/30° (DSTF-01 p.5)
- **Comando:** `DSETTINGS` (alias `DS`).
- **Dónde:** pestaña "Forzcursor y rejilla" (Snap and Grid).
- **Qué seleccionar:** en "Tipo de forzcursor", marque "Forzcursor isométrico" y active "Forzcursor activado"; Aceptar.
- **Cómo usarlo:** `F5` cambia entre los tres planos isométricos; `F8` activa el modo ortogonal; con `LINE` el cursor sigue las direcciones de 30°, 90° y 150°.
- **Resultado esperado:** el cursor cambia a una forma de rombo.
- **Cómo verificar:** dibuje una línea inclinada y use `LIST`: el ángulo en el plano XY debe ser 30 o 150 grados.
- **Cómo revertir:** `DSETTINGS` > "Forzcursor rectangular", o `Ctrl+Z` para deshacer lo dibujado.

### I-4 Medir longitudes y contar artefactos (para LE y UA, sin calcular aún)
- **Medir:** `DIST` (alias `DI`); clic en dos puntos o `LIST` sobre una polilínea; la distancia aparece en la línea de comandos.
- **Prueba de unidades:** antes de medir, dibuje un rectángulo de 1 m de lado y mida: si da 1 000, la unidad del dibujo es mm; si da 1, es m. Convierta pies a metros (× 0.3048) cuando use tablas en pies (DSTF-07 p.24).
- **Contar artefactos (si son bloques):** `QSELECT` > "Aplicar a: Todo el dibujo" > Tipo de objeto: "Referencia a bloque" > Propiedad: "Nombre" > Operador: "= Igual a" > Valor: el nombre del bloque. Aceptar. La línea de comandos informa cuántos objetos se seleccionaron. En AutoCAD 2018 o posterior, el comando `COUNT` también cuenta bloques.
- **Cómo verificar:** cuente a mano 3 artefactos conocidos y compare.
- **Cómo revertir:** `Esc` para deseleccionar; ninguno de estos comandos modifica el dibujo.

---

## J. DATOS PENDIENTES (NO VERIFICABLE)

| # | Dato faltante | Para qué | A quién / dónde pedirlo |
|---|---|---|---|
| J-1 | Tabla original de Hunter ajustada (4, 300, 340, 390, 650 UA y último tramo) | Cerrar O-05 y O-27 | Prof. Coronado / fuente de la tabla |
| J-2 | Texto de los art. 30, 44, 46, 51, 52, 74, 75 y 77 del Decreto 323 | Pendientes, sifones, ventilaciones, diámetros | Decreto 323 de 1971 (MINSA) |
| J-3 | Título y unidad del cuadro de dotación por área (DSTF-03-04 p.4) | O-15 | Prof. Coronado |
| J-4 | Diámetros interiores del acero (Sch 40/80) | Aplicar Renouard | Tabla de tuberías de acero ASTM A53 |
| J-5 | Definición de M, unidades de D y L, temperatura de diseño en Panamá | O-11 | Prof. Coronado |
| J-6 | Composición del GLP y gas natural del PCS usado | O-12 | Prof. Coronado |
| J-7 | Fuente de la equivalencia 0.64 m² = 2 UA | O-14 | Prof. Coronado |
| J-8 | Gráficas de Hunter de agua caliente con valores (DSTF-03-04 p.38–39) y curva densidad/área tabulada (DSTF-05 p.26) | Cuantificar | Prof. Coronado / NFPA 13 |
| J-9 | Edición de NFPA vigente en el curso; presión mínima de mangueras | O-04, O-17, O-18 | Prof. Coronado |
| J-10 | Nota `**` del CPVC, asterisco `20*`, restricción de 12 m (DSTF-05 p.31) | O-19, O-25, O-18 | Prof. Coronado |
| J-11 | Texto del reglamento panameño sobre "red seca" y duración de 1 h | O-20, O-10 | Cuerpo de Bomberos |
| J-12 | Tabla de Hunter para > 35 UA en desagües | O-30 | Prof. Coronado |
| J-13 | Ejemplo resuelto de recirculación y de capacidad de tanque | O-08, O-11 | Prof. Coronado |

---

## K. PRÓXIMAS TAREAS

1. **Consultar al profesor** las 4 críticas y las 12 altas (puedo prepararle una lista de preguntas de una página).
2. **Contrastar con fuentes originales:** tabla de Hunter ajustada, tabla de ventilaciones (Decreto 323, art. 75), art. 30 (pendientes) y NFPA 13/14 de la edición del curso.
3. **Tarea de la clase:** DSTF-05 p.19 pide un "informe detallado de los tipos de rociadores automáticos y sus aplicaciones" con fecha "próxima clase"; confirmar formato y fecha de entrega (NO VERIFICABLE aquí).
4. **No usar para cálculo** hasta resolver: 4 UA del Hunter ajustado, Renouard caso 2, signo vertical del GLP, presión de mangueras (30 vs 65 psi), "lts/seg" de agua caliente, Qrec, lavadoras de agua caliente, bajante de 5" con 500 UA y cuadro de dotación sin título.
5. **REV01 de esta auditoría** con las respuestas del profesor y las correcciones confirmadas.
6. Opcional: una hoja de verificación (xlsx) que reproduzca F-01 a F-22 con las correcciones aplicadas.

---

## L. REGISTRO DE VERSIONES

| Versión | Fecha | Autor | Cambios | Estado |
|---|---|---|---|---|
| REV00 | 2026-12-10 | Claude | Auditoría inicial de DSTF-01 a DSTF-07: 40 observaciones, 22 comprobaciones, 13 datos pendientes | Borrador para revisión |
| REV01 | (pendiente) | — | Incorporar respuestas del profesor y fuentes originales | Por hacer |

*Fin del documento.*
