# ASSUMPTIONS REGISTER — DSTF 2026

Corte: 2026-12-05. "Autorizado por diseñador" no significa "verificado en CAD" ni "validado por el profesor".

| ID | Supuesto / condición | Valor o alcance | Estado | Efecto | Evidencia / cierre requerido |
|---|---|---|---|---|---|
| A-ACS-001 | Clasificación funcional | Hotel / hospedaje | AUTORIZADO POR DISEÑADOR | Criterios de demanda y ACS | Confirmar clase/servicio aplicable en DSTF-03-04 p.34 y p.36 |
| A-ACS-002 | Duchas habitaciones | 20 (10 en Segundo y 10 en Tercero) | AUTORIZADO; NO VERIFICADO EN CAD | Se incluyen en AF, ACS y sistema objetivo de recirculación | Dibujar en copia CAD con etiqueta de supuesto. Definir caudal/unidad con fuente aprobada |
| A-ACS-003 | Lavamanos habitaciones | 20 (10 por piso) | CONTEO CAD; USO PRIVADO INFERIDO | Puntos candidatos de ACS | p.37: lavamanos privado 0.75 UA_AC. Subtotal condicional: 15 UA_AC |
| A-ACS-004 | Ocupación | Personas por habitación no definidas | PENDIENTE | Impide demanda diaria por persona y almacenamiento | Confirmar ocupación de diseño |
| A-ACS-005 | Clase hotelera/servicios | No se seleccionó hotel con lavandería, segunda clase o tercera clase | PENDIENTE | Cambia dotación diaria | Confirmar clase y si hay lavandería hotelera |
| A-ACS-006 | Temperatura de calentador/servicio | No adoptada | PENDIENTE | Cambia balance térmico | p.36: hotel aseo humano 140–150 °F / servicio 130–140 °F; hotel lavandería y cocina 180 °F |
| A-ACS-007 | Caída de temperatura recirculación | Máximo 10 °F según p.49 | CRITERIO DEL CURSO | Qrec | Verificar en cada circuito |
| A-ACS-008 | Pérdida térmica tabulada | Agua 140 °F, aire 70 °F | CONDICIÓN DE TABLA | Pérdidas por tramo | p.47; documentar material/aislamiento real |
| A-ACS-009 | Unidades para duchas | No asignadas | PENDIENTE | Impide UA_AC formal para ducha | p.37 no tiene fila ducha; no usar fila "Baño" por analogía |
| A-ACS-010 | Tabla de demanda p.35 | No se usan cifras como caudales todavía | BLOQUEO POR UNIDADES | Demanda por artefacto | Cabecera dice L/s a 60 °C; aclarar significado y periodo |
| A-ACS-011 | Topología de recirculación | Se definirá después del dibujo | PENDIENTE DE CAD | Longitudes y pérdidas | Planta, isométrico y tabla de tramos |
| A-ACS-012 | Ubicación de calentador/bomba | No identificada | PENDIENTE | Impide cerrar circuito | Confirmar cuarto técnico/ubicación |

## Gestión
- Supuestos deben aparecer como tales en CAD, Excel e informe.
- No transformar un supuesto en hecho por repetirlo en un entregable.
- Registrar cada cambio en DESIGN_DECISIONS.md.
