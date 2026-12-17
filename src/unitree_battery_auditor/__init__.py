"""Public exports for unitree_battery_auditor."""

from typing import List, Optional

from .auditor import (
    PACK_SPECS,
    BatteryShippingAudit,
    audit_battery_dict,
    audit_battery_file,
    audit_battery_json_text,
    build_demo_battery_json,
)


def cli_main(argv: Optional[List[str]] = None) -> int:
    from .cli import main

    return main(argv)


__all__ = [
    "PACK_SPECS",
    "BatteryShippingAudit",
    "audit_battery_dict",
    "audit_battery_file",
    "audit_battery_json_text",
    "build_demo_battery_json",
    "cli_main",
]
__version__ = "1.0.0"
