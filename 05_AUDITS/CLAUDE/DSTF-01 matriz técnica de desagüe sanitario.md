# Matriz técnica de extracción DSTF-01: diseño del sistema de desagüe sanitario

Auditoría técnica independiente · Fuente única: DSTF-01.pdf (25 láminas; M. Coronado, UTP CR Azuero) · 4 de diciembre de 2026

## 1. Alcance y método

- Se usó exclusivamente DSTF-01. No se aplicaron normas externas, no se completaron valores ausentes y no se modificó ningún archivo.
- «p.» indica el número de lámina del PDF. Las tablas de las p. 13, 19 y 20 se rasterizaron y se leyeron visualmente, porque la capa de texto pierde la alineación de columnas.
- **El Excel no fue adjuntado a esta conversación.** Se evaluó la fórmula tal como fue transcrita: D = 1.548 × (n·Q/√S)^(3/8), con Q convertido de L/s a m³/s y la columna de resultado rotulada en metros. No se pueden auditar celdas, referencias ni formatos del libro.
- Los casos numéricos marcados como **sintéticos** son pruebas de la ecuación con datos arbitrarios; no representan cantidades del edificio.
- Los valores marcados como **derivados** se calcularon con las ecuaciones del documento; no están impresos en él.
- El documento llama «unidades artefacto» (UA) a lo que aquí se abrevia UD.

## 2. Hallazgos principales

1. **Manning (criterio 6).** La constante 1.548 es coherente con la ecuación de las p. 15 y 17: derivada de forma independiente da 1.5483 (diferencia de −0.020 %). El diámetro resultante está en **metros** si Q está en m³/s y S en m/m, por lo que la conversión L/s → m³/s y el rótulo en metros son correctos. La constante solo vale con esas unidades (§8).
2. **Pendiente (D-1).** La p. 9 fija 2 % como mínima para la colectora; la p. 17 recomienda 0.005 m/m (0.5 %) para tuberías de hasta 12 pulg. DSTF-01 no reconcilia ambos valores y aquí no se resolvió (§7).
3. **Llenado parcial (D-2).** La p. 14 pide diseñar con tuberías parcialmente llenas (½, ¾), pero las ecuaciones de Manning del documento son de sección llena (R = D/4, A = πD²/4) y no traen factor de corrección. El diámetro de Manning es un diámetro teórico a sección llena.
4. **Unidades del caudal (D-3, D-4).** La tabla Hunter (p. 13) tiene una columna de demanda sin rótulo que, por consistencia numérica, corresponde a L/s. El documento no da un factor UA → L/s explícito.
5. **Valores por confirmar con el autor (D-5 a D-8).** Una celda de la p. 13 y varias de las p. 19 y 20 presentan inconsistencias de transcripción. No se corrigieron.
6. **Ausencias.** DSTF-01 no contiene pendientes máximas, tabla de diámetro frente a UD para ramales o bajantes, ni umbral para decidir cuándo «predominan» artefactos de tanque o de fluxómetro.

## 3. Matriz de criterios (resumen)

