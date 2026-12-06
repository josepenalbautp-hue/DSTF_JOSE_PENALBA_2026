# TRAZABILIDAD MÉTODO DEL CURSO A EXCEL: SISTEMA ACS (`MATRIX_INPUTS_EQUATIONS_ACS_REV01`)

* **Repositorio de referencia:** `https://github.com/josepenalbautp-hue/DSTF_JOSE_PENALBA_2026`
* **Orden maestra:** `05_AUDITS/WORK_ORDERS/01_EJECUCION_CAD_ACS_REV03_STAGE1.md` (Issue `#1`)
* **Commit base reportado:** `f5a3a0d3ac530097d26c7a670253fd0f427cfe72`
* **Fuente primaria:** `04_STANDARDS_AND_REGULATIONS/COURSE_MATERIAL/DSTF-03-04.pdf` (Dr. Marcelo Coronado) y auditoría literal `AUDIT_GEMINI_DSTF0304_ACS_REV01.md`.
* **Estado de escritura en workspace:** `NO PUDE ESCRIBIR EN EL REPOSITORIO` (generado como artefacto limpio sin editar archivos `.xlsx`).

---

## 1. TAXONOMÍA DE ESTADOS Y SEPARACIÓN DE DOMINIOS

Para evitar errores de modelado en Excel, cada fila de la matriz clasifica la naturaleza del dato y separa estrictamente los siete dominios de cálculo:

1. **Etiquetas de trazabilidad:**
   * `FUENTE/PDF`: Dato, tabla o ecuación extraída literalmente de `DSTF-03-04.pdf`.
   * `CAD_VERIFICADO`: Dato geométrico o de inventario de artefactos que debe extraerse de los planos CAD del proyecto (no inventado).
   * `INFERENCIA`: Conversión dimensional o cierre algebraico derivado directamente de las ecuaciones del PDF.
   * `SUPUESTO`: Parámetro de ingeniería adoptado cuando el PDF no lo especifica (ej. espesor de aislante, temperatura ambiente real del proyecto, denominador de referencia del $2\%$).
   * `PENDIENTE`: Dato de entrada del proyecto aún no vinculado en esta fase de ejecución.

2. **Separación estricta de variables (Regla Anti-Mezcla):**
   * **Demanda Diaria ($V_{D,\text{AC}}$):** Volumen diario acumulado ($\text{Gal/día}$ o $\text{L/día}$) para dimensionar almacenamiento/energía diaria (p. 34). No es caudal pico ni caudal de recirculación.
   * **Unidades Artefacto del Curso ($\text{UA}_{\text{AC}}$):** Ponderación adimensional propia del material del profesor (p. 37) para entrar a las curvas de Hunter de ACS (pp. 38–39). **No es caudal ($\text{L/s}$) ni equivale numéricamente a WSFU.**
   * **WSFU Externo:** Unidad de código externo (IPC Apéndice E). Excluida del flujo principal del método del curso; documentada únicamente en la Sección 4 como referencia externa.
   * **Pérdida Térmica del Circuito ($Q_C$):** Flujo de calor disipado en las tuberías de distribución y retorno ($\text{Btu/h}$), calculado a partir de las pérdidas lineales (p. 47) y longitudes de tramo.
   * **Caudal de Recirculación ($Q_{\text{REC}}$):** Caudal volumétrico continuo necesario para compensar $Q_C$ manteniendo $\Delta T = 10\text{ }^\circ\text{F}$ (pp. 45–46, 49). Depende **únicamente** de las pérdidas térmicas de la red, nunca de $\text{UA}_{\text{AC}}$ ni de WSFU.
   * **Pérdida Hidráulica ($h_f$):** Pérdida de carga por fricción en tuberías y accesorios mediante Hazen-Williams (pp. 24–26, 48).
   * **Bomba de Recirculación ($H_{\text{bomba}}, Q_{\text{REC}}$):** Selección del circulador para el punto de operación $(Q_{\text{REC}}, H_{\text{bomba}})$ (p. 49).

---

