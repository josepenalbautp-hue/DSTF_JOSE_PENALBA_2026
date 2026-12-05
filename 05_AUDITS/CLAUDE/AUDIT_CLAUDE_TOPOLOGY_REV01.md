# AUDIT_CLAUDE_TOPOLOGY_REV01 — Topología conceptual ACS/retorno y cuartos técnicos

**Estado: PRELIMINAR.** No contiene trazado definitivo ni dimensionamiento. No elige ubicación de equipos.

| Campo | Valor |
|---|---|
| Proyecto | DSTF_JOSE_PENALBA_2026 |
| Auditor | Claude Auxiliar 2 (orden `ORDEN_CLAUDE_AUX2_TOPOLOGIA_REV01.md`) |
| Fecha | 2026-12-05 |
| Alcance | Opciones de topología ACS y retorno y alternativas de cuartos técnicos, a partir de planos y condiciones arquitectónicas visibles |
| Etiquetas de evidencia (`05_AUDITS/README.md`) | VERIFICADO EN FUENTE · VERIFICADO EN CAD · SUPUESTO AUTORIZADO · INFERENCIA · PENDIENTE |

## 0. Resumen ejecutivo

1. **Base de evidencia.** Seis PDF REV02 (hash idéntico al de las auditorías previas) y los DXF REV02 y REV02A del repositorio. Ambos DXF son idénticos por handle en sus entidades LINE, INSERT y LWPOLYLINE (0 diferencias). El DWG `MCP_TEST.dwg` **no se comparó** con los PDF: la Puerta 1 sigue abierta y no existen en el repositorio `AUDIT_CAD_ACS_REV02.md` ni `COMPARACION_DWG_REV02_REV01.md`.
2. **Ejes húmedos dibujados.** Hay 10 baños de habitación por planta en Segundo y Tercero, agrupados en cuatro conjuntos que se repiten en la misma posición en ambas plantas. Los núcleos públicos de Ground y First están en el sector norte-oeste y **no quedan apilados** con los baños superiores (§2.3).
3. **Rutas verticales dibujadas.** Hay recuadros con «X» apilados entre niveles (S-A a S-D, §2.2) y escalera/ascensor. Su función **no está rotulada**; no se pueden llamar shafts MEP.
4. **Alternativa A (Basement).** El rectángulo «zona libre» propuesto en REV01 contiene cuatro vehículos dibujados y un contorno en L sin rótulo. La afirmación de REV01 **no se sostiene** con REV02 (§3.1).
5. **Niveles.** Las secciones muestran 7 superficies de piso/cubierta frente a 6 plantas (E1 de `AUDIT_CLAUDE_REV02_DXF0329.md`). Mientras no se resuelva, no hay base fiable para rutas verticales ni para el número de niveles con ACS.
6. **Topología.** Se presentan tres esquemas conceptuales (§5). Recomendación condicionada (§8): usar T1 como esquema base de trabajo CAD y comparar con T2 cuando existan longitudes; T3 solo si se documenta carga de cocina.
7. **Puntos terminales.** Las 20 duchas siguen siendo SUPUESTO AUTORIZADO A-ACS-002; no están en el CAD.

## 1. Fuentes, método y límites

### 1.1 Archivos usados