| # | Criterio | Fórmula o valor | Variables y unidades | Pág. | Limitaciones y pendientes |
| --- | --- | --- | --- | --- | --- |
| 1 | UD por artefacto | Tabla por artefacto, tipo y uso (§4) | UD adimensional; uso privado o público | 11, 12 | «Baño» sin definir; sin UD para «Ducha»; Bidet solo en privado; Lavadora 16 lb solo en público (D-9) |
| 2 | Tabla Hunter sanitaria | Demanda en función de ΣUD; 18 puntos (tanque) y 14 (fluxómetro) (§5) | UD; gpm; segunda columna sin rótulo, inferida L/s | 13 | Solo 1–35 UD; sin regla de interpolación; «no corregido» (D-3, D-4, D-5, D-10) |
| 3 | Ramales (derivaciones) | ΣUD → caudal → Manning; sifón por artefacto (§6) | Q m³/s; D m | 9, 14, 15, 22, 23 | El término «ramal» no aparece; no hay tabla de diámetro frente a UD (D-2) |
| 4 | Colectoras horizontales | ΣUD → L/s → Manning, tubería parcialmente llena | Q m³/s; D m; S m/m | 9, 14, 15, 17 | D-1, D-2 |
| 5 | Pendientes | Mínima 2 % (p. 9); 0.005, 0.0025, 0.0013 y 0.0010 m/m según Ø (p. 17); máxima: no indicada | S en % (p. 9) o m/m (p. 17) | 9, 17 | D-1 |
| 6 | Manning | Q = (1/N)·(D/4)^(2/3)·S^(1/2)·A; D = 1.548·(N·Q/S^(1/2))^(3/8) | Q m³/s; D m; S m/m; N sin unidad en el documento; A m² | 15, 16, 17 | Sección llena (D-2); constante válida solo en SI |
| 7 | Bajantes: Wyly–Eaton | Q = 27.8·r\_s^(5/3)·D^(8/3) | Q gpm; D pulg.; r\_s adimensional | 18 | Constante empírica ligada a gpm y pulg. |
| 8 | Relación de caudales y r\_s | 6/24 ≤ r\_s ≤ 7/24 (0.2500 a 0.2917) | r\_s adimensional | 18 | Definición de r\_s ambigua (D-11) |
| 9 | Diámetros mínimos y límites tabulados | Inodoro ≥ 4 pulg.; sifones y trampas por artefacto; rangos de las tablas (§10) | pulg.; UD; m | 13, 16–23 | Art. 74 del Decreto 323 se cita sin valor |
| 10 | Comprobaciones adicionales | §12 | n/a | n/a | n/a |

## 4. Unidades de descarga por artefacto (criterio 1; p. 11 y 12)

**Definición (p. 11).** La unidad artefacto se basa en el tiempo que tarda un artefacto en descargar cierta cantidad de agua por su orificio de desagüe. El documento indica que un lavamanos descarga normalmente 28.5 litros en un minuto y, por separado, que 28.32 litros = 1 pie³. Según la p. 12, para dimensionar el desagüe sanitario se asume igual al agua potable entregada a los artefactos, salvo la pequeña cantidad que consumen los ocupantes.

| Artefacto | Tipo | UD uso privado | UD uso público |
| --- | --- | --- | --- |
| Lavamanos | n/a | 1 | 2 |
| Baño | n/a | 2 | 4 |
| Bidet | n/a | 1 | no tabulado |
| Inodoro | Tanque | 3 | 5 |
| Inodoro | Fluxómetro | 6 | 10 |
| Fregador | n/a | 2 | 4 |
| Urinal | Fluxómetro | 5 | 5 |
| Cuarto de aseo | n/a | 1.5 | 1.5 (rotulado «Cuarto de aceo» en el original) |
| Llave roscada | n/a | 1.5 | 1.5 |
| Tina de lavar | n/a | 3 | 4 |
| Lavadora (8 lb) | n/a | 2 | 3 |
| Lavadora (16 lb) | n/a | no tabulada | 4 |

**Limitaciones.** El documento clasifica solo en «uso privado» y «uso público» y no define qué instalaciones corresponden a cada uno. «Baño» no se define (bañera, ducha o cuarto completo), y la p. 22 trata «Ducha» sin asignarle UD (D-9).

## 5. Tabla Hunter sanitaria (criterio 2; p. 13)

Título del original: «Método para la estimación de la carga máxima probable no corregido de Roy B. Hunter». Nota al pie: «Tabla no ajustada para el Método de Hunter; utilizada en los desagües sanitarios».

| UA | Tanque: gpm | Tanque: L/s\* | Fluxómetro: gpm | Fluxómetro: L/s\* |
| --- | --- | --- | --- | --- |
| 1 | 3.0 | 0.19 | n/a | n/a |
| 2 | 5.0 | 0.32 | n/a | n/a |
| 3 | 6.5 | 0.41 | n/a | n/a |
| 4 | 8.0 | 0.51 | n/a | n/a |
| 5 | 9.4 | 0.59 | 15.0 | 0.95 |
| 6 | 10.7 | 0.68 | 17.4 | 1.10 |
| 7 | 11.8 | 0.74 | 19.8 | 1.25 |
| 8 | 12.8 | 0.81 | 22.2 | 1.40 |
| 9 | 13.7 | 0.86 | 24.6 | 1.55 |
| 10 | 14.6 | 0.92 | 27.0 | 1.70 |
| 12 | 16.0 | 1.01 | 28.6 | 1.80 |
| 14 | 17.0 | 1.07 | 30.2 | 1.91 |
| 16 | 18.0 | 1.14 | 31.8 | 2.01 |
| 18 | 18.8 | 1.19 | 33.4 | 2.11 |
| 20 | 19.6 | 1.24 | 35.0 | 2.21 |
| 25 | 21.5 | 1.36 | 38.0 | 2.40 |
| 30 | 23.3 | 1.47 | 42.0 | 2.65 |
| 35 | 24.9 | 1.57 | 44.0 | 2.78 |