## 2. MATRIZ MAESTRA: INPUT $\rightarrow$ FUENTE/PÁGINA $\rightarrow$ UNIDAD $\rightarrow$ FÓRMULA $\rightarrow$ VARIABLE DE SALIDA $\rightarrow$ DATOS REQUERIDOS $\rightarrow$ ESTADO

| Dominio | Input (Variable de Entrada) | Fuente / Página | Unidad Input | Fórmula Literal / Implementación Excel | Variable de Salida (Unidad) | Datos Requeridos del Proyecto / CAD | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Demanda Diaria** | Cantidad de unidades de ocupación ($N_{\text{pers}}$, $N_{\text{apt}}$, $N_{\text{camas}}$, $N_{\text{comidas}}$) y dotación unitaria $d_{\text{AC}}$ | `DSTF-03-04.pdf` p. 34 (Tabla *Demanda probable de agua caliente*) | $\text{persona}$, $\text{apt.}$, $\text{cama}$, $\text{comida}$;<br>$d_{\text{AC}}$ en $\text{Gal/día}$ o $\text{L/día}$ | $V_{D,\text{AC}} = N_{\text{ocup}} \times d_{\text{AC}}$ | $V_{D,\text{AC}}$: Demanda diaria probable de ACS ($\text{Gal/día}$ o $\text{L/día}$) | Tipología de edificación, conteo de apartamentos/personas/camas verificados en arquitectura/CAD. *(Nota: mantener coherencia interna Gal vs. L; ver Nota 3.1)*. | `FUENTE/PDF` + `CAD_VERIFICADO` / `PENDIENTE` |
| **1B. Demanda Horaria por Artefacto (Ambigua)** | Conteo de artefactos $n_i$, consumo unitario $q_{i,60^\circ\text{C}}$, factor de demanda $F_d$, factor de almacenamiento $F_{\text{alm}}$ | `DSTF-03-04.pdf` p. 35 (Tabla *Demanda probable... para los artefactos sanitarios*) | Literal PDF: $\text{lts/seg}$ *(físicamente $\text{L/h}$)*;<br>$F_d, F_{\text{alm}}$ adimensionales | $Q_{\text{máx,h}} = F_d \sum (n_i \cdot q_{i,60^\circ\text{C}})$<br>$V_{\text{alm}} = F_{\text{alm}} \cdot Q_{\text{máx,h}}$ | $Q_{\text{máx,h}}$: Demanda horaria probable;<br>$V_{\text{alm}}$: Volumen de acumulación | Conteo de artefactos por tipo y tipología del edificio. **Alerta crítica:** Verificar unidad real antes de programar en Excel (ver Sección 3.1). | `FUENTE/PDF` *(CON ALERTA DE UNIDAD)* |
| **2. Temperaturas de Diseño** | Uso y tipología del edificio ($T_{\text{calentador}}$, $T_{\text{mín,serv}}$) | `DSTF-03-04.pdf` p. 36 (Tabla *Temperaturas de utilización*) y p. 45 | $^\circ\text{F}$ | Selección por tabla p. 36 (ej. Residencia: $140\text{ }^\circ\text{F}$ / $128\text{ }^\circ\text{F}$; Lavandería/Cocina: $180\text{ }^\circ\text{F}$).<br>En p. 45 (*Aplicaciones domésticas*): $T_{\text{sum}} = 160\text{ }^\circ\text{F}$. | $T_{\text{calentador}}$, $T_{\text{mín,serv}}$, $T_{\text{sum}}$ ($^\circ\text{F}$) | Definición del régimen térmico del proyecto ($140\text{ }^\circ\text{F}$ vs. $160\text{ }^\circ\text{F}$) y corrección de filas 5–6 de Hospitales en p. 36. | `FUENTE/PDF` + `SUPUESTO` |
| **3. Unidades Artefacto ($\text{UA}_{\text{AC}}$) y Caudal Pico de Suministro** | Conteo de artefactos con agua caliente $n_i$ (Uso Privado / Uso Público) y peso unitario $u_{i,\text{AC}}$ | `DSTF-03-04.pdf` p. 37 (Tabla *Unidades artefactos para el suministro de agua caliente*) | $\text{UA}_{\text{AC}}$ (adimensional) | $\text{UA}_{\text{AC,total}} = \sum_{i} (n_i \times u_{i,\text{AC}})$ | $\text{UA}_{\text{AC,total}}$: Carga total en Unidades Artefacto de ACS ($\text{UA}_{\text{AC}}$) | Inventario y clasificación (privado/público) de artefactos alimentados con ACS desde planos CAD. *(Revisar cruce en fila Lavadora 8 lb vs. 16 lb público en p. 37)*. | `FUENTE/PDF` + `CAD_VERIFICADO` / `PENDIENTE` |
| **3B. Caudal Pico Probable de ACS (Hunter)** | $\text{UA}_{\text{AC,total}}$ y categoría de edificio (4 curvas) | `DSTF-03-04.pdf` p. 38 ($400\text{–}3000\text{ UA}_{\text{AC}}$) y p. 39 ($0\text{–}400\text{ UA}_{\text{AC}}$, *Sección A*) | Eje X: $\text{UA}_{\text{AC}}$;<br>Eje Y: $\text{gal/min}$ | Lectura / interpolación de curva Hunter según tipología:<br>$Q_{\text{pico,AC}}\text{ [L/s]} = Q_{\text{pico,AC}}\text{ [gpm]} \times \frac{3.78541}{60}$ | $Q_{\text{pico,AC}}$: Caudal probable de diseño de tuberías de suministro ACS ($\text{gal/min}$ o $\text{L/s}$) | $\text{UA}_{\text{AC,total}}$ por tramo del árbol de suministro y curva de edificio aplicable. **No confundir con $Q_{\text{REC}}$.** | `FUENTE/PDF` + `INFERENCIA` |
| **4. Geometría de Red y Ramales Muertos** | Trazado isométrico / en planta de tuberías de suministro, retorno y ramales terminales | `DSTF-03-04.pdf` pp. 44–45, 50 | $\text{m}$ y $\text{pie}$ ($\text{ft}$) | Verificación de ramal terminal sin recirculación:<br>$L_{\text{ramal no recirculado}} \le 6\text{ m}$ (p. 45)<br>Conversión: $L\text{ [ft]} = L\text{ [m]} \times 3.28084$ | $L_{\text{tramo}}$ ($\text{m}$, $\text{ft}$) y cumplimiento geométrico ($\le 6\text{ m}$) | Longitudes reales medidas en CAD por tramo, diámetro nominal, material y condición de aislamiento. | `CAD_VERIFICADO` + `FUENTE/PDF` |
| **5. Pérdida Térmica del Circuito ($Q_C$)** | Longitud por tramo $L_k$, diámetro nominal $D_k$, material, aislamiento, y pérdida lineal unitaria $q_{\text{lin},k}$ | `DSTF-03-04.pdf` p. 47 (Tabla *Pérdidas de calor para las tuberías...* a $T_{\text{agua}} = 140\text{ }^\circ\text{F}$, $T_{\text{aire}} = 70\text{ }^\circ\text{F}$) | $L_k$ en $\text{pie}$ ($\text{ft}$);<br>$q_{\text{lin},k}$ en $\text{Btu}/(\text{h}\cdot\text{pie})$ | $Q_{C,\text{tramo } k} = L_k \times q_{\text{lin},k}$<br>$Q_{C,\text{total}} = \sum_{k} (L_k \times q_{\text{lin},k})$ | $Q_C$: Flujo de calor perdido en el circuito de recirculación ($\text{Btu/h}$) | Trazado CAD ($L_k, D_k$), especificación de material (Cobre L, latón, acero galv.) y presencia de aislamiento. *(Si $T_{\text{agua}} \neq 140\text{ }^\circ\text{F}$ o $T_{\text{aire}} \neq 70\text{ }^\circ\text{F}$, ver Nota 3.2)*. | `FUENTE/PDF` + `CAD_VERIFICADO` / `SUPUESTO` |
| **6. Flujo Másico de Recirculación ($M$)** | Pérdida térmica $Q_C$, calor específico $C_p$, caída de temperatura $(T_E - T_S)$ | `DSTF-03-04.pdf` p. 46 (Ec. 1) y pp. 45, 49 ($\Delta T = 10\text{ }^\circ\text{F}$) | $Q_C$ en $\text{Btu/h}$;<br>$C_p = 1$ [$\text{Btu}/(\text{lbm}\cdot^\circ\text{F})$];<br>$T_E, T_S$ en $^\circ\text{F}$ | Ecuación literal p. 46:<br>$Q_C = M \cdot C_p \cdot (T_E - T_S)$<br>Despeje para Excel:<br>$M = \frac{Q_C}{C_p \cdot (T_E - T_S)}$ | $M$: Flujo másico de recirculación ($\text{lbm/h}$) | $Q_C$ del circuito o ramal y salto térmico de diseño ($T_E - T_S = 10\text{ }^\circ\text{F}$ según pp. 45 y 49). | `FUENTE/PDF` + `INFERENCIA` |
| **7. Caudal Volumétrico de Recirculación ($Q_{\text{REC}}$)** | Flujo másico $M$ y densidad absoluta del agua $\rho_{H_2O}$ | `DSTF-03-04.pdf` p. 46 (Ec. 2) | $M$ en $\text{lbm/h}$;<br>$\rho_{H_2O} = 2.204\text{ lbm/l}$ | Ecuación literal p. 46:<br>$Q_{\text{REC.}} = \frac{M}{\rho_{H_2O}}$ *(arroja $\text{L/h}$)*<br>Implementación Excel en $\text{L/s}$:<br>$Q_{\text{REC}}\text{ [L/s]} = \frac{M}{\rho_{H_2O} \times 3600}$ | $Q_{\text{REC}}$: Caudal volumétrico de recirculación ($\text{L/h}$ literal; $\text{L/s}$ corregido por $3600$) | Flujo másico $M$ ($\text{lbm/h}$). **Verificación dimensional obligatoria en Sección 3.3.** | `FUENTE/PDF` *(LITERAL)* + `INFERENCIA` *(FACTOR 3600)* |
| **8. Pérdida Hidráulica por Fricción ($h_f$)** | Caudal $Q$ ($\text{m}^3/\text{s}$), diámetro interior $D$ ($\text{m}$), rugosidad $C$, longitud real $L_{\text{real}}$ y longitud equivalente de accesorios $L_{\text{eq}}$ | `DSTF-03-04.pdf` p. 48 (remite a Hazen-Williams en pp. 24–26) | $Q$ en $\text{m}^3/\text{s}$;<br>$D$ en $\text{m}$;<br>$C$ adim. ($130$ cobre, $150$ CPVC);<br>$L$ en $\text{m}$ | $Q = 0.28 \, C \, D^{2.63} \, S^{0.54}$<br>$S = \left(\frac{Q}{0.28 \, C \, D^{2.63}}\right)^{\frac{1}{0.54}}$<br>$h_f = S \times (L_{\text{real}} + L_{\text{eq}})$ | $S$: Gradiente hidráulico ($\text{m/m}$);<br>$h_f$: Pérdida de carga por fricción ($\text{m.c.a.}$) | Diámetros internos reales (pp. 21–22), inventario de válvulas/accesorios en CAD (p. 26) y $Q_{\text{REC}}$ convertido a $\text{m}^3/\text{s}$ ($Q\text{ [L/s]} / 1000$). | `FUENTE/PDF` + `CAD_VERIFICADO` / `INFERENCIA` |
| **9. Balance Hidráulico entre Ramales** | Pérdidas por fricción de cada ramal paralelo $h_{f,1}, h_{f,2}, \dots, h_{f,n}$ | `DSTF-03-04.pdf` p. 48 (*Diseño de los sistemas de recirculación*) y p. 45 (*Unidad de balance*) | $\text{m.c.a.}$ (o unidades consistentes de carga) y $\%$ | $\Delta h_{f,\%} = \frac{\lvert h_{f,i} - h_{f,j} \rvert}{h_{f,\text{ref}}} \times 100 \le 2\%$ | $\Delta h_{f,\%}$: Desbalance relativo entre ramales ($\%$) | Pérdidas $h_{f,i}$ calculadas para todos los circuitos paralelos. **Ver análisis del denominador ambiguo en Sección 3.4.** | `FUENTE/PDF` + `SUPUESTO` *(DENOMINADOR)* |
| **10. Selección de Bomba de Recirculación** | Caudal total de recirculación $Q_{\text{REC,total}}$ (a $\Delta T_{\text{máx}} = 10\text{ }^\circ\text{F}$) y pérdida de carga $h_f$ | `DSTF-03-04.pdf` p. 49 (*Cálculo y selección de la bomba de recirculación*) | $Q_{\text{REC}}$ en $\text{L/s}$ o $\text{m}^3/\text{h}$;<br>$H_{\text{bomba}}$ en $\text{m.c.a.}$ | Criterio literal p. 49:<br>$H_{\text{bomba}} = h_{f,\text{circuito de retorno}}$<br>*(Ver Nota 3.5 sobre lazo completo ida + retorno)* | Punto de operación $(Q_{\text{REC,total}}, H_{\text{bomba}})$ y modelo de circulador | Curva característica $H\text{–}Q$ del fabricante (ej. serie circuladores rotor húmedo p. 49, verificando frecuencia eléctrica local $60\text{ Hz}$ vs. $50\text{ Hz}$). | `FUENTE/PDF` + `PENDIENTE` |

