# Informe técnico: extracción independiente de DSTF-02 (ventilación sanitaria)

Fuente única: DSTF-02, *Sistemas Térmicos y Fluídicos* · 4 de diciembre de 2026

## Alcance

- Fuente única: DSTF-02, *Sistemas Térmicos y Fluídicos* (M. Coronado, Fac. Ing. Mecánica), 13 páginas en formato diapositiva.
- “Pág.” es la página del PDF.
- Se leyó el texto de las diapositivas y los rótulos de las figuras. No se usó ninguna fuente externa y no se modificó ningún archivo.
- El documento no trata agua potable fría, así que no hay nada que separar.

## 1. Conclusión principal

- El documento es **descriptivo y clasificatorio**. Define 8 tipos de ventilación y da solo 4 cifras ligadas a ventilación. No hay fórmulas, tablas de dimensionamiento ni variables de cálculo.
- Los diámetros (2"Ø y 4"Ø) aparecen únicamente como rótulos de un dibujo (p. 2), sin criterio que los explique.
- El dimensionamiento de ventilaciones (Art. 75), el diámetro mínimo de desagües (Art. 74) y las pendientes (Art. 30) se citan por número del Decreto N° 323 (p. 12). **Su contenido no se reproduce.**
- El documento no dice que toda bajante necesite un diseño de ventilación adicional idéntico, ni lo contrario.

## 2. Inventario de datos numéricos y normativos

| Dato | Valor | Pág. | Aplica a | Limitación |
| --- | --- | --- | --- | --- |
| Ángulo de derivación | 45° o 90° | 4 | Ventilación trasera, sobre desagüe horizontal | No indica cuándo usar uno u otro |
| Distancia entre sifones | ≤ 36 pulg (≈ 914 mm) | 5 | Ventilación húmeda | Dice “normalmente”; no define el punto de medición |
| Elevación vertical | ≈ 6 pulg mínimo (≈ 152 mm) sobre el punto de derrame | 8 | Ventilación de vuelta | “Aproximadamente… como mínimo” es ambiguo; “punto de derrame” no se define |
| Máx. de artefactos | 8 sencillos / 16 en conexión doble | 9 | Ventilación de circuito (ver §3.7) | La nota no está atada explícitamente a un tipo |
| Diámetros | 2"Ø y 4"Ø | 2 | Rótulos del esquema | Ilustrativo, no es criterio |
| Capacidad del pozo | entre 0,5 h y 12 h del gasto probable | 11 | Pozo de bombeo (desagüe) | No es ventilación |
| Decreto N° 323 (4-may-1971) | Arts. 30, 44, 46, 74, 75, 77 | 12 | Referencias | Solo títulos, sin contenido |

Las conversiones a mm son aritmética propia, no del documento.

## 3. Registro por criterio

### 3.1 Ventilación individual

- **Descripción:** no está definida como tipo. Las figuras de continua (p. 3) y trasera (p. 4) dibujan un solo artefacto, pero el texto no las llama “individual”.
- **Fórmula/tabla · Variables:** ninguna.
- **Página:** ausente como concepto.
- **Condiciones:** no aplica.
- **Limitaciones:** no equiparar continua o trasera con individual sin confirmarlo en el reglamento.

### 3.2 Ventilación continua (p. 3)

- **Descripción:** prolongación de un desagüe vertical; puede subir independiente o unirse a otra ventilación.
- **Fórmula/tabla · Variables:** ninguna.
- **Condiciones:** solo la alternativa independiente o unida.
- **Limitaciones:** sin diámetro, longitud ni criterio para elegir entre las dos alternativas.

### 3.3 Ventilación de grupo (p. 7)

- **Descripción:** ventila dos o más artefactos distintos que no estén conectados por piezas dobles. Se distingue de la doble (p. 6, dos artefactos iguales en pieza doble) y de la de circuito (p. 9, misma clase en serie).
- **Fórmula/tabla · Variables:** ninguna.
- **Limitaciones:** sin número máximo de artefactos, distancias ni diámetro.

### 3.4 Ventilación de bajantes

- **Descripción:** no hay sección ni definición. Solo el esquema de la p. 2 muestra dos configuraciones:
  - Un sistema de un nivel (Baño, Lav., Inod.) sin bajante rotulada, con “Vent. 2"Ø” y drenaje 4"Ø.
  - Un sistema de tres grupos de artefactos apilados, con “Bajante sanitaria 4"Ø”, “Vent. 4"Ø” en la cima y tramos discontinuos rotulados 2"Ø.
- **Fórmula/tabla · Variables:** ninguna. Unidad en el dibujo: pulgadas (Ø).
- **Limitaciones:** el documento no explica por qué una ventilación es de 2" y la otra de 4". Que las líneas discontinuas sean ventilación es lectura visual, ya que el dibujo no trae leyenda.

### 3.5 Conexiones de ventilación y ramales

- **Descripción:**
  - Trasera: se deriva a 45° o 90° de un desagüe horizontal (p. 4).
  - Húmeda: el tramo sirve de desagüe a un artefacto y de ventilación a otro (p. 5).
  - Alivio/auxiliar: tubo conectado a un ramal horizontal entre el primer artefacto y la bajante (p. 9).
  - Vuelta: sube ≈ 6 pulg sobre el punto de derrame, baja, corre por el piso a la pared más cercana y sube por ella o se une a otra ventilación (p. 8).
- **Fórmula/tabla · Variables:** ninguna. Ángulo en grados, longitud en pulgadas.
- **Limitaciones:** no se precisa la posición de la conexión respecto al tubo de desagüe ni cómo se une a otra ventilación.