| Archivo | Uso | Estado |
|---|---|---|
| `02_EXPORTACIONES/PDF/{BASEMENT,GROUND,FIRST,SECOND,THIRD,ROOF}_FLOOR_PLAN_REV02.pdf` (p.1 de cada uno) | Inspección visual (vista general y recortes a 120 ppp) | VERIFICADO EN FUENTE. SHA-256 (primeros 16): 02949ec9b3507cc4, ba9ea111db3f3785, d699f0f1f3a7326c, e42b752859b2e792, a5bf82a63462548a, b0a1df079ea17db0, coinciden con `AUDIT_CLAUDE_REV02_DXF0329.md` §B.1 |
| `02_EXPORTACIONES/DXF/DSTF_JOSE_PENALBA_REV02.dxf` y `…REV02A.dxf` | Lectura con `ezdxf`: bloques, recuadros con X, posiciones | VERIFICADO EN CAD (solo DXF). **Los hashes del repositorio (7e36d788… y caa1bfac…) difieren de los registrados en auditorías previas (a40c12ab… y D43D2D9A…)**: son archivos re-guardados; su equivalencia con el DWG vigente no está demostrada |
| `05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV01.md` | Alternativas A–D de equipos, capas, incidencias | Informe recibido; valores reportados por Autodesk Assistant |
| `05_AUDITS/CLAUDE/AUDIT_CLAUDE_REV02_DXF0329.md` y `…_CURRENT_DWG.md` | Inventario, secciones (C.7), observaciones E1–E13 | Auditorías previas de Claude |
| `05_AUDITS/CONSOLIDATED/PLAN_CAD_RECIRCULACION_REV00.md`, `07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md`, `DESIGN_DECISIONS.md` | Reglas, supuestos y decisiones | Leídos antes de proponer |
| `04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf` p.43–51 | Fuente académica de recirculación | Citada por página |
| Material de apoyo: `ISOMETRICO DE AGUA POTABLE-ejemplo ISO-A. POT.pdf`, `sistemas.pdf`, `ejemplo1.pdf`, `ejemplo 1A.pdf`, `ejemplo2.pdf` (p.1 de cada uno) | Referencia gráfica solamente (Anexo B) | No se copian diámetros, longitudes ni equipos |

### 1.2 Método y convenciones de medida

- Las coordenadas son **unidades de dibujo (UD)** leídas del DXF. La cabecera dice `$INSUNITS=1` (pulgadas) y `$MEASUREMENT=0`, mientras la geometría se interpreta como metros (E4). **No se convirtió ni se escaló nada.** Las UD son orientativas y **no son longitudes de tubería ni datos de diseño**.
- «rel-x» = x − x del marcador de corte A de cada planta (A: Basement 21.03, Ground 67.03, First 119.10, Second 168.86, Third 211.45, Roof 260.81, de `AUDIT_CLAUDE_REV02_CURRENT_DWG.md` §C.1). Comprobación: el recuadro S-D da rel-x 6.93, 6.93, 7.09, 7.09 y 7.09 de Basement a Third (dispersión ≤ 0.16 UD).
- Los recuadros con «X» se localizaron buscando pares de LINE con el mismo punto medio y la misma longitud. Los recuadros dibujados con otras entidades quedan como «visual, no medido».
- Límites: los PDF no tienen rótulos de recintos ni de aparatos; los recintos son inferencias geométricas. No hay PDF de secciones. El PDF de Ground se trazó a otra escala que los demás (E13).

## 2. Qué está dibujado realmente

### 2.1 Resumen por planta

| Planta (PDF p.1) | Núcleos sanitarios / ejes húmedos | Recuadros con X | Rutas verticales visibles | Observaciones |
|---|---|---|---|---|
| **Basement** | Ninguno; sin aparatos | S-D (`3353`) en la esquina de un recinto sin rótulo; dos más (`36BE`, `36C5`) dentro de un contorno en L | Escalera y ascensor al suroeste | Parqueo con 4 autos; dos recintos contiguos sin rótulo al este del ascensor (uno con puerta doble hacia el pasillo, otro con puerta simple); capas MEP vacías |
| **Ground** | G-SS-A (3 cabinas con fluxómetro y 2 ovalines), G-SS-B (2 urinales y 3 ovalines), G-CX (2 cabinas bajo una X; condicional), G-ACC (accesible) | S-D (`2EE8`); X sobre G-CX (`2F32`/`2F33`) | Escalera y ascensor al oeste | Núcleo público en el noroeste |
| **First** | F-WC-A (baño pequeño), F-SS-B (4 cabinas públicas con fluxómetro y 4 ovalines), cocina (fregador de 2 pozas `304A` y fregador de 1 poza `2C83`), 3 círculos sin bloque (`3156`, `315E`, `3160`) | S-D (`3356`), S-B (`3361`); X grande en el norte (visual, no medido) | Escalera y ascensor al oeste | Barra circular en cocina; sin rótulos de recintos |
| **Second** | 10 baños B01–B10 (inodoro con tanque y lavamanos LAV-2 cada uno) en 4 conjuntos | S-A (`2DB3`), S-B (`2E02`), S-C (`2D18`, `2D19`), S-D (`3369`); X norte (visual) | Escalera y ascensor al suroeste | Cada baño tiene un rectángulo con círculo pequeño (posible ducha con sumidero, E7); sin bloque de ducha |
| **Third** | Igual a Second en posición de aparatos (21 = 21) | S-A (`34E9`), S-B (`353A`), S-C (`344B`, `344C`), S-D (`3622`) | Igual | No idéntica a Second en mobiliario y muros (E5) |
| **Roof** | Ninguno; azotea abierta | S-A (`31F4`), S-B (`320D`), S-C (`31E4`, `31E5`), recuadro 1.5×1.6 UD (`36B9`) en la torre del ascensor; X norte (visual) | Torre de escalera y casa de máquinas del ascensor al suroeste | Sin aparatos |

