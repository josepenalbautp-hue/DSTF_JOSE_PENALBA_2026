# Informe técnico de extracción: DSTF-03-04, agua potable fría

*Matriz de auditoría para la hoja de cálculo de agua potable fría · Fuente única: DSTF-03-04, «Sistemas Térmicos y Fluídicos» (Marcelo Coronado PhD., Facultad de Ing. Mecánica), 53 págs. · 4 de diciembre de 2026*

## 0. Alcance y convenciones

- **Fuente y páginas.** Todo valor sale del PDF; «p.N» es la página del PDF. Agua potable fría: p.2–31. Agua caliente: p.32–52 (fuera de alcance, salvo p.37 por un conflicto con p.6).
- **Etiquetas.** **\[DIRECTO\]**: dato explícito, sin inconsistencia detectada. **\[CONFIRMAR\]**: dato presente pero ambiguo, inconsistente o incompleto; requiere confirmación académica. **\[NO EN DOC\]**: el PDF no lo contiene y no se inventa. «Derivado» marca un cálculo del revisor (conversión, diferencia, umbral) que no es afirmación del PDF.
- **UA y UD no se mezclan.** El PDF solo usa «unidades artefacto» de abastecimiento (p.6, 8, 9, 37); la sigla «UA» es del encargo y no aparece en el PDF. No contiene unidades de descarga (UD) ni dimensionamiento de desagües; la p.16 es un plano de agua potable y sistema sanitario sin valores UD. En la auditoría debe verificarse que la hoja no sume UD de desagüe con UA de suministro, ni UA de agua caliente (p.37) con las de agua fría (p.6).
- **Siglas ajenas a UA y UD.** VD = volumen almacenado (p.3, 28); TA = tiempo de almacenamiento (p.3); TB = tiempo de llenado (p.28); «S.C.I.» no se define (p.5).
- **Fuera del encargo.** No se modifica el Excel ni se diseña la red. No hay datos de proyecto (presión de acometida, elevaciones, diámetros, longitudes, ocupación) y ninguno se asume.

## 1. Unidades de artefacto de agua fría por tipo y uso (p.6)

| Artefacto | Tipo | Priv. Total | Priv. AF | Priv. AC | Púb. Total | Púb. AF | Púb. AC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Lavamanos | — | 1 | 0.75 | 0.75 | 2 | 1.5 | 1.5 |
| Baño | — | 2 | 1.5 | 1.5 | 4 | 3 | 3 |
| Bidet | — | 1 | 0.75 | 0.75 | n/d | n/d | n/d |
| Inodoro | de tanque | 3 | 3 | — | 5 | 5 | — |
| Inodoro | fluxómetro | 6 | 6 | — | 10 | 10 | — |
| Fregador | — | 2 | 1.5 | 1.5 | 4 | 3 | 3 |
| Urinal | fluxómetro | 5 | 5 | — | 5 | 5 | — |
| Cuarto de aseo | — | 1.5 | 1.5 | — | 1.5 | 1.5 | — |
| Llave roscada | — | 1.5 | 1.5 | — | 1.5 | 1.5 | — |
| Tina de lavar | — | 2 | 1.5 | 1.5 | 4 | 3 | 3 |
| Lavadora 8 lb | — | 2 | 1.5 | 1.5 | 3 | 2.25 | 2.25 |
| Lavadora 16 lb | — | n/d | n/d | n/d | 4 | 3 | 3 |

AF = agua fría; AC = agua caliente; «—» = el PDF muestra «---» (no aplica); n/d = el artefacto no figura en esa clasificación. El PDF no da unidades a las UA.

- **\[DIRECTO\]** Los valores de la tabla, salvo lo señalado a continuación.
- **\[CONFIRMAR\] «Baño».** No se define (¿regadera o bañera?). La p.10 trata «Tina» y «Regadera» por separado y la p.6 trae «Baño» y «Tina de lavar». No se asume equivalencia.
- **\[CONFIRMAR\] Artefactos sin UA en p.6:** regadera (QIM en p.10), ducha sanitaria (p.11, 29), ice maker (p.29) y llave de manguera (p.10, 11, 29; la p.6 trae «llave roscada» y el PDF no declara que sean lo mismo).
- **\[CONFIRMAR\] Total frente a AF.** El PDF no dice cuándo usar cada columna. En los artefactos mixtos, Total ≠ AF + AC; derivado: AF = AC = 0.75 × Total.
- **\[CONFIRMAR\] Conflicto p.37 frente a p.6 (lavadoras de uso público).** p.6: 8 lb → 3 / 2.25 / 2.25 y 16 lb → 4 / 3 / 3. p.37: 8 lb → 3 / 3 / 3 y 16 lb → 4 / 2.25 / 2.25 (valores intercambiados). Las demás filas de p.37 coinciden con p.6. La p.6 es la sección de agua potable, pero la discrepancia debe aclararse.

## 2. Tabla Hunter ajustada (p.8–9)

### 2.1 Estructura y puntos disponibles

