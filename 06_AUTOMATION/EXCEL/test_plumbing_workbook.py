from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import math
import os
from collections import defaultdict
from pathlib import Path

import openpyxl


EXPECTED_SHEETS = [
    "LEEME",
    "INVENTARIO",
    "SAN_RAMAL",
    "SAN_BAJANTES",
    "AGUA_FRIA",
    "TUBERIAS_AF",
    "BOMBEO",
    "TAB_SAN",
    "TAB_AF",
    "FUENTES",
]

SAN_FIXTURES = {
    ("Lavamanos", "Privado"): 1,
    ("Inodoro - Tanque", "Privado"): 3,
    ("Inodoro - Fluxómetro", "Público"): 10,
}
AF_FIXTURES = {
    ("Lavamanos", "Privado"): 0.75,
    ("Inodoro - Tanque", "Privado"): 3,
    ("Inodoro - Fluxómetro", "Público"): 10,
}
SAN_HUNTER_TANK = {
    1: 3.0,
    2: 5.0,
    3: 6.5,
    4: 8.0,
    5: 9.4,
    6: 10.7,
    7: 11.8,
    8: 12.8,
    9: 13.7,
    10: 14.6,
    12: 16.0,
    14: 17.0,
    16: 18.0,
    18: 18.8,
    20: 19.6,
    25: 21.5,
    30: 23.3,
    35: 24.9,
}
AF_HUNTER_TANK = {
    3: 0.12,
    4: 0.46,
    5: 0.23,
    6: 0.25,
    10: 0.34,
}


def col_letter(value: str) -> str:
    return re.sub(r"\d+", "", value)


def normalize_formula(formula: str) -> str:
    formula = re.sub(r"\$?[A-Z]{1,3}\$?[0-9]+", "<REF>", formula, flags=re.I)
    formula = re.sub(r"\s+", "", formula)
    return formula.upper()


def sheet_references(formula: str) -> list[str]:
    return re.findall(r"(?<![A-Z0-9_])([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ0-9_ ]*)!", formula.upper())


def find_formula_variants(ws) -> list[dict]:
    by_column: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for row in ws.iter_rows():
        for cell in row:
            if cell.data_type == "f" and isinstance(cell.value, str):
                by_column[col_letter(cell.coordinate)][normalize_formula(cell.value)].append(cell.coordinate)

    findings = []
    for column, patterns in by_column.items():
        if len(patterns) <= 1:
            continue
        ranked = sorted(patterns.items(), key=lambda item: len(item[1]), reverse=True)
        dominant_cells = ranked[0][1]
        other_cells = [coord for _, coords in ranked[1:] for coord in coords]
        if len(dominant_cells) >= 3 and len(other_cells) <= len(dominant_cells):
            findings.append(
                {
                    "sheet": ws.title,
                    "pattern": ranked[0][0],
                    "cells": (dominant_cells + other_cells)[:30],
                    "count": len(dominant_cells) + len(other_cells),
                }
            )
    return findings