### 2.2 Recuadros con X apilados (posibles rutas verticales)

Estado: **VERIFICADO EN CAD** la existencia y la posición; **función PENDIENTE**. En este dibujo la capa `SEGMENTED 1 100` contiene las X de pozos, vacíos y del atrio (C.6 del informe DXF0329), así que la X no distingue ducto de vacío.

| ID | Niveles con recuadro medido | rel-x (UD) | y (UD) | Tamaño aprox. (UD) | Adyacente a | Lectura |
|---|---|---|---|---|---|---|
| S-D | Basement, Ground, First, Second, Third | 6.9–7.1 | 19.9–20.1 | 0.7 × 0.8 | Ascensor y escalera; en Basement dentro de un recinto sin rótulo | INFERENCIA: ducto junto al ascensor; el recuadro 1.5×1.6 de Roof no coincide en posición |
| S-B | First, Second, Third, Roof | 10.8 | 34.3 | 0.75 × 0.75 | Extremo este de F-SS-B (First); entre los baños B02 y B03 (Second y Third) | INFERENCIA: ducto continuo de First a Roof; no aparece medido en Ground ni en Basement |
| S-C | Second, Third, Roof | 11.6 y 13.0 (dos recuadros) | 27.5 | ≈ 1.05 × 0.6 y ≈ 1.2 × 0.6 | Entre los 4 baños centrales B04–B07 | INFERENCIA: ducto del conjunto central; **no continúa en First** |
| S-A | Second, Third, Roof | 6.2 | 28.3 | 2.4 × 4.1 | Zona central-oeste | E5 lo describe como «atrio»: vacío, no candidato a ruta |

### 2.3 Apilamiento de núcleos húmedos (rel-x y y en UD, DXF REV02)

| Conjunto | Ground | First | Second y Third |
|---|---|---|---|
| Norte-oeste y norte | G-SS-A: rel-x 2.1, y 33.7–35.6; G-SS-B: rel-x 4.5–7.3 | F-WC-A: rel-x 3.7–5.1, y 35.4–36.1; F-SS-B: rel-x 7.6–10.1, y 32.6–36.4 | B01: rel-x 5.4–6.1, y 32.1; B02 y B03: rel-x 10.9–12.2, y 32.7–36.5 |
| Centro | — | Salón abierto (sin aparatos) | B04–B07: rel-x 12.2–12.4, y 25.1–29.9 |
| Sur | — | Salón abierto (sin aparatos) | B08–B10: rel-x 8.8–13.2, y 20.0–21.8 |
| Cocina | — | Fregaderos: rel-x 5.1–5.3, y 30.7–30.9 | — |

Lecturas (INFERENCIA, derivadas de la tabla):
- G-SS-A (rel-x 2.1) y F-SS-B (rel-x 7.6) distan unas 5.5 UD en x: no están apilados.
- S-B es el único elemento dibujado que une el extremo de F-SS-B (≈ 0.9 UD de distancia del ovalín `3099`) con los baños B02/B03 (≈ 1.0 UD del lavamanos `30F3`).
- Los conjuntos centro y sur de Second/Third no tienen aparatos debajo en First: el camino vertical hacia abajo no está dibujado (S-C no continúa; S-D queda unas 1.7 UD al oeste de B08).

## 3. Alternativas de cuartos técnicos (REV01 Alt-A a Alt-D) — sin decisión

Fuente de las alternativas: `AUDIT_CAD_ACS_REV01.md` §6. Ninguna se convierte en decisión (I-06 sigue abierta).

### 3.1 Alt-A — Basement

