# Sinbo CMM Inspection Skill

> Agent Skill · CMM inspection planning, first-article reports and gauge design
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for turning a drawing into a measurable,
defensible inspection plan: datum simulation, measurement sequence, tolerance source,
critical-feature coverage, sampling plans (ANSI Z1.4 / AQL), gauge design and
measurement uncertainty.

It gives the agent a **12-point inspection screen**, a **14-rule inspection rule
book** (IN-01 … IN-14), **FAI / sampling / gauge reference tables**, and a
**zero-dependency calculator** for tolerance stacks, ISO 2768, gauge uncertainty
and Z1.4 sampling plans.

## What it covers

| Area | What the skill knows |
|---|---|
| Datums | datum simulation (plate / mandrel / ring), sequence |
| Measurement | strategy per feature (CMM / gauge / indicator) |
| Tolerance | ISO 2768, ISO 286, explicit FCF |
| Coverage | FAI (100 %) vs production sampling |
| Sampling | ANSI Z1.4 / ISO 2859, AQL, inspection level, sample size |
| Gauges | functional / pin / ring gauges at MMC, GO / NO-GO |
| Uncertainty | gauge tolerance ≤ 10 % of part tolerance, guard band |
| Environment | 20 ±2 °C, clean, stable, calibrated |
| Report | FAI report format, disposition, traceability |

## What's in the box

```
sinbo-cmm-inspection-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # IN-01 … IN-14 rule book
│   ├── fai-and-sampling.md           # first-article report, sampling plans
│   └── gauge-design.md               # gauges, measurement uncertainty
├── scripts/
│   └── sinbo_cmm_inspection.py       # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_cmm_inspection.py
├── examples/
│   ├── sample-plan.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_cmm_inspection.py stack --items 0.1 0.1 0.05
# 3 contributions → worst case ±0.25 (band 0.5) · RSS ±0.15 (band 0.3)

python3 scripts/sinbo_cmm_inspection.py gauge --tol 0.1 --gauge-mmc 0.02
# part tol ±0.1 mm · gauge unc ±0.02 mm → TOO LOOSE (guard band ±0.08)

python3 scripts/sinbo_cmm_inspection.py sample --lot 500 --aql 1.0 --level II
# lot 500 · AQL 1.0 · level II → code L, n=32, Ac2 / Re3
```

Commands: `stack` · `tol` · `gauge` · `sample` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Plan CMM inspection for this 6061-T6 bracket: datum A bottom face, Ø10 H7 bore,
> M5 threads, sealing face Ra 1.6. Lot 500 pcs."

The agent runs the calculator and answers with an inspection plan table citing IN
rule IDs — see `examples/sample-plan.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering CNC machining, sheet metal,
die casting, injection molding and quality assurance (CMM, CCD, X-Ray, MES/ERP).
This skill packages the everyday inspection-planning checks used before measurement.

> **Note:** values are general shop defaults for CMM inspection. Gauge design and
> measurement uncertainty depend on the specific feature and equipment — confirm
> with the quality engineer. This is an inspection planning aid, not a certified
> inspection report or calibration certificate.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) ﾷ
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ﾷ [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
