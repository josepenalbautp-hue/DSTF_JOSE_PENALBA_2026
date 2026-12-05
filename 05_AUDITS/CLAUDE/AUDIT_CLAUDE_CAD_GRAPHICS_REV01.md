# AUDITORÍA GRÁFICA Y COORDINACIÓN CAD/ACS — CLAUDE PRINCIPAL (REV01)

Proyecto: DSTF_JOSE_PENALBA_2026 · Asignatura: Diseño de Sistemas Térmicos y Fluídicos · Responsable: José Peñalba
Fecha: 2026-12-05 · Ruta de destino: `05_AUDITS/CLAUDE/AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md` · Coordinación: `00_COORDINACION_MULTI_IA_REV01.md` (Claude Principal)
Alcance: especificación gráfica MEP/ACS a partir de las referencias gráficas 2025. **Sin diámetros, caudales, longitudes ni ubicación de equipos. Las 20 duchas son el supuesto A-ACS-002, no están verificadas en CAD.**

> **NO PUDE ESCRIBIR EN EL REPOSITORIO.** Trabajé en un entorno de chat sin acceso a su workspace de VS Code ni a su copia local. Solo pude leer el repositorio público con un clon superficial de solo lectura (rama `main`, commit `f0da6be`), que no es su workspace. Este informe se entrega como archivo para que usted lo guarde en la ruta indicada. **No ejecuté `git status` en su workspace, no hice commits ni push.** El archivo existe únicamente en mi entorno (ver la comprobación al final del chat).

## A. Estado general

**Resultado: especificación gráfica entregada, con una limitación importante: las referencias de 2025 no contienen ninguna convención demostrable para ACS, retorno, válvula de balance ni aislamiento.** Por eso toda la leyenda ACS de este informe es **PROPUESTA** y así se rotula; lo OBSERVADO se limita a agua potable, sanitario, ventilación, gas, aire acondicionado, niveles, escalas y estilo de rotulación.

| Tarea de la orden | Estado | Dónde |
|---|---|---|
| 1. Inspeccionar referencias 2025 y extraer convenciones demostrables | Hecho, con límites (D) | B, C |
| 2. Separar convención observada de propuesta | Hecho | C (observado) vs I (propuesto); columna «Grado/Origen» |
| 3. Leyenda ACS (suministro, retorno, ramal, montante, válvula de balance, aislamiento, equipo, punto terminal supuesto) | Hecho como **PROPUESTA** | I.2 |
| 4. Retorno ACS distinguible de agua fría | Verificado numéricamente para la propuesta | F.4, I.2 |
| 5. Especificación gráfica implementable por Autodesk Assistant | Hecho | I.1–I.5 |
| 6. Lista QA de ploteo | Hecho | I.6 |

**Hallazgos principales**
1. **No hay convención ACS en las referencias.** En `ejemplo1` y `ejemplo_1A` el cian es agua potable; en `ISOMETRICO` el «CALENTADOR DE AGUA» cuelga de la misma red cian; en ninguno hay línea de retorno ni de agua caliente diferenciada. `sistemas.pdf` tiene líneas violeta y salmón discontinuas sin rótulo que las identifique: su significado no es demostrable. En `DSTF-03-04` p.50 el suministro y el retorno se dibujan **con el mismo rojo** (muestra ≈ RGB 192, 3, 4) y se distinguen solo por flechas y leyenda; p.51 usa rojo/azul oscuro, pero es un esquema de calefacción con radiadores.
2. **La capa existente `agua caliente` no es usable tal cual:** su linetype `ACAD_ISO12W100` tiene un patrón de 21 unidades; si la unidad de dibujo es el metro, equivale a 210 mm de papel a 1:100 y 420 mm a 1:50, es decir, se vería continua (F.3). La unidad real sigue sin demostrarse (`INSUNITS = 1`, pulgadas, frente a geometría en metros).
3. **Texto de rotulación ilegible al imprimir:** el amarillo, el verde y el cian de los ejemplos 2025 tienen relaciones de contraste de 1.06–1.37 contra papel blanco (F.5).
4. **Los PDF REV02 del proyecto no están a escala estándar** (≈ 1:45.5 a 1:62, ajustados a la página; F.6). Los PDF de ACS deben trazarse a escala fija.
5. **`DSTF Aldo.dwg` no pude leerlo** (LibreDWG: error 0x941); no extraje nada de él (B).

**Recomendación final (resumen):** adoptar la familia de capas `ACS-*` de I.1 en la copia de trabajo, con suministro rojo continuo y retorno rojo oscuro discontinuo, texto negro, y símbolos de supuesto/candidato diferenciados por forma y capa. Validarla con una prueba de ploteo (I.6) y con el profesor (J) antes de dibujar el circuito completo.

## B. Archivos examinados

Los SHA-256 y tamaños son de los archivos adjuntados al chat. Los 11 archivos de `SUPPORT_MATERIAL`, `DSTF-03-04.pdf` y los 4 `.md` coinciden con las copias del repositorio (comparación de SHA-256 y de texto).