| Aspecto | Registro |
|---|---|
| Afirmación REV01 | «Zona libre aproximada X = 28–45, Y = 19–37» (valor reportado, sin verificar) |
| Evidencia en REV02 | Dentro de ese rectángulo: 4 vehículos (`AUTO 3` `2C4A`, `2C5C`, `3140`; `Mercd1_p` `2C49`; x 34.05–36.37, y 23.49–31.12), contorno en L de dos polilíneas en `SEGMENTED 1 100` (`36C7`, `36C9`; x 32.9–37.3, y 23.2–31.2), dos recuadros X (`36BE`, `36C5`) y, según la vista del PDF, el borde de los dos recintos sin rótulo junto al ascensor. **«Libre» no se sostiene.** |
| Ventajas | Nivel más bajo; el recuadro S-D nace en un recinto del sótano y sube hasta Third; acceso por escalera, ascensor y puerta doble al pasillo del parqueo; sin habitaciones encima en Ground |
| Interferencias | Parqueo dibujado; uso desconocido de los dos recintos; contorno en L sin identificar; salida de gases hasta la azotea si el combustible lo exige (no definido) |
| Acceso para mantenimiento | Escalera y ascensor llegan al sótano (dibujados); acceso de equipos pesados no verificado |
| Drenaje y ventilación | No hay drenajes ni ventilación dibujados; el círculo dentro del recinto con S-D podría ser un sumidero (INFERENCIA, sin rótulo) |
| Datos que faltan | Uso y dimensiones de los recintos; sumideros y drenajes; aberturas de ventilación; fuente de energía (DSTF-03-04 p.40); vigas; relación con la cisterna de agua fría (no definida) |

### 3.2 Alt-B — Roof

| Aspecto | Registro |
|---|---|
| Afirmación REV01 | «Baja ocupación reportada» |
| Evidencia en REV02 | `ROOF_FLOOR_PLAN_REV02.pdf` p.1: azotea abierta sin aparatos; torre de escalera y casa de máquinas del ascensor al suroeste; recuadros X de S-A, S-B y S-C llegan a la azotea; un vacío X grande en el norte (visual) |
| Ventajas | Superficie libre; S-B y S-C llegan arriba, con posible alimentación desde arriba; ventilación al exterior; acceso por la torre de escalera |
| Interferencias | Aberturas de losa (X); queda sobre las habitaciones de Third (ruido y vibración); lejos de cualquier cisterna o fuente de AF (no dibujadas); intemperie |
| Acceso para mantenimiento | Torre de escalera dibujada; vía para subir equipos no verificada |
| Drenaje y ventilación | Sin drenajes de azotea dibujados; ventilación exterior |
| Datos que faltan | Capacidad estructural; pretil; protección contra lluvia y viento; vía de izaje; drenajes; criterio acústico; fuente de energía |

### 3.3 Alt-C — First Floor (cocina y lavadero)

| Aspecto | Registro |
|---|---|
| Afirmación REV01 | «Zona cercana a cocina/lavadero X ≈ 121–127» (rel-x ≈ 1.9–7.9) |
| Evidencia en REV02 | `FIRST_FLOOR_PLAN_REV02.pdf` p.1: cocina con 2 fregaderos, cocina de 4 hornillas y refrigerador, barra circular; baño F-WC-A; local con 3 círculos y 2 cuadros sin rótulo (E8); X grande contigua (visual); pavimento con cuadrícula en todas esas zonas |
| Ventajas | Junto a la carga de cocina y a los baños públicos (F-SS-B a 2–5 UD); zona de piso húmedo; cerca de S-D (rel-x 7.1) y S-B (rel-x 10.8) |
| Interferencias | Operación de cocina e higiene; calor y ventilación; sin recinto técnico rotulado; espacio reducido (REV01) |
| Acceso para mantenimiento | Por la cocina o por el corredor; no verificado |
| Drenaje y ventilación | Fregaderos con drenaje implícito; no hay drenajes dibujados |
| Datos que faltan | Uso real de cada local; dimensiones; aprobación del diseño de cocina; si la cocina exige temperatura de 180 °F (DD-ACS-009, p.36) |

### 3.4 Alt-D — Shaft vertical