- **Título y nota (p.9).** «Gastos probable para la aplicación del Método de Hunter (ajustado)». La nota dice que la tabla es un ajuste de la original; el PDF no incluye la tabla original ni el criterio del ajuste.
- **Unidades.** Gasto probable en L/s (rótulo «lts/seg»); entrada en «N° de unidades» (UA de abastecimiento, p.8).
- **Columnas.** Tanque y Válvula para 3–1000 UA (Válvula desde 5 UA; vacía en 3 y 4 UA). Columna única para 1100–4000 UA, con la nota de que para ese rango es indiferente que los artefactos sean de tanque o de válvula.
- **Puntos disponibles: 108 filas (39 + 39 + 30).** 3–10 de 1 en 1; 12–50 de 2 en 2; 55–100 de 5 en 5; 110–300 de 10 en 10; 320, 340, 380, 390 y 400; 420–500 de 20 en 20; 550–1000 de 50 en 50; 1100–4000 de 100 en 100. No hay valores intermedios y este informe no interpola.

### 2.2 Transcripción literal, sin correcciones (L/s)

| UA | Tanque | Válvula | UA | Tanque | Válvula | UA | Único |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 0.12 | (vacío) | 120 | 1.83 | 2.72 | 1100 | 8.27 |
| 4 | 0.46 | (vacío) | 130 | 1.91 | 2.80 | 1200 | 8.70 |
| 5 | 0.23 | 0.91 | 140 | 1.98 | 2.85 | 1300 | 9.15 |
| 6 | 0.25 | 0.94 | 150 | 2.06 | 2.95 | 1400 | 9.56 |
| 7 | 0.28 | 0.97 | 160 | 2.14 | 3.04 | 1500 | 9.90 |
| 8 | 0.29 | 1.00 | 170 | 2.22 | 3.12 | 1600 | 10.42 |
| 9 | 0.32 | 1.03 | 180 | 2.29 | 3.20 | 1700 | 10.85 |
| 10 | 0.34 | 1.06 | 190 | 2.37 | 3.25 | 1800 | 11.25 |
| 12 | 0.38 | 1.12 | 200 | 2.45 | 3.36 | 1900 | 11.71 |
| 14 | 0.42 | 1.17 | 210 | 2.53 | 3.44 | 2000 | 12.14 |
| 16 | 0.46 | 1.22 | 220 | 2.60 | 3.51 | 2100 | 12.57 |
| 18 | 0.50 | 1.27 | 230 | 2.65 | 3.58 | 2200 | 13.00 |
| 20 | 0.54 | 1.33 | 240 | 2.75 | 3.65 | 2300 | 13.42 |
| 22 | 0.58 | 1.37 | 250 | 2.84 | 3.71 | 2400 | 13.86 |
| 24 | 0.61 | 1.42 | 260 | 2.91 | 3.79 | 2500 | 14.29 |
| 26 | 0.67 | 1.45 | 270 | 2.99 | 3.87 | 2600 | 14.71 |
| 28 | 0.71 | 1.51 | 280 | 3.07 | 3.94 | 2700 | 15.12 |
| 30 | 0.75 | 1.55 | 290 | 3.15 | 4.04 | 2800 | 15.53 |
| 32 | 0.79 | 1.59 | 300 | 3.32 | 4.12 | 2900 | 15.97 |
| 34 | 0.82 | 1.63 | 320 | 3.37 | 4.24 | 3000 | 16.20 |
| 36 | 0.85 | 1.67 | 340 | 3.52 | 4.35 | 3100 | 16.51 |
| 38 | 0.88 | 1.70 | 380 | 3.67 | 4.46 | 3200 | 17.23 |
| 40 | 0.91 | 1.74 | 390 | 3.83 | 4.60 | 3300 | 17.85 |
| 42 | 0.95 | 1.78 | 400 | 3.97 | 4.72 | 3400 | 18.07 |
| 44 | 1.00 | 1.82 | 420 | 4.12 | 4.84 | 3500 | 18.40 |
| 46 | 1.03 | 1.84 | 440 | 4.27 | 4.96 | 3600 | 18.91 |
| 48 | 1.09 | 1.92 | 460 | 4.42 | 5.08 | 3700 | 19.23 |
| 50 | 1.13 | 1.97 | 480 | 4.57 | 5.20 | 3800 | 19.75 |
| 55 | 1.19 | 2.04 | 500 | 4.71 | 5.31 | 3900 | 20.17 |
| 60 | 1.25 | 2.11 | 550 | 5.02 | 5.57 | 4000 | 20.50 |
| 65 | 1.31 | 2.17 | 600 | 5.34 | 5.83 |  |  |
| 70 | 1.36 | 2.23 | 650 | 5.85 | 6.09 |  |  |
| 75 | 1.41 | 2.29 | 700 | 5.95 | 6.35 |  |  |
| 80 | 1.45 | 2.35 | 750 | 6.20 | 6.61 |  |  |
| 85 | 1.50 | 2.40 | 800 | 6.60 | 6.84 |  |  |
| 90 | 1.56 | 2.45 | 850 | 6.91 | 7.11 |  |  |
| 95 | 1.62 | 2.50 | 900 | 7.22 | 7.36 |  |  |
| 100 | 1.67 | 2.55 | 950 | 7.53 | 7.61 |  |  |
| 110 | 1.75 | 2.60 | 1000 | 7.84 | 7.85 |  |  |

### 2.3 Anomalía obligatoria: 3, 4 y 5 UA (columna Tanque)

| UA | Tanque (L/s) | Válvula (L/s) | Tanque en L/min (derivado) | Prueba de monotonía | Estado |
| --- | --- | --- | --- | --- | --- |
| 3 | 0.12 | (vacío) | 7.2 | Primer valor; la serie crece hasta 5 UA | \[CONFIRMAR\] (ver punto 3, último ítem) |
| 4 | 0.46 | (vacío) | 27.6 | Rompe la serie: 0.12 < 0.46 > 0.23 | **Anómalo** \[CONFIRMAR\] |
| 5 | 0.23 | 0.91 | 13.8 | Coherente con 0.25 (6 UA) | \[DIRECTO\] |