| Archivo adjunto (carpeta equivalente en el repositorio; allí los nombres llevan espacios) | Bytes | SHA-256 | Formato | Cómo se examinó | ¿Abierto visualmente? |
|---|---:|---|---|---|---|
| `05_AUDITS/WORK_ORDERS/00_COORDINACION_MULTI_IA_REV01.md` | 5,057 | `3D69D09BB200504FB0CC1BB3AAD0CA487E7D3930DDE0A49FC2E373D995B19A28` | Markdown | Leído como texto; idéntico al del repositorio salvo los escapes de acento grave | n/a (texto) |
| `05_AUDITS/CONSOLIDATED/PLAN_CAD_RECIRCULACION_REV00.md` | 3,826 | `B38BA9FA7AA76C09A346A8C196798C9D32AC4B82AF65549DAA064FBE4AD15875` | Markdown | Leído como texto; idéntico al del repositorio salvo los escapes | n/a (texto) |
| `07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md` | 2,342 | `A8EF16064FE9159F354265C88E4B1340FF8B9806C5B4B7F98F091B91B41F8A4F` | Markdown | Leído como texto; idéntico al del repositorio salvo los escapes | n/a (texto) |
| `07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md` | 4,104 | `CC5502F1CEA0FEFC9828DB2B9371FA799DA32F918E7B4DB59F2C0B43C5B2E298` | Markdown | Leído como texto; idéntico al del repositorio salvo los escapes | n/a (texto) |
| `04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf` | 1,673,765 | `0ACF16D59302BCC9B72DF4564FC2526ED1A072D34CE9781A0DD90093D271ACF4` | PDF 53 págs. (diapositivas) | Texto de las 53 páginas; muestreo de color en pp. 50–51 | Sí: pp. 16, 43, 44, 45, 50, 51 renderizadas por mí; pp. 15 y 17–19 vistas como imagen de página del documento adjunto |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/sistemas.pdf` | 520,207 | `244D9AF14EFA666DC7E0396858B269CEFC2567B07D412B7F53063C971CB9F843` | PDF 1 pág.; imagen ráster 1572×1471 px, 200 ppp | Paleta de color por píxeles (aproximada) | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/ejemplo1.pdf` | 173,209 | `16E7574179E9F438A099F3A612532541EB75189C57EADC1B15FC92292E28332C` | PDF 1 pág.; ráster 1558×1406 px, 219 ppp | Paleta por píxeles (aproximada) | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/ejemplo_1A.pdf` | 183,842 | `909354D6C9FD1F8A5E1284AADB9DE1ED34678B50B91874529F35DB1CF6445698` | PDF 1 pág.; ráster 1724×1753 px, 241 ppp | Paleta por píxeles (aproximada) | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/ejemplo2.pdf` | 329,660 | `20CA485886520B0B081682738FC75D845792F2BCCBDE458CB25B5B5794881E92` | PDF 1 pág.; ráster 1299×1742 px, 200 ppp | Paleta por píxeles (aproximada) | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/ISOMETRICO_DE_AGUA_POTABLE-ejemplo_ISO-A__POT.pdf` | 44,254 | `2BFC5209DC403730275088D7EACD89C6D7C91AC44ADEBD3477092276E31F587F` | PDF 1 pág.; vectorial (1,390 trazos; texto convertido a trazos) | Colores RGB exactos de los trazos | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/NIVEL_000_Model__1_.pdf` | 82,177 | `1ED24E9A679C0C19CF9B642D68350A56C78E202556395CC59AD431BBB40EDC81` | PDF 1 pág.; vectorial (texto convertido a trazos) | Colores RGB exactos | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/NIVEL_100_Model__1_.pdf` | 95,655 | `08423E27D888D86E4123F22D68418C0C7D87AA5940618C123B33C101078CACC4` | PDF 1 pág.; vectorial (texto convertido a trazos) | Colores RGB exactos | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/Practica_1.pdf` | 93,454 | `570779EBB540DC5ADF89CDA99F0EC03F84A816A8A99746718C8073466DCC3A6C` | PDF 1 pág.; vectorial (515 trazos) | Colores RGB exactos | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/practica_2.pdf` | 454,937 | `246FD253EF376B5B6FFF7F55677AF0BE9F4E69630B3BBC9EC4CBD7590D2B70C0` | PDF 1 pág.; escaneo (CamScanner) con anotaciones azules | Solo visual | Sí |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/ARQ-01A__1_.dwg` | 2,699,668 | `69F6F5D76F271DD540BA6AD2EEA24791D09EAC5665B60491A47C60CE4E406467` | DWG AC1032 | Copia de trabajo convertida a DXF con LibreDWG (original intacto): capas, linetypes, estilos, bloques, textos, layouts | No en AutoCAD; no visualicé su geometría, solo tablas y textos |
| `04_STANDARDS_AND_REGULATIONS/SUPPORT_MATERIAL/ARQ-02A__1_.dwg` | 906,587 | `D4BF3FAC5B2DD7A43958FA7106F0F2DEA130F3DF9B1E0E0F9DDC64BEF9AD9EA8` | DWG AC1032 | Igual que ARQ-01A | No en AutoCAD; no visualicé su geometría, solo tablas y textos |

**Fuente adicional no adjuntada al chat:** `00_ORIGINALES_NO_MODIFICAR/DSTF Aldo.dwg` (13,780,301 B, SHA-256 `6FFFC6DCA9F31A891110189A2FE75B401E5CAC5AD36E97C1532860204933EAB6`, tomada del clon de solo lectura). **NO LEGIBLE** con mi conversor (`READ ERROR 0x941`): no extraje ninguna capa, escala ni convención de ese archivo. Es la «referencia gráfica principal» según otra orden del repositorio y `DD-ACS-005` (ver J).

**Proyecto:** capas y linetypes del proyecto se leyeron del `DSTF_JOSE_PENALBA_REV02_1.dxf` adjuntado en la ronda anterior (SHA-256 `A40C12ABEFE3416C5DB53B34C25A04F4A780A0F6CDF876945449E87AF1545FB5`).

**Herramientas:** `ezdxf` 1.4.5, LibreDWG (`dwg2dxf`) sobre copias, PyMuPDF/poppler, matplotlib. **No usé AutoCAD.** Los DWG originales no se tocaron.

## C. Elementos identificados (convenciones OBSERVADAS)

Grado: **Observado** = verificado en datos o a la vista con rótulo que lo confirma · **Parcial** = visible pero sin leyenda; el significado es inferido · **No demostrable** = no hay evidencia.

### C.1 Tabla de convenciones