\*En el original, la segunda columna de «Demanda» no tiene rótulo; solo la primera dice «gpm».

- **Puntos disponibles.** Tanque: 18 (UA 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 25, 30, 35). Fluxómetro: 14 (UA 5 a 35, los mismos valores desde 5).
- **Fuera de rango.** No hay datos para fluxómetro por debajo de 5 UA ni para ninguna columna por encima de 35 UA. El documento no da regla de interpolación ni de extrapolación; los UA intermedios (11, 13, 15, 17, 19, 21 a 24, 26 a 29, 31 a 34) no están tabulados.
- **Verificación de unidades (derivada).** La columna sin rótulo coincide con gpm × 0.0630902 redondeado a dos decimales en 31 de 32 filas; la excepción es UA 4 de tanque (D-5). Que esa columna sea L/s es una inferencia de esta auditoría, no una afirmación del documento.
- **Uso en el procedimiento.** La p. 14 indica sumar UA y convertir a L/s; la p. 18 expresa Q de bajantes en gpm, unidad de la primera columna.

## 6. Ramales y colectoras horizontales (criterios 3 y 4; p. 9, 14, 15, 17, 22 y 23)

**Definiciones (p. 9).** Derivación: une los artefactos sanitarios con las bajantes. Colectora sanitaria: tubería de evacuación horizontal con pendiente mínima de 2 %, que recibe el agua residual de los artefactos y de las bajantes. El término «ramal» no aparece en DSTF-01; aquí se trata como derivación.

**Procedimiento (p. 14).** (1) Sumar las UA. (2) Transformar las UA a L/s. (3) Diseñar para que el fluido circule por las tuberías de evacuación solo parcialmente llenas (½, ¾). El documento no dice cuándo corresponde ½ y cuándo ¾.

**Ecuación (p. 15, lámina rotulada «Colectora sanitaria y derivaciones horizontales»).** Manning, con N de la p. 16 y pendiente de la p. 17 o la p. 9 (D-1). Detalle en §8.

**Dispositivos por artefacto (p. 22 y 23).** Sifones y trampas con sus diámetros; ver §10.

**Limitaciones.**

- No hay tabla de UA máximas por diámetro de derivación o colectora. Las tablas de las p. 19 y 20 relacionan UA con diámetros de desagüe, pero están destinadas a dimensionar ventilación, no capacidad de desagüe.
- El isométrico de la p. 10 es ilustrativo (rótulos de 2 y 4 pulg.); no establece criterio ni pendiente.

## 7. Pendientes y discrepancia obligatoria D-1 (criterio 5; p. 9 y 17)

| Aspecto | Página 9 | Página 17 |
| --- | --- | --- |
| Texto | Colectora sanitaria: «pendiente mínima de 2%» | «Pendientes mínimas recomendadas» |
| Valor | 2 % = 0.02 m/m | 0.005 m/m (Ø ≤ 12 pulg.); 0.0025 (24 pulg.); 0.0013 (30 pulg.); 0.0010 (36 pulg.) |
| Unidad | Porcentaje | m/m |
| Alcance | Colectora sanitaria, sin diámetro asociado | Tuberías calculadas con Manning (colectoras y derivaciones horizontales, p. 15), por diámetro |
| Calificativo | «mínima» | «mínimas recomendadas» |

**Relación numérica.** 0.02 m/m es 4 veces 0.005 m/m para Ø ≤ 12 pulg. DSTF-01 no explica si son criterios distintos (mínima absoluta frente a recomendación por diámetro) ni cuál prevalece. La p. 24 remite al Artículo 30 del Decreto 323 («pendientes») sin dar su valor; esa fuente queda fuera de esta extracción.