def audit_workbook(path: Path) -> dict:
    wb_formula = openpyxl.load_workbook(path, data_only=False, read_only=True)
    wb_values = openpyxl.load_workbook(path, data_only=True, read_only=True)
    wb_standard = openpyxl.load_workbook(path, data_only=False)

    sheet_names = wb_formula.sheetnames
    findings = []
    formulas = []

    missing_sheets = [name for name in EXPECTED_SHEETS if name not in sheet_names]
    if missing_sheets:
        findings.append(
            {
                "severity": "ALTO",
                "sheet": "<libro>",
                "cell": "-",
                "finding": "Faltan hojas esperadas",
                "evidence": ", ".join(missing_sheets),
            }
        )

    for ws in wb_formula.worksheets:
        if ws.title not in wb_formula.sheetnames:
            continue
        data_ws = wb_values[ws.title]
        dimensions = (ws.max_row, ws.max_column)

        for row in ws.iter_rows():
            for cell in row:
                if cell.data_type == "f" and isinstance(cell.value, str):
                    formulas.append(
                        {
                            "sheet": ws.title,
                            "cell": cell.coordinate,
                            "formula": cell.value,
                        }
                    )
                    for sheet_name in sheet_references(cell.value):
                        sheet_name = sheet_name.strip().rstrip(" ")
                        if sheet_name not in sheet_names:
                            findings.append(
                                {
                                    "severity": "CRÍTICO",
                                    "sheet": ws.title,
                                    "cell": cell.coordinate,
                                    "finding": "Referencia a hoja inexistente",
                                    "evidence": cell.value,
                                }
                            )

                    cached = data_ws[cell.coordinate].value
                    if isinstance(cached, str) and cached.startswith("#"):
                        findings.append(
                            {
                                "severity": "ALTO",
                                "sheet": ws.title,
                                "cell": cell.coordinate,
                                "finding": "Valor calculado almacenado contiene error",
                                "evidence": cached,
                            }
                        )

        for variant in find_formula_variants(ws):
            findings.append(
                {
                    "severity": "MEDIO",
                    "sheet": ws.title,
                    "cell": ", ".join(variant["cells"]),
                    "finding": "Fórmulas variantes dentro de un rango repetitivo",
                    "evidence": f"{variant['count']} usos; patrón normalizado {variant['pattern']}",
                }
            )

    for sheet_name in [
        "INVENTARIO",
        "SAN_RAMAL",
        "SAN_BAJANTES",
        "AGUA_FRIA",
        "TUBERIAS_AF",
        "BOMBEO",
    ]:
        ws = wb_standard[sheet_name]
        validations = [str(rule.sqref) for rule in ws.data_validations.dataValidation]
        if sheet_name == "BOMBEO" and not validations:
            findings.append(
                {
                    "severity": "MEDIO",
                    "sheet": sheet_name,
                    "cell": "B5:B10",
                    "finding": "Entradas hidráulicas sin validación de datos",
                    "evidence": "No existen reglas dataValidation en el rango de entrada.",
                }
            )
        elif sheet_name == "TUBERIAS_AF" and len(validations) < 4:
            findings.append(
                {
                    "severity": "MEDIO",
                    "sheet": sheet_name,
                    "cell": "A7:Z36",
                    "finding": "Cobertura incompleta de validación en entradas hidráulicas",
                    "evidence": f"Solo se encontraron validaciones en: {', '.join(validations) or 'ninguna'}",
                }
            )

    wb_formula = openpyxl.load_workbook(path, data_only=False, read_only=False)
    san = wb_formula["SAN_RAMAL"]
    assert san["G6"].value == "Q Hunter (L/s)"
    assert san["H6"].value == "Pendiente S (m/m)"
    assert san["I6"].value == "n Manning"
    assert san["J6"].value == "D calculado (m)"
    assert san["J7"].value == '=IF(OR(G7="",H7="",I7=""),"",1.548*((I7*(G7/1000))/SQRT(H7))^(3/8))'
    findings.append({
        "severity": "BAJO",
        "sheet": "SAN_RAMAL",
        "cell": "G5:J7",
        "finding": "Manning consistente con los encabezados",
        "evidence": "G=L/s, H=S m/m, I=n Manning, J=m; J7 convierte G7 de L/s a m³/s y usa n/S.",
    })

    bajantes = wb_formula["SAN_BAJANTES"]
    assert "D7>MAX(TAB_SAN!$G$5:$G$22)" in bajantes["J7"].value
    assert "PUNTO MENOR QUE UD" in bajantes["J7"].value

    agua = wb_formula["AGUA_FRIA"]
    assert 'B9="NO TABULADO"' not in agua["B10"].value
    assert "ISNUMBER" not in agua["B10"].value
    findings.append({
        "severity": "ALTO",
        "sheet": "AGUA_FRIA",
        "cell": "B9:B10",
        "finding": "Control Hunter ajustado puede aceptar NO TABULADO como estado no numérico",
        "evidence": f"B9={agua['B9'].value}; B10={agua['B10'].value}",
    })

    tuberias = wb_formula["TUBERIAS_AF"]
    assert "D7>=C7" not in tuberias["F7"].value
    findings.append({
        "severity": "ALTO",
        "sheet": "TUBERIAS_AF",
        "cell": "C7:D7/F7",
        "finding": "No existe control explícito UA tabla >= UA acumuladas",
        "evidence": f"F7={tuberias['F7'].value}",
    })
    wb_formula.close()

    sheets = [
        {"name": ws.title, "rows": ws.max_row, "columns": ws.max_column}
        for ws in wb_formula.worksheets
    ]

    wb_formula.close()
    wb_values.close()
    wb_standard.close()

    return {
        "path": str(path),
        "sheets": sheets,
        "formula_count": len(formulas),
        "formulas": formulas,
        "findings": findings,
    }