| # | Tema | Convención observada | Evidencia (archivo · página/capa) | Grado |
|---|---|---|---|---|
| 1 | Potable | Tubería cian continua con válvulas de «corbata» y diámetros `3/4"Ø`, `1/2"Ø`, `1-1/2"Ø`; ascenso rotulado `SUBE TUB. DE AGUA POTABLE 2"Ø` | `ejemplo1.pdf`, `ejemplo_1A.pdf` (planta de baños); `ISOMETRICO…pdf` (trazos cian exactos = ACI 4) | Observado |
| 2 | Sanitario | Líneas naranja-rojizas con ramales a 45°; rótulos `B. SANIT. #n-nØ`, `REG. nØ`, `S.P. 2"Ø` | `ejemplo1.pdf`, `ejemplo_1A.pdf` | Observado |
| 3 | Bajantes | Círculo magenta con sigla arriba y número abajo (`B.P./1`, `B.S./2`, `B.E./7A`, `A/A`) y diámetro afuera con prefijo `S.`/`B.` (sube/baja) | `sistemas.pdf`; `DSTF-03-04` p.16 | Parcial (significado de siglas inferido) |
| 4 | Ventilación y colgantes | `S.VENT.-2"Ø`, `SUBE VENT. 3"Ø`, `nØ COLG.` | `sistemas.pdf`, `ejemplo_1A.pdf` | Parcial |
| 5 | Gas | Línea azul discontinua con el texto `GAS` incrustado | `sistemas.pdf` | Observado |
| 6 | Aire acondicionado | Recuadro gris discontinuo con texto cian `SPLIT`; desagüe `A/A 2"Ø` | `sistemas.pdf`; `DSTF-03-04` p.16 | Parcial |
| 7 | Directrices y diámetros | Fracción + comillas + `Ø` (`3/4"Ø`). En planta: directriz fina con círculo terminal y texto amarillo. En isométrico: directriz en «L» con dos círculos y texto verde | `ejemplo1.pdf`, `sistemas.pdf`, `ISOMETRICO…pdf` | Observado |
| 8 | Ejes y base | Ejes azules de trazo y punto (RGB 0,63,255 ≈ ACI 160) con burbujas magenta; muros negros; puertas doradas (ACI 53); columnas rojas (ACI 1); aparatos violeta (ACI 190); gris 152 de fondo | `NIVEL_000_Model (1).pdf`, `NIVEL_100_Model (1).pdf` (colores RGB exactos) | Observado |
| 9 | Rotulación de nivel | Plantas almacenadas como bloques con nombre de nivel: `NIVEL -100 SOTANO`, `NIVEL 000` (ARQ-01A); `NIVEL 100`, `NIVEL 200 AL 400` (ARQ-02A). Textos `NIVEL 300`, `NIVEL 400` (ARQ-01A, capa TEXTO). Títulos `PLANTA DE PLOMERIA DEL NIV. 100.` / `200.` / `300.` con `ESCALA = 1/50`. Isométricos: `NIVEL 200 AL 1700` (título subrayado), `NIV. 100`, `NIV. 100 Y 200`. Numeración por centenas, sótano −100 | `ARQ-01A (1).dwg`, `ARQ-02A (1).dwg` (bloques y capa TITULO); `ISOMETRICO…pdf`; `ejemplo2.pdf` | Observado |
| 10 | Escala y unidades | ARQ-02A: viewports de 431.9×567 mm y 351.9×567 mm que muestran 28.35 m de alto → **1:50**; ARQ-01A: viewport de 534.7 mm que muestra 53.47 m → **1:100**. `INSUNITS = 0` (sin unidad) en ambos; la geometría se lee como metros | `ARQ-01A/02A`, Layout1 | Observado (unidad: inferida) |
| 11 | Texto en CAD | `TEXTO` 0.13 m (2.6 mm a 1:50); título 0.6 m (12 mm); `ESCALA` 0.25 m (5 mm); cotas 0.35 m; estilos `ARCHS`, `DIM50/75/150`, `TEXTO` | `ARQ-02A` capas TITULO y TEXTO; `ARQ-01A` capa COTAS | Observado |
| 12 | Leyenda numerada | Círculos verdes con número y lista `LEYENDA` | `DSTF-03-04` pp.17–19 | Observado |
| 13 | Isométrico potable | Tubería cian a 30°, aparatos nombrados (`INODORO`, `LAVAMA.`, `DUCHA`, `FREGADOR`, `ICE MAKER`, `LAVADORA`, `T. LAVAR`, `CALENTADOR DE AGUA`), rótulos `C.A. 3/4"Ø`, `LL.M. 1/2"Ø`, `D.S.`, título subrayado, nota magenta `LLAVE DE MAN…` | `ISOMETRICO…pdf` | Observado (siglas `C.A.`, `D.S.`: inferidas) |
| 14 | Isométrico sanitario | Líneas naranja-salmón (continuas y discontinuas claras), símbolos magenta, directrices azul claro con círculo, rótulos amarillos `NIV. 100`, `S. VENT. 2"Ø` | `ejemplo2.pdf` | Parcial (continuo vs discontinuo: sin leyenda) |
| 15 | Circuito de recirculación | Calentador, bomba, línea de suministro, línea de retorno, alimentación de agua fría, ramales; vertical: pequeño cuadrado = «unidad de balance» en el retorno y válvula de corbata en el suministro (textos de p.45 cortados en el PDF) | `DSTF-03-04` pp.43–45 | Observado |
| 16 | Color suministro/retorno | p.50: ambos en el mismo rojo (≈ RGB 192, 3, 4); se distinguen por flechas y leyenda. p.51: suministro rojo y retorno azul oscuro (≈ RGB 0, 0, 128), esquema de calefacción con radiadores (fuente `arrakis.es` rotulada) | `DSTF-03-04` pp.50–51 | Observado |
| 17 | Retorno directo/invertido | Esquemas comparativos de retorno directo e invertido | `DSTF-03-04` p.51 | Observado |
| 18 | Jerarquía de grosor | **No demostrable en los PDF**: todos los trazos vectoriales miden 0.72 pt (0.25 mm) o 0.24 pt. Solo hay grosores en los DWG: `AGUAS NEGRAS` 0.40 mm y `TEXTOS` 0.20 mm | PDF vectoriales; DWG | No demostrable (PDF) / Observado (DWG) |
| 19 | Linetypes en los PDF | **No demostrable**: AutoCAD exportó los discontinuos como segmentos sueltos, sin patrón de trazo en el PDF | PDF vectoriales | No demostrable |
| 20 | Líneas sin leyenda | En `sistemas.pdf` hay líneas violeta y salmón discontinuas (junto a rótulos `3/4"Ø`, `1/2"Ø`) sin leyenda que diga si son agua fría, caliente u otro sistema | `sistemas.pdf` | No demostrable |
| 21 | Sellos de plot | `Practica_1`, `ISOMETRICO…` y `NIVEL 000/100` llevan el sello `PRODUCED BY AN AUTODESK STUDENT VERSION` o `…EDUCATIONAL PRODUCT`; los PDF REV02 del proyecto no llevan ese texto | PDF 2025; PDF REV02 | Observado |