**Efecto potencial (derivado con la ecuación de Manning del documento: D ∝ S^(−3/16); capacidad a sección llena ∝ S^(1/2)).**

- Mismo Q y mismo N: usar 0.005 en lugar de 0.02 aumenta el diámetro teórico en un factor 1.297 (+29.7 %).
- Mismo tubo: a 2 % tiene el doble de capacidad a sección llena que a 0.5 %.
- Caída por metro de longitud: 20 mm/m a 2 % frente a 5 mm/m a 0.5 %.
- Caso sintético (N = 0.009, Q = 10 L/s): D teórico de 98.0 mm con S = 0.02 frente a 127.1 mm con S = 0.005.

**Vacíos de la tabla de la p. 17.** Solo cubre Ø ≤ 12, 24, 30 y 36 pulg.; no hay valores para diámetros intermedios (por ejemplo 15, 18 o 21 pulg.) ni mayores de 36 pulg., y no se interpoló. **Pendiente máxima: no indicada en DSTF-01.**

**Estado:** pendiente. La memoria de cálculo debe declarar cuál criterio aplicó y por qué.

## 8. Ecuación de Manning (criterio 6; p. 15, 16 y 17)

**Ecuación del documento (p. 15):** Q = (1/N) · (D/4)^(2/3) · S^(1/2) · A

| Variable | Significado | Unidad | Pág. |
| --- | --- | --- | --- |
| Q | Carga de diseño | m³/s | 15 |
| D | Diámetro de la tubería | m | 15 |
| S | Pendiente de la tubería | m/m | 15 |
| N | Coeficiente de rugosidad de Manning | Sin unidad en el documento; valores en la p. 16 (PVC 0.009; asbesto-cemento 0.012; concreto reforzado prefabricado 0.013; gres o concreto simple 0.014; mampostería de ladrillo 0.016; hierro fundido corroído 0.020; cobre 0.009) | 15, 16 |
| A | Área de la sección, A = π·D²/4 | m² (implícita) | 17 |

**Forma despejada (p. 17):** D = 1.548 · (N·Q / S^(1/2))^(3/8)

### 8.1 Reproducción del procedimiento

1. Sustituir A: Q = (1/N)·(D/4)^(2/3)·S^(1/2)·(π·D²/4).
2. Agrupar potencias de D: (D/4)^(2/3)·D² = 4^(−2/3)·D^(2/3 + 2) = 4^(−2/3)·D^(8/3).
3. Q = \[π / (4·4^(2/3))\] · D^(8/3) · S^(1/2) / N, con π / (4·4^(2/3)) = 0.311685.
4. Despejar: D^(8/3) = N·Q / (0.311685·S^(1/2)).
5. Elevar a 3/8: D = (1/0.311685)^(3/8) · (N·Q/S^(1/2))^(3/8) = **1.5483** · (N·Q/S^(1/2))^(3/8). Forma cerrada de la constante: 4^(5/8) / π^(3/8) = 1.548304.
6. Comparación: el documento usa 1.548, que difiere −0.020 % de 1.548304; el efecto en D es −0.020 % (y +0.05 % en un Q retrosustituido). Despreciable.

El exponente 3/8 es el inverso de 8/3, el √S queda en el denominador dentro del paréntesis y N·Q en el numerador. Todo coincide con la forma de la p. 17.

### 8.2 Comprobación dimensional independiente

- En SI, N tiene unidades s·m^(−1/3) y Q m³·s^(−1). Entonces \[N·Q\] = s·m^(−1/3) · m³·s^(−1) = m^(8/3).
- S es adimensional, por lo que S^(1/2) no altera las unidades.
- (m^(8/3))^(3/8) = m¹. La constante 1.548 es adimensional, así que **D sale en metros**. Si N se trata como número puro, como hace el documento, el resultado numérico es el mismo.
- Consecuencia: la forma Q = (1/N)·… es la forma SI. La constante 1.548 solo es válida con Q en m³/s, D en m y S en m/m. Con otras unidades hace falta otra constante, y DSTF-01 no la proporciona.

### 8.3 Caso sintético de verificación (no es del edificio)