| Aspecto | Registro |
|---|---|
| Afirmación REV01 | «Posible montante central; no hay shaft confirmado» |
| Evidencia en REV02 | S-C coincide con «central» (§2.2); S-B y S-D también son recuadros apilados; S-A es atrio. Ninguno tiene rótulo ni leyenda |
| Ventajas | S-C queda entre los 4 baños centrales y sus rectángulos con círculo; S-B sirve a B02/B03 y a F-SS-B; S-D conecta Basement con Third |
| Interferencias | Función no rotulada (la capa también marca vacíos); tamaños pequeños (S-B 0.75 × 0.75 UD, S-C ≈ 1.05 × 0.6 y 1.2 × 0.6 UD, S-D 0.7 × 0.8 UD); S-C no baja de Second; posible uso compartido (sanitario, ventilación, aire acondicionado) |
| Acceso para mantenimiento | Sin registros ni paneles dibujados |
| Drenaje y ventilación | No aplicable hasta conocer la función |
| Datos que faltan | Función; dimensión interior; instalaciones que ya los usan; paso por losas; sellos cortafuego |

### 3.5 Matriz comparativa (evidencia a favor o en contra; no es una selección)

| Criterio | A Basement | B Roof | C First | D Shaft |
|---|---|---|---|---|
| Espacio libre demostrado | En contra (vehículos, contorno) | A favor (azotea abierta) | Incierto | No aplica |
| Cercanía a puntos terminales de Second/Third | Lejos (varios niveles) | Cerca (por arriba) | Intermedia | S-C y S-B cercanos |
| Interferencia dibujada | Parqueo, recintos | Aberturas de losa | Cocina | Función no rotulada |
| Acceso | Escalera y ascensor | Torre de escalera | Cocina o corredor | Sin registros |
| Drenaje y ventilación | No dibujados | Ventilación exterior | Drenaje implícito | No aplicable |
| Estado | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |

**Orden sugerido de verificación** (no es una decisión): (1) función de S-B, S-C y S-D; (2) uso y dimensiones de los recintos del sótano; (3) uso de los locales de First; (4) estructura de la azotea.

## 4. ACS de consumo, retorno de recirculación y red fría

| Línea | Función | Fuente | No es |
|---|---|---|---|
| ACS suministro (consumo) | Del calentador a los puntos terminales | DSTF-03-04 p.43–45 | La red fría |
| ACS retorno (recirculación) | Devuelve agua del circuito al calentador y a la bomba; mantiene la temperatura | DSTF-03-04 p.44–45, p.50; cálculo en p.46–49 | Una derivación de agua fría |
| AF de alimentación al calentador | Reposición de agua fría al calentador | DSTF-03-04 p.43–44 | Retorno |
| Red de AF de consumo | Servicio frío a los aparatos | Memoria de AF | Retorno ACS; I-03 **prohíbe** reutilizar la capa «agua fría» como retorno |

- Capas existentes (todas vacías): `agua caliente` (color 10, ACAD_ISO12W100; linetype por revisar), `agua fría` (150, TRAZO_Y_PUNTO), `gas`, `Layer1`, `SCI`. No existen capas ACS-*. Nombre, color y linetype finales: PENDIENTE de contrastar con la convención del profesor.
- La topología solo define lazos y nodos. WSFU y UA_AC no se suman; la recirculación se calcula por pérdidas térmicas y ΔT (p.46–49), no por WSFU.

### 4.1 Puntos terminales candidatos

| Nivel | Candidatos | Estado |
|---|---|---|
| Second | 10 lavamanos LAV-2 | VERIFICADO EN CAD (bloques); uso privado INFERIDO |
| Second | 10 duchas | SUPUESTO AUTORIZADO A-ACS-002; no en CAD; REV01 §10 trae coordenadas aproximadas sin verificar |
| Third | 10 lavamanos LAV-2 | VERIFICADO EN CAD; uso privado INFERIDO |
| Third | 10 duchas | SUPUESTO AUTORIZADO; sin coordenadas propuestas; no extrapolar desde Second |
| First | 2 fregaderos de cocina; 4 ovalines y 1 lavamanos públicos; 3 círculos sin bloque | Candidatos; ACS en lavamanos públicos: I-08 PENDIENTE |
| Ground | 5 ovalines públicos y 1 lavamanos del baño accesible | Candidatos; I-08 PENDIENTE |
| Second y Third | 1 «urinario» dudoso por planta (`30CE`, `3588`) y `3098` en First | CONDICIONALES (E6); podrían ser bidés |