### C.2 Capas de ARQ-02A y ARQ-01A (DWG convertido; color ACI y RGB inferido de la tabla estándar)

| Capa (ARQ-02A) | Color ACI (RGB) | Linetype | Grosor | Entidades en Model |
|---|---|---|---|---:|
| `ACCESORIOS` | 2 (255, 255, 0) | CONTINUOUS | defecto | 28 |
| `AGUA POT FRIA` | 200 (191, 0, 255) | CENTER | defecto | 0 |
| `AGUAS NEGRAS` | 30 (255, 127, 0) | CONTINUOUS | 0.40 mm | 25 |
| `ART-COCINA` | 2 (255, 255, 0) | HIDDEN | defecto | 0 |
| `ART-SANIT` | 140 (0, 191, 255) | CONTINUOUS | defecto | 0 |
| `B PLUVIAL` | 2 (255, 255, 0) | CONTINUOUS | defecto | 16 |
| `INCL` | 2 (255, 255, 0) | CONTINUOUS | defecto | 45 |
| `PUERTAS` | 41 (255, 223, 127) | CONTINUOUS | defecto | 16 |
| `TEXTO` | 3 (0, 255, 0) | CONTINUOUS | defecto | 222 |
| `TITULO` | 7 (blanco o negro según el fondo) | CONTINUOUS | defecto | 12 |
| `VENTANAS` | 4 (0, 255, 255) | CONTINUOUS | defecto | 148 |

| Capa (ARQ-01A) | Color ACI (RGB) | Linetype | Grosor | Entidades en Model |
|---|---|---|---|---:|
| `B PLUVIAL` | 2 (255, 255, 0) | CONTINUOUS | defecto | 0 |
| `B.SANIT` | 2 (255, 255, 0) | CONTINUOUS | defecto | 0 |
| `COTAS` | 8 (128, 128, 128) | CONTINUOUS | defecto | 110 |
| `NIV` | 41 (255, 223, 127) | CONTINUOUS | defecto | 439 |
| `PL-PLUVIAL` | 130 (0, 255, 255) | CONTINUOUS | defecto | 0 |
| `PLUVIAL` | 41 (255, 223, 127) | CONTINUOUS | defecto | 0 |
| `TEXTO` | 3 (0, 255, 0) | CONTINUOUS | defecto | 411 |
| `TEXTOS` | 3 (0, 255, 0) | CONTINUOUS | 0.20 mm | 0 |
| `TITULOS` | 7 (blanco o negro según el fondo) | CONTINUOUS | defecto | 0 |

Observaciones: `AGUA POT FRIA` (ACI 200, `CENTER`) existe pero está vacía en Model; `AGUAS NEGRAS` es la única capa de plomería con geometría y con grosor propio (0.40 mm); **22 textos de nombres de recinto (`A/C`, `RECEPCIÓN`, `SALÓN DE REUNIONES`…) están en la capa `AGUAS NEGRAS`**, no en una capa de texto. No hay capas de agua caliente, retorno, gas ni ACS en ninguno de los dos DWG.

### C.3 Capas actuales del proyecto relacionadas con MEP (DXF REV02)

| Capa | Color ACI (RGB) | Linetype | Grosor | Entidades |
|---|---|---|---|---:|
| `agua caliente` | 10 (255, 0, 0) | ACAD_ISO12W100 | defecto | 0 |
| `agua fría` | 150 (0, 127, 255) | TRAZO_Y_PUNTO | defecto | 0 |
| `gas` | 211 (255, 127, 255) | GAS_LINE | defecto | 0 |
| `Layer1` | 150 (0, 127, 255) | GAS_LINE | defecto | 0 |
| `SCI` | 110 (0, 255, 127) | SCILINE | defecto | 0 |

Linetypes definidos en el DXF: `HIDDEN` [0.25, −0.125], `TRAZO_Y_PUNTO` [0.5, −0.25, 0, −0.25], `ACAD_ISO12W100` [12, −3, 0, −3, 0, −3], `NASCOSTA`, `GAS_LINE`, `SCILINE` (unidades de dibujo). Estilos de texto: `Standard` y `ARIAL-1` (arial.ttf), `SS Projects_100_notes` (bahnschrift.ttf). Grosores de la arquitectura del proyecto: WALL 1 100 0.30 mm, DOOR WINDOW 1 100 0.15 mm, FURNITURE F 1 100 0.13 mm, SEGMENTED 1 100 0.35 mm, CUT 1 100 0.05 mm.

### C.4 Lo que NO existe en las referencias (no demostrable)

Línea de agua caliente o de retorno ACS, válvula de balance rotulada, aislamiento, calentador, bomba y tanque de ACS dibujados, símbolo de punto terminal supuesto, y cualquier leyenda de colores o linetypes por sistema. Las pruebas están en C.1 (filas 1–21).

## D. Deficiencias (límites de esta auditoría)

1. **Seis referencias son ráster o escaneo** (`sistemas`, `ejemplo1`, `ejemplo_1A`, `ejemplo2`, `practica_2`); de ellas solo hay paleta aproximada por píxeles (el suavizado de bordes aclara los tonos: los ACI inferidos son familias de color, no valores exactos).
2. **Los PDF vectoriales convierten el texto en trazos**: no se puede leer la altura de texto ni las fuentes.
3. **Los discontinuos de los PDF son segmentos sueltos**: el linetype no es demostrable.
4. **Los PDF no tienen leyenda**: el significado de cada color solo se afirma donde un rótulo adyacente lo confirma.
5. **`DSTF Aldo.dwg` ilegible** con LibreDWG; no se extrajo nada.
6. **ARQ-01A y ARQ-02A se leyeron convertidos con LibreDWG** (de un tercero, con avisos de segmentos `AcDs` no manejados); no se abrieron en AutoCAD y no visualicé su geometría.
7. **Unidad de dibujo del proyecto sin demostrar** (`INSUNITS = 1`, geometría interpretada en metros): afecta la escala de linetypes y de texto.
8. **Siglas** (`B.E.`, `S.P.`, `C.A.`, `D.S.`, `JJL`) no tienen leyenda en los PDF; solo se interpretaron donde un material del curso las respalda (`C.A.` ≈ cámara de aire por el símbolo `C.A` de `DSTF-03-04` p.15; `LL/M` ≈ llave de manguera por p.29).
9. No se revisó la hoja de plotter (CTB/STB) de ninguna referencia.