### 3.6 Diámetros

- **Descripción:** solo rótulos 2"Ø y 4"Ø (p. 2). Los Arts. 74 y 75 se citan sin contenido (p. 12).
- **Fórmula/tabla · Variables:** ninguna. No aparecen unidades de descarga ni tabla diámetro-longitud.
- **Limitaciones:** no se puede derivar un diámetro de este documento ni extrapolar los rótulos.

### 3.7 Longitudes y límites permitidos

- **Descripción:** 36 pulg entre sifones (p. 5), 6 pulg de elevación (p. 8) y máximo de 8 sencillos o 16 dobles (p. 9).
- **Fórmula/tabla:** ninguna.
- **Variables y unidades:** distancia y elevación en pulgadas; número de artefactos adimensional.
- **Condiciones:** el límite de 36 pulg se da para artefactos adosados o separados (p. 5). El de 8/16 queda junto a la figura de circuito y alivio. Por significado (“artefactos ventilados… en serie”) se lee como de circuito, pero la diapositiva no lo ata explícitamente.
- **Limitaciones:** no hay longitud máxima de ventilación, distancia máxima sifón-ventilación ni altura.

### 3.8 Pendientes y terminaciones

- **Pendientes:** solo se cita el Art. 30 (p. 12), sin valores.
- **Terminaciones:** las figuras (pp. 2–9) dibujan un símbolo de remate en el extremo superior de las ventilaciones. Ningún texto define altura, ubicación, material ni dispositivo.
- **Fórmula/tabla · Variables:** ninguna.

### 3.9 Relación entre ramales sanitarios y ventilaciones

- **Descripción:** cada tipo se define por su vínculo con un elemento del desagüe.
- **Fórmula/tabla · Variables:** ninguna.

| Tipo | Se vincula a | Pág. |
| --- | --- | --- |
| Continua | Prolongación de desagüe vertical | 3 |
| Trasera | Derivación de desagüe horizontal | 4 |
| Húmeda | Desagüe de un artefacto que ventila a otro | 5 |
| Doble | Pieza doble, dos artefactos iguales | 6 |
| De grupo | Dos o más artefactos distintos sin pieza doble | 7 |
| De vuelta | Punto de derrame del artefacto y retorno a pared | 8 |
| De alivio | Ramal horizontal entre primer artefacto y bajante | 9 |
| De circuito | Grupo de la misma clase en serie | 9 |

### 3.10 Condiciones de instalación y excepciones

- **Descripción:** no hay sección de excepciones. Solo matices de redacción: “puede” (p. 3), “normalmente” (p. 5), “aproximadamente” (p. 8) y “se recomienda” para el pozo de bombeo (p. 11).
- **Condiciones:** el Art. 77 (p. 12) menciona los desagües de hospitales, plantas químicas, lavanderías, mataderos y plantas industriales, pero no dice qué cambia para las ventilaciones.
- **Limitaciones:** la abreviatura “Reg. 4"Ø” (p. 2) no está definida; presumiblemente es registro.

## 4. Cómo organiza el documento la ventilación respecto al desagüe

- La ventilación se presenta como **parte del sistema de desagüe sanitario**, no como sistema aparte. La p. 2 se titula “Partes principales del sistema de desagüe sanitario” y dibuja las ventilaciones dentro del mismo isométrico.
- La secuencia es:
  - p. 1: portada.
  - p. 2: esquema general.
  - pp. 3–9: tipología, un tipo por diapositiva con planta, isométrico y definición de una frase (la p. 9 trae dos).
  - pp. 10–11: pozo de bombeo.
  - p. 12: normativa.
  - p. 13: cierre sin contenido técnico.
- El criterio de clasificación es la **forma de conexión al desagüe** y los **artefactos servidos**, no el diseño bajante por bajante.
- El único contraste entre configuraciones es el de la p. 2 (ventilación 2" sin bajante frente a 4" con bajante). El documento no lo convierte en regla, así que no hay base para replicar un mismo diseño en cada bajante.

## 5. Lo que el documento no contiene

No hay unidades de descarga ni equivalentes, tabla de diámetros, longitud máxima de ventilación, distancia máxima sifón-ventilación, valores de pendiente, altura o terminación sobre cubierta, material, criterio para que una bajante tenga ventilación propia o comparta, ni ejemplos numéricos resueltos.

## 6. Implicación para la decisión (hoja adicional o anexo)

- Con DSTF-02 solo, **no se puede construir una hoja de cálculo de ventilación**, porque no hay método que calcular.
- El documento sustenta una **verificación tipológica** (qué tipo de ventilación corresponde a cada grupo de artefactos) y **tres comprobaciones numéricas**: 36 pulg, 6 pulg y 8/16 artefactos.
- Si la memoria debe dimensionar ventilaciones, hay que consultar directamente los Arts. 74 y 75 del Decreto N° 323, fuera de este documento.
- Si se opta por una hoja o un anexo, eso es decisión de proyecto. Este documento aporta poco contenido normativo citable y ninguna base para un diseño idéntico por bajante.

## 7. Reservas de lectura

- Las figuras son esquemas de baja resolución. Los rótulos citados se leyeron tal como aparecen.
- La asociación de la nota 8/16 con la ventilación de circuito y la identificación de las líneas discontinuas como ventilación son inferencias visuales, no afirmaciones del texto.
- El texto de la p. 7 aparece truncado en la figura (“Ventilación de”), sin efecto sobre la definición.