---

## 3. AUDITORÍA TÉCNICA Y NOTAS CRÍTICAS PARA IMPLEMENTACIÓN EN EXCEL

### 3.1. Ambigüedad Crítica en la Tabla de la Página 35 (Unidades y Magnitudes)
* **Hallazgo literal:** El encabezado de la tabla en la página 35 establece textualmente: *"Demanda de agua caliente sanitaria en lts/seg calculado a $60\text{ }^\circ\text{C}$"*, seguido de un *"Factor de demanda"* ($0.25$ a $0.40$) y un *"Factor de capacidad de almacenamiento"* ($0.50$ a $2.00$).
* **Evidencia de inconsistencia física:** Los valores tabulados (ej. *Baño* = $300$ a $850$, *Tinas* = $75$ a $110$, *Lavadora* = $80$ a $100$, *Fregador* = $38$ a $75$, *Lavamanos privado* = $8$) son físicamente imposibles en $\text{litros/segundo}$ ($850\text{ L/s} = 3\,060\text{ m}^3/\text{h}$ para un solo baño). En la metodología clásica de dimensionamiento de acumuladores y calentadores (ASHRAE / tablas de consumo horario por aparato), estos números corresponden a **litros por hora ($\text{L/h}$)** (o su equivalente numérico aproximado en $\text{gal/h}$ en tablas imperiales). Además, la presencia del *Factor de capacidad de almacenamiento* (en horas, ej. $0.50\text{ h}$ a $2.00\text{ h}$) solo es dimensionalmente coherente si multiplica a un caudal horario ($\text{L/h} \times \text{h} = \text{L}$).
* **Regla para Excel:** **No utilizar la tabla de la p. 35 como caudal instantáneo en $\text{L/s}$ ni para dimensionar diámetros de tuberías.** Para diámetros de tuberías de suministro de ACS debe emplearse exclusivamente el método de $\text{UA}_{\text{AC}}$ (p. 37) + Curvas de Hunter (pp. 38–39). Si se usa la p. 35 para volumen de tanque acumulador, debe documentarse explícitamente el `SUPUESTO` de interpretación horaria ($\text{L/h}$).
* **Nota adicional en p. 34:** En la tabla de dotación diaria (p. 34), la equivalencia entre Galones y Litros varía dentro de la misma tabla: en *Residencia*, *Hospitales (todos los servicios)* y *Hoteles (con lavandería)* se imprime $32.7\text{ Gal. }(120\text{ L})$ ($120 / 32.7 = 3.670\text{ L/Gal}$), mientras que en *Apartamentos* se imprime $42.0\text{ Gal. }(159.5\text{ L})$ ($159.5 / 42.0 = 3.798\text{ L/Gal}$, cercano al factor estándar $3.785\text{ L/Gal}$). En Excel debe fijarse una sola unidad base ($\text{L/día}$ o $\text{Gal/día}$) sin mezclar columnas.