| Paso | Valor |
| --- | --- |
| N (PVC, p. 16) | 0.009 |
| Q | 10 L/s = 0.010 m³/s |
| S | 0.02 m/m |
| N·Q | 9.0 × 10⁻⁵ |
| N·Q/√S | 6.364 × 10⁻⁴ |
| (N·Q/√S)^(3/8) | 0.06330 |
| D = 1.548 × 0.06330 | 0.09799 m = 97.99 mm = 3.858 pulg. |
| Retrosustitución en Manning (sección llena) | Q = 0.009995 m³/s (−0.05 %) |

**Modos de error detectables con este caso:**

- Q = 10 sin dividir entre 1000: D = 1.307 m (factor 13.335 = 1000^(3/8)).
- S = 2 (porcentaje) en lugar de 0.02: D = 41.3 mm (factor 0.4217 = 100^(−3/16)).
- Resultado en metros comparado con una tabla en pulgadas sin convertir: 0.098 m equivale a 3.858 pulg. (pulg. = m ÷ 0.0254).
- Sensibilidad: D ∝ Q^(3/8) · N^(3/8) · S^(−3/16); un error de +10 % en Q o en N produce +3.6 % en D.

### 8.4 Dictamen sobre la fórmula del Excel

- **Orden de variables:** correcto.
- **Constante 1.548:** coherente con la ecuación del documento (derivada 1.5483).
- **Unidad del resultado:** metros es coherente con la p. 15, siempre que Q entre en m³/s y S en m/m.
- **Conversión L/s → m³/s (÷ 1000):** necesaria y coherente con la p. 15 y con la columna L/s inferida en la p. 13.
- **Límites que persisten:** (a) el resultado es un diámetro teórico a sección llena, no un diámetro de diseño a ½ o ¾ de llenado (D-2); (b) N y S dependen del criterio declarado (D-1); (c) la tabla de pendientes de la p. 17 rotula el diámetro en pulgadas, de modo que la selección comercial y los mínimos de §10 exigen convertir m a pulg.; DSTF-01 no describe esa selección.
- **No verificable:** celdas, redondeos y referencias del libro, porque no fue recibido.

## 9. Bajantes: Wyly–Eaton y r\_s (criterios 7 y 8; p. 18)

**Ecuación (p. 18):** Q = 27.8 · r\_s^(5/3) · D^(8/3), válida para 6/24 ≤ r\_s ≤ 7/24.

| Variable | Significado | Unidad |
| --- | --- | --- |
| Q | Carga de diseño | gpm |
| D | Diámetro de la bajante | pulg. |
| r\_s | Fracción recomendada de la capacidad de desagüe de las bajantes | adimensional; 0.2500 a 0.2917 |

- **Dimensional.** La constante 27.8 es empírica y lleva implícitas las unidades gpm·pulg^(−8/3); solo vale con Q en gpm y D en pulg.
- **Despeje (derivado, no está en el documento):** D = \[Q / (27.8·r\_s^(5/3))\]^(3/8).
- **Relación entre extremos del rango (derivada):** Q ∝ r\_s^(5/3), así que pasar de r\_s = 6/24 a 7/24 aumenta la capacidad en un factor (7/6)^(5/3) = 1.293 (+29.3 %).

| D (pulg.) | r\_s = 6/24: gpm | r\_s = 6/24: L/s | r\_s = 7/24: gpm | r\_s = 7/24: L/s |
| --- | --- | --- | --- | --- |
| 2 | 17.5 | 1.11 | 22.6 | 1.43 |
| 3 | 51.6 | 3.26 | 66.8 | 4.21 |
| 4 | 111.2 | 7.02 | 143.8 | 9.07 |
| 5 | 201.6 | 12.72 | 260.7 | 16.45 |
| 6 | 327.9 | 20.68 | 423.9 | 26.74 |
| 8 | 706.1 | 44.55 | 912.9 | 57.60 |

Valores derivados de la ecuación de la p. 18 como ayuda de revisión; no son valores del documento.

**Limitaciones.** El documento no da una relación Q/Q\_lleno explícita, no dice qué valor de r\_s dentro del rango corresponde a cada caso y no precisa si r\_s es fracción de la sección o del caudal (D-11). No indica rango de validez para D ni tabla de UA por bajante. La p. 9 termina con un encabezado «Bajantes Sanitarias:» sin texto, y la imagen de «30.5 cm» de esa lámina no tiene explicación; no se usaron como criterio.