def compare_independent_table_data(path: Path) -> list[dict]:
    workbook = openpyxl.load_workbook(path, data_only=True, read_only=True)
    findings = []

    def compare_cell(sheet: str, cell: str, python_value: object) -> None:
        excel_value = workbook[sheet][cell].value
        matches = (
            isinstance(excel_value, (int, float))
            and isinstance(python_value, (int, float))
            and math.isclose(excel_value, python_value, rel_tol=1e-9, abs_tol=1e-9)
        )
        if excel_value == python_value or matches:
            return
        findings.append(
            {
                "severity": "ALTO",
                "sheet": sheet,
                "cell": cell,
                "finding": "Diferencia entre tabla Excel y diccionario de pruebas",
                "excel_value": excel_value,
                "python_value": python_value,
                "difference": (
                    excel_value - python_value
                    if isinstance(excel_value, (int, float))
                    and isinstance(python_value, (int, float))
                    else "Los valores no coinciden"
                ),
            }
        )

    san = workbook["TAB_SAN"]
    san_fixture_rows = {
        (san.cell(row, 1).value, san.cell(row, 2).value): row
        for row in range(4, san.max_row + 1)
        if san.cell(row, 1).value and san.cell(row, 2).value
    }
    for key, value in SAN_FIXTURES.items():
        row = san_fixture_rows.get(key)
        if row is None:
            findings.append(
                {
                    "severity": "ALTO",
                    "sheet": "TAB_SAN",
                    "cell": "A5:C25",
                    "finding": "Artefacto sintético no encontrado en la tabla Excel",
                    "excel_value": None,
                    "python_value": {"fixture": key, "UD": value},
                    "difference": "No existe la fila correspondiente en TAB_SAN",
                }
            )
        else:
            compare_cell("TAB_SAN", f"C{row}", value)

    san_hunter_rows = {
        san.cell(row, 7).value: row
        for row in range(4, san.max_row + 1)
        if san.cell(row, 7).value is not None
    }
    for point, value in SAN_HUNTER_TANK.items():
        row = san_hunter_rows.get(point)
        if row is None:
            findings.append(
                {
                    "severity": "ALTO",
                    "sheet": "TAB_SAN",
                    "cell": "G5:H22",
                    "finding": "Punto Hunter sintético no encontrado en la tabla Excel",
                    "excel_value": None,
                    "python_value": {"UD": point, "gpm": value},
                    "difference": "No existe el punto correspondiente en TAB_SAN",
                }
            )
        else:
            compare_cell("TAB_SAN", f"H{row}", value)

    af = workbook["TAB_AF"]
    af_fixture_rows = {
        (af.cell(row, 1).value, af.cell(row, 2).value): row
        for row in range(4, af.max_row + 1)
        if af.cell(row, 1).value and af.cell(row, 2).value
    }
    for key, value in AF_FIXTURES.items():
        row = af_fixture_rows.get(key)
        if row is None:
            findings.append(
                {
                    "severity": "ALTO",
                    "sheet": "TAB_AF",
                    "cell": "A5:C26",
                    "finding": "Artefacto sintético no encontrado en la tabla Excel",
                    "excel_value": None,
                    "python_value": {"fixture": key, "UA_AF": value},
                    "difference": "No existe la fila correspondiente en TAB_AF",
                }
            )
        else:
            compare_cell("TAB_AF", f"C{row}", value)

    af_hunter_rows = {
        af.cell(row, 7).value: row
        for row in range(4, af.max_row + 1)
        if af.cell(row, 7).value is not None
    }
    for point, value in AF_HUNTER_TANK.items():
        row = af_hunter_rows.get(point)
        if row is None:
            findings.append(
                {
                    "severity": "ALTO",
                    "sheet": "TAB_AF",
                    "cell": "G5:H112",
                    "finding": "Punto Hunter sintético no encontrado en la tabla Excel",
                    "excel_value": None,
                    "python_value": {"UA": point, "L/s": value},
                    "difference": "No existe el punto correspondiente en TAB_AF",
                }
            )
        else:
            compare_cell("TAB_AF", f"H{row}", value)

    workbook.close()
    return findings


