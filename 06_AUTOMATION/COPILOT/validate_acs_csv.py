from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


INVENTORY_FILE = Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/INVENTARIO_PUNTOS_AC.csv")
SEGMENT_FILES = (
    Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV00.csv"),
    Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01.csv"),
)
BALANCE_FILE = Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BALANCES_RECIRCULACION_REV00.xlsx")

INVENTORY_HEADERS = (
    "ID",
    "Planta",
    "Recinto",
    "Artefacto",
    "Cantidad",
    "AF",
    "AC",
    "Recirculacion",
    "UA_AC_unidad",
    "UA_AC_total",
    "Estado",
    "Nota",
)
SEGMENT_HEADERS = (
    "ID_Tramo",
    "Planta",
    "Loop_ID",
    "Nodo_Inicial",
    "Nodo_Final",
    "Sistema",
    "Longitud_real_m",
    "Cota_inicial_m",
    "Cota_final_m",
    "Accesorios",
    "Diametro_nominal_pulg",
    "Diametro_interior_mm",
    "Material",
    "Coef_HazenWilliams_C",
    "Aislamiento",
    "Observacion",
    "Estado",
)

PACKAGE_REFERENCES = (
    Path(".github/copilot-instructions.md"),
    Path("05_AUDITS/WORK_ORDERS/00_COORDINACION_MULTI_IA_REV01.md"),
    Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/README.md"),
    INVENTORY_FILE,
    *SEGMENT_FILES,
    Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/CAD_SEGMENTS_AC_REV01_STATUS.md"),
    Path("03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BASE_DISENO_AGUA_CALIENTE.md"),
    Path("07_PROJECT_DOCUMENTATION/ASSUMPTIONS_REGISTER.md"),
    Path("07_PROJECT_DOCUMENTATION/DESIGN_DECISIONS.md"),
    Path("05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV01.md"),
    Path("05_AUDITS/AUTODESK ASSISTANT/AUDIT_CAD_ACS_REV02.md"),
    Path("05_AUDITS/AUTODESK ASSISTANT/COMPARACION_DWG_REV02_REV01.md"),
    Path("02_EXPORTACIONES/PDF/BASEMENT_FLOOR_PLAN_REV02.pdf"),
    Path("02_EXPORTACIONES/PDF/GROUND_FLOOR_PLAN_REV02.pdf"),
    Path("02_EXPORTACIONES/PDF/FIRST_FLOOR_PLAN_REV02.pdf"),
    Path("02_EXPORTACIONES/PDF/SECOND_FLOOR_PLAN_REV02.pdf"),
    Path("02_EXPORTACIONES/PDF/THIRD_FLOOR_PLAN_REV02.pdf"),
    Path("02_EXPORTACIONES/PDF/ROOF_FLOOR_PLAN_REV02.pdf"),
)


def _issue(severity: str, code: str, message: str, **details: object) -> dict:
    return {
        "severity": severity,
        "code": code,
        "message": message,
        **details,
    }


def _text(value: object) -> str:
    return "" if value is None else str(value).strip()


def _number(value: object) -> float | None:
    text = _text(value)
    if not text:
        return None
    try:
        number = float(text)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _classification(status: object) -> str | None:
    value = _text(status).upper()
    if "CAD_VERIFICADO" in value:
        return "CAD_VERIFICADO"
    if "SUPUESTO" in value:
        return "SUPUESTO"
    if any(token in value for token in ("PENDIENTE", "CANDIDATO", "PRELIMINAR", "INFERIDO")):
        return "PENDIENTE"
    return None


def _check_headers(headers: list[str], required: tuple[str, ...]) -> list[dict]:
    issues = []
    counts = Counter(headers)
    for header, count in counts.items():
        if count > 1:
            issues.append(
                _issue("ERROR", "DUPLICATE_HEADER", "Encabezado repetido.", header=header, count=count)
            )
    missing = [header for header in required if header not in headers]
    if missing:
        issues.append(
            _issue("ERROR", "MISSING_HEADERS", "Faltan encabezados requeridos.", headers=missing)
        )
    return issues