### 3.2. Condiciones de Validez de Pérdidas Térmicas (Pág. 47) y Temperaturas (Págs. 36 y 45)
* La tabla de pérdidas lineales de la p. 47 ($\text{Btu/h}\cdot\text{pie}$) está fijada estrictamente para:
  $$T_{\text{agua}} = 140\text{ }^\circ\text{F} \quad \text{y} \quad T_{\text{aire}} = 70\text{ }^\circ\text{F} \implies \Delta T_{\text{amb,ref}} = 70\text{ }^\circ\text{F}$$
* **Desviación respecto a p. 45:** La p. 45 indica $T_{\text{suministro}} = 160\text{ }^\circ\text{F}$ para aplicaciones domésticas (con $\Delta T_{\text{circuito}} = 10\text{ }^\circ\text{F}$, temperatura media del agua $\bar{T}_{\text{agua}} = 155\text{ }^\circ\text{F}$). Además, en clima tropical (Panamá, $T_{\text{aire}} \approx 75\text{–}85\text{ }^\circ\text{F}$), $\Delta T_{\text{amb}}$ difiere de $70\text{ }^\circ\text{F}$. Si el libro de Excel aplica directamente la tabla de la p. 47, debe marcarse `FUENTE/PDF` ($140\text{ }^\circ\text{F} / 70\text{ }^\circ\text{F}$); si se escala linealmente por $\Delta T_{\text{amb}}$, debe marcarse explícitamente como `INFERENCIA / SUPUESTO`.
* **Permutación de columnas en tabla p. 47:** En el bloque *"Sin aislamiento"*, los valores de las filas $1\frac{1}{4}\text{"}$, $1\frac{1}{2}\text{"}$, $3\text{"}$ y $4\text{"}$ presentan intercambio visual entre columnas (*latón/cobre* vs. *cobre tipo L* vs. *acero galvanizado*). En Excel se debe auditar qué columna corresponde al material real del CAD (cobre vs. CPVC/galvanizado; nótese que la tabla p. 47 no incluye columna específica para CPVC sin aislar, por lo que para CPVC aislado se usa la columna *"Aislado (Todos los tipos de tuberías)"* o se declara `SUPUESTO`).