## E. Observaciones (clasificadas)

| # | Clase | Observación |
|---|---|---|
| E1 | **ALTA** | Ninguna referencia demuestra cómo se dibuja ACS, retorno, válvula de balance o aislamiento; la leyenda ACS es propuesta y requiere validación con el profesor (J). |
| E2 | **ALTA** | La capa `agua caliente` usa `ACAD_ISO12W100` (patrón de 21 unidades). Si la unidad es el metro se verá continua a 1:50 y 1:100 (F.3). No dibujar sobre esa capa sin corregir la escala del linetype en la copia. |
| E3 | **ALTA** | Texto amarillo, verde y cian sobre papel blanco: contraste 1.06–1.37 (F.5). No replicar; usar texto negro o asignar plumas negras. |
| E4 | **ALTA** | En `DSTF-03-04` p.50 suministro y retorno comparten color; en p.51 el retorno es azul (calefacción). Para ACS no usar azul/cian en el retorno: se confundiría con la capa `agua fría` y con el potable de 2025. |
| E5 | **MEDIA** | El proyecto define `agua fría` en ACI 150 con trazo y punto; los ejemplos 2025 dibujan el potable en cian continuo y usan el azul de trazo y punto (ACI 160) para los ejes. Revisar antes de añadir una retícula. |
| E6 | **MEDIA** | El naranja de `AGUAS NEGRAS` (ACI 30) y el rojo propuesto para ACS tienen ΔE = 39.8 (F.4): distinguibles pero cercanos. Mantener diferencia de linetype, grosor y rótulo. |
| E7 | **MEDIA** | Los PDF REV02 del proyecto no están a escala estándar (F.6). |
| E8 | **MEDIA** | ARQ-02A pone nombres de recinto en la capa `AGUAS NEGRAS` (error a evitar: texto en capa de sistema). |
| E9 | **MEDIA** | Las referencias usan líneas discontinuas arquitectónicas (`PROY-LOSA`, proyecciones en `HIDDEN`); un retorno discontinuo puede confundirse con proyecciones si no se distingue por color, grosor y rótulo. |
| E10 | **BAJA** | Existen `gas` (ACI 211, `GAS_LINE`) y `Layer1` (ACI 150, `GAS_LINE`): la segunda comparte color con `agua fría` y está vacía; no renombrar ni eliminar sin identificar su uso. |
| E11 | **BAJA** | `DSTF Aldo.dwg` queda sin leer; si contiene convenciones ACS reales, pueden cambiar I.1. |

## F. Comprobaciones matemáticas

Solo cálculos gráficos. **No se calculó ningún diámetro, caudal, pérdida ni potencia.** Magnitudes en milímetros de papel, metros de modelo y adimensionales.

**F.1 Escala de los viewports (ARQ).** Variables: h_modelo = alto de vista en modelo [m]; h_papel = alto del viewport en papel [mm]; den = denominador de escala. Ecuación: den = 1000 · h_modelo / h_papel. ARQ-02A: den = 1000 · 28.350 / 567.0 = **50.0**. ARQ-01A: den = 1000 · 53.470 / 534.7 = **100.0**. Verificación: coincide con el rótulo `ESCALA = 1/50` de ARQ-02A. Conclusión: la geometría de ARQ está en metros (h_modelo en metros produce escalas estándar).

**F.2 Altura de texto en papel.** Ecuación: h_papel = h_modelo · 1000 / den. ARQ-02A a 1:50: 0.13 → **2.6 mm**; título 0.6 → **12.0 mm**; `ESCALA` 0.25 → **5.0 mm**. Propuesta derivada: texto de 2.5 mm de papel → h_modelo = 2.5 · den / 1000 = **0.125 m a 1:50** y **0.25 m a 1:100**.

**F.3 Longitud del patrón de linetype en papel** (suponiendo unidad = metro y `LTSCALE` = 1). Ecuación: L_papel = L_patrón · 1000 / den.

| Linetype del proyecto | Patrón [m] | mm en papel a 1:50 | mm en papel a 1:100 |
|---|---:|---:|---:|
| `HIDDEN` | 0.375 | 7.5 | 3.8 |
| `TRAZO_Y_PUNTO` | 1.000 | 20.0 | 10.0 |
| `ACAD_ISO12W100` | 21.000 | 420.0 | 210.0 |
| `GAS_LINE` | 0.950 | 19.0 | 9.5 |
| `SCILINE` | 4.600 | 92.0 | 46.0 |

Verificación: `ACAD_ISO12W100` tiene un trazo de 12 unidades (240 mm a 1:50; 120 mm a 1:100) en un edificio de unos 24 m (≈ 480 mm a 1:50): **no se distingue de una línea continua**. Los demás patrones miden 4–92 mm. Si la unidad fuera la pulgada la conclusión cambiaría, por eso la unidad debe probarse antes (I.0).

**F.4 Distinguibilidad de color.** Variables: ΔE = distancia CIE76 en Lab [adimensional]; ΔY = diferencia de luminancia relativa. Ecuación: ΔE = √(ΔL² + Δa² + Δb²). Referencia: ΔE ≳ 30 es claramente distinto; ΔY pequeño implica que en blanco y negro los dos se verán del mismo gris.

| Capa propuesta | Comparada con | ΔE | ΔY |
|---|---|---:|---:|
| ACS-SUMINISTRO (ACI 1) | agua fría del proyecto (ACI 150) | 151.3 | 0.01 |
| ACS-RETORNO (ACI 12) | agua fría del proyecto (ACI 150) | 127.2 | 0.14 |
| ACS-RETORNO (ACI 12) | potable en ejemplo1/isométrico (ACI 4 cian) | 135.5 | 0.71 |
| ACS-SUMINISTRO (ACI 1) | ACS-RETORNO (ACI 12) | 35.1 | 0.13 |
| ACS-SUMINISTRO (ACI 1) | AGUAS NEGRAS de ARQ-02A (ACI 30) | 39.8 | 0.15 |
| ACS-RETORNO (ACI 12) | AGUAS NEGRAS de ARQ-02A (ACI 30) | 44.2 | 0.28 |
| ACS-SUMINISTRO (ACI 1) | gas del proyecto (ACI 211) | 112.1 | 0.22 |
| ACS-SUMINISTRO (ACI 1) | SCI del proyecto (ACI 110) | 162.2 | 0.52 |