1. **Transcripción.** La capa de texto del PDF y la imagen de la p.9 muestran los mismos tres valores (0.12; 0.46; 0.23), con la celda Válvula vacía en 3 y 4 UA. No es un artefacto de extracción: el valor está impreso así en la diapositiva.
2. **Contexto.** La p.8 describe el método como uso intermitente de artefactos expresado en unidades artefacto. La p.9 advierte que la tabla es un ajuste de la original, sin mostrar esa tabla ni el criterio del ajuste. El PDF no ofrece ningún dato para contrastar el tramo 3–5 UA.
3. **Pruebas de consistencia (derivadas).**
   - Monotonía: 0.46 es el único valor de toda la columna Tanque (3–1000 UA) que rompe la secuencia creciente; supera a los valores de 5 a 14 UA y coincide exactamente con el de 16 UA (0.46, misma página).
   - Razón 0.46 / 0.23 = 2.00: 4 UA demandarían exactamente el doble que 5 UA.
   - Incrementos entre 5 y 10 UA: +0.02, +0.03, +0.01, +0.03 y +0.02 L/s; los saltos 3→4 (+0.34) y 4→5 (−0.23) son incompatibles con ese patrón.
   - 3 y 5 UA no violan la monotonía. El paso 3→5 (+0.11 L/s en 2 UA) es más pronunciado que los siguientes, lo cual no prueba error.
   - Contexto QIM (p.10): 3 UA equivalen a un inodoro de tanque privado (p.6), cuyo QIM es 11.3 L/min (= 0.188 L/s, derivado), mayor que 0.12 L/s. El PDF no dice si se toma el mayor entre QIM y Hunter ni cómo se usa QIM al dimensionar.
4. **Explicaciones posibles** (de mayor a menor respaldo interno; ninguna es verificable con el PDF):
   - A. Error tipográfico en la celda de 4 UA (respaldo: monotonía, razón 2.00 y repetición de 0.46).
   - B. Efecto del «ajuste» no documentado de la tabla en el tramo inicial.
   - C. Error de extracción del PDF: descartada, porque texto e imagen coinciden.
5. **Tratamiento.** No se corrige ni se interpola. Solo como prueba de coherencia: un valor creciente en 4 UA quedaría entre 0.12 y 0.23 L/s; esto no es un valor propuesto. Para la auditoría: registrar qué valor usa la hoja en 3, 4 y 5 UA; si es 0.46, reportar «coincide con la fuente pero es incoherente»; si es otro, exigir su fuente; pedir al docente la tabla original. Clasificación: 4 UA \[CONFIRMAR\], no usar directamente; 3 UA \[CONFIRMAR\]; 5 UA \[DIRECTO\] con la salvedad general de la tabla ajustada.

### 2.4 Otras irregularidades locales (no se corrigen)

- **Rótulos de UA.** 340 → 380 → 390 → 400 rompe el paso de 20 UA del resto del tramo 300–500; no aparece 360.
- **Incrementos de la columna Tanque (derivados).** 280→290→300→320→340: +0.08, +0.17, +0.05 (en 20 UA) y +0.15 (en 20 UA). 550→600→650→700→750: +0.32, +0.51, +0.10 y +0.25 por 50 UA (+0.31 entre 800 y 1000). 2900→3500 por 100 UA: +0.23, +0.31, +0.72, +0.62, +0.22 y +0.33, frente a +0.41…+0.44 entre 2400 y 2900.
- Los valores de Válvula crecen sin saltos en esos tramos.
- Estas irregularidades no alteran la conclusión del §2.3, pero indican que la tabla ajustada no es uniforme. Los puntos afectados deben cotejarse con la tabla original antes de usarse.

## 3. Procedimiento para obtener el caudal probable (p.6, 8, 9, 10)

El PDF no presenta un procedimiento paso a paso ni un ejemplo resuelto; lo siguiente se reconstruye de sus páginas y cada paso cita su origen.

1. Clasificar cada artefacto por tipo y por uso privado o público (p.6).
2. Asignar a cada artefacto sus UA de la columna «Agua fría» (p.6). \[CONFIRMAR\] si en algún tramo corresponde «Total» (ver §1).
3. Sumar ΣUA del tramo o del edificio. \[NO EN DOC\] la regla para agrupar tramos.
4. Elegir la columna: Tanque o Válvula según el tipo de artefactos para ΣUA ≤ 1000; columna única para ΣUA ≥ 1100 (p.9).
5. Leer el gasto probable en L/s en la fila de ΣUA (p.9). Expresión: Q\_probable = Hunter(ΣUA\_AF; tipo de artefacto), por lectura de tabla; el PDF no da ecuación.

**Caudal instantáneo mínimo, QIM (p.10).** El PDF lo define como el agua que recibe un artefacto con independencia del funcionamiento de los demás.

| Artefacto | QIM privado (L/min) | QIM público (L/min) |
| --- | --- | --- |
| Lavamanos | 11.3 | 22.7 |
| Tina | 18.9 | 37.8 |
| Regadera | 18.9 | 37.8 |
| Inodoro de tanque | 11.3 | 18.9 |
| Inodoro de fluxómetro | 37.8 | 60.6 |
| Urinal | \*\*\* | 18.9 |
| Fregador | 15.1 | 30.3 |
| Llave de manguera | 18.9 | \*\*\* |

