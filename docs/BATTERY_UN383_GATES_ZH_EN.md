# Battery SOH, Cell Delta-mV & UN38.3 Gate Spec (ZH / EN)

Offline inspection & shipping compliance rules enforced by `unitree-battery-un383` (`v1.0.0`).

## 1. SOH Grading & Cell Imbalance / SOH 分级与电芯压差

1. Pre-owned SOH grading: `A` (`>= 90%`), `B` (`80-89.9%`), `C` (`70-79.9%`, bench/discount warning), `REJECT` (`< 70%`).
2. Cell voltage readings (`cell_voltages_mv`) must all lie inside `[2950, 4300] mV` with `delta_mv = max - min <= 50 mV` (`WARN` above `20 mV`).
3. Physical swelling/damage triggers immediate `REJECT`.

## 2. UN38.3 & IATA PI965 / PI967 Air-Freight Gates / 空运危险品边界

1. Air shipment requires `un383_report_present=True` (`REJECT` if missing) and `msds_present=True` (`WARN` if missing).
2. `PI965` (UN3480 standalone lithium-ion pack) requires `shipping_soc_pct <= 30.0%` and Cargo Aircraft Only (`CAO`).
3. `PI967` (UN3481 installed in equipment) emits `WARN` when `pack_wh > 100 Wh` (Class 9 DG) and `> 300 Wh` (Special Provision clearance).