## 5. Esquemas de topología conceptual — PRELIMINAR

Apoyo en el curso: sistema horizontal (p.44), vertical con unidad de balance por nivel (p.45), lazo tradicional con «última carga del lazo» (p.50), retorno directo e invertido (p.51), balance hidráulico con diferencia ≤ 2 % entre ramales (p.48).

### T1 — Montantes únicos de suministro y retorno con lazos horizontales por planta (PRELIMINAR)

```mermaid
flowchart TD
  AF["AF alimentación al calentador (red fría; no es retorno)"] --> EQ["Equipo ACS: calentador, bomba, tanque (ubicación POR DECIDIR)"]
  EQ --> MS["Montante ACS suministro (ruta por confirmar)"]
  MS --> L2["Piso 2: lazo horizontal"]
  MS --> L3["Piso 3: lazo horizontal"]
  L2 --> P2["Piso 2: 10 lavamanos y 10 duchas SUPUESTO A-ACS-002"]
  L3 --> P3["Piso 3: 10 lavamanos y 10 duchas SUPUESTO A-ACS-002"]
  L2 -->|"válvula de balance"| MR["Montante ACS retorno (ruta por confirmar)"]
  L3 -->|"válvula de balance"| MR
  MR --> EQ
```

- **Apoyo dibujado:** S-B y S-C llegan a ambas plantas; el conjunto sur solo tiene S-D como ducto cercano (≈ 1.7 UD al oeste de B08; función sin confirmar).
- **Ventajas:** menos supuestos y menos nodos; simple de trazar.
- **Limitaciones:** longitud de ramales hasta los conjuntos extremos desconocida; balance depende de longitudes aún no medidas.
- **Datos que faltan:** ubicación del equipo; función y dimensión de los ductos; niveles.

### T2 — Dos zonas por planta con retornos propios (PRELIMINAR)

```mermaid
flowchart TD
  AF["AF alimentación al calentador (red fría; no es retorno)"] --> EQ["Equipo ACS (ubicación POR DECIDIR)"]
  EQ --> SA["Suministro zona A: B01 a B07 (norte y centro)"]
  EQ --> SB["Suministro zona B: B08 a B10 (sur)"]
  SA --> A2["Piso 2 zona A"]
  SA --> A3["Piso 3 zona A"]
  SB --> B2["Piso 2 zona B"]
  SB --> B3["Piso 3 zona B"]
  A2 -->|"balance A"| RA["Retorno zona A"]
  A3 -->|"balance A"| RA
  B2 -->|"balance B"| RB["Retorno zona B"]
  B3 -->|"balance B"| RB
  RA --> EQ
  RB --> EQ
```

- **Apoyo dibujado:** zona A usa S-B y S-C; zona B necesitaría una ruta vertical propia (S-D es candidato sin confirmar).
- **Ventajas:** ramales más cortos por zona; permite equilibrar zonas por separado (p.48, p.51).
- **Limitaciones:** más nodos y más ductos; el uso del límite de 6 m de p.45 en hotel no está confirmado (aplicaciones domésticas).
- **Datos que faltan:** función de S-D; espacio para dos pares de montantes.

### T3 — Habitaciones centralizadas más circuito aparte para First y Ground (PRELIMINAR)

```mermaid
flowchart TD
  AF["AF alimentación al calentador (red fría; no es retorno)"] --> EQ["Equipo ACS habitaciones (ubicación POR DECIDIR)"]
  EQ --> H["Circuito habitaciones Second y Third (T1 o T2)"]
  H --> EQ
  AF --> EQ2["Equipo o ramal aparte para First y Ground (por decidir)"]
  EQ2 --> C["First: cocina y lavamanos públicos (ACS público I-08 pendiente)"]
  EQ2 --> G["Ground: lavamanos públicos (I-08 pendiente)"]
  C --> EQ2
  G --> EQ2
  EQ2 --> BK["Booster local de cocina solo si DD-ACS-009 lo exige (180 °F, p.36)"]
```