El PDF muestra «\*\*\*» sin explicarlo; se lee como «no aplica» \[CONFIRMAR\].

**Huecos \[CONFIRMAR\] / \[NO EN DOC\]:**

- ΣUA no tabuladas: faltan, por ejemplo, 11, 13, 15, 17, 19, 21 y los intermedios de 111–119 o 121–129. Las UA de p.6 incluyen 0.75, 1.5 y 2.25, de modo que ΣUA puede ser no entera o menor que 3. El PDF no indica redondeo, interpolación ni tratamiento del caso.
- Instalaciones mixtas (tanque y válvula): sin regla.
- El PDF no vincula QIM con Hunter.
- «Caudal de cálculo» (p.10) muestra Qc = V/t y Qc = v·A, que son definiciones. No iguala Qc al gasto Hunter ni a un gasto Hunter multiplicado por un factor de simultaneidad.
- Unidades distintas: Hunter en L/s (p.9); QIM en L/min (p.10); Hazen–Williams en m³/s (p.24); llenado de tanques en gal/min (p.28). Conversiones estándar, no del PDF: 1 L/s = 60 L/min = 0.001 m³/s ≈ 15.85 gal/min.

## 4. Factor de simultaneidad y condiciones de uso (p.7)

| Ecuación (p.7) | Variables | Título en el PDF |
| --- | --- | --- |
| f\_V = 1 / √(n − 1) | f\_V = coeficiente de simultaneidad por artefactos sanitarios; n = número de artefactos sanitarios | «En función del número de aparatos» |
| f = (19 + N) / (10 (N + 1)) | f = coeficiente de simultaneidad para edificios o urbanizaciones; N = número de apartamentos o casas | «Según el número de apartamentos» |

Ambos coeficientes son adimensionales. Límite inferior (texto rojo al pie de la p.7): el coeficiente de simultaneidad por condiciones de diseño no puede ser inferior a 0.20.

- **\[DIRECTO\]** Las dos ecuaciones, sus variables y el límite 0.20.
- **Derivado.** f\_V: n = 1 → división por cero (1/√0); n = 2 → 1.00; n = 26 → 0.20, de modo que el piso rige desde n = 26. f: N = 1 → 1.00; N = 17 → 0.20 exacto; N ≥ 18 → menor que 0.20, de modo que el piso rige desde N = 17.

**Condiciones de uso \[CONFIRMAR\]:**

- El PDF no dice sobre qué magnitud actúa el factor (gasto Hunter, suma de QIM o UA). No se asume multiplicación automática por el caudal Hunter.
- La p.8 señala que Hunter ya contempla el uso intermitente; el PDF no aclara si el factor se aplica además de Hunter, en lugar de él o solo con otra metodología.
- No indica si f\_V y f son alternativos o acumulables.
- El 0.20 aparece una sola vez, debajo de ambas ecuaciones; no precisa si rige para las dos.
- No declara el dominio de n y N (n = 1 no está definido) ni da ejemplo numérico.

## 5. Almacenamiento y consumo (p.3–5)

### 5.1 Ecuación (p.3)

**VD = G × TA.** VD = volumen de agua almacenada; G = grado de consumo (gal/día, tablas de p.4); TA = tiempo de almacenamiento, aproximadamente un día. Finalidad: abastecer el edificio si falla la red pública. **\[DIRECTO\]** La ecuación y las variables. **\[CONFIRMAR\]** VD no tiene unidad escrita; derivado: gal/día × día = gal, y el tipo de galón no se especifica.

### 5.2 Grado de consumo G (p.4, gal/día)

**Residencias por área construida (m²):**

| Área (m²) | G | Área (m²) | G |
| --- | --- | --- | --- |
| ≤ 200 | 390 | 1001–1200 | 740 |
| 201–300 | 450 | 1201–1400 | 790 |
| 301–400 | 500 | 1401–1700 | 890 |
| 401–500 | 550 | 1701–2000 | 1005 |
| 501–600 | 580 | 2001–2500 | 1190 |
| 601–700 | 600 | 2501–3000 | 1320 |
| 701–800 | 630 | ≥ 3000 | 1320 más 25 por cada 100 m² |
| 801–900 | 660 |  |  |
| 901–1000 | 690 |  |  |

**Otros casos:**

| Caso | G (gal/día) |
| --- | --- |
| Apartamento de 1 / 2 / 3 / 4 / 5 dormitorios | 130 / 225 / 315 / 360 / 400 (por apartamento) |
| Hotel y motel | 130 por dormitorio |
| Pensiones | 90 por dormitorio |
| Tabla por área sin título de uso: ≤ 40 m² | 530 |
| Misma tabla: 41–100 m² | 15 por m² |
| Misma tabla: ≥ 100 m² | 10 por m² |

- **\[CONFIRMAR\] Límite de 3000 m².** Aparece en dos filas (2501–3000 y ≥ 3000). Además, «por cada 100 m²» no aclara si se mide sobre el área total o sobre el excedente de 3000 m².
- **\[CONFIRMAR\] Tabla por área sin título de uso.** El PDF no identifica el tipo de local. El límite de 100 m² está en dos filas; derivado: a 100 m², 15 × 100 = 1500 gal/día frente a 10 × 100 = 1000 gal/día. No aclara si cada tarifa cubre toda el área o solo el tramo.
- **\[CONFIRMAR\] Apartamentos.** G figura «por departamento»; el PDF no escribe la multiplicación por el número de apartamentos.
- **Cobertura \[NO EN DOC\].** La p.3 menciona consumo «por persona», «por área», «por departamento», «por dormitorio» y «por asiento». No hay tablas por persona ni por asiento, ni G para oficinas, comercios o escuelas. La dotación de p.34 es de agua caliente y no aplica al volumen de agua fría.

