# Sinbo CMM 检验 Skill（中文说明）

> Agent Skill · CMM 检验计划、首件检验报告与量具设计
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：把图纸变成一份可测量、
可辩护的检验计划——基准模拟、测量顺序、公差来源、关键特征覆盖、抽样方案（ANSI Z1.4 /
AQL）、量具设计与测量不确定度。

技能里包含：**12 项检验筛查**、**14 条检验规则**（IN-01 … IN-14）、**首件 / 抽样 / 量具表**，
以及一个**零依赖 Python 计算器**：公差叠加、ISO 2768、量具不确定度和 Z1.4 抽样方案。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 基准 | 基准模拟（平台 / 芯轴 / 环规）、测量顺序 |
| 测量 | 按特征的测量方法（CMM / 量具 / 指示表） |
| 公差 | ISO 2768、ISO 286、明确的 FCF |
| 覆盖 | 首件（100%）vs 生产抽样 |
| 抽样 | ANSI Z1.4 / ISO 2859、AQL、检验水平、样本量 |
| 量具 | 功能 / 塞规 / 环规（MMC）、GO / NO-GO |
| 不确定度 | 量具公差 ≤ 零件公差的 10%、保护带 |
| 环境 | 20±2°C、清洁、稳定、已校准 |
| 报告 | 首件报告格式、处置、可追溯 |

## 目录结构

```
sinbo-cmm-inspection-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # IN-01 … IN-14 规则库
│   ├── fai-and-sampling.md           # 首件报告、抽样方案
│   └── gauge-design.md               # 量具、测量不确定度
├── scripts/
│   └── sinbo_cmm_inspection.py
├── tests/
│   └── test_sinbo_cmm_inspection.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_cmm_inspection.py stack --items 0.1 0.1 0.05
# 3 项 → 最坏 ±0.25（全带 0.5）· RSS ±0.15（全带 0.3）

python3 scripts/sinbo_cmm_inspection.py gauge --tol 0.1 --gauge-mmc 0.02
# 零件公差 ±0.1 mm · 量具不确定度 ±0.02 mm → TOO LOOSE（保护带 ±0.08）

python3 scripts/sinbo_cmm_inspection.py sample --lot 500 --aql 1.0 --level II
# 批 500 · AQL 1.0 · II 级 → 代码 L，n=32，Ac2 / Re3
```

命令：`stack` · `tol` · `gauge` · `sample` · `checklist` · `list`。任何命令加 `--json`
得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我规划这个 6061-T6 支架的 CMM 检验：基准 A 底面，Ø10 H7 孔，M5 螺纹，密封面 Ra 1.6。500 件一批。"

AI 跑完计算器后按 IN 规则编号给出检验计划表（示例见 `examples/sample-plan.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供 CNC 加工、钣金、压铸、注塑与质量保证（CMM、CCD、
X-Ray、MES/ERP）等服务。本技能把测量前常用的检验规划检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是 CMM 检验的通用经验值，量具设计与不确定度取决于具体特征和设备，
> 请与质量工程师确认。本技能是检验规划辅助工具，不是正式检验报告或校准证书。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ﾷ
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) ·
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ﾷ [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
