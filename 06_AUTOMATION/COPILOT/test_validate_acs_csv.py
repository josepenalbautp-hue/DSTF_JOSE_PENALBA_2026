"""Tests use synthetic records labeled TEST; they are not project measurements."""

import unittest

from validate_acs_csv import (
    INVENTORY_HEADERS,
    SEGMENT_HEADERS,
    validate_inventory,
    validate_segments,
)


def test_shower_rows() -> list[dict[str, str]]:
    rows = []
    for floor_number, floor in ((2, "Segundo"), (3, "Tercero")):
        for room_number in range(1, 11):
            note = (
                "TEST: A-ACS-002; B08 sin zona húmeda visible en PDF; "
                "no asignar coordenada física de ducha"
                if room_number == 8
                else "TEST: A-ACS-002; no hay bloque de ducha verificado"
            )
            rows.append(
                {
                    "ID": f"TEST-SH-{floor_number}-{room_number:02}",
                    "Planta": floor,
                    "Recinto": f"TEST-B{room_number:02}",
                    "Artefacto": "Ducha asumida",
                    "Cantidad": "1",
                    "AF": "SI",
                    "AC": "SI",
                    "Recirculacion": "SI",
                    "UA_AC_unidad": "",
                    "UA_AC_total": "",
                    "Estado": "SUPUESTO_AUTORIZADO_NO_CAD",
                    "Nota": note,
                }
            )
    return rows


def test_segment_row() -> dict[str, str]:
    return {
        "ID_Tramo": "TEST-SEG-01",
        "Planta": "TEST",
        "Loop_ID": "TEST-LOOP",
        "Nodo_Inicial": "TEST-NODE-01",
        "Nodo_Final": "TEST-NODE-02",
        "Sistema": "TEST-SUPPLY",
        "Longitud_real_m": "1.25",
        "Cota_inicial_m": "-0.50",
        "Cota_final_m": "0.00",
        "Accesorios": "",
        "Diametro_nominal_pulg": "",
        "Diametro_interior_mm": "",
        "Material": "",
        "Coef_HazenWilliams_C": "",
        "Aislamiento": "",
        "Observacion": "TEST: datos sintéticos únicamente",
        "Estado": "CAD_VERIFICADO",
    }


class InventoryValidationTests(unittest.TestCase):
    def test_a_acs_002_remains_an_explicit_non_cad_assumption(self) -> None:
        report = validate_inventory(list(INVENTORY_HEADERS), test_shower_rows())

        self.assertEqual(report["A-ACS-002"]["status"], "OK")
        self.assertEqual(report["A-ACS-002"]["actual_quantity"], 20)
        self.assertEqual(report["A-ACS-002"]["quantity_by_floor"], {"Segundo": 10, "Tercero": 10})
        self.assertEqual(report["classification_counts"], {"SUPUESTO": 20})
        self.assertFalse(report["issues"])

    def test_duplicate_ids_are_reported_without_dropping_rows(self) -> None:
        rows = test_shower_rows()
        duplicate = dict(rows[0])
        duplicate["Planta"] = "Segundo"
        rows.append(duplicate)

        report = validate_inventory(list(INVENTORY_HEADERS), rows)

        self.assertEqual(report["row_count"], 21)
        self.assertIn("DUPLICATE_ID", {issue["code"] for issue in report["issues"]})


class SegmentValidationTests(unittest.TestCase):
    def test_valid_test_segment_allows_negative_elevation(self) -> None:
        report = validate_segments(
            list(SEGMENT_HEADERS),
            [test_segment_row()],
            node_catalog={"TEST-NODE-01", "TEST-NODE-02"},
        )

        self.assertEqual(report["node_status"], "VERIFICADO")
        self.assertFalse(report["issues"])

    def test_invalid_length_elevation_and_unknown_node_are_reported(self) -> None:
        row = test_segment_row()
        row["Longitud_real_m"] = "-1"
        row["Cota_final_m"] = "TEST-no-numérico"
        row["Nodo_Final"] = "TEST-NODE-UNKNOWN"

        report = validate_segments(
            list(SEGMENT_HEADERS),
            [row],
            node_catalog={"TEST-NODE-01", "TEST-NODE-02"},
        )
        codes = {issue["code"] for issue in report["issues"]}

        self.assertIn("INVALID_LENGTH", codes)
        self.assertIn("INVALID_ELEVATION", codes)
        self.assertIn("UNKNOWN_NODE", codes)

    def test_empty_template_is_pending_and_not_calculated(self) -> None:
        report = validate_segments(list(SEGMENT_HEADERS), [])

        self.assertEqual(report["row_count"], 0)
        self.assertEqual(report["node_status"], "NO_EVALUABLE_SIN_SEGMENTOS")
        self.assertIn("NO_MEASURED_SEGMENTS", {issue["code"] for issue in report["issues"]})

    def test_duplicate_handles_are_reported_and_rows_are_preserved(self) -> None:
        headers = [*SEGMENT_HEADERS, "Handle"]
        first = test_segment_row()
        second = test_segment_row()
        second["ID_Tramo"] = "TEST-SEG-02"
        first["Handle"] = "TEST-HANDLE-01"
        second["Handle"] = "TEST-HANDLE-01"

        report = validate_segments(
            headers,
            [first, second],
            node_catalog={"TEST-NODE-01", "TEST-NODE-02"},
        )

        self.assertEqual(report["row_count"], 2)
        self.assertEqual(report["handle_audit"]["status"], "DUPLICATES_FOUND")
        self.assertIn("DUPLICATE_HANDLE", {issue["code"] for issue in report["issues"]})


if __name__ == "__main__":
    unittest.main()
