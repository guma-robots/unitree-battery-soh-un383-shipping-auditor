# Unitree Battery SOH, Cell Delta-mV & UN38.3 Shipping Auditor (`unitree-battery-soh-un383-shipping-auditor`)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](pyproject.toml)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0_(stdlib_only)-teal.svg)](pyproject.toml)
[![Unit Tests](https://img.shields.io/badge/Unit_Tests-12%2F12_Passing-brightgreen.svg)](tests/test_battery_auditor.py)

**[中文文档](README_zh.md) · [Bilingual SOH & UN38.3 Spec](docs/BATTERY_UN383_GATES_ZH_EN.md) · [Interactive Project Page](https://guma-robots.github.io/unitree-battery-soh-un383-shipping-auditor/)**

A pure-Python, zero-dependency CLI for Unitree `G1 / R1 / H1 / Go2 / B2` buyers, show fleets, and pre-owned inspection labs. Audit battery State of Health (`SOH %`) and 48-point pre-owned grading (`A / B / C / REJECT`), catch cell voltage drift (`delta-mV`), verify `UN38.3` / `MSDS` paperwork, and validate `IATA PI965` (`<= 30% SoC`, Cargo Aircraft Only) vs. `PI967` air-shipping rules before booking international freight.

## Inspection & Air-Freight Audit Gates

| Check Dimension | Threshold / Rule | Audit Outcome |
|---|---|---|
| SOH 48-Pt Used Grade | `A >= 90%`, `B 80-89.9%`, `C 70-79.9%`, `REJECT < 70%` | `< 70%` rejects (`exit 1`); Grade C warns |
| Cell Voltage Imbalance (`delta-mV`) | `< 20 mV` pass, `20-50 mV` warn, `> 50 mV` reject; safe window `2950-4300 mV` | `> 50 mV` or out-of-window rejects (`exit 1`) |
| Physical Integrity & Cycles | Swelling/damage forbidden; warns above rated cycle limit (`600-1000`) | Physical damage rejects (`exit 1`) |
| `UN3480 PI965` (Standalone Air) | Requires `UN38.3` report, `SoC <= 30.0%`, Cargo Aircraft Only | Missing `UN38.3` or `SoC > 30%` rejects (`exit 1`) |
| `UN3481 PI967` (Installed) & `> 300 Wh` | Warns on `> 100 Wh` Class 9 DG & `> 300 Wh` Special Provision | Flags carrier paperwork before airway booking |

## Quick Start

Run directly with Python 3.9+ standard library only:

```bash
git clone https://github.com/guma-robots/unitree-battery-soh-un383-shipping-auditor.git
cd unitree-battery-soh-un383-shipping-auditor
PYTHONPATH=src python -m unitree_battery_auditor.cli demo
```

Audit the bundled passing Grade-A `PI965` sample vs. the failing over-SoC/swollen pack:

```bash
PYTHONPATH=src python -m unitree_battery_auditor.cli audit --input examples/g1_grade_a_pi965_audit.json
PYTHONPATH=src python -m unitree_battery_auditor.cli audit --input examples/damaged_over_soc_reject.json --format json
```

Run the 12-case unit test suite (`unittest` or `pytest`):

```bash
PYTHONPATH=src python -B -m unittest discover -s tests -v
```

## GUMA Robots Engineering & Pre-Owned Hardware Portal

This repository contains 100% standalone open-source MIT battery & shipping inspection code. For 48-point pre-owned Unitree battery SOH verification, online workbenches, or cross-border export logistics:

| Workbench / Resource | Purpose | Access |
|---|---|---|
| JiFuBao (Guangzhou Xiawa Tech) | 48-point used robot & battery SOH inspection + 212-SKU index | [robsbao.com](https://robsbao.com/) |
| GUMA Robots Global Site | Unitree G1 / R1 / H1 / Go2 / B2 integration & air/sea export | [goomrobot.com](https://goomrobot.com/) |
| Robots Studio (No-Login Web Demo) | Unitree robot & hardware workbench preview | [www.lllrobots.com/studio-demo/](https://www.lllrobots.com/studio-demo/) |
| Motion Studio (No-Login Web Demo) | Browser motion preview & choreography check | [www.lllrobots.com/motion-demo/](https://www.lllrobots.com/motion-demo/) |
| DAQ Center (No-Login Web Demo) | Telemetry & episode quality audit portal | [www.lllrobots.com/daq-demo/](https://www.lllrobots.com/daq-demo/) |
| Sim2Real Preflight Dataset | Public Unitree deployment preflight benchmark on Hugging Face | [zbr/unitree-sim2real-preflight-bench](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench) |

## Contact & Maintainers

Maintained by GUMA Robots Engineering (Shanghai GUMA Robots Co., Ltd. / Guangzhou Xiawa Technology Co., Ltd.):
1. Email (China / Global): `hi@lllrobots.com` · `hello@info.robotandpet.com`
2. Phone / WhatsApp: `400-160-6010` (GUMA Robots) · `400-110-1606` (JiFuBao) · `+86 199 0379 9558`
3. Security & audit edge-case reports: see [SECURITY.md](SECURITY.md)