## 10. Diámetros mínimos y límites tabulados (criterio 9; p. 13 y 16 a 23)

### 10.1 Diámetros por artefacto

| Elemento | Valor | Carácter según la redacción | Pág. |
| --- | --- | --- | --- |
| Desagüe sanitario de inodoro (cualquier tipo) | Diámetro mínimo de 4 pulg. | «establece por norma» (Decreto 323, 4 de mayo de 1971) y «como mínimo» | 21 |
| Lavamanos | Sifón de 1¼ pulg. conectado a desagüe vertical de 2 pulg. | «Generalmente» | 22 |
| Ducha | Sifón de 2 pulg. con parrilla, conectado a derivación de 2 pulg. | Sin matiz | 22 |
| Fregador | Sifón de 1½ pulg. conectado a desagüe vertical de 2 pulg. | Sin matiz; texto repetido en la p. 23 | 22, 23 |
| Lavadora | Sifón de 2 pulg. | «se suele instalar» | 23 |
| Tina de lavar | Trampa de 1½ pulg. | Sin matiz | 23 |

Solo el inodoro aparece como mínimo normativo. Los demás describen la práctica habitual o el dispositivo del artefacto. DSTF-01 no da un diámetro mínimo general para derivaciones, colectoras o bajantes; el Art. 74 del Decreto 323 se cita en la p. 24 sin valor.

### 10.2 Rangos cubiertos por cada tabla o ecuación

| Tabla o ecuación | Rango cubierto | Pág. |
| --- | --- | --- |
| Hunter, tanque | 1 a 35 UA; 3.0 a 24.9 gpm | 13 |
| Hunter, fluxómetro | 5 a 35 UA; 15.0 a 44.0 gpm | 13 |
| N de Manning | 7 materiales; 0.009 a 0.020 | 16 |
| Pendientes mínimas recomendadas | Ø ≤ 12, 24, 30 y 36 pulg.; 0.0010 a 0.005 m/m | 17 |
| Wyly–Eaton | 6/24 ≤ r\_s ≤ 7/24; sin rango declarado para D | 18 |
| Ventilación de bajantes | Ø de bajante de 1¼ a 10 pulg.; 2 a 5600 UD; Ø de ventilación de 1¼ a 8 pulg.; longitudes de 5.0 a 390.0 m | 19 |
| Ventilación de derivaciones | Ø de derivación de 1½ a 5 pulg.; 10 a 1100 UD; Ø de ventilación de 1½ a 5 pulg.; longitudes de 1.8 a 60.0 m | 20 |

### 10.3 Ventilación de bajantes (p. 19), transcrita y verificada visualmente

Columnas de ventilación del original: 1¼, 1½, 2, 2½, 3, 4, 5, 6 y 8 pulg. Cada celda indica «Ø de ventilación: longitud máxima en metros». Las celdas vacías del original se omiten.

