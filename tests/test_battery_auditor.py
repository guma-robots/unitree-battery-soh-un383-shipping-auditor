import json
from pathlib import Path
import tempfile
import unittest

from unitree_battery_auditor import (
    audit_battery_dict,
    audit_battery_json_text,
    build_demo_battery_json,
    cli_main,
)


def _base_pack(**overrides) -> dict:
    d = {
        "pack_id": "test_pack",
        "platform_profile": "g1",
        "soh_pct": 93.0,
        "cycle_count": 50,
        "pack_wh": 288.0,
        "packing_instruction": "PI965",
        "shipping_soc_pct": 26.0,
        "un383_report_present": True,
        "msds_present": True,
        "swelling_or_damage": False,
        "cell_voltages_mv": [3650, 3652, 3649, 3653, 3651, 3654],
    }
    d.update(overrides)
    return d


class TestBatteryAuditor(unittest.TestCase):
    def test_01_demo_g1_432wh_grade_a_warns_only_for_over_300wh_cao(self) -> None:
        report = audit_battery_json_text(build_demo_battery_json())
        self.assertEqual(report.soh_grade, "A")
        self.assertEqual(report.status, "WARN")
        self.assertTrue(report.cargo_aircraft_only)
        self.assertTrue(any("> 300 Wh" in w for w in report.warnings))

    def test_02_sub_300wh_pi965_grade_a_passes_clean(self) -> None:
        report = audit_battery_dict(_base_pack(pack_wh=288.0))
        self.assertEqual(report.status, "PASS")
        self.assertEqual(report.soh_grade, "A")
        self.assertEqual(report.delta_mv, 5.0)

    def test_03_pi965_over_30pct_soc_rejected(self) -> None:
        report = audit_battery_dict(_base_pack(shipping_soc_pct=45.0))
        self.assertEqual(report.status, "REJECT")
        self.assertTrue(any("SoC <= 30.0%" in r for r in report.reject_reasons))

    def test_04_missing_un383_report_rejected(self) -> None:
        report = audit_battery_dict(_base_pack(un383_report_present=False))
        self.assertEqual(report.status, "REJECT")
        self.assertTrue(any("UN38.3" in r for r in report.reject_reasons))

    def test_05_severe_cell_imbalance_delta_mv_rejected(self) -> None:
        report = audit_battery_dict(_base_pack(cell_voltages_mv=[3600, 3605, 3685, 3602]))
        self.assertEqual(report.status, "REJECT")
        self.assertEqual(report.delta_mv, 85.0)
        self.assertTrue(any("Severe cell imbalance" in r for r in report.reject_reasons))

    def test_06_moderate_cell_drift_warns_between_20_and_50mv(self) -> None:
        report = audit_battery_dict(_base_pack(cell_voltages_mv=[3620, 3655, 3622, 3624]))
        self.assertEqual(report.status, "WARN")
        self.assertEqual(report.delta_mv, 35.0)

    def test_07_low_soh_below_70_rejected_and_grade_c_warns(self) -> None:
        r_rej = audit_battery_dict(_base_pack(soh_pct=65.0))
        self.assertEqual(r_rej.status, "REJECT")
        self.assertEqual(r_rej.soh_grade, "REJECT")

        r_c = audit_battery_dict(_base_pack(soh_pct=75.0))
        self.assertEqual(r_c.status, "WARN")
        self.assertEqual(r_c.soh_grade, "C")

    def test_08_physical_swelling_rejected(self) -> None:
        report = audit_battery_dict(_base_pack(swelling_or_damage=True))
        self.assertEqual(report.status, "REJECT")
        self.assertTrue(any("swelling" in r.lower() for r in report.reject_reasons))

    def test_09_cell_undervoltage_or_overvoltage_rejected(self) -> None:
        r_low = audit_battery_dict(_base_pack(cell_voltages_mv=[2800, 2810, 2805]))
        r_high = audit_battery_dict(_base_pack(cell_voltages_mv=[4350, 4345, 4348]))
        self.assertEqual(r_low.status, "REJECT")
        self.assertEqual(r_high.status, "REJECT")

    def test_10_pi967_installed_high_wh_warns_class9_dg(self) -> None:
        report = audit_battery_dict(_base_pack(platform_profile="b2", pack_wh=2250.0, packing_instruction="PI967", shipping_soc_pct=40.0))
        self.assertEqual(report.status, "WARN")
        self.assertIn("UN3481 PI967", report.iata_dg_class)
        self.assertFalse(any("SoC <= 30.0%" in r for r in report.reject_reasons))

    def test_11_nan_soh_or_empty_cells_fails_closed(self) -> None:
        with self.assertRaises(ValueError):
            audit_battery_dict(_base_pack(soh_pct="nan"))
        with self.assertRaises(ValueError):
            audit_battery_dict(_base_pack(cell_voltages_mv=[3650]))

    def test_12_cli_demo_audit_strict_and_json_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "warn_pack.json"
            out_json = Path(tmp) / "audit.json"
            p.write_text(json.dumps(_base_pack(msds_present=False)), encoding="utf-8")
            self.assertEqual(cli_main(["demo"]), 0)
            self.assertEqual(cli_main(["audit", "--input", str(p), "--format", "json", "--out", str(out_json)]), 0)
            payload = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(payload["status"], "WARN")
            self.assertEqual(cli_main(["audit", "--input", str(p), "--strict"]), 1)


if __name__ == "__main__":
    unittest.main()
