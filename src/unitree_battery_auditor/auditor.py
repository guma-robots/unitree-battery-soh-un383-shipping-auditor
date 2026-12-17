"""Zero-dependency Unitree battery SOH grading, cell delta-mV & IATA UN38.3 auditor."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
import json
import math
from pathlib import Path
from typing import Any, Dict, List


PACK_SPECS: Dict[str, Dict[str, float]] = {
    "go2": {"nominal_wh": 384.0, "cell_series": 8.0, "rated_cycles": 600.0},
    "r1": {"nominal_wh": 432.0, "cell_series": 12.0, "rated_cycles": 600.0},
    "g1": {"nominal_wh": 432.0, "cell_series": 13.0, "rated_cycles": 800.0},
    "h1": {"nominal_wh": 864.0, "cell_series": 15.0, "rated_cycles": 800.0},
    "b2": {"nominal_wh": 2250.0, "cell_series": 14.0, "rated_cycles": 1000.0},
}


@dataclass
class BatteryShippingAudit:
    pack_id: str
    platform_profile: str
    soh_pct: float
    cycle_count: int
    soh_grade: str  # A | B | C | REJECT
    delta_mv: float
    min_cell_mv: float
    max_cell_mv: float
    pack_wh: float
    packing_instruction: str  # PI965 | PI967
    shipping_soc_pct: float
    iata_dg_class: str
    cargo_aircraft_only: bool
    status: str  # PASS | WARN | REJECT
    warnings: List[str] = field(default_factory=list)
    reject_reasons: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    def to_text(self) -> str:
        lines = [
            f"Unitree Battery SOH & UN38.3 Air-Shipping Audit [{self.status}]",
            f"  Pack / Model     : {self.pack_id} | profile={self.platform_profile} | energy={self.pack_wh:.1f} Wh | cycles={self.cycle_count}",
            f"  SOH & Cells      : SOH={self.soh_pct:.1f}% (Grade {self.soh_grade}) | delta={self.delta_mv:.1f} mV (min={self.min_cell_mv:.0f}, max={self.max_cell_mv:.0f} mV)",
            f"  UN38.3 / IATA    : {self.packing_instruction} | SoC={self.shipping_soc_pct:.1f}% | class='{self.iata_dg_class}' | CAO={self.cargo_aircraft_only}",
        ]
        for w in self.warnings:
            lines.append(f"  [WARN]   {w}")
        for r in self.reject_reasons:
            lines.append(f"  [REJECT] {r}")
        return "\n".join(lines)


def _finite_float(val: Any, context: str, *, allow_zero: bool = True) -> float:
    try:
        f = float(val)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{context}: expected finite number, got '{val}'.") from exc
    if not math.isfinite(f):
        raise ValueError(f"{context}: non-finite NaN/Inf value (fail-closed).")
    if allow_zero and f < 0.0:
        raise ValueError(f"{context}: must be >= 0, got {f}.")
    if not allow_zero and f <= 0.0:
        raise ValueError(f"{context}: must be > 0, got {f}.")
    return f


def _grade_soh(soh_pct: float) -> str:
    if soh_pct >= 90.0:
        return "A"
    if soh_pct >= 80.0:
        return "B"
    if soh_pct >= 70.0:
        return "C"
    return "REJECT"


def audit_battery_dict(
    data: Dict[str, Any],
    *,
    max_delta_mv_warn: float = 20.0,
    max_delta_mv_reject: float = 50.0,
    min_soh_pct: float = 70.0,
) -> BatteryShippingAudit:
    if not isinstance(data, dict):
        raise ValueError("Battery audit JSON must be an object.")

    pack_id = str(data.get("pack_id") or "unitree_pack_01").strip()
    prof = str(data.get("platform_profile") or "g1").strip().lower()
    if prof not in PACK_SPECS:
        raise ValueError(f"Unsupported platform_profile '{prof}'. Expected {sorted(PACK_SPECS)}.")

    spec = PACK_SPECS[prof]
    soh = _finite_float(data.get("soh_pct"), "soh_pct", allow_zero=False)
    if soh > 105.0:
        raise ValueError(f"soh_pct={soh} cannot exceed 105%.")

    raw_cycles = _finite_float(data.get("cycle_count", 0), "cycle_count", allow_zero=True)
    if not raw_cycles.is_integer():
        raise ValueError("cycle_count must be an integer.")
    cycles = int(raw_cycles)

    pack_wh = _finite_float(data.get("pack_wh", spec["nominal_wh"]), "pack_wh", allow_zero=False)
    pi = str(data.get("packing_instruction") or "PI965").strip().upper()
    if pi not in {"PI965", "PI967"}:
        raise ValueError(f"Unsupported packing_instruction '{pi}'. Expected 'PI965' or 'PI967'.")

    ship_soc = _finite_float(data.get("shipping_soc_pct", 28.0), "shipping_soc_pct", allow_zero=True)
    if ship_soc > 100.0:
        raise ValueError(f"shipping_soc_pct={ship_soc} must be within [0, 100].")

    un383_ok = bool(data.get("un383_report_present", False))
    msds_ok = bool(data.get("msds_present", False))
    swollen = bool(data.get("swelling_or_damage", False))

    raw_cells = data.get("cell_voltages_mv")
    if not isinstance(raw_cells, list) or len(raw_cells) < 2:
        raise ValueError("cell_voltages_mv must be a list of >= 2 cell millivolt readings.")
    cells = [_finite_float(c, f"cell_voltages_mv[{i}]", allow_zero=False) for i, c in enumerate(raw_cells)]
    min_mv = min(cells)
    max_mv = max(cells)
    delta_mv = max_mv - min_mv

    warnings: List[str] = []
    rejects: List[str] = []

    if swollen:
        rejects.append("Physical swelling or casing damage detected; strictly forbidden for air freight and deployment.")

    soh_grade = _grade_soh(soh)
    if soh < min_soh_pct:
        rejects.append(f"Battery SOH {soh:.1f}% < {min_soh_pct:.1f}% floor (Grade REJECT).")
    elif soh_grade == "C":
        warnings.append(f"Battery SOH {soh:.1f}% (Grade C): suitable only for short bench testing; discount valuation required.")

    if cycles > spec["rated_cycles"]:
        warnings.append(f"Cycle count {cycles} exceeds rated {int(spec['rated_cycles'])} cycle endurance.")

    if min_mv < 2950.0 or max_mv > 4300.0:
        rejects.append(f"Cell voltage out of safe Li-ion bounds [{min_mv:.0f}, {max_mv:.0f}] mV (must be 2950..4300 mV).")

    if delta_mv > max_delta_mv_reject:
        rejects.append(f"Severe cell imbalance delta={delta_mv:.1f} mV > {max_delta_mv_reject:.1f} mV reject limit.")
    elif delta_mv > max_delta_mv_warn:
        warnings.append(f"Moderate cell drift delta={delta_mv:.1f} mV > {max_delta_mv_warn:.1f} mV; run top-balance cycle.")

    # IATA UN38.3 / PI965 vs PI967 air-freight checks
    if not un383_ok:
        rejects.append("Missing UN38.3 test summary report required for lithium-ion air transport.")
    if not msds_ok:
        warnings.append("Missing current-year MSDS sheet; forwarder booking may hold shipment.")

    if pi == "PI965":
        # Standalone lithium-ion packs: strictly <= 30% SoC & Cargo Aircraft Only
        dg_class = "Class 9 (UN3480 PI965-IA/IB)" if pack_wh > 100.0 else "Section IB/II (UN3480 <= 100Wh)"
        cao = True
        if ship_soc > 30.0:
            rejects.append(f"UN3480 PI965 standalone air cargo requires SoC <= 30.0%, got {ship_soc:.1f}%.")
    else:
        # PI967 contained in equipment
        dg_class = "Class 9 DG (UN3481 PI967-I > 100Wh)" if pack_wh > 100.0 else "Excepted (UN3481 PI967-II <= 100Wh)"
        cao = pack_wh > 300.0
        if pack_wh > 100.0:
            warnings.append(f"Pack {pack_wh:.0f} Wh > 100 Wh under UN3481 PI967: requires Class 9 dangerous-goods air waybill.")

    if pack_wh > 300.0:
        warnings.append(f"High-capacity pack ({pack_wh:.0f} Wh > 300 Wh) requires Special Provision / Cargo Aircraft Only clearance.")

    status = "REJECT" if rejects else ("WARN" if warnings else "PASS")
    return BatteryShippingAudit(
        pack_id=pack_id,
        platform_profile=prof,
        soh_pct=round(soh, 2),
        cycle_count=cycles,
        soh_grade=soh_grade,
        delta_mv=round(delta_mv, 2),
        min_cell_mv=round(min_mv, 1),
        max_cell_mv=round(max_mv, 1),
        pack_wh=round(pack_wh, 1),
        packing_instruction=pi,
        shipping_soc_pct=round(ship_soc, 1),
        iata_dg_class=dg_class,
        cargo_aircraft_only=cao,
        status=status,
        warnings=warnings,
        reject_reasons=rejects,
    )


def audit_battery_json_text(text: str, **kwargs: Any) -> BatteryShippingAudit:
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed battery audit JSON: {exc}") from exc
    return audit_battery_dict(obj, **kwargs)


def audit_battery_file(path: str | Path, **kwargs: Any) -> BatteryShippingAudit:
    return audit_battery_json_text(Path(path).read_text(encoding="utf-8"), **kwargs)


def build_demo_battery_json() -> str:
    """Return a Grade-A Unitree G1 battery pack ready for UN3480 PI965 export (<30% SoC, UN38.3+MSDS)."""
    demo = {
        "pack_id": "g1_pack_sn_demo_01",
        "platform_profile": "g1",
        "soh_pct": 94.5,
        "cycle_count": 68,
        "pack_wh": 432.0,
        "packing_instruction": "PI965",
        "shipping_soc_pct": 27.0,
        "un383_report_present": True,
        "msds_present": True,
        "swelling_or_damage": False,
        "cell_voltages_mv": [3642, 3645, 3644, 3641, 3646, 3643, 3645, 3642, 3644, 3645, 3643, 3644, 3642],
    }
    return json.dumps(demo, indent=2) + "\n"