| Ø bajante (pulg.) | UD máx. | Longitud máxima por Ø de ventilación (m) |
| --- | --- | --- |
| 1¼ | 2 | 1¼: 9.0 |
| 1½ | 8 | 1¼: 15.0; 1½: 45.0 |
| 1½ | 42 | 1½: 9.0; 2: 30.0; 2½: 90.0 |
| 2 | 12 | 1¼: 9.0; 1½: 23.0; 2: 60.0 |
| 2 | 20 | 1¼: 8.0; 1½: 15.0; 2: 45.0 |
| 2½ | 10 | 1¼: 9.0; 1½: 30.0 |
| 3 | 10 | 1½: 9.0; 2: 30.0; 2½: 60.0; 3: 180.0 |
| 3 | 30 | 2: 18.0; 2½: 60.0; 3: 150.0 |
| 3 | 60 | 2: 15.0; 2½: 24.0; 3: 120.0 |
| 4 | 100 | 2: 11.0; 2½: 60.0; 3: 78.0; 4: 300.0 |
| 4 | 200 | 2: 9.0; 2½: 27.0; 3: 75.0; 4: 270.0 |
| 4 | 500 | 2: 6.0; 2½: 21.0; 3: 54.0; 4: 210.0 |
| 5 | 200 | 2½: 11.0; 3: 24.0; 4: 105.0; 5: 300.0 |
| 5 | 500 | 2½: 90.0 (ver D-6); 3: 21.0; 4: 90.0; 5: 270.0 |
| 5 | 1100 | 2½: 6.0; 3: 15.0; 4: 60.0; 5: 210.0 |
| 6 | 350 | 2½: 8.0; 3: 15.0; 4: 60.0; 5: 120.0; 6: 390.0 |
| 6 | 620 | 2½: 5.0; 3: 9.0; 4: 38.0; 5: 90.0; 6: 330.0 |
| 6 | 960 | 3: 7.0; 4: 30.0; 5: 75.0; 6: 300.0 |
| 6 | 1900 | 3: 6.0; 4: 21.0; 5: 60.0; 6: 210.0 |
| 8 | 600 | 4: 15.0; 5: 54.0; 6: 150.0; 8: 390.0 |
| 8 | 1400 | 4: 12.0; 5: 30.0; 6: 120.0; 8: 360.0 |
| 8 | «2.200» (ver D-7) | 4: 9.0; 5: 24.0; 6: 105.0; 8: 330.0 |
| 8 | 3600 | 4: 8.0; 5: 18.0; 6: 75.0; 8: 240.0 |
| 10 | 1000 | 5: 23.0; 6: 38.0; 8: 200.0 |
| 10 | 2500 | 5: 15.0; 6: 30.0; 8: 150.0 |
| 10 | 3800 | 5: 15.0; 6: 24.0; 8: 105.0 |
| 10 | 5600 | 5: 8.0; 6: 18.0; 8: 75.0 |

### 10.4 Ventilación de derivaciones horizontales (p. 20)

El subtítulo del original dice «las derivadas de ventilación» (sic). Columnas de ventilación: 1½, 2, 2½, 3, 4 y 5 pulg.

| Ø derivación (pulg.) | UD máx. | Longitud máxima por Ø de ventilación (m) |
| --- | --- | --- |
| 1½ | 10 | 1½: 6.0 |
| 2 | 12 | 1½: 4.5; 2: 12.0 |
| 2 | 20 | 1½: 3.0; 2: 9.0 |
| 3 | 10 | 2: 6.0; 2½: 12.0 |
| 3 | 30 | 2: «--»; 2½: 12.0; 3: 30.0 |
| 3 | 60 | 2: «--»; 2½: 4.8; 3: 24.0 |
| 4 | 100 | 2: 2.1; 2½: 6.0; 3: 15.6; 4: 60.0 |
| 4 | 200 | 2: 1.8; 2½: 5.4; 3: 15.0; 4: 54.0 |
| 4 | 500 | 2½: 4.2; 3: 10.8; 4: 42 (sin decimal en el original) |
| 5 | 200 | 3: 4.8; 4: 21.0; 5: 60.0 |
| 5 | 1100 | 3: 3.0; 4: 12.0; 5: 42.0 |

La p. 9 enumera las funciones de la ventilación (conservar el sello hidráulico de los sifones, dejar salir malos olores y mantener la presión atmosférica) pero no da un diámetro mínimo de ventilación ni otra regla de dimensionamiento fuera de estas dos tablas.

## 11. Registro de discrepancias y anomalías

