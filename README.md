# Unitree Battery SOH, Cell Delta-mV & UN38.3 Shipping Auditor (`unitree-battery-soh-un383-shipping-auditor`)

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor)
> **Custom Dev & Shanghai Showroom**: [**UN38.3 Airfreight & Used Fleet Verification**](https://www.lllrobots.com/cases.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-battery-soh-un383-shipping-auditor)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Unitree G1 / R1 / Go2 / B2 battery packs *(B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | BMS SOH + IATA UN38.3 SOC/Wh airfreight compliance check |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](pyproject.toml)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0_(stdlib_only)-teal.svg)](pyproject.toml)
[![Unit Tests](https://img.shields.io/badge/Unit_Tests-12%2F12_Passing-brightgreen.svg)](tests/test_battery_auditor.py)

**[中文文档](README_zh.md) · [Bilingual SOH & UN38.3 Spec](docs/BATTERY_UN383_GATES_ZH_EN.md) · [Interactive Project Page](https://guma-robots.github.io/unitree-battery-soh-un383-shipping-auditor/)**

A pure-Python, zero-dependency CLI for Unitree `G1 / R1 / H1 / Go2 / B2` buyers, show fleets, and pre-owned inspection labs. Audit battery State of Health (`SOH %`) and 48-point pre-owned grading (`A / B / C / REJECT`), catch cell voltage drift (`delta-mV`), verify `UN38.3` / `MSDS` paperwork, and validate `IATA PI965` (`<= 30% SoC`, Cargo Aircraft Only) vs. `PI967` air-shipping rules before booking international freight.


<!-- R48_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_illumina_ciie_show.webp" alt="Unitree G1 air-case logistics and event setup 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://robotandpet.com/api/v1/assets/real-shots/b2-hz-front.webp" alt="Unitree B2 UN38.3 battery logistics audit"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-battery-soh-un383-shipping-auditor.git && cd unitree-battery-soh-un383-shipping-auditor && PYTHONPATH=src python3 -m unittest discover -s tests</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r48&utm_campaign=unitree-battery-soh-un383-shipping-auditor"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R48_2026_VISUAL_HERO:END -->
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