### 3.3. Verificación Dimensional de $Q_{\text{REC}} = M / \rho_{H_2O}$ y el Factor $3600$ (Pág. 46)
En la página 46, el profesor escribe literalmente:
$$Q_C = M \cdot C_p \cdot (T_E - T_S)$$
$$Q_{\text{REC.}} = \frac{M}{\rho_{H_2O}}$$
con las siguientes unidades declaradas al pie de la ecuación:
* $Q_c$: Flujo de calor en $\text{Btu/h}$
* $M$: Flujo másico en $\text{lbm/h}$
* $C_p = 1$ (implícitamente $\text{Btu}/(\text{lbm}\cdot^\circ\text{F})$)
* $T_E, T_S$: Temperaturas en $^\circ\text{F}$
* $Q_{\text{REC}}$: Caudal de recirculación en $\text{ltr/s}$
* $\rho_{H_2O}$: Densidad absoluta; $2.204\text{ lbm/l}$

**Análisis dimensional paso a paso:**
1. **Despeje de $M$:**
   $$M = \frac{Q_C\text{ [Btu/h]}}{1\text{ [Btu/(lbm}\cdot^\circ\text{F)]} \times 10\text{ [}^\circ\text{F]}} = \frac{Q_C}{10}\text{ }\left[\frac{\text{lbm}}{\text{h}}\right]$$