def independent_cases() -> list[dict]:
    cases = []
    cases.append(
        {
            "case": "Lavamanos privado",
            "UD": SAN_FIXTURES[("Lavamanos", "Privado")],
            "UA_AF": AF_FIXTURES[("Lavamanos", "Privado")],
        }
    )
    cases.append(
        {
            "case": "Inodoro de tanque privado",
            "UD": SAN_FIXTURES[("Inodoro - Tanque", "Privado")],
            "UA_AF": AF_FIXTURES[("Inodoro - Tanque", "Privado")],
        }
    )
    cases.append(
        {
            "case": "Inodoro fluxómetro público",
            "UD": SAN_FIXTURES[("Inodoro - Fluxómetro", "Público")],
            "UA_AF": AF_FIXTURES[("Inodoro - Fluxómetro", "Público")],
        }
    )

    ud_ramal = sum(SAN_FIXTURES.values())
    ua_ramal = sum(AF_FIXTURES.values())
    cases.append(
        {
            "case": "Ramal sintético de varios artefactos",
            "UD_acumuladas": ud_ramal,
            "UA_AF_acumuladas": ua_ramal,
            "Hunter_sanitario_punto_requerido": first_tabulated_point(SAN_HUNTER_TANK, ud_ramal),
            "Nota": "Usado solo para validar procedimiento; no representa datos reales",
        }
    )

    cases.append(
        {
            "case": "Bajante sintética acumulada",
            "UD_acumuladas": 14,
            "Rango_Wyly_Eaton": "r_s=6/24 a 7/24",
            "Procedimiento": "Q=27.8*r_s^(5/3)*D^(8/3); despejar D=(Q/(27.8*r_s^(5/3)))^(3/8)",
        }
    )

    q_ls = 0.34
    q_m3s = q_ls / 1000.0
    d_mm = 50.8
    d_m = d_mm / 1000.0
    length_m = 20.0
    c = 150
    area = 3.141592653589793 * d_m**2 / 4
    velocity = q_m3s / area
    # Hazen-Williams: J = (Q/(0.28*C*D^2.63))^(1/0.54), D en m y Q en m3/s
    j = (q_m3s / (0.28 * c * d_m**2.63)) ** (1 / 0.54)
    hf = j * length_m
    cases.append(
        {
            "case": "Tramo AF completo sintético",
            "UA_acumuladas": 10,
            "Q_L_s": q_ls,
            "Q_m3_s": q_m3s,
            "D_in": d_mm / 25.4,
            "D_m": d_m,
            "L_m": length_m,
            "C": c,
            "J_m_por_m": j,
            "Hf_m": hf,
            "Velocidad_m_s": velocity,
        }
    )
    cases.append(
        {"case": "Datos incompletos", "estado": "PENDIENTE", "control": "No emitir resultado definitivo"}
    )
    cases.append(
        {
            "case": "Fuera de rango sanitario",
            "UD_acumuladas": 36,
            "resultado": "NO TABULADO",
            "limite": "Hunter sanitario disponible hasta 35 UD",
        }
    )
    cases.append(
        {
            "case": "Hunter AF 4 UA",
            "UA": 4,
            "valor_tabla_L_s": AF_HUNTER_TANK[4],
            "alerta": "Valor no monótono respecto a 3 UA y 5 UA; requiere confirmación",
        }
    )
    return cases


def first_tabulated_point(table: dict, accumulated: float) -> float | None:
    for point in sorted(table):
        if point >= accumulated:
            return point
    return None


def hunter_selection_status(selected: object, accumulated: float, table: dict) -> str:
    if selected is None:
        return "DATOS INCOMPLETOS"
    if not isinstance(selected, (int, float)):
        return "NO TABULADO"
    if accumulated > max(table):
        return "FUERA DE TABLA HUNTER"
    if selected not in table:
        return "NO TABULADO"
    if selected < accumulated:
        return "PUNTO TABLA INFERIOR A UNIDADES"
    return "OK"


def detect_excel_engine() -> dict:
    names = ["soffice", "libreoffice"]
    candidates = [
        shutil.which(name) for name in names
    ]
    candidates += [
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    ]
    found = [path for path in candidates if path and os.path.isfile(path)]
    return {
        "mode": "engine_compatible",
        "available": bool(found),
        "engine": found[0] if found else None,
        "tests_executed": False,
        "reason": "LibreOffice no fue localizado" if not found else "Motor localizado; no se ejecutó una recarga/calculación automatizada",
    }