Resultado: el retorno ACS (ΔE = 127.2 contra `agua fría`) **es distinguible de agua fría por color**. Pero ΔY entre ACS-SUMINISTRO y `agua fría` es 0.01: **en blanco y negro solo el linetype, el grosor y los rótulos los separan**. Por eso el retorno propuesto usa un linetype distinto (`HIDDEN`) al de `agua fría` (`TRAZO_Y_PUNTO`) y flechas con rótulo `R`.

**F.5 Contraste del texto sobre papel blanco.** Variables: Y = luminancia relativa sRGB; CR = relación de contraste. Ecuación: CR = (1 + 0.05) / (Y + 0.05).

| Elemento | RGB | Y | CR | Lectura |
|---|---|---:|---:|---|
| Texto amarillo de rotulación (muestra ráster ≈ ACI 51) | (255, 255, 127) | 0.943 | 1.06 | NO legible |
| ACI 2 amarillo puro | (255, 255, 0) | 0.928 | 1.07 | NO legible |
| Texto verde del isométrico (ACI 3, exacto) | (0, 255, 0) | 0.715 | 1.37 | NO legible |
| Tubería cian del isométrico (ACI 4, exacto) | (0, 255, 255) | 0.787 | 1.25 | NO legible |
| ACS-SUMINISTRO propuesto (ACI 1) | (255, 0, 0) | 0.213 | 4.00 | Límite |
| ACS-RETORNO propuesto (ACI 12) | (165, 0, 0) | 0.080 | 8.08 | Legible |
| Capa 'agua fría' del proyecto (ACI 150) | (0, 127, 255) | 0.224 | 3.83 | Límite |
| ACS-PUNTOS-CAD propuesto (ACI 190) | (127, 0, 255) | 0.117 | 6.28 | Legible |
| ACS-ANOTACIONES propuesto (ACI 250, negro) | (0, 0, 0) | 0.000 | 21.00 | Legible |

Verificación: un texto con CR < 3 es ilegible al imprimir. Conclusión: el amarillo, verde y cian de los ejemplos no se deben copiar; el negro es la opción de rotulación propuesta.

**F.6 Escala real de los PDF REV02 del proyecto.** Ecuación: mm/m = pt/m · 25.4 / 72; den = 1000 / (mm/m). (pt/m salen del ajuste de las marcas de corte A/B de cada PDF en la auditoría REV02.)

| Planta | pt por metro | mm por metro | Escala efectiva |
|---|---:|---:|---|
| BASEMENT | 62.12 | 21.91 | 1:45.6 |
| GROUND | 45.80 | 16.16 | 1:61.9 |
| FIRST | 61.63 | 21.74 | 1:46.0 |
| SECOND | 62.21 | 21.95 | 1:45.6 |
| THIRD | 62.30 | 21.98 | 1:45.5 |
| ROOF | 58.87 | 20.77 | 1:48.2 |

Conclusión: ninguna planta está a una escala estándar (1:50 o 1:100); fueron ajustadas a la página y no coinciden entre sí.

## G. Referencias normativas

Solo material del curso: `DSTF-03-04` pp.15–19 (isométricos y leyendas), p.29 (artefactos), pp.43–45 y 49–51 (circuito, retorno y balance), p.47 (tuberías aisladas y sin aislar). `DSTF-03-04` pp.31 y 52 citan el Decreto 323 de 1971 (plomería sanitaria): **no se aplicó** a la parte gráfica. **No se aplicó ninguna norma externa de dibujo (NO VERIFICABLE).** No se usó WSFU, UA_AC ni UD.

## H. Correcciones y propuestas (pendientes de autorización; no ejecutadas)

1. En la copia de trabajo, probar la unidad con una dimensión conocida y, solo después, decidir `INSUNITS` y `LTSCALE` (I.0).
2. Crear las capas `ACS-*` de I.1; **no** reutilizar `agua fría` para el retorno y **no** dibujar sobre `agua caliente` sin corregir su linetype.
3. Rotular todo texto en negro (o plumas negras) y usar el estilo de texto del proyecto.
4. Trazar los PDF de ACS a 1:50 fijo, sin ajustar a la página.
5. Decidir con el profesor la leyenda de colores ACS (J).

## I. Especificación gráfica implementable (Autodesk Assistant) — todo **PROPUESTA** salvo lo marcado

### I.0 Reglas de trabajo
Trabajar en una copia fuera de `00_ORIGINALES_NO_MODIFICAR`; proteger la arquitectura como XREF overlay o capas bloqueadas; no editar `MCP_TEST` ni los originales; no ejecutar `SCALE` sobre la arquitectura. Medir primero: comando `DIST` sobre una dimensión conocida (por ejemplo el alto de piso de las secciones, 3.00) y anotar el valor; recién entonces decidir `INSUNITS`/`LTSCALE`. Para cada capa nueva, registrar en la nota del dibujo si su origen es **OBSERVADO** (cita) o **PROPUESTA**.

### I.1 Capas propuestas