def _check_unique_values(
    headers: list[str], rows: list[dict], column: str, label: str
) -> list[dict]:
    if column not in headers:
        return []
    locations: dict[str, list[int]] = defaultdict(list)
    issues = []
    for row_number, row in enumerate(rows, start=2):
        value = _text(row.get(column))
        if not value:
            issues.append(
                _issue(
                    "ERROR",
                    f"EMPTY_{label.upper()}",
                    f"El campo {column} está vacío.",
                    row=row_number,
                    column=column,
                )
            )
        else:
            locations[value].append(row_number)
    for value, row_numbers in locations.items():
        if len(row_numbers) > 1:
            issues.append(
                _issue(
                    "ERROR",
                    f"DUPLICATE_{label.upper()}",
                    f"{column} aparece más de una vez; no se eliminó ninguna fila.",
                    value=value,
                    rows=row_numbers,
                )
            )
    return issues


def _audit_handles(headers: list[str], rows: list[dict]) -> dict:
    handle_columns = [
        header
        for header in headers
        if _text(header).casefold() in {"handle", "cad_handle", "handle_id"}
    ]
    if not handle_columns:
        return {
            "status": "NO_DISPONIBLE",
            "columns": [],
            "duplicates": [],
            "note": "El CSV no contiene columna Handle; no se infieren handles.",
        }

    duplicates = []
    for column in handle_columns:
        locations: dict[str, list[int]] = defaultdict(list)
        for row_number, row in enumerate(rows, start=2):
            handle = _text(row.get(column))
            if handle:
                locations[handle].append(row_number)
        for handle, row_numbers in locations.items():
            if len(row_numbers) > 1:
                duplicates.append(
                    {"column": column, "handle": handle, "rows": row_numbers}
                )
    return {
        "status": "DUPLICATES_FOUND" if duplicates else "NO_DUPLICATES",
        "columns": handle_columns,
        "duplicates": duplicates,
        "note": "Solo se reportan duplicados; no se elimina ni combina ninguna fila.",
    }


def _check_handle_findings(handle_audit: dict) -> list[dict]:
    return [
        _issue(
            "ERROR",
            "DUPLICATE_HANDLE",
            "Handle repetido; se conservan todas las filas para revisión.",
            **duplicate,
        )
        for duplicate in handle_audit["duplicates"]
    ]


def _validate_binary_fields(rows: list[dict], fields: tuple[str, ...]) -> list[dict]:
    allowed = {"SI", "NO", "PENDIENTE", "CANDIDATO"}
    issues = []
    for row_number, row in enumerate(rows, start=2):
        for field in fields:
            value = _text(row.get(field)).upper()
            if not value:
                issues.append(
                    _issue(
                        "WARNING",
                        "UNSPECIFIED_FLAG",
                        f"{field} no está suministrado; se conserva como vacío, no como cero.",
                        row=row_number,
                        column=field,
                    )
                )
            elif value not in allowed:
                issues.append(
                    _issue(
                        "ERROR",
                        "INVALID_FLAG",
                        f"Valor no reconocido en {field}.",
                        row=row_number,
                        column=field,
                        value=value,
                        allowed=sorted(allowed),
                    )
                )
    return issues


