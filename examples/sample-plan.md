# Example — Sinbo CMM inspection plan

**Input prompt:** "Plan CMM inspection for this 6061-T6 bracket: datum A bottom face,
Ø10 H7 bore, M5 threads, sealing face Ra 1.6. Lot 500 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_cmm_inspection.py tol --nominal 45.6 --class m
ISO 2768-m · 45.6 mm → ±0.3 mm | accepted 45.3 … 45.9 mm

$ python3 scripts/sinbo_cmm_inspection.py gauge --tol 0.1 --gauge-mmc 0.02
part tol ±0.1 mm · gauge unc ±0.02 mm → TOO LOOSE (guard band ±0.08)
WARNING: gauge uncertainty 0.02 mm is > 10 % of part tolerance 0.1 mm — use a finer gauge

$ python3 scripts/sinbo_cmm_inspection.py sample --lot 500 --aql 1.0 --level II
lot 500 · AQL 1.0 · level II → code L, n=32, Ac2 / Re3
```

**Output**

## Sinbo CMM inspection plan — bracket

Drawing: ISO GPS | Critical features: Ø10 H7 bore, M5 threads, sealing face
Inspection: FAI (1 pc) + production sampling (AQL 1.0, level II)

| # | Feature | Tolerance | Method | Datum | Pass / Fail |
|---|---------|-----------|--------|-------|-------------|
| 1 | Datum A (base face) | flatness 0.05 | CMM plane | plate | — |
| 2 | Ø10 H7 bore | 10.000 / 10.021 | CMM bore | A | measured 10.012 → PASS |
| 3 | M5 thread | ISO 2768-m | thread gauge | A | GO / NO-GO → PASS |
| 4 | Sealing face | Ra 1.6 | profilometer | A | measured 1.4 → PASS |
| 5 | General dims | ISO 2768-m | CMM points | A/B/C | 32 sampled → PASS |

**Notes:** the Ø10 H7 bore must be measured 100 % (fit-critical); general dims sampled
per ANSI Z1.4 (lot 500 → n=32, Ac2/Re3). The gauge for the bore needs uncertainty
≤ 0.01 mm (10 % of 0.1 mm tolerance) — the example gauge (0.02 mm) is too loose.

> General shop defaults — confirm with the quality engineer and equipment.

> AI生成