| # | Capa | Contenido | ACI (RGB) | Linetype | Grosor | Origen y justificación |
|---|---|---|---|---|---|---|
| 1 | `ACS-SUMINISTRO` | Circuito principal de suministro | 1 (255,0,0) | CONTINUOUS | 0.35 mm | PROPUESTA; rojo coherente con `DSTF-03-04` p.50 |
| 2 | `ACS-RETORNO` | Circuito principal de retorno | 12 (165,0,0) | HIDDEN | 0.25 mm | PROPUESTA; rojo oscuro, discontinuo; nunca azul/cian (E4) |
| 3 | `ACS-RAMALES` | Ramales de distribución a puntos terminales | 1 (255,0,0) | CONTINUOUS | 0.25 mm | PROPUESTA |
| 4 | `ACS-MONTANTES` | Montantes de suministro y de retorno | 1 (255,0,0) | CONTINUOUS | 0.35 mm | PROPUESTA; etiqueta en círculo magenta (patrón observado en bajantes, fila 3 de C.1) |
| 5 | `ACS-VALVULAS` | Válvulas de balance y de corte | 1 (255,0,0) | CONTINUOUS | 0.25 mm | Símbolo de corbata OBSERVADO (`ejemplo1.pdf`; `DSTF-03-04` p.45); rótulo `VB-n`: PROPUESTA |
| 6 | `ACS-EQUIPOS` | Calentador, bomba, tanque (símbolo; **sin ubicar**) | 6 (255,0,255) | CONTINUOUS | 0.35 mm | PROPUESTA; ubicación pendiente (A-ACS-012) |
| 7 | `ACS-AISLAMIENTO` | Indicación de tramos aislados | 8 (128,128,128) | CONTINUOUS | 0.13 mm | PROPUESTA; la tabla de pérdidas de p.47 distingue aislado/no aislado; material pendiente |
| 8 | `ACS-PUNTOS-CAD` | Puntos terminales con conteo CAD (lavamanos de habitaciones, A-ACS-003) | 190 (127,0,255) | CONTINUOUS | 0.25 mm | PROPUESTA; violeta como los aparatos de `NIVEL 000/100` |
| 9 | `ACS-DUCHAS-SUPUESTO` | 20 duchas supuestas (A-ACS-002) | 190 (127,0,255) | HIDDEN | 0.25 mm | PROPUESTA; círculo discontinuo + texto `SUPUESTO A-ACS-002` |
| 10 | `ACS-CANDIDATOS` | Fregaderos, lavaderos y lavamanos públicos candidatos | 190 (127,0,255) | CONTINUOUS | 0.25 mm | PROPUESTA; **triángulo** (no círculo) |
| 11 | `ACS-ANOTACIONES` | Textos, flechas de flujo, rótulos de nivel, IDs de nodo/tramo (los del CSV de segmentos), leyenda | 250 (0,0,0) | CONTINUOUS | 0.18 mm | PROPUESTA; negro por legibilidad (F.5) |

Estado inicial: encendidas, descongeladas, desbloqueadas, con plot activo. Grosor 0.35 mm supera al de los muros del proyecto (`WALL 1 100`, 0.30 mm): comprobarlo en la prueba de ploteo y bajar a 0.30 mm si domina la planta.

### I.2 Leyenda ACS propuesta

| Elemento | Representación | Capa | Rótulo | Origen |
|---|---|---|---|---|
| Suministro | Línea continua roja gruesa + flecha de flujo rellena en cada tramo | `ACS-SUMINISTRO` | `S` | PROPUESTA (colores: p.50) |
| Retorno | Línea discontinua roja oscura + flecha **hueca** en sentido opuesto | `ACS-RETORNO` | `R` | PROPUESTA (flechas: p.50) |
| Ramal | Línea continua roja fina, termina en el punto terminal | `ACS-RAMALES` | diámetro `POR CALCULAR` hasta el cálculo | PROPUESTA |
| Montante | Círculo magenta con `M.S.` o `M.R.` arriba y número abajo | `ACS-MONTANTES` | `M.S. n` / `M.R. n` | Círculo con sigla y número: OBSERVADO en bajantes; siglas: PROPUESTA |
| Válvula de balance | Símbolo de corbata con rótulo; «unidad de balance» como cuadrado pequeño en el retorno | `ACS-VALVULAS` | `VB-n` | Símbolos: OBSERVADOS (`ejemplo1`; p.45); rótulo: PROPUESTA |
| Aislamiento | Línea paralela gris fina a cada lado del tramo + nota `AISL.` | `ACS-AISLAMIENTO` | `AISL.` / `SIN AISL.` | PROPUESTA; **datos pendientes** |
| Equipo | Contorno con rótulo (`CALENTADOR`, `BOMBA RECIRC.`, `TANQUE`); **no colocar** hasta confirmar cuarto técnico | `ACS-EQUIPOS` | nombre | PROPUESTA |
| Punto terminal con conteo CAD | Círculo pequeño con punto, línea continua | `ACS-PUNTOS-CAD` | — | PROPUESTA |
| Punto terminal supuesto (ducha) | Círculo **discontinuo** con `S` y la nota `SUPUESTO A-ACS-002` | `ACS-DUCHAS-SUPUESTO` | `SUPUESTO A-ACS-002` | PROPUESTA |
| Candidato a ACS | Triángulo con `?` y `CANDIDATO` | `ACS-CANDIDATOS` | `CANDIDATO` | PROPUESTA |
| Retorno vs agua fría | Rojo oscuro discontinuo (ΔE 127) frente a azul de trazo y punto; rótulo `R` | — | — | Verificado numéricamente en F.4 |

### I.3 Linetypes y escala
Usar `HIDDEN` (definido en el proyecto) para el retorno; `CONTINUOUS` para el resto. No usar `ACAD_ISO12W100` con `LTSCALE` 1 si la unidad es el metro (F.3). `PSLTSCALE` = 1 (ya lo está en el DXF). Probar el aspecto de los discontinuos a 1:50 antes de dibujar. **Conflicto a vigilar:** la arquitectura usa discontinuos para proyecciones (E9).

### I.4 Texto, niveles y presentación
- **Texto:** altura de papel 2.5 mm (0.125 m a 1:50); título 12 mm (0.6 m a 1:50) y nota de escala 5 mm (0.25 m), como en `ARQ-02A`; color negro (F.2, F.5). Usar un estilo del proyecto (`SS Projects_100_notes`, `bahnschrift.ttf`) o crear `ACS-TEXTO` con esa fuente.
- **Niveles:** usar los nombres de las seis plantas REV02 tal como están rotulados (`Basement`, `Ground`, `First`, `Second`, `Third`, `Roof Floor Plan`). **No adoptar la numeración 000/100/200** de 2025 (la orden y `DD-ACS-005` indican que es solo referencia) y **no cerrar el número de niveles** hasta resolver la discrepancia de 6 plantas frente a 7 superficies de losa de la auditoría REV02. Título propuesto: `PLANTA DE ACS — SEGUNDO PISO` + `ESCALA = 1/50` (formato observado en ARQ-02A: `PLANTA DE PLOMERIA DEL NIV. 100.`).
- **Plantas:** arquitectura como XREF overlay o capas bloqueadas; el Segundo y el Tercero por separado (no son idénticos); un layout por nivel a 1:50.
- **Isométrico:** archivo o layout aparte; ejes a 30°; las líneas de suministro y retorno con las mismas capas; montantes con círculo `M.S./M.R.`; título subrayado `ISOMÉTRICO DE ACS` con los niveles incluidos (formato observado: `NIVEL 200 AL 1700`); sin copiar aparatos ni diámetros de los ejemplos.