- **Apoyo dibujado:** cocina y baños públicos en First y Ground forman un sector distinto de las habitaciones.
- **Ventajas:** aísla la carga de cocina y su posible temperatura mayor (DD-ACS-009).
- **Limitaciones:** dos sistemas; depende de confirmar ACS en lavamanos públicos (I-08) y la carga de cocina.
- **Datos que faltan:** carga de cocina; ubicación de los equipos; confirmación de ACS público.

**Referencia descartada:** equipo individual por baño (DSTF-03-04 p.43, «sistema individual») no cumple el objetivo de recirculación autorizado (DD-ACS-001, A-ACS-002). Se menciona solo como contraste.

### Mapa de esquemas frente a lo dibujado

| Esquema | Ductos usados | Conjuntos servidos | Brechas |
|---|---|---|---|
| T1 | S-B, S-C (más S-D si hace falta) | B01 a B10 | Sur depende de S-D (sin confirmar); función de ductos |
| T2 | Zona A: S-B y S-C; zona B: S-D (sin confirmar) | A: B01–B07; B: B08–B10 | Ruta vertical de zona B |
| T3 | Como T1 o T2 y un circuito aparte | Habitaciones y sector de cocina y baños públicos | I-08, carga de cocina |

## 6. Información necesaria para que el CAD trace recorridos medibles

| # | Dato | Para qué | Estado |
|---|---|---|---|
| 1 | Decisión de base CAD (Puerta 1): `MCP_TEST.dwg` frente a REV02; DWG fuente | Que los tramos midan sobre la base correcta | PENDIENTE |
| 2 | Unidades: `INSUNITS` y una dimensión conocida antes y después (puerta 0.9000), solo en copia | Longitudes y cotas en m | PENDIENTE (E4, I-01) |
| 3 | Niveles: cotas de piso, entrepiso, y resolución de 6 plantas frente a 7 superficies | Longitudes verticales y número de plantas con ACS | PENDIENTE (E1) |
| 4 | Función, dimensión interior y usuarios de S-B, S-C y S-D | Elegir montantes | PENDIENTE |
| 5 | Uso de recintos sin rótulo: sótano, locales de First, contorno en L | Evaluar cuartos técnicos | PENDIENTE |
| 6 | Ubicación de las 20 duchas por recinto, rotuladas `SUPUESTO A-ACS-002 — NO EN CAD ORIGINAL` | Puntos terminales | PENDIENTE; Third sin propuesta |
| 7 | Tratamiento de `3098`, `30CE`, `3588` (¿urinal, bidé o lavamanos?) | Inventario de puntos ACS | PENDIENTE (E6) |
| 8 | ACS en lavamanos públicos, fregaderos y lavaderos; carga de cocina y temperatura | Alcance de T3 | PENDIENTE (I-08, DD-ACS-009) |
| 9 | Altura de conexión, altura libre de cielo raso, vigas y corredores utilizables | Rutas horizontales y cotas | PENDIENTE |
| 10 | Fuente de energía, ubicación del equipo, ventilación y salida de gases | Cuarto técnico | PENDIENTE (A-ACS-012) |
| 11 | Material y aislamiento | Pérdidas térmicas (A-ACS-008) | PENDIENTE |
| 12 | Convención de capas y linetypes del profesor | Capas ACS-* | PENDIENTE |
| 13 | Trazar Second y Third por separado | Las plantas difieren (E5) | Regla de trabajo |
| 14 | Llenar `CAD_SEGMENTS_AC_REV00.csv` con nodos, longitud real, cotas, accesorios, material y aislamiento | Entrada del Excel | PENDIENTE; el diámetro queda POR CALCULAR |

Puerta para dimensionar (`PLAN_CAD_RECIRCULACION_REV00.md`): no dimensionar hasta cumplir los siete requisitos allí enumerados.

## 7. Riesgos

