# ASSUMPTIONS REGISTER — DSTF 2026

Corte: 2026-12-05. "Autorizado por diseñador" no significa "verificado en CAD" ni "validado por el profesor".

| ID | Supuesto / condición | Valor o alcance | Estado | Efecto | Evidencia / cierre requerido |
|---|---|---|---|---|---|
| A-ACS-001 | Clasificación funcional | Hotel / hospedaje | AUTORIZADO POR DISEÑADOR | Criterios de demanda y ACS | Confirmar clase/servicio aplicable en DSTF-03-04 p.34 |
| A-ACS-002 | Duchas habitaciones | 20 (10 en Segundo y 10 en Tercero) | AUTORIZADO; NO VERIFICADO EN CAD | Se incluyen en AF, ACS y sistema objetivo de recirculación. B08 de ambas plantas no presenta zona húmeda visible; la posición física de esas dos duchas no se asigna. | Mantener schedule de 20 supuestos; no colocar coordenadas de ducha sin confirmación funcional/arquitectónica |
| A-ACS-002B | Factor externo para dimensionamiento preliminar de ramales de duchas | IPC 2024 Appendix E Table E103.3(2), ducha privada: 1.0 WSFU hot, 1.0 WSFU cold y 1.4 WSFU total por cabezal. Para 20 duchas: 20 hot WSFU, 20 cold WSFU, 28 total WSFU | CRITERIO EXTERNO PRELIMINAR AUTORIZADO POR DISEÑADOR; APLICABILIDAD LOCAL NO CONFIRMADA | Permite una corrida preliminar de demanda para dimensionamiento de ramales, mediante el método IPC completo | No mezclar con UA_AC de DSTF-03-04. Confirmar con profesor/autoridad qué norma/edición aplica en Panamá. WSFU no equivale a L/s ni a caudal de recirculación |
| A-ACS-003 | Lavamanos habitaciones | 18 asociados a recintos de habitación (9 por piso); 2 LAV-2 B08 excluidos como candidatos | CONTEO CAD-DXF/PDF PRELIMINAR; USO PRIVADO INFERIDO PARA 18; B08 NO PRIVADO CONFIRMADO | Puntos candidatos de ACS; B08 no entra al subtotal privado | DSTF-03-04 p.37: lavamanos privado 0.75 UA_AC; subtotal condicional 18 × 0.75 = 13.5 UA_AC. En IPC, lavamanos privado = 0.5 hot, 0.5 cold, 0.7 total WSFU. Confirmar uso privado y conexión; mantener metodologías separadas |
| A-ACS-004 | Ocupación | Personas por habitación no definidas | PENDIENTE | Impide demanda diaria por persona y almacenamiento | Confirmar ocupación de diseño |
| A-ACS-005 | Clase hotelera/servicios | No se seleccionó hotel con lavandería, segunda clase o tercera clase | PENDIENTE | Cambia dotación diaria | Confirmar clase y si hay lavandería hotelera |
| A-ACS-006 | Temperatura de calentador/servicio | Escenario base preliminar: calentador 140–150 °F; servicio 130–140 °F | ESCENARIO BASE PRELIMINAR AUTORIZADO POR DISEÑADOR | Base del balance térmico inicial | DSTF-03-04 p.36, hotel para aseo humano. No adoptar 180 °F sin confirmar proceso hotelero de lavandería/cocina. Si un equipo local exige sanitización a temperatura superior, evaluar booster dedicado |
| A-ACS-007 | Caída de temperatura recirculación | Máximo 10 °F según p.49 | CRITERIO DEL CURSO | Qrec | Verificar en cada circuito |
| A-ACS-008 | Pérdida térmica tabulada | Agua 140 °F, aire 70 °F | CONDICIÓN DE TABLA | Pérdidas por tramo | p.47; documentar material/aislamiento real |
| A-ACS-009 | Unidades de curso para duchas | No asignadas en DSTF-03-04 p.37 | PENDIENTE EN METODOLOGÍA DEL CURSO | Impide UA_AC formal de ducha | No usar fila "Baño" por analogía. Mantener IPC WSFU en columna/metodología independiente |
| A-ACS-010 | Tabla de demanda p.35 | No se usan cifras como caudales todavía | BLOQUEO POR UNIDADES | Demanda por artefacto | Cabecera dice L/s a 60 °C; aclarar significado y periodo |
| A-ACS-011 | Topología de recirculación | Se definirá después del dibujo | PENDIENTE DE CAD | Longitudes y pérdidas | Planta, isométrico y tabla de tramos |
| A-ACS-012 | Ubicación de calentador/bomba | No identificada | PENDIENTE | Impide cerrar circuito | Confirmar cuarto técnico/ubicación |
| A-ACS-013 | Conteo LAV-2 del segundo piso en auditoría Autodesk | Autodesk REV01 reporta 10 handles únicos; 30F3 corresponde a una sola entidad y la repetición anterior fue un error de transcripción | RESUELTA EN INFORME AUTODESK REV01; NO EQUIVALE A RECONCILIACIÓN DWG–PDF | Evita sobreconteo del inventario preliminar | Evidencia reportada: AUDIT_CAD_ACS_REV01 §§1.4–1.5; la asignación recinto–habitación y la equivalencia MCP_TEST–PDF REV02 siguen pendientes |
| A-ACS-014 | LAV-2 en baños de Ground y First | Handles 330D (Ground, baño accesible) y 302C (First, baño pequeño noroeste) | CANDIDATOS ACS; NO INCLUIDOS EN DEMANDA | Evita omitir puntos potenciales del inventario mientras se confirma su servicio | Añadidos en INVENTARIO_PUNTOS_AC.csv como CANDIDATO_NO_INCLUIDO; confirmar uso real, si requieren ACS y conexión de retorno antes de incorporarlos al balance |

## Gestión
- Supuestos deben aparecer como tales en CAD, Excel e informe.
- No transformar un supuesto en hecho por repetirlo en un entregable.
- No sumar WSFU con UA_AC. Elegir una metodología consistente para cada cálculo.
- WSFU es carga de dimensionamiento; no es caudal térmico de recirculación.
- Registrar cada cambio en DESIGN_DECISIONS.md.
