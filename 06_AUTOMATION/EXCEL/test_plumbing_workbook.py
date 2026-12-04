from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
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


def independent_cases() -> list[dict]:
    san = {
        ("Lavamanos", "Privado"): 1,
        ("Inodoro - Tanque", "Privado"): 3,
        ("Inodoro - Fluxómetro", "Público"): 10,
    }
    af = {
        ("Lavamanos", "Privado"): 0.75,
        ("Inodoro - Tanque", "Privado"): 3,
        ("Inodoro - Fluxómetro", "Público"): 10,
    }
    san_hunter_tank = {1: 3, 2: 5, 3: 6.5, 4: 8, 5: 9.4, 6: 10.7}
    af_hunter = {
        3: 0.12,
        4: 0.46,
        5: 0.23,
        6: 0.25,
        10: 0.34,
    }

    cases = []
    cases.append(
        {
            "case": "Lavamanos privado",
            "UD": san[("Lavamanos", "Privado")],
            "UA_AF": af[("Lavamanos", "Privado")],
        }
    )
    cases.append(
        {
            "case": "Inodoro de tanque privado",
            "UD": san[("Inodoro - Tanque", "Privado")],
            "UA_AF": af[("Inodoro - Tanque", "Privado")],
        }
    )
    cases.append(
        {
            "case": "Inodoro fluxómetro público",
            "UD": san[("Inodoro - Fluxómetro", "Público")],
            "UA_AF": af[("Inodoro - Fluxómetro", "Público")],
        }
    )

    ud_ramal = sum([san[("Lavamanos", "Privado")], san[("Inodoro - Tanque", "Privado")], san[("Inodoro - Fluxómetro", "Público")]])
    ua_ramal = sum([af[("Lavamanos", "Privado")], af[("Inodoro - Tanque", "Privado")], af[("Inodoro - Fluxómetro", "Público")]])
    cases.append(
        {
            "case": "Ramal sintético de varios artefactos",
            "UD_acumuladas": ud_ramal,
            "UA_AF_acumuladas": ua_ramal,
            "Hunter_sanitario_punto_requerido": next((k for k in san_hunter_tank if k >= ud_ramal), None),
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
            "valor_tabla_L_s": af_hunter[4],
            "alerta": "Valor no monótono respecto a 3 UA y 5 UA; requiere confirmación",
        }
    )
    return cases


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