### 5.3 Reparto en tanques (p.5)

- **\[DIRECTO\]** La capacidad se basa en G y TA. Tanque elevado = 40 % de VD; tanque bajo = 60 % de VD.
- **\[CONFIRMAR\]** «Se suele incluir el S.C.I en la reserva superior»: el PDF no define S.C.I., no da su volumen y no dice si se suma a VD.
- Los ejemplos de p.17–18 (cisterna de 8,000 gal; tanque elevado «8,000» sin unidad) no reflejan el reparto 40/60 y son ilustrativos: no usar como criterio.

## 6. Criterios para el dimensionamiento de tuberías (p.12–13, 15, 20–22, 24, 28–29)

### 6.1 Diámetros de suministro a los artefactos (p.29)

| Diámetro (pulg.) | Artefactos |
| --- | --- |
| ½ | Tina, lavadora, fregador, lavamanos, baño, inodoro (tanque), bidet, ducha sanitaria, cuarto de aseo, llave de manguera, «Ice Make» (sic) |
| 1 | Urinal (fluxómetro) |
| 1½ | Inodoro (fluxómetro) |

**\[CONFIRMAR\]** El PDF no dice si son diámetros mínimos o fijos ni si son nominales. Son diámetros de conexión a artefactos, no de troncales. La p.15 (ilustrativa, sin cálculo) rotula ½ y ¾ en el esquema de alimentación directa.

### 6.2 Dimensionamiento de líneas

- **Cadena reconstruida del PDF:** caudal (Hunter, §3) → diámetro D por Hazen–Williams (§9, p.24) → verificación de velocidad (§7, p.12–13) y de pérdidas (§10, p.26–27).
- **\[NO EN DOC\]** La pérdida unitaria S admisible o de diseño, el orden de iteración y el criterio para elegir el diámetro comercial.

### 6.3 Línea de llenado de tanques (p.28)

- Caudal de llenado: Q = VD / TB, con TB entre 1 h y 4 h.
- Continuidad: **Q = 2.448 · D² · V**, con Q en gal/min, D en pulg. y V en ft/s (la diapositiva dice «pies/seg»); V no debe exceder 8 pies/s.
- Despeje: D = √(Q / (2.448 · V)).
- **Derivado.** La constante 2.448 es dimensionalmente consistente con esas unidades; 8 ft/s = 2.44 m/s. TB se da en horas y Q en gal/min: con VD en gal hay que pasar TB a minutos (× 60).
- **\[CONFIRMAR\]** Qué límite de velocidad rige en esta línea: 2.44 m/s es más estricto que la p.13 para 1¼ pulg. o más (2.85 y 3.00 m/s) y menos estricto para ½ y ¾ pulg. (1.90 y 2.20 m/s).

### 6.4 Materiales y dimensiones (p.20–22)

- **Criterio de uso (p.20).** CPVC en edificaciones pequeñas y económicas, de consumo y presiones mínimos; cobre en edificaciones de gran consumo y presiones elevadas.
- **Cobre (p.20).** Tipo M rígido, tramos de 6.10 m, de 3/8 a 4 pulg. Tipo L rígido, 6.10 m, de 3/8 a 4 pulg., letras azules. Tipo K rígido, 6.10 m, de 3/8 a 4 pulg., letras verdes. Tipo K flexible, rollos de 18.30 m, de ¼ a 2 pulg.
- **Válvulas (p.23).** Compuerta: abre o cierra, no regula. Globo: regula con un disco sobre un asiento. Retención: flujo en un solo sentido.

**Tubo de cobre, ASTM B 88 (p.21; dimensiones en pulgadas):**

| Nominal (pulg.) | Diámetro exterior | Pared K | Pared L | Pared M |
| --- | --- | --- | --- | --- |
| ¼ | 0.375 | 0.035 | 0.030 | 0.025 |
| ⅜ | 0.500 | 0.049 | 0.035 | 0.025 |
| ½ | 0.625 | 0.049 | 0.040 | 0.028 |
| ⅝ | 0.750 | 0.049 | 0.042 | 0.030 |
| ¾ | 0.875 | 0.065 | 0.045 | 0.032 |
| 1 | 1.125 | 0.065 | 0.050 | 0.035 |
| 1¼ | 1.375 | 0.065 | 0.055 | 0.042 |
| 1½ | 1.625 | 0.072 | 0.060 | 0.049 |
| 2 | 2.125 | 0.083 | 0.070 | 0.058 |
| 2½ | 2.625 | 0.095 | 0.080 | 0.065 |
| 3 | 3.125 | 0.109 | 0.090 | 0.072 |
| 3½ | 3.625 | 0.120 | 0.100 | — |
| 4 | 4.125 | 0.134 | — | — |
| 5 | 5.125 | — | 0.125 | — |

**CPVC, ASTM F441 (p.22; pulgadas y psi; solo ½–4 pulg., el PDF también trae ¼, ⅜ y 6–24 pulg.):**