| ID | Riesgo | Efecto | Clase |
|---|---|---|---|
| R1 | Posible planta tipo faltante (7 superficies frente a 6 plantas) | Cambia el número de duchas y de niveles con ACS | INFERENCIA, alto |
| R2 | Equivalencia DWG–PDF no demostrada; hashes del repositorio distintos de los auditados | Trazar sobre una base distinta | Alto |
| R3 | Función de S-B, S-C y S-D no rotulada | Montantes sin espacio o compartidos | Alto |
| R4 | Conjuntos centro y sur sin aparatos debajo y S-C sin continuidad | Recorrido vertical difícil de resolver | INFERENCIA, medio |
| R5 | Duchas fuera del CAD | Longitudes y cargas sin sustento medido | Alto (supuesto autorizado) |
| R6 | Equipo en parqueo (A) o cocina (C) | Conflicto de uso | Medio |
| R7 | Unidades del dibujo inconsistentes | Longitudes erróneas | Alto |
| R8 | Transferir sin confirmar el límite de 6 m (p.45) | Diseño de ramales inadecuado | Medio |
| R9 | Capa «agua fría» usada como retorno | Prohibido (I-03) | Medio |
| R10 | Tomar las UD de este informe como longitudes de proyecto | Errores de cálculo | Alto |

## 8. Recomendación condicionada

**No se selecciona ubicación de equipos** ni se convierte ninguna alternativa en decisión.

1. Como esquema base para empezar el trazado CAD: **T1**, por tener menos supuestos. Se compara con **T2** cuando existan longitudes y cotas medidas. **T3** solo si se documenta carga de cocina y se resuelve I-08.
2. Condiciones previas:
   - **C1.** Decisión de base CAD registrada (Puerta 1) y unidades probadas en copia.
   - **C2.** Resolución de la discrepancia de niveles (E1).
   - **C3.** Confirmación de la función de S-B, S-C y S-D por el proyectista.
   - **C4.** Duchas rotuladas como supuesto y puntos terminales confirmados (E6, I-08).
   - **C5.** Uso y dimensiones de los recintos candidatos a cuarto técnico.
3. Hasta cumplir C1 a C5 los esquemas no pasan a trazado definitivo ni a dimensionamiento.

## 9. Conformidad con las reglas del proyecto

- No se fijaron diámetros, longitudes de tubería, cotas, material, aislamiento, temperaturas ni potencias. Las UD de §2 son lecturas de dibujo, no datos de diseño.
- WSFU y UA_AC no se mezclan; no se asignó UA_AC a duchas (DD-ACS-006).
- Las 20 duchas se tratan como supuesto A-ACS-002.
- Se conservan 10 LAV-2 en Second y 10 en Third (30F3 es único).
- No se modificó ningún original ni resultado de otra IA. No se hizo commit ni push.

## Anexo A — Consultas reproducibles

1. Recuadros X: con `ezdxf` se recorrieron las LINE del Model y se agruparon pares con el mismo punto medio (redondeado a 0.01) y la misma longitud (diferencia < 0.02), con longitud 0.3–9 y diagonales de más de 0.2 en x y en y.
2. Posiciones de aparatos: INSERT de `INO-1`, `INODORO-FLUX`, `LAV-2`, `LAVA-OVALIN`, `urinario`, `MINUSVALIDO`, `LAV 2P` y `LAVADERO` dentro de la ventana de cada planta (Basement 17–50, Ground 60–100, First 112–150, Second 160–200, Third 205–245, Roof 255–290), con rel-x = x − marcador A.
3. Comparación REV02–REV02A: por handle, tipo, capa y geometría de LINE, INSERT y LWPOLYLINE (9,124 entidades del Model en ambos; 0 diferencias).
4. Basement: autos y polilíneas cerradas con caja mayor que 3 UD dentro de la ventana (`36C7`, `36C9`).

## Anexo B — Referencias gráficas (solo para aprender presentación; no copiar valores)

| Archivo (p.1) | Qué muestra |
|---|---|
| `ISOMETRICO DE AGUA POTABLE-ejemplo ISO-A. POT.pdf` | Recorrido típico de nivel con calentador, derivaciones a ducha, lavamanos, inodoro, lavadora, fregador y máquina de hielo, rotulado por tramo |
| `sistemas.pdf` | Planta con convenciones de color y linetype (gas, aire acondicionado, bajantes) |
| `ejemplo1.pdf`, `ejemplo 1A.pdf` | Plantas de núcleo sanitario con rótulos de bajantes, ventilación y subida de tubería de agua potable |
| `ejemplo2.pdf` | Isométrico sanitario con rótulos de nivel y de elevaciones |