def validate_inventory(headers: list[str], rows: list[dict]) -> dict:
    issues = _check_headers(headers, INVENTORY_HEADERS)
    issues.extend(_check_unique_values(headers, rows, "ID", "id"))
    handle_audit = _audit_handles(headers, rows)
    issues.extend(_check_handle_findings(handle_audit))

    if all(field in headers for field in ("AF", "AC", "Recirculacion")):
        issues.extend(_validate_binary_fields(rows, ("AF", "AC", "Recirculacion")))

    classification_counts: Counter = Counter()
    shower_rows = []
    for row_number, row in enumerate(rows, start=2):
        status = _classification(row.get("Estado"))
        if status is None:
            issues.append(
                _issue(
                    "ERROR",
                    "INVALID_CLASSIFICATION",
                    "Estado debe poder clasificarse como CAD_VERIFICADO, SUPUESTO o PENDIENTE.",
                    row=row_number,
                    value=_text(row.get("Estado")),
                )
            )
            classification_counts["NO_CLASIFICADO"] += 1
        else:
            classification_counts[status] += 1

        quantity = _number(row.get("Cantidad"))
        if quantity is None or quantity <= 0 or not quantity.is_integer():
            issues.append(
                _issue(
                    "ERROR",
                    "INVALID_QUANTITY",
                    "Cantidad debe ser un entero positivo.",
                    row=row_number,
                    value=_text(row.get("Cantidad")),
                )
            )

        for field in ("UA_AC_unidad", "UA_AC_total"):
            raw_value = _text(row.get(field))
            if raw_value and (_number(raw_value) is None or _number(raw_value) < 0):
                issues.append(
                    _issue(
                        "ERROR",
                        "INVALID_UA_AC",
                        f"{field} debe ser numérico y no negativo cuando se suministre.",
                        row=row_number,
                        column=field,
                        value=raw_value,
                    )
                )

        if _text(row.get("Artefacto")).casefold() == "ducha asumida":
            shower_rows.append((row_number, row, status, quantity))

    shower_total = sum(quantity or 0 for _, _, _, quantity in shower_rows)
    shower_by_floor: Counter = Counter()
    for _, row, _, quantity in shower_rows:
        shower_by_floor[_text(row.get("Planta"))] += quantity or 0
    shower_check = {
        "expected_records": 20,
        "actual_records": len(shower_rows),
        "expected_quantity": 20,
        "actual_quantity": shower_total,
        "quantity_by_floor": dict(shower_by_floor),
        "expected_by_floor": {"Segundo": 10, "Tercero": 10},
        "status": "OK",
    }
    if len(shower_rows) != 20 or shower_total != 20:
        shower_check["status"] = "ERROR"
        issues.append(
            _issue(
                "ERROR",
                "A_ACS_002_SHOWER_COUNT",
                "La cantidad explícita del supuesto A-ACS-002 debe seguir siendo 20.",
                records=len(shower_rows),
                quantity=shower_total,
            )
        )
    if dict(shower_by_floor) != {"Segundo": 10, "Tercero": 10}:
        shower_check["status"] = "ERROR"
        issues.append(
            _issue(
                "ERROR",
                "A_ACS_002_FLOORS",
                "La distribución del supuesto A-ACS-002 debe ser 10 duchas en Segundo y 10 en Tercero.",
                actual=dict(shower_by_floor),
            )
        )

    for row_number, row, status, _ in shower_rows:
        note = _text(row.get("Nota")).casefold()
        no_cad_evidence = any(
            phrase in note
            for phrase in (
                "no hay bloque de ducha verificado",
                "no existe bloque de ducha verificado",
                "sin zona húmeda visible en pdf",
                "sin zona humeda visible en pdf",
                "posición física pendiente",
                "posicion fisica pendiente",
                "no asignar coordenada física de ducha",
                "no asignar coordenada fisica de ducha",
            )
        )
        if (
            status != "SUPUESTO"
            or "A-ACS-002" not in _text(row.get("Nota"))
            or not no_cad_evidence
            or _text(row.get("Estado")) != "SUPUESTO_AUTORIZADO_NO_CAD"
        ):
            shower_check["status"] = "ERROR"
            issues.append(
                _issue(
                    "ERROR",
                    "A_ACS_002_NOT_CAD",
                    "Cada ducha debe conservar A-ACS-002 y estar marcada como supuesto no verificado en CAD.",
                    row=row_number,
                    id=_text(row.get("ID")),
                    state=_text(row.get("Estado")),
                    note=_text(row.get("Nota")),
                )
            )
        if _text(row.get("UA_AC_unidad")) or _text(row.get("UA_AC_total")):
            shower_check["status"] = "ERROR"
            issues.append(
                _issue(
                    "ERROR",
                    "SHOWER_UA_AC_UNASSIGNED",
                    "No asignar UA_AC de curso a duchas sin fila/fuente autorizada.",
                    row=row_number,
                    id=_text(row.get("ID")),
                )
            )

    return {
        "row_count": len(rows),
        "header_status": "OK" if not any(i["code"] in {"DUPLICATE_HEADER", "MISSING_HEADERS"} for i in issues) else "ERROR",
        "classification_counts": dict(classification_counts),
        "handle_audit": handle_audit,
        "A-ACS-002": shower_check,
        "issues": issues,
    }