| Nominal (pulg.) | Diámetro exterior | Sch 40: D. int. / pared mín. / P. máx. | Sch 80: D. int. / pared mín. / P. máx. |
| --- | --- | --- | --- |
| ½ | 0.840 | 0.602 / 0.109 / 600 | 0.526 / 0.147 / 850 |
| ¾ | 1.050 | 0.804 / 0.113 / 480 | 0.722 / 0.154 / 690 |
| 1 | 1.315 | 1.029 / 0.133 / 450 | 0.936 / 0.179 / 630 |
| 1¼ | 1.660 | 1.360 / 0.140 / 370 | 1.255 / 0.191 / 520 |
| 1½ | 1.900 | 1.590 / 0.145 / 330 | 1.476 / 0.200 / 470 |
| 2 | 2.375 | 2.047 / 0.154 / 280 | 1.913 / 0.218 / 400 |
| 2½ | 2.875 | 2.445 / 0.203 / 300 | 2.290 / 0.276 / 420 |
| 3 | 3.500 | 3.042 / 0.216 / 260 | 2.864 / 0.300 / 370 |
| 4 | 4.500 | 3.998 / 0.237 / 220 | 3.786 / 0.337 / 320 |

- **Derivado.** Diámetro interior del cobre = diámetro exterior − 2 × pared. Hazen–Williams pide diámetro interior (p.24); el PDF da el diámetro interior promedio solo para CPVC.
- **\[CONFIRMAR\] Cobre, p.20 frente a p.21.** La p.20 da los tipos M y L de 3/8 a 4 pulg.; la p.21 muestra M hasta 3 pulg. y L sin fila de 4 pulg. (L llega a 5 pulg.). La p.20 da K flexible hasta 2 pulg.; la p.21 solo trae número de rollo hasta 1½ pulg.
- **\[CONFIRMAR\] CPVC.** Los rótulos «Schedule 40» y «Schedule 80» están bajo cada tabla; la asociación (primera tabla = Sch 40, segunda = Sch 80) se infiere del espesor de pared y de la presión máxima (derivado). La columna «Max. W.P. PSI\*\*» lleva un asterisco cuya nota no aparece en la diapositiva.

## 7. Velocidades recomendadas (p.12–13)

- **Rango recomendado (p.12):** mínimo 0.6 m/s, máximo 3 m/s.
- **Velocidades altas:** golpe de ariete, ruido por vibraciones, erosión interna. **Velocidades bajas:** sedimentación de materias disueltas, depósitos calcáreos, obstrucción por poco arrastre de partículas.

| Diámetro (pulg.) | Límite de velocidad (m/s) |
| --- | --- |
| ½ | 1.90 |
| ¾ | 2.20 |
| 1 | 2.48 |
| 1¼ | 2.85 |
| 1½ y mayores | 3.00 |

- **Ecuación de apoyo (p.10):** Qc = v · A (v = velocidad del fluido; A = área transversal). La velocidad real exige el diámetro interior (§6.4).
- **\[DIRECTO\]** Rango de p.12 y límites de p.13.
- **\[CONFIRMAR\]** La p.13 da solo máximos por diámetro; el mínimo de 0.6 m/s es general. El PDF no dice si el diámetro es nominal o interior ni si la tabla sustituye al máximo de 3 m/s de la p.12 (es más estricta hasta 1¼ pulg.).

## 8. Presiones mínimas y presión residual (p.11, 27)

- **Red pública (p.11).** La presión de la red de la ciudad de Panamá fluctúa de 30 a 50 psi. El diseño se hace con la presión mínima disponible en la red y la presión mínima de operación de los artefactos.

| Artefacto | Presión mínima de trabajo (psi) |
| --- | --- |
| Lavamanos | 8 |
| Inodoro de tanque | 8 |
| Inodoro de válvula | 15 @ 20 |
| Baño | 12 |
| Fregador | 5 |
| Tina | 6 |
| Lavadora | 12 |
| Urinal | 15 |
| Ducha sanitaria | 5 |
| Llave de manguera | 10 |

- **\[DIRECTO\]** Los valores de la tabla, salvo «15 @ 20».
- **\[CONFIRMAR\]** «15 @ 20» (inodoro de válvula): el símbolo «@» no está definido; se lee como rango de 15 a 20 psi, sin confirmar. «Baño» no está definido (§1).
- **\[CONFIRMAR\]** El rango 30–50 psi es de la ciudad de Panamá, no del sitio del proyecto. El PDF no fija una presión de diseño: «mínima disponible» no se traduce en un número (derivado: el mínimo del rango es 30 psi). Las p.17–18 repiten 30–50 psi solo como calibración de un ejemplo hidroneumático.
- **Presión residual \[NO EN DOC\].** El PDF no usa el término ni da fórmula. Lectura derivada: P\_F de la ecuación de energía (p.27, §10) es la presión en el punto final y debe compararse con la mínima de operación del artefacto; requiere confirmación del docente.
- **Unidades.** La p.11 usa psi; la ecuación de p.27 trabaja con carga. Conversión estándar, no del PDF: 1 psi ≈ 0.703 m c.a.

## 9. Ecuación de Hazen–Williams (p.24–25)

**Q = 0.28 · C · D^2.63 · S^0.54**

| Símbolo | Significado según el PDF | Unidad |
| --- | --- | --- |
| Q | Caudal | m³/s |
| C | Coeficiente de rugosidad de Hazen–Williams | no indicada (adimensional) |
| D | Diámetro interior de la tubería | m |
| S | Pérdidas de carga | m/m |

