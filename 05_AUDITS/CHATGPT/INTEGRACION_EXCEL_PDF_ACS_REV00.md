# INTEGRACIÓN EXCEL Y MEMORIA PRELIMINAR ACS — REV00

**Fecha:** 2026-12-05  
**Responsable de integración:** ChatGPT  
**Repositorio de referencia:** `josepenalbautp-hue/DSTF_JOSE_PENALBA_2026`  
**HEAD de fuentes consultado:** `7be8536c4d6cdac94a688452f79140f8a50e8188`  
**Estado:** PRELIMINAR — NO APTA PARA CONSTRUCCIÓN

## 1. Resultado de integración

Se prepararon dos archivos fuera del árbol GitHub, disponibles como descargas en la conversación:

| Archivo | Tamaño comprobado | Contenido | Estado GitHub |
|---|---:|---|---|
| `BALANCES_RECIRCULACION_ACS_REV00_INTEGRADO.xlsx` | 111,367 bytes | Libro activo de 11 hojas, fórmulas y QA | Generado; pendiente de copiar al workspace y commit |
| `INFORME_RECIRCULACION_ACS_REV00_PRELIMINAR.pdf` | 130,517 bytes | Memoria preliminar de auditoría y criterios, 13 páginas | Generado; pendiente de copiar al workspace y commit |

**No se registran como archivos existentes en GitHub en esta revisión.** Los archivos deben copiarse desde las descargas del chat a `08_DELIVERABLES/2026-12-05/` y después agregarse mediante un commit local.

## 2. Estructura del Excel

El libro contiene las once hojas requeridas por `PLAN_INTEGRACION_EXCEL_PDF_ACS_REV01.md`:

1. `README_CONTROL`
2. `INPUTS`
3. `FIXTURE_INVENTORY`
4. `DEMAND_WSFU`
5. `DEMAND_UA_AC`
6. `CAD_SEGMENTS`
7. `HEAT_LOSS`
8. `RECIRC_FLOW`
9. `HYDRAULIC_BALANCE`
10. `PUMP_SELECTION`
11. `QA_CHECKS`

Las entradas editables están diferenciadas de las salidas calculadas. El CSV CAD de `main` sigue teniendo únicamente el encabezado de 17 columnas y **cero tramos medidos**; la hoja `CAD_SEGMENTS` es la estructura de captura y no contiene longitudes ni cotas inventadas.

## 3. Criterios separados

- `DEMAND_WSFU`: método externo IPC preliminar, separado de las unidades del curso. Los valores consignados para el inventario actual son 30 WSFU caliente, 30 WSFU fría y 42 WSFU totales. No se convierten directamente a L/s ni a caudal de recirculación. La aplicabilidad local del IPC no está confirmada en este proyecto.
- `DEMAND_UA_AC`: método DSTF-03-04 p.37. Los 20 lavamanos privados preliminares equivalen aritméticamente a 15 UA_AC solo si su uso privado se confirma. La diapositiva no contiene una fila explícita para ducha; las 20 duchas autorizadas por A-ACS-002 no reciben UA_AC por analogía.
- `HEAT_LOSS`: aplica la tabla de DSTF-03-04 p.47 para agua a 140 °F y ambiente a 70 °F, eligiendo DN, material y aislamiento. Las pérdidas del edificio quedan pendientes hasta importar longitudes reales y definir el alcance de la suma (suministro, retorno o ambos).
- `RECIRC_FLOW`: usa (M=Q_c/(C_p\Delta T)) y (Q_{rec}=M/(2.204\times3600)) en L/s. El (Delta T) de diseño permanece vacío; 10 °F es el límite de p.49, no un valor automáticamente adoptado.
- `HYDRAULIC_BALANCE`: prepara Hazen-Williams con diámetro interior, coeficiente y longitud equivalente. La topología, reparto de Qrec, accesorios y criterio del denominador para el 2 % siguen pendientes.
- `PUMP_SELECTION`: no selecciona marca, modelo ni potencia. La selección exige Qrec real, pérdida de carga del retorno y curva Q-H del fabricante.

## 4. QA y pruebas

Se realizó un escaneo de errores de fórmulas (`#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`): **0 coincidencias**.

La hoja `QA_CHECKS` contiene pruebas unitarias etiquetadas `TEST`, separadas de datos del edificio. Entre ellas:
- (M=1000\;lbm/h\) → (Q_{rec}\approx0.1260\;L/s).
- (Q_c=1000\;Btu/h\), (Delta T=10\;°F\) → (M=100\;lbm/h) y (Q_{rec}\approx0.01260\;L/s).
- (1\;m=3.28084\;ft).
- Caso de pérdida térmica aislada sintética: DN 3/4, (q=17\;Btu/(h\cdot ft)), (L=1\;m) → (Q_{c,i}\approx55.77\;Btu/h).

Además, se ejecutó una prueba temporal de extremo a extremo (pérdida térmica → flujo másico → caudal de recirculación → Hazen-Williams) en una copia temporal. Esa fila sintética **no se conservó** en el libro de entrega. No se han usado sus resultados como resultados del edificio.

## 5. Estado de evidencia y bloqueos

| Entrada / producto | Estado al corte |
|---|---|
| DWG REV03_ACS validado | No existe |
| Planos PDF ACS por nivel | No existen |
| CSV de tramos medidos | 0 filas |
| Inventario de 46 registros | Preliminar; PDF/DWG y asociación recinto-habitación sin reconciliar completamente |
| Auditoría Gemini de la fuente | Disponible; se conserva la anomalía de transcripción de p.47 frente a la lectura visual de la página original |
| Revisión Grok | Disponible; no es certificación normativa |
| Checklist Claude Auxiliar 3 | Disponible; QA preparatorio, sin balances de proyecto |
| Informe de Claude Auxiliar 1 `AUDIT_CLAUDE_INVENTORY_REV01.md` | No localizado en `main`; su orden sí existe |
| Auditoría gráfica Claude Principal | Disponible en `AUDIT_CLAUDE_CAD_GRAPHICS_REV01.md` |
| Balances térmicos/hidráulicos del edificio | Pendientes |
| Selección de bomba | Pendiente |

El archivo `CHECKLIST_QA_BALANCES_ACS_REV00.md` corresponde a **Claude Auxiliar 3**, según el campo `ORDEN_CLAUDE_AUX3_QA_BALANCES_REV00.md`; no debe atribuirse al Claude Principal.

## 6. Estado del PDF

El PDF de 13 páginas se titula **Memoria preliminar de auditoría, criterios y preparación de cálculo**. Todas las páginas llevan la identificación **PRELIMINAR / NO APTA PARA CONSTRUCCIÓN**. Documenta alcance, datos, inventario, método, criterios térmicos e hidráulicos, limitaciones, trazabilidad al libro y próximos pasos. No es un informe final de resultados ni acredita una instalación ejecutada.

## 7. Criterio de cierre

No retirar la condición preliminar hasta completar:
1. Conciliación de DWG y seis PDF REV02 y decisión documentada de base.
2. Creación y validación de DWG REV03_ACS, plantas e isométrico.
3. CSV con segmentos medidos, nodos, cotas, accesorios, material y aislamiento.
4. Reconciliación del inventario de terminales.
5. Definición de (Delta T), nodos (T_E/T_S), alcance de (Q_c), topología y criterio del 2 %.
6. QA independiente de los cálculos y selección contra una curva real de bomba.

**Avance global DSTF: 30%.** La generación del libro y de la memoria preliminar mejora la preparación del entregable, pero no sustituye CAD medido ni balances reales.
