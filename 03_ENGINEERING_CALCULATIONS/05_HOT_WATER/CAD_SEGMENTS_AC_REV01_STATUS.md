# CAD_SEGMENTS_AC_REV01 — ESTADO DEL ARCHIVO

**Estado:** PLANTILLA DE ESTRUCTURA — SIN TRAMOS MEDIDOS  
**Fecha:** 2026-12-05  
**Archivo CSV:** \`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01.csv\`

Este archivo se creó para establecer el esquema de importación y permitir que Claude Auxiliar 3 prepare la lista de control de QA. Contiene únicamente el encabezado; tiene **0 registros de tramos**.

## No es un levantamiento CAD

No se ha dibujado la red de suministro o retorno ACS en REV03. Por tanto, aún no existen mediciones aceptadas de:
- longitud de cada segmento;
- cotas inicial y final;
- nodos y conectividad;
- accesorios por tramo;
- diámetro/material/aislamiento seleccionados.

No completar las columnas con valores estimados ni con longitudes calculadas a partir de coordenadas de lavamanos o camas. Las coordenadas de terminales no constituyen recorridos de tubería.

## Estado de uso

| Actividad | ¿Puede ejecutarse con este archivo? |
|---|---|
| Revisar el esquema de columnas y tipos de datos | Sí |
| Crear checklist QA y validaciones | Sí |
| Probar el importador con datos sintéticos etiquetados TEST en una copia | Sí |
| Calcular pérdidas térmicas reales | No |
| Calcular caudal real de recirculación | No |
| Balancear ramales | No |
| Calcular pérdidas hidráulicas y bomba | No |

## Condición para convertirlo en CSV de ingeniería

Autodesk/operador CAD debe entregar un DWG autorizado REV03_ACS con suministro y retorno trazados, y exportar al menos un registro por tramo. Cada longitud debe ser medida desde la geometría del dibujo, con unidades y cotas comprobadas.

Al recibir esos registros, crear una nueva revisión del CSV o actualizar REV01 con trazabilidad y revisión documentada. No borrar el estado actual de plantilla.
