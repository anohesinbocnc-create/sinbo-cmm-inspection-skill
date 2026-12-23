---
name: sinbo-cmm-inspection
description: >-
  Plan and review CMM (coordinate measuring machine) inspection for machined parts:
  feature measurement plan, datum simulation, inspection sequence, tolerance
  evaluation from a drawing (GD&T), first-article / PPAP inspection report, sampling
  plans (AQL / ANSI Z1.4), gauge / functional gauge design and measurement
  uncertainty. Use when the user asks to plan inspection, write an inspection report,
  build a first-article report, design a gauge, or asks "how do I measure this feature".
  适用于 CMM 检验计划、首件检验报告、测量规划与量具设计。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill
  category: cmm-inspection-planning
---

# Sinbo Precision — CMM Inspection Planning & Reporting

Shop-floor inspection knowledge — turning a drawing into a measurable, defensible
inspection plan (CMM program, datum simulation, first-article report, sampling) —
packaged as a reusable Agent Skill.

Goal: **measure what matters, prove it pass/fail, and keep the report auditable.**

## When to use this skill

- "How do I measure this feature?" / "这个特征怎么测？"
- Plan a CMM inspection program for a machined part
- Write a first-article inspection report (FAI / PPAP)
- Choose a sampling plan (AQL, ANSI Z1.4) and inspection frequency
- Design a functional / pin gauge for a hole or shaft

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Drawing standard | ISO GPS / ASME Y14.5 |
| Critical features | none stated → flag bores, fits, threads, sealing faces |
| Inspection level | first article (FAI) or production sampling |
| Sampling | ANSI Z1.4 AQL 1.0, general inspection level II |

### Step 1 — Fast screen: the 12 inspection checks

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Datum simulation | surface plate / mandrel / ring gauge | IN-01 |
| 2 | Feature order | datums first, then critical, then general | IN-02 |
| 3 | Measurement strategy | CMM points / gauge / indicator per feature | IN-03 |
| 4 | Tolerance from drawing | ISO 2768 / ISO 286 / explicit FCF | IN-04 |
| 5 | Critical features measured 100 % | FAI, fits, sealing, threads | IN-05 |
| 6 | Sampling plan | AQL + inspection level; documented | IN-06 |
| 7 | Gauge design | functional gauge at MMC; pin / ring | IN-07 |
| 8 | Measurement uncertainty | gauge tolerance ≤ 10 % of part tolerance | IN-08 |
| 9 | Environment | temperature 20 ±2 °C, clean, stable | IN-09 |
| 10 | Report format | FAI report with measured vs nominal | IN-10 |
| 11 | Disposition | pass / fail / concession / MRB | IN-11 |
| 12 | Traceability | part number, serial, date, operator | IN-12 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_cmm_inspection.py stack    --items 0.1 0.1 0.05
python scripts/sinbo_cmm_inspection.py tol      --nominal 45.6 --class m
python scripts/sinbo_cmm_inspection.py gauge    --tol 0.1 --gauge-mmc 0.02
python scripts/sinbo_cmm_inspection.py sample    --lot 500 --aql 1.0 --level II
python scripts/sinbo_cmm_inspection.py checklist
python scripts/sinbo_cmm_inspection.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the inspection plan

```
## Sinbo CMM inspection plan — <part name>

Drawing: ISO GPS | Critical features: Ø10 H7 bore, M5 threads, sealing face
Inspection: FAI (1 pc) + production sampling (AQL 1.0, level II)

| # | Feature | Tolerance | Method | Datum | Pass / Fail |
|---|---------|-----------|--------|-------|-------------|
| 1 | Datum A (base face) | flatness 0.05 | CMM plane | plate | — |
| 2 | Ø10 H7 bore | 10.000 / 10.021 | CMM bore | A | measured 10.012 → PASS |
| 3 | M5 thread | ISO 2768-m | gauge / CMM pitch | A | PASS |
| 4 | Sealing face | Ra 1.6 | profilometer | A | measured 1.4 → PASS |
```

- **PASS** — within tolerance
- **FAIL** — out of tolerance → concession / MRB
- **N/A** — not measured (general tolerance, sampling only)

Cite the rule ID for every check (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for CMM inspection. Gauge design and measurement
  uncertainty depend on the specific feature and equipment — confirm with the
  quality engineer.
- This is an inspection planning aid, not a certified inspection report or a
  calibration certificate.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book IN-01 … IN-14 with numbers and fixes |
| `references/fai-and-sampling.md` | First-article report, sampling plans (AQL / Z1.4), disposition |
| `references/gauge-design.md` | Functional / pin / ring gauges, measurement uncertainty |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.