### I.5 Orden de implementación en AutoCAD (copia de trabajo)
1. Abrir la copia; comando `UNITS` → anotar la unidad y **Cancel**; `DIST` entre dos puntos de dimensión conocida; registrar el resultado.
2. Comando `-LAYER`, `N`, escribir los 11 nombres de I.1 separados por comas, Enter; luego `C`, el número de color y los nombres de las capas de ese color; `LT`, el linetype y las capas; `LW`, el grosor y las capas; Enter. Verificar abriendo `LAYER` (paleta *Layer Properties Manager*): 11 capas nuevas con las propiedades de la tabla. Revertir: `Ctrl+Z`, o cerrar sin guardar.
3. Cargar `HIDDEN` si falta: `-LINETYPE`, `L`, `HIDDEN`, Enter.
4. Crear los bloques de símbolo de I.2 en el layout de leyenda de la copia; nombrarlos `ACS-SIM-…`. No copiar los símbolos de los ejemplos.
5. Antes del primer ploteo ejecutar la lista I.6.

### I.6 Lista QA de ploteo

| # | Comprobación | Criterio |
|---|---|---|
| 1 | Escala del viewport | 1:50 fijo; `ESCALA = 1/50` en el título; no «ajustar a página» (F.6) |
| 2 | Unidad y `LTSCALE` | Medición de I.0 registrada; discontinuos visibles a 1:50 |
| 3 | Grosores | Suministro ≥ ramal ≥ retorno; comparación con muros 0.30 mm; ninguno domina la arquitectura |
| 4 | Legibilidad | Texto negro, altura 2.5 mm de papel; sin amarillo, verde ni cian (CR ≥ 4.5) |
| 5 | Capas | Todas las `ACS-*` visibles; capas de arquitectura bloqueadas; nada congelado que oculte una ACS |
| 6 | Viewports | Capas congeladas por viewport revisadas; sin `VP Freeze` imprevisto |
| 7 | Leyenda | Presente en cada layout; incluye el supuesto A-ACS-002 y los candidatos |
| 8 | Diferenciación | Suministro/retorno por línea y flecha; retorno distinguible de `agua fría` también en blanco y negro (F.4) |
| 9 | Supuestos | Las 20 duchas con nota `SUPUESTO A-ACS-002` en cada planta; no confundir con puntos CAD |
| 10 | Niveles | Un PDF por nivel con el nombre REV02 correcto; Segundo y Tercero por separado |
| 11 | Sellos | Sin texto `PRODUCED BY AN AUTODESK…` (los PDF REV02 no lo tienen; algunos de 2025 sí) |
| 12 | Magnitudes inventadas | Diámetros `POR CALCULAR`; ninguna longitud, caudal o equipo sin dibujo medido |

## J. Datos pendientes

1. **Convención de color/linetype para ACS que espera el profesor** (¿hay leyenda oficial?). Hasta entonces, I.1 es propuesta.
2. **`DSTF Aldo.dwg`:** exportar una copia a DXF (`SAVEAS` → DXF 2018) o listar capas con `-LAYER`, `?`, `*` y pegar el resultado; contiene la «referencia gráfica principal» (`DD-ACS-005`).
3. Resultado de `DIST`/`UNITS` en la copia (unidad real) y decisión sobre `INSUNITS`/`LTSCALE`.
4. Hoja de plotter (CTB/STB) y tamaño de papel de los PDF de entrega.
5. Escala de los layouts de las plantas de ACS (se propone 1:50).
6. Decisión sobre la discrepancia de niveles (6 plantas vs 7 losas) de la auditoría REV02; sin ella no se fija la numeración de niveles.
7. Significado de las siglas `B.E.`, `S.P.`, `JJL` de las referencias, si se quiere adoptarlas.
8. Confirmación del profesor de que el retorno ACS puede ir en rojo oscuro discontinuo.

## K. Próximas tareas

1. Usted revisa y guarda este archivo en `05_AUDITS/CLAUDE/`; se integra en el commit coordinado.
2. Autodesk Assistant aplica I.0–I.6 en la copia de trabajo y declara el origen (OBSERVADO/PROPUESTA) de cada capa.
3. Claude Auxiliar 1 y 2 (inventario y topología) pueden usar las capas `ACS-PUNTOS-CAD`, `ACS-DUCHAS-SUPUESTO` y `ACS-CANDIDATOS` como contenedor de sus resultados.
4. Resolver J.2 para cerrar la comparación con la referencia principal; **otra orden del repositorio** (`ORDEN_CLAUDE_CAD_2025_Y_COORDINACION.md` → `AUDIT_CLAUDE_CAD_SUPPORT_2025.md`) pide el estudio de Aldo, escalas y layouts; **no la ejecuté** en este informe.

**Recomendación final:** adoptar la familia `ACS-*` de I.1 como propuesta de trabajo, con texto negro, 1:50 fijo, retorno rojo oscuro discontinuo con flechas huecas y rótulo `R`, y símbolos de supuesto y candidato que se distingan por forma y capa; no tomar ninguna convención ACS de los ejemplos porque no existe; validar con la prueba de ploteo I.6 y con el profesor (J.1, J.8) antes de dibujar el circuito completo.

## L. Registro de versiones

| Versión | Fecha | Autor | Cambio |
|---|---|---|---|
| 1.0 | 2026-12-05 | Claude Principal | Primera auditoría gráfica CAD/ACS REV01; no escrita en el repositorio (NO PUDE ESCRIBIR EN EL REPOSITORIO). |

**Lista de comprobación del agente.** (a) El archivo existe en mi entorno, **no** en el repositorio. (b) Se puede abrir (Markdown UTF-8). (c) Los datos tienen fuente (archivo, página o capa) o están marcados como PROPUESTA. (d) No contiene diámetros, caudales, longitudes ni ubicación de equipos. (e) Esta lista y la salida del chat informan ruta, tamaño y fecha. No pude mostrar `git status` de su workspace.