def validate_segments(
    headers: list[str], rows: list[dict], node_catalog: set[str] | None = None
) -> dict:
    issues = _check_headers(headers, SEGMENT_HEADERS)
    issues.extend(_check_unique_values(headers, rows, "ID_Tramo", "id"))
    handle_audit = _audit_handles(headers, rows)
    issues.extend(_check_handle_findings(handle_audit))
    classification_counts: Counter = Counter()
    node_status = "NO_EVALUABLE_SIN_SEGMENTOS"

    if not rows:
        issues.append(
            _issue(
                "WARNING",
                "NO_MEASURED_SEGMENTS",
                "CSV de plantilla sin registros; no se ejecutan cálculos hidráulicos ni térmicos.",
            )
        )
    else:
        node_status = "NO_VERIFICABLE_SIN_CATALOGO"
        if node_catalog is not None:
            node_status = "VERIFICADO"
        elif rows:
            issues.append(
                _issue(
                    "WARNING",
                    "NODE_CATALOG_NOT_SUPPLIED",
                    "No hay catálogo maestro de nodos; solo se comprobará que los campos de nodo no estén vacíos.",
                )
            )

    for row_number, row in enumerate(rows, start=2):
        for field in ("Nodo_Inicial", "Nodo_Final", "Sistema"):
            if not _text(row.get(field)):
                issues.append(
                    _issue(
                        "ERROR",
                        "EMPTY_SEGMENT_FIELD",
                        f"{field} es obligatorio cuando existe un tramo.",
                        row=row_number,
                        column=field,
                    )
                )

        length = _number(row.get("Longitud_real_m"))
        if length is None or length <= 0:
            issues.append(
                _issue(
                    "ERROR",
                    "INVALID_LENGTH",
                    "Longitud_real_m debe ser numérica y mayor que cero.",
                    row=row_number,
                    value=_text(row.get("Longitud_real_m")),
                )
            )

        for field in ("Cota_inicial_m", "Cota_final_m"):
            if _number(row.get(field)) is None:
                issues.append(
                    _issue(
                        "ERROR",
                        "INVALID_ELEVATION",
                        f"{field} debe ser una elevación numérica finita; puede ser negativa.",
                        row=row_number,
                        column=field,
                        value=_text(row.get(field)),
                    )
                )

        for field in ("Diametro_nominal_pulg", "Diametro_interior_mm", "Coef_HazenWilliams_C"):
            raw_value = _text(row.get(field))
            if raw_value and (_number(raw_value) is None or _number(raw_value) <= 0):
                issues.append(
                    _issue(
                        "ERROR",
                        "INVALID_NUMERIC_INPUT",
                        f"{field} debe ser numérico y mayor que cero cuando se suministre.",
                        row=row_number,
                        column=field,
                        value=raw_value,
                    )
                )

        status = _classification(row.get("Estado"))
        if status is None:
            issues.append(
                _issue(
                    "ERROR",
                    "INVALID_CLASSIFICATION",
                    "Estado debe indicar CAD_VERIFICADO, SUPUESTO o PENDIENTE.",
                    row=row_number,
                    value=_text(row.get("Estado")),
                )
            )
            classification_counts["NO_CLASIFICADO"] += 1
        else:
            classification_counts[status] += 1

        if node_catalog is not None:
            for field in ("Nodo_Inicial", "Nodo_Final"):
                node = _text(row.get(field))
                if node and node not in node_catalog:
                    issues.append(
                        _issue(
                            "ERROR",
                            "UNKNOWN_NODE",
                            "El nodo de tramo no aparece en el catálogo suministrado.",
                            row=row_number,
                            column=field,
                            node=node,
                        )
                    )

    return {
        "row_count": len(rows),
        "header_status": "OK" if not any(i["code"] in {"DUPLICATE_HEADER", "MISSING_HEADERS"} for i in issues) else "ERROR",
        "classification_counts": dict(classification_counts),
        "handle_audit": handle_audit,
        "node_status": node_status,
        "issues": issues,
    }


def _read_csv(path: Path) -> tuple[list[str], list[dict], list[dict]]:
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            headers = reader.fieldnames or []
            rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as error:
        return [], [], [
            _issue(
                "ERROR",
                "CSV_READ_ERROR",
                "No se pudo leer el CSV.",
                path=str(path),
                error=str(error),
            )
        ]

    issues = []
    for row_number, row in enumerate(rows, start=2):
        if None in row:
            issues.append(
                _issue(
                    "ERROR",
                    "EXTRA_CSV_FIELDS",
                    "La fila contiene más campos que los encabezados.",
                    row=row_number,
                    values=row[None],
                )
            )
    return headers, rows, issues