| ID | Pág. | Hallazgo | Efecto potencial | Estado |
| --- | --- | --- | --- | --- |
| D-1 | 9 y 17 | Pendiente mínima de 2 % (colectora) frente a 0.005 m/m (Ø ≤ 12 pulg.) | Ø teórico +29.7 % o capacidad ×2 según el valor usado (§7) | Pendiente; el Art. 30 del Decreto 323 se cita en la p. 24 sin valor |
| D-2 | 14 frente a 15 y 17 | Diseño a llenado parcial (½, ¾) frente a ecuaciones de sección llena, sin factor de corrección | El Ø de Manning es teórico a sección llena; la magnitud de la corrección no se puede calcular con DSTF-01 | Pendiente |
| D-3 | 13 | Segunda columna de demanda sin rótulo; inferida como L/s | Leída como gpm, el error sería ×15.85 | Inferencia verificada en 31 de 32 filas; confirmar con el autor |
| D-4 | 11, 13 y 14 | Sin factor UA → L/s explícito; 28.5 L/min (p. 11) frente a 28.32 L por pie³ (diferencia de 0.64 %) | Menor; relevante si se convierte UA a caudal sin la tabla | Pendiente |
| D-5 | 13 | Tanque UA 4: la tabla dice 0.51 L/s; 8.0 gpm × 0.0630902 = 0.5047 (0.50) | +0.005 L/s (+1.0 %), del lado conservador | No corregido |
| D-6 | 19 | Bajante de 5 pulg., 500 UD, ventilación de 2½ pulg.: 90.0 m. Rompe la tendencia de la columna (11.0; 90.0; 6.0) y supera los 21.0 m de 3 pulg. en la misma fila | Valor posiblemente erróneo; usarlo permitiría una ventilación mucho más larga | Pendiente; no se sugiere reemplazo |
| D-7 | 19 | UD de la bajante de 8 pulg. escritas «2.200» | Se lee como 2 200 por la progresión 600, 1400, 3600; confirmar | Pendiente |
| D-8 | 20 | Celdas «--» (derivación de 3 pulg., 30 y 60 UD, ventilación de 2 pulg.) y «42» sin decimal, sin leyenda | No se puede asumir «no permitido» | Pendiente |
| D-9 | 12 y 22 | «Baño» sin definir; «Ducha» sin UD; «Cuarto de aceo» (sic); Bidet solo en privado y Lavadora de 16 lb solo en público | UD omitidas o mal asignadas en la memoria | Pendiente |
| D-10 | 13 | «Predominan» tanque o fluxómetro sin umbral; sistemas mixtos no cubiertos | Columna Hunter ambigua | Pendiente |
| D-11 | 18 | r\_s es «fracción recomendada de la capacidad de desagüe»; no precisa si de sección o de caudal | Interpretación del rango 6/24 a 7/24 | Pendiente |
| D-12 | 15 y 17 | D en m en la ecuación frente a «pulg.» en la tabla de pendientes | No es una contradicción: exige convertir (÷ 0.0254) | Aclarado |

## 12. Condiciones que requieren comprobación adicional (criterio 10)

1. **Pendiente.** La memoria debe declarar si usó 2 % (p. 9) o el valor por diámetro (p. 17) y justificarlo; verificar contra el Art. 30 del Decreto 323, citado en la p. 24 pero sin valor en DSTF-01 (D-1).
2. **Llenado.** Confirmar qué grado de llenado (½ o ¾) se aplicó y que el diámetro de Manning a sección llena no se tome como diámetro final de diseño (D-2).
3. **Selección de diámetro.** DSTF-01 no describe el paso del diámetro teórico al comercial; comprobar la conversión m → pulg. y que el resultado respete los mínimos de §10.1.
4. **Unidades.** Hunter en gpm y L/s (columna sin rótulo), Manning en m³/s y Wyly–Eaton en gpm; verificar cada conversión de caudal en la hoja (D-3, D-4).
5. **UD.** Toda UD debe provenir de la p. 12 según uso privado o público; los artefactos sin entrada (Ducha, Baño ambiguo, Bidet público, Lavadora de 16 lb privada) requieren sustento (D-9).
6. **Hunter.** Justificar la columna elegida (tanque o fluxómetro). Fuera de 1 a 35 UA (5 a 35 en fluxómetro) no hay dato ni regla; toda interpolación debe justificarse (D-10).
7. **Inodoros.** Comprobar que ningún tramo ni bajante que reciba inodoros sea menor de 4 pulg. (p. 21). Las tablas de ventilación de las p. 19 y 20 incluyen diámetros de 1¼ a 3 pulg., y DSTF-01 no indica cuáles aplican a tramos con inodoro.
8. **Ventilación.** Leer la longitud máxima en la columna del diámetro correcto y comprobar D-6, D-7 y D-8 antes de usar esas filas.
9. **Artículos del Decreto 323 citados en la p. 24 sin contenido en DSTF-01:** 30 (pendientes), 44 (sifones), 46 (trampas de grasa), 74 (diámetro mínimo de desagüe), 75 (ventilación) y 77 (hospitales, plantas químicas, lavanderías, mataderos y plantas industriales). Si el proyecto incluye trampas de grasa o esas instalaciones, DSTF-01 no basta.
10. **Excel.** No fue recibido; verificar el exponente 3/8, la división entre 1000, que S esté en m/m y que N corresponda al material declarado.