2. **Sustitución literal en $M / \rho_{H_2O}$:**
   $$\frac{M}{\rho_{H_2O}} = \frac{M\text{ [lbm/h]}}{2.204\text{ [lbm/L]}} = \frac{M}{2.204}\text{ }\left[\frac{\text{L}}{\text{h}}\right]$$
   El cociente $M / \rho_{H_2O}$ tiene dimensiones de **litros por hora ($\text{L/h}$)**, **NO de litros por segundo ($\text{ltr/s}$)**.
3. **Necesidad del factor $3600$:**
   Dado que $1\text{ hora} = 3600\text{ segundos}$, omitir el divisor $3600$ sobredimensiona el caudal volumétrico en $\text{L/s}$ por un factor de **$3600\times$** (lo cual haría colapsar el cálculo de velocidades y pérdidas por fricción $h_f \propto Q^{1.852}$ por un factor de $3600^{1.852} \approx 3.87 \times 10^6$).
   Por lo tanto, en Excel:
   * Columna intermedia literal: $Q_{\text{REC,h}}\text{ [L/h]} = \frac{M}{\rho_{H_2O}}$ (`FUENTE/PDF`)
   * Columna de conversión dimensional: $Q_{\text{REC,s}}\text{ [L/s]} = \frac{M}{\rho_{H_2O} \times 3600}$ (`INFERENCIA`)
   * Columna para Hazen-Williams (p. 24): $Q_{\text{REC,m}^3/\text{s}}\text{ [m}^3/\text{s]} = \frac{Q_{\text{REC,s}}}{1000} = \frac{M}{\rho_{H_2O} \times 3\,600\,000}$ (`INFERENCIA`)