def run_asserted_independent_tests() -> list[dict]:
    san_tank = SAN_HUNTER_TANK
    af_tank = AF_HUNTER_TANK
    results = []

    point = first_tabulated_point(san_tank, 14)
    assert point == 14
    assert san_tank[point] == 17.0
    results.append({"test": "Hunter sanitario válido 14 UD", "pass": True, "point": point, "gpm": san_tank[point]})

    status = hunter_selection_status(14, 14, san_tank)
    assert status == "OK"
    results.append({"test": "Punto Hunter sanitario válido 14 UD", "pass": True, "status": status})

    status = hunter_selection_status(12, 14, san_tank)
    assert status == "PUNTO TABLA INFERIOR A UNIDADES"
    results.append({"test": "Punto Hunter inferior a unidades acumuladas", "pass": True, "status": status})

    status = hunter_selection_status(15, 14, san_tank)
    assert status == "NO TABULADO"
    results.append({"test": "Punto Hunter no existente en tabla", "pass": True, "status": status})

    status = hunter_selection_status(35, 36, san_tank)
    assert status == "FUERA DE TABLA HUNTER"
    results.append({"test": "Demanda superior al máximo sanitario", "pass": True, "status": status})

    status = hunter_selection_status("NO TABULADO", 14, san_tank)
    assert status == "NO TABULADO"
    results.append({"test": "Resultado NO TABULADO", "pass": True, "status": status})

    status = hunter_selection_status(None, 14, san_tank)
    assert status == "DATOS INCOMPLETOS"
    results.append({"test": "Datos incompletos", "pass": True, "status": status})

    assert af_tank[3] == 0.12
    assert af_tank[4] == 0.46
    assert af_tank[5] == 0.23
    assert not (af_tank[3] <= af_tank[4] <= af_tank[5])
    results.append({
        "test": "Anomalía Hunter AF 4 UA",
        "pass": True,
        "values": {"3 UA": af_tank[3], "4 UA": af_tank[4], "5 UA": af_tank[5]},
        "academic_confirmation_required": True,
    })

    q_m3s = 0.001
    n = 0.009
    slope = 0.005
    diameter_m = 1.548 * ((n * q_m3s) / math.sqrt(slope)) ** (3 / 8)
    assert math.isclose(diameter_m, 0.053586454, rel_tol=1e-6)
    results.append({
        "test": "Manning sintético y dimensional",
        "pass": True,
        "formula": "D=1.548*(n*Q/sqrt(S))^(3/8)",
        "Q_m3_s": q_m3s,
        "n": n,
        "S_m_per_m": slope,
        "D_m": diameter_m,
    })
    return results


def create_qa_copy(master: Path, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(master, output)
    wb = openpyxl.load_workbook(output)
    inventory = wb["INVENTARIO"]
    # Synthetic labels only; no real building quantities.
    inventory["A7"] = "QA-SINTÉTICO"
    inventory["B7"] = "Prueba lavamanos"
    inventory["C7"] = "Lavamanos"
    inventory["D7"] = "Privado"
    inventory["E7"] = 1
    inventory["F7"] = "QA-R1"
    inventory["G7"] = "QA-B1"
    inventory["H7"] = "QA-AF1"
    inventory["I7"] = "=IF(OR(C7=\"\",D7=\"\"),\"\",IF(COUNTIFS(TAB_SAN!$A$5:$A$26,C7,TAB_SAN!$B$5:$B$26,D7)=0,\"NO TABULADO\",SUMIFS(TAB_SAN!$C$5:$C$26,TAB_SAN!$A$5:$A$26,C7,TAB_SAN!$B$5:$B$26,D7)))"
    inventory["J7"] = "=IF(OR(E7=\"\",I7=\"\"),\"\",E7*I7)"
    inventory["K7"] = "=IF(OR(C7=\"\",D7=\"\"),\"\",IF(COUNTIFS(TAB_AF!$A$5:$A$26,C7,TAB_AF!$B$5:$B$26,D7)=0,\"NO TABULADO\",SUMIFS(TAB_AF!$C$5:$C$26,TAB_AF!$A$5:$A$26,C7,TAB_AF!$B$5:$B$26,D7)))"
    inventory["L7"] = "=IF(OR(E7=\"\",K7=\"\"),\"\",E7*K7)"
    inventory["M7"] = "SYNTHETIC_QA_ONLY"
    inventory["N7"] = "Prueba"
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.save(output)


def main() -> int:
    parser = argparse.ArgumentParser(description="QA estático y sintético del libro de plomería")
    parser.add_argument("workbook", nargs="?", type=Path)
    parser.add_argument("--qa-copy", type=Path)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    master = args.workbook or root / "03_ENGINEERING_CALCULATIONS" / "00_PLUMBING_MASTER" / "MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx"
    if not master.exists():
        print(f"No existe el libro maestro: {master}", file=sys.stderr)
        return 2

    report = audit_workbook(master)
    report["independent_cases"] = independent_cases()
    report["independent_assertions"] = run_asserted_independent_tests()
    table_findings = compare_independent_table_data(master)
    report["findings"].extend(table_findings)
    report["table_comparison"] = {
        "sheets": ["TAB_SAN", "TAB_AF"],
        "compared_values": (
            len(SAN_FIXTURES)
            + len(SAN_HUNTER_TANK)
            + len(AF_FIXTURES)
            + len(AF_HUNTER_TANK)
        ),
        "differences": len(table_findings),
        "pass": not table_findings,
    }
    report["excel_engine"] = detect_excel_engine()

    if args.qa_copy:
        create_qa_copy(master, args.qa_copy)
        report["qa_copy"] = str(args.qa_copy)

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
