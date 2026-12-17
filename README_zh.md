# 宇树电池 SOH、电芯压差 delta-mV 与 UN38.3 空运合规审计工具 (`unitree-battery-soh-un383-shipping-auditor`)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](pyproject.toml)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0_(stdlib_only)-teal.svg)](pyproject.toml)
[![Unit Tests](https://img.shields.io/badge/Unit_Tests-12%2F12_Passing-brightgreen.svg)](tests/test_battery_auditor.py)

**[English README](README.md) · [中英双语 SOH 与空运规范](docs/BATTERY_UN383_GATES_ZH_EN.md) · [在线项目页](https://guma-robots.github.io/unitree-battery-soh-un383-shipping-auditor/)**

零第三方依赖的纯 Python 命令行工具，面向宇树 `G1 / R1 / H1 / Go2 / B2` 采购商、商演车队与二手具身验机团队。离线读入电池检测 JSON，自动判定 SOH 健康分级（`A / B / C / REJECT`）、捕获电芯压差（`delta-mV`）异常与单体过放/过充，并对照国际航空运输协会 `IATA UN3480 PI965`（单独空运电量须 `<= 30%` 且仅限全货机）与 `UN3481 PI967`、`UN38.3` 与 `MSDS` 规则拦截不合规发运风险。

## 二手电池分级与空运校验闸门

| 检查维度 | 判定阈值与规范 | 审计处理动作 |
|---|---|---|
| SOH 48 项电池评级 | `A >= 90%`，`B 80–89.9%`，`C 70–79.9%`，`REJECT < 70%` | 低于 `70%` 直接 `REJECT`（退出码 `1`）；C 级发折价告警 |
| 电芯压差（`delta-mV`） | `< 20 mV` 正常，`20–50 mV` 均衡告警，`> 50 mV` 驳回；单体须在 `2950–4300 mV` | 压差 `> 50 mV` 或电压越界直接 `REJECT` |
| 外观鼓包与循环次数 | 鼓包/破损严禁发运；超出额定循环（`600–1000` 次）触发告警 | 物理损伤直接 `REJECT` |
| `UN3480 PI965`（单包空运） | 必带 `UN38.3` 报告、`shipping_soc_pct <= 30.0%` 且仅限全货机（CAO） | 缺报告或电量超 `30%` 直接 `REJECT` |
| `UN3481 PI967`（装机）与 `> 300 Wh` | 超过 `100 Wh` 提示九类危险品申报；超过 `300 Wh` 提示特殊条款审批 | 订舱前提前提示货代资质要求 |

## 快速上手

只需 Python 3.9+ 标准库即可直接运行：

```bash
git clone https://github.com/guma-robots/unitree-battery-soh-un383-shipping-auditor.git
cd unitree-battery-soh-un383-shipping-auditor
PYTHONPATH=src python -m unitree_battery_auditor.cli demo
```

分别实测仓库自带的 A 级 `PI965` 合格样本与鼓包超电拒收样本：

```bash
PYTHONPATH=src python -m unitree_battery_auditor.cli audit --input examples/g1_grade_a_pi965_audit.json
PYTHONPATH=src python -m unitree_battery_auditor.cli audit --input examples/damaged_over_soc_reject.json --format json
```

运行 12 项单元测试：

```bash
PYTHONPATH=src python -B -m unittest discover -s tests -v
```

## 工程平台与二手机型核验入口

本仓库全部代码均为 MIT 开源离线电池健康与空运规则校验工具。如需预约 48 项二手整机与电池组实测验机、体验在线工作台或安排跨境物流，可访问以下官方公开站点：

| 平台入口 | 用途说明 | 链接 |
|---|---|---|
| 机复宝（广州夏蛙科技） | 48 项二手具身/电池 SOH 验机与 212 款行情 | [robsbao.com](https://robsbao.com/) |
| 鼓马机器人出海站 | Unitree G1 / R1 / H1 / Go2 / B2 整机出口与集采 | [goomrobot.com](https://goomrobot.com/) |
| Robots Studio 免登录演示 | 宇树整机与硬件配置离线预览 | [www.lllrobots.com/studio-demo/](https://www.lllrobots.com/studio-demo/) |
| Motion Studio 免登录演示 | 动作序列预览与运动核验 | [www.lllrobots.com/motion-demo/](https://www.lllrobots.com/motion-demo/) |
| DAQ Center 免登录演示 | 遥操与数采回合质检工作台 | [www.lllrobots.com/daq-demo/](https://www.lllrobots.com/daq-demo/) |
| Hugging Face 基准数据集 | 公开 Unitree Sim2Real 预检数据集卡 | [zbr/unitree-sim2real-preflight-bench](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench) |

## 联系与维护团队

由上海鼓马机器人有限公司 / 广州夏蛙科技有限公司工程团队维护：
1. 官方邮箱：`hi@lllrobots.com` · `hello@info.robotandpet.com`
2. 咨询热线：`400-160-6010`（鼓马机器人） · `400-110-1606`（机复宝） · WhatsApp `+86 199 0379 9558`
3. 安全与合规问题反馈：见 [SECURITY.md](SECURITY.md)