### 3.4. Ambigüedad del Denominador en el Criterio de Balance del $2\%$ (Pág. 48)
* **Texto literal en p. 48:** *"El objetivo principal del diseño de los sistemas de recirculación es el balance térmico e hidráulico del sistema. Este último se logra cuando las pérdidas por fricción de cada ramal se aproximen, con una diferencia menor o igual a un $2\%$."*
* **Ambigüedad matemática:** El texto no especifica algebraicamente qué pérdida de carga constituye el **denominador** ($h_{f,\text{ref}}$) respecto al cual se calcula el porcentaje de diferencia entre dos ramales $i$ y $j$ (o entre un ramal $i$ y el ramal crítico/índice). Existen tres formulaciones posibles en hojas de cálculo:
  1. **Respecto al ramal de mayor pérdida (ramal índice o crítico, $h_{f,\text{máx}}$):**
     $$\varepsilon_1 = \frac{h_{f,\text{máx}} - h_{f,i}}{h_{f,\text{máx}}} \le 0.02$$
  2. **Respecto al ramal de menor pérdida ($h_{f,\text{mín}}$):**
     $$\varepsilon_2 = \frac{h_{f,\text{máx}} - h_{f,\text{mín}}}{h_{f,\text{mín}}} \le 0.02$$
  3. **Respecto al promedio de los ramales ($\bar{h}_f$):**
     $$\varepsilon_3 = \frac{\lvert h_{f,i} - \bar{h}_f \rvert}{\bar{h}_f} \le 0.02$$
* **Regla para Excel:** Declarar explícitamente como `SUPUESTO` la fórmula elegida (se recomienda normalizar contra el ramal índice/crítico $h_{f,\text{máx}}$, es decir, $\frac{h_{f,\text{máx}} - h_{f,i}}{h_{f,\text{máx}}} \le 2\%$, indicando que el ajuste fino se ejecuta mediante la *Unidad de balance* mostrada en la p. 45 o mediante retorno invertido ilustrado en la p. 51).

### 3.5. Criterio de Altura Dinámica de la Bomba de Recirculación (Pág. 49)
* **Texto literal en p. 49:**
  * *"Caudal considerando una caída de temperatura máxima de $10\text{ }^\circ\text{F}$"*
  * *"Energía necesaria para compensar únicamente la pérdida de carga del circuito de retorno."*