- **Despeje (p.24):** D = (Q / (0.28 · C · S^0.54))^(1/2.63).
- **C aplicables (p.25):** cobre y latón 130; plástico PVC y CPVC 150. La p.25 trae 12 materiales más (acero, hierro fundido, asbesto cementado, concreto, barro vitrificado) que no se copian aquí.
- **\[DIRECTO\]** Ecuación, variables, unidades de Q, D y S, y los C del cobre y del CPVC.
- **Derivado.** S = hf / L\_total, con L\_total = longitud real + longitud equivalente (p.26–27). El PDF define S solo como «pérdidas de carga; m/m».
- **Conversión.** Q va en m³/s y el gasto Hunter en L/s: dividir entre 1000.
- **Observación del revisor (fuera del PDF).** 0.28 es un redondeo del coeficiente SI habitual (0.2785); si la hoja usa 0.2785 la diferencia es de unos 0.5 %.

## 10. Pérdidas de presión y longitud equivalente (p.26–27)

- **Ecuación de energía (p.27):** V\_I²/(2g) + P\_I/γ + Z\_I = V\_F²/(2g) + P\_F/γ + Z\_F + hf.
- **Variables según el PDF:** V\_I = velocidad inicial; «V2» = velocidad final (la ecuación rotula V\_F); g = gravedad; γ = «densidad del agua»; Z\_I y Z\_F = alturas inicial y final; P\_I y P\_F = presiones inicial y final; hf = pérdidas por fricción total. El PDF no da unidades.
- **\[CONFIRMAR\]** γ se rotula como densidad del agua, pero en el término P/γ expresado en altura corresponde al peso específico. El PDF no da valor ni unidades de γ ni de g.

**Longitud equivalente de accesorios de cobre (p.26, metros):**

| Accesorio | ½ | ¾ | 1 | 1¼ | 1½ | 2 | 2½ | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Unión | 0.00 | 0.02 | 0.03 | 0.04 | 0.05 | 0.06 | 0.09 | 0.12 | 0.15 |
| Reducción | 0.30 | 0.50 | 0.65 | 0.85 | 1.00 | 1.30 | 2.00 | 2.30 | 3.00 |
| Codo de 90° | 0.50 | 0.63 | 0.76 | 1.01 | 1.32 | 1.71 | 1.94 | 2.01 | 2.21 |
| Codo de 45° | 0.34 | 0.43 | 0.47 | 0.56 | 0.70 | 0.83 | 1.00 | 1.18 | 1.25 |
| Te paso recto | 0.15 | 0.20 | 0.30 | 0.40 | 0.50 | 0.60 | 0.70 | 0.80 | 0.90 |
| Te paso a 90° | 2.50 | 3.00 | 3.60 | 4.10 | 4.60 | 5.00 | 5.50 | 6.20 | 6.90 |
| Válvula de retención | 0.30 | 0.55 | 0.75 | 1.15 | 1.50 | 1.90 | 2.65 | 3.40 | 4.85 |
| Válvula de compuerta | 0.18 | 0.21 | 0.26 | 0.36 | 0.44 | 0.55 | 0.69 | 0.81 | 1.09 |
| Válvula de globo | 4.95 | 6.25 | 8.25 | 10.8 | 13.0 | 17.0 | 21.0 | 25 | 33.0 |

Encabezado de columnas: diámetro de la tubería en pulgadas.

- **Derivado.** Longitud total del tramo = Σ longitud real + Σ longitud equivalente; hf = S × L\_total. El PDF no escribe esta suma.
- **\[DIRECTO\]** Los valores de la tabla para accesorios de cobre de ½ a 4 pulg.
- **\[NO EN DOC\]** Longitudes equivalentes para CPVC; entrada o salida de tanque; medidor; fluxómetro; pérdida propia del artefacto; accesorios menores de ½ pulg. o mayores de 4 pulg.
- **\[CONFIRMAR\]** «Reducción» no indica a qué diámetro (mayor, menor o relación) corresponde el valor.

## 11. Criterios de bombeo y selección de equipos (p.14, 17–19, 28, 30–31, 52)

- **Sistemas de suministro (p.14).** Alimentación directa: red continua con presión mínima adecuada. Gravedad: tanques en la azotea. Combinada: tanque bajo o cisterna, tanque elevado, bombas principales hacia el elevado y equipo de bombeo en la azotea para los tres últimos pisos. Hidroneumático: zonas donde la red no garantiza una presión mínima constante.
- **Selección (p.30).** La diapositiva solo lista tres pasos: determinar caudales, pérdidas de carga y catálogos.
- **Datos de apoyo.** Caudal (§3), pérdida de carga y energía (§9–10, p.27), caudal de llenado Q = VD / TB (p.28).
- **Ejemplos ilustrativos (p.17–19).** Dos bombas centrífugas de 10 HP con control automático y cisterna de 8,000 gal; tanque elevado de «8,000»; equipo en azotea con tanque hidroneumático de membrana de 50 gal y bombas de 2 HP calibradas a 30–50 psi; esquema hidroneumático con bypass para aprovechar la presión de la red y bombas con switch alternador. Son ilustraciones, no criterios de selección.
- **\[NO EN DOC\]** Ecuación de altura dinámica total de bombeo, potencia, rendimiento, NPSH, número de bombas, dimensionamiento del tanque hidroneumático (volumen, presiones de arranque y paro) y criterios de reserva.
- **Normativa (p.31, 52).** Decreto 323 del 4 de mayo de 1971 (Ministerio de Salud). La p.31 cita el artículo 51 (diámetro de tuberías) y el 52 (válvula de control) sin transcribir su contenido: \[NO EN DOC\].

