"""CLI entrypoint for Unitree Battery SOH & UN38.3 Shipping Auditor."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import List, Optional

from .auditor import audit_battery_file, audit_battery_json_text, build_demo_battery_json


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="unitree-battery-un383",
        description="Zero-dependency Unitree G1/R1/H1/Go2/B2 battery SOH, cell delta-mV & IATA UN38.3 air-shipping auditor.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="Audit a battery inspection JSON file.")
    p_audit.add_argument("--input", "-i", required=True, help="Path to battery audit JSON file.")
    p_audit.add_argument("--min-soh", type=float, default=70.0, help="Minimum allowed SOH percentage (default 70).")
    p_audit.add_argument("--max-delta-reject", type=float, default=50.0, help="Reject threshold for cell delta-mV (default 50).")
    p_audit.add_argument("--strict", action="store_true", help="Exit non-zero on WARN as well as REJECT.")
    p_audit.add_argument("--format", choices=["text", "json"], default="text")
    p_audit.add_argument("--out", help="Optional output file path.")

    p_demo = sub.add_parser("demo", help="Audit built-in Grade-A Unitree G1 PI965 sample.")
    p_demo.add_argument("--format", choices=["text", "json"], default="text")
    p_demo.add_argument("--out", help="Optional output file path.")
    return parser


def _emit(payload: str, out_path: Optional[str]) -> None:
    if out_path:
        dest = Path(out_path)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "demo":
            report = audit_battery_json_text(build_demo_battery_json())
            strict_fail = False
        else:
            report = audit_battery_file(
                args.input,
                min_soh_pct=args.min_soh,
                max_delta_mv_reject=args.max_delta_reject,
            )
            strict_fail = bool(args.strict and report.status == "WARN")
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    output = json.dumps(report.to_dict(), indent=2, ensure_ascii=False) if args.format == "json" else report.to_text()
    _emit(output, getattr(args, "out", None))

    if report.status == "REJECT" or strict_fail:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