def _load_node_catalog(path: Path) -> tuple[set[str] | None, list[dict]]:
    headers, rows, issues = _read_csv(path)
    if issues:
        return None, issues
    if "ID_Nodo" not in headers:
        return None, [
            _issue(
                "ERROR",
                "NODE_CATALOG_HEADER",
                "El catálogo de nodos debe contener una columna ID_Nodo.",
                path=str(path),
            )
        ]
    issues.extend(_check_unique_values(headers, rows, "ID_Nodo", "node_id"))
    nodes = {_text(row.get("ID_Nodo")) for row in rows if _text(row.get("ID_Nodo"))}
    return nodes, issues


def _file_record(root: Path, relative_path: Path, expected_later: bool = False) -> dict:
    path = root / relative_path
    if not path.is_file():
        return {
            "path": str(relative_path),
            "exists": False,
            "size_bytes": None,
            "status": "NOT_CREATED_EXPECTED" if expected_later else "MISSING",
        }
    return {
        "path": str(relative_path),
        "exists": True,
        "size_bytes": path.stat().st_size,
        "status": "PRESENT",
    }


def audit_project(root: Path, node_catalog: set[str] | None = None) -> dict:
    references = [_file_record(root, path) for path in PACKAGE_REFERENCES]
    balance = _file_record(root, BALANCE_FILE, expected_later=True)
    issues = []
    for record in references:
        if not record["exists"]:
            issues.append(
                _issue(
                    "ERROR",
                    "REFERENCED_FILE_MISSING",
                    "Falta un archivo fuente requerido o citado.",
                    path=record["path"],
                )
            )

    inventory_path = root / INVENTORY_FILE
    inventory_headers, inventory_rows, inventory_read_issues = _read_csv(inventory_path)
    inventory_report = validate_inventory(inventory_headers, inventory_rows)
    inventory_report["issues"] = inventory_read_issues + inventory_report["issues"]
    inventory_report["path"] = str(INVENTORY_FILE)

    segment_reports = []
    for relative_path in SEGMENT_FILES:
        path = root / relative_path
        headers, rows, read_issues = _read_csv(path)
        segment_report = validate_segments(headers, rows, node_catalog)
        segment_report["issues"] = read_issues + segment_report["issues"]
        segment_report["path"] = str(relative_path)
        segment_reports.append(segment_report)

    all_issues = issues + inventory_report["issues"]
    for report in segment_reports:
        all_issues.extend(report["issues"])

    error_count = sum(issue["severity"] == "ERROR" for issue in all_issues)
    warning_count = sum(issue["severity"] == "WARNING" for issue in all_issues)
    status = "ERROR" if error_count else "PENDIENTE" if warning_count else "OK"
    return {
        "repository_root": str(root),
        "referenced_files": references,
        "future_deliverable": balance,
        "inventory": inventory_report,
        "segments": segment_reports,
        "node_catalog_supplied": node_catalog is not None,
        "calculations_executed": False,
        "summary": {
            "status": status,
            "errors": error_count,
            "warnings": warning_count,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Valida estructura y metadatos de CSV del paquete ACS; no calcula hidráulica ni térmica."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Raíz del repositorio (por defecto, se infiere desde este script).",
    )
    parser.add_argument(
        "--nodes-csv",
        type=Path,
        help="Catálogo opcional de nodos con encabezado ID_Nodo para verificar referencias.",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    node_catalog = None
    node_issues = []
    if args.nodes_csv:
        nodes_path = args.nodes_csv if args.nodes_csv.is_absolute() else root / args.nodes_csv
        node_catalog, node_issues = _load_node_catalog(nodes_path)

    report = audit_project(root, node_catalog)
    if node_issues:
        report["summary"]["errors"] += sum(issue["severity"] == "ERROR" for issue in node_issues)
        report["summary"]["warnings"] += sum(issue["severity"] == "WARNING" for issue in node_issues)
        report["node_catalog_issues"] = node_issues
        report["summary"]["status"] = "ERROR" if report["summary"]["errors"] else "PENDIENTE"

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["summary"]["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