* **Nota técnica para Excel:** En un circuito cerrado de recirculación, la bomba debe vencer las pérdidas por fricción de **todo el lazo cerrado más desfavorable** desde la descarga de la bomba hasta su succión (es decir, $h_{f,\text{lazo}} = h_{f,\text{suministro (ruta crítica)}} + h_{f,\text{ramal}} + h_{f,\text{retorno}}$, más la pérdida de carga de la válvula de balanceo y válvula de retención). Si en Excel se calcula estrictamente la fórmula literal del profesor ($H_{\text{bomba}} = h_{f,\text{retorno}}$), debe documentarse junto a la suma del lazo completo ($H_{\text{bomba,lazo}} = h_{f,\text{ida}} + h_{f,\text{retorno}}$) para evitar subdimensionar la cabeza dinámica de la bomba circuladora.

---

## 4. SECCIÓN EXTERNA SEPARADA: REFERENCIA IPC / ASHRAE (NO MEZCLAR CON EL MÉTODO DEL CURSO)

> **ADVERTENCIA DE TRAZABILIDAD:** Los parámetros listados a continuación **no pertenecen a `DSTF-03-04.pdf`**. Se incluyen únicamente como marco de contraste externo y **no deben sustituir** los valores de $\text{UA}_{\text{AC}}$ (p. 37) ni las curvas de Hunter del curso (pp. 38–39) en el modelo principal de Excel.

| Concepto | Método del Curso (`DSTF-03-04.pdf`) | Código Externo (IPC / ASHRAE) | Regla de Separación en Excel |
| :--- | :--- | :--- | :--- |
| **Unidades de carga por artefacto** | $\text{UA}_{\text{AC}}$ (p. 37): Lavamanos priv. $= 0.75$, Baño priv. $= 1.50$, Fregador priv. $= 1.50$, Baño púb. $= 3.00$. | **IPC Tabla E103.3(2) (WSFU):** Lavamanos priv. $= 0.75\text{ WSFU}_{\text{AC}}$, Bañera/Ducha priv. $= 1.0\text{ WSFU}_{\text{AC}}$, Fregador priv. $= 1.0\text{ WSFU}_{\text{AC}}$. | Mantener en columnas o pestañas independientes. Nunca sumar $\text{UA}_{\text{AC}}$ con $\text{WSFU}$ ni ingresar $\text{WSFU}$ en las gráficas de pp. 38–39. |
| **Conversión a caudal pico** | Gráficas de Hunter específicas para ACS (pp. 38–39) según 4 tipos de edificios. | **IPC Tabla E103.3(3):** Tabla única de conversión $\text{WSFU} \rightarrow \text{gpm}$ (diseñada originalmente para agua fría / demanda total). | No usar Tabla E103.3(3) del IPC como sustituto silencioso de las curvas de las pp. 38–39. |
| **Longitud máxima de ramal muerto** | $L_{\text{máx}} = 6\text{ m}$ ($\approx 19.7\text{ ft}$) desde el circuito de recirculación (p. 45). | **IPC Sección 607.2:** Máximo $50\text{ ft}$ ($15.24\text{ m}$) de longitud desarrollada (o volumen límite según IPC 2021 Tabla 607.2). | Aplicar el criterio más restrictivo del curso ($6\text{ m}$) en la verificación geométrica CAD. |
| **Control de escaldaduras** | $T_{\text{sum}} = 160\text{ }^\circ\text{F}$ (p. 45) o $140\text{ }^\circ\text{F}$ (p. 36). | **IPC Sección 607.1.2 / ASSE 1017:** Máximo $120\text{ }^\circ\text{F}$ ($49\text{ }^\circ\text{C}$) en punto de uso de aseo humano mediante válvula mezcladora termostática. | Considerar válvula mezcladora a la salida del calentador (esquema conceptual p. 32) como nota de seguridad externa. |