## 12. Información necesaria para determinar la capacidad de almacenamiento

| Dato requerido | Regla en el PDF | Pág. | Estado |
| --- | --- | --- | --- |
| Tipo de edificación | Define la tabla de G | 3–4 | \[DIRECTO\]; tipos cubiertos limitados (§5.2) |
| Base de G: área de la residencia, dormitorios por apartamento, dormitorios de hotel, motel o pensión, o área del local | Tablas de G | 4 | \[DIRECTO\]; \[CONFIRMAR\] la tabla por área sin título |
| Número de unidades (apartamentos, dormitorios) | La multiplicación no está escrita | 4 | \[CONFIRMAR\] |
| G (gal/día) | Tablas | 4 | \[DIRECTO\] |
| TA | Aproximadamente un día | 3 | \[DIRECTO\] |
| VD | VD = G × TA | 3 | \[DIRECTO\] |
| Reparto elevado y bajo | 40 % y 60 % | 5 | \[DIRECTO\] |
| Reserva S.C.I. | «Se suele incluir» en la superior | 5 | \[CONFIRMAR\] |
| TB de la línea de llenado | 1 h a 4 h | 28 | \[DIRECTO\] |

Datos que debe aportar la memoria y que el PDF no suple (no se asumen): tipo de edificación, área, número de dormitorios o apartamentos, ocupación, volumen de S.C.I., TA y TB adoptados.

## 13. Resumen: uso directo frente a confirmación académica

| Elemento | Estado | Motivo |
| --- | --- | --- |
| UA de agua fría de p.6 (filas no listadas abajo) | \[DIRECTO\] | Valores explícitos |
| UA de «Baño»; regadera, ducha sanitaria, llave de manguera e ice maker; lavadoras públicas; uso de Total frente a AF | \[CONFIRMAR\] | Términos no definidos o conflicto con p.37 |
| Hunter ajustado p.9, filas distintas de 3 y 4 UA | \[DIRECTO\] con salvedad | Tabla «ajustada» sin original; irregularidades de §2.4 por cotejar |
| Hunter 3 UA | \[CONFIRMAR\] | Sin evidencia interna de error, pero frente a QIM (§2.3) |
| Hunter 4 UA (0.46 L/s) | \[CONFIRMAR\]: anómalo | Rompe la monotonía; no se corrige ni se interpola |
| Procedimiento: lectura de tabla por ΣUA | \[DIRECTO\] como lectura | El PDF no da pasos |
| ΣUA no tabuladas, fraccionarias o menores de 3; instalaciones mixtas | \[NO EN DOC\] | Sin regla de redondeo ni interpolación |
| Ecuaciones de simultaneidad y límite 0.20 | \[DIRECTO\] | Explícitas en p.7 |
| Aplicación del factor al caudal | \[CONFIRMAR\] | No se indica magnitud ni relación con Hunter |
| VD = G × TA, TA ≈ 1 día, reparto 40/60 | \[DIRECTO\] | Explícitos en p.3 y p.5 |
| Tablas de G | \[DIRECTO\] salvo límites de 3000 m² y tabla sin título \[CONFIRMAR\] | Solapes y tipo de local sin identificar |
| S.C.I. | \[CONFIRMAR\] | Sin definición ni volumen |
| Diámetros a artefactos (p.29) | \[CONFIRMAR\] | ¿Mínimos o fijos? |
| Velocidades (p.12–13) | \[DIRECTO\]; cuál rige \[CONFIRMAR\] | p.13 más estricta que p.12; p.28 usa 8 ft/s |
| Presiones mínimas (p.11) | \[DIRECTO\] salvo «15 @ 20» \[CONFIRMAR\] | Símbolo «@» sin definir |
| Presión de alimentación del proyecto | \[NO EN DOC\] | El rango 30–50 psi es de la ciudad |
| Hazen–Williams y C | \[DIRECTO\] | Explícitos en p.24–25 |
| Longitud equivalente | \[DIRECTO\] para cobre; CPVC \[NO EN DOC\] | Solo accesorios de cobre |
| Ecuación de energía y presión residual | \[DIRECTO\] como forma; γ y residual \[CONFIRMAR\] | Rótulo de γ; término no definido |
| Materiales y dimensiones (p.20–22) | \[DIRECTO\] los datos de tabla; discrepancias \[CONFIRMAR\] | p.20 frente a p.21; asterisco de P. máx. |
| Bombeo y selección | \[NO EN DOC\] salvo criterios cualitativos | Los ejemplos de p.17–19 no son criterio |

**Preguntas para el docente (en orden de impacto):**

1. ¿Cuál es el valor correcto de 4 UA en la tabla ajustada, se confirma el de 3 UA y existe la tabla original?
2. ¿Cómo se tratan las ΣUA no tabuladas o fraccionarias y las instalaciones con artefactos de tanque y de válvula?
3. ¿A qué magnitud se aplica el factor de simultaneidad y es compatible con Hunter?
4. ¿Qué columna de UA (Total o agua fría) corresponde a cada tramo y qué significa «Baño»?
5. ¿Cómo se incluye el S.C.I. en el volumen y qué G aplica a tipos de edificio no cubiertos?
6. ¿Qué límite de velocidad rige (p.12, p.13 o p.28) y qué presión de diseño se adopta en el sitio?
