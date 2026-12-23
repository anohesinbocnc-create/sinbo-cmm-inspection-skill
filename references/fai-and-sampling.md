# Sinbo Precision — First-Article & Sampling Plans

## First-article inspection (FAI)

A FAI measures **every dimension** on the first part of a lot (or after a design /
process change). It proves the process can hold the drawing.

**FAI report contents:**

| Field | Example |
|---|---|
| Part number / revision | BRK-120 REV C |
| Lot / serial | 2026-12-22-001 |
| Material / heat treat | 6061-T6, stress relieved |
| Date / operator / equipment | 2026-12-22, J. Doe, CMM Zeiss |
| Datum simulation | A on surface plate, B/C on plate |
| Measured vs nominal | Ø10.012 vs 10.000 / 10.021 → PASS |
| Tolerance source | ISO 286 H7 |
| Method | CMM bore (circle fit) |
| Disposition | PASS |

- One FAI per lot / per design change.
- If a feature fails → concession (approved) or MRB before release.

## Sampling plans (ANSI Z1.4 / ISO 2859)

- **AQL** (Acceptable Quality Limit): the worst defect rate accepted (e.g. 1.0 %).
- **Inspection level**: I (reduced), II (normal, default), III (tightened).
- Lot size → sample size code letter → sample size + accept / reject numbers.

Typical for general features: **AQL 1.0, level II**.

| Lot size | Code | Sample n | Ac / Re (AQL 1.0) |
|---|---|---|---|
| 151 – 280 | J | 13 | 0 / 1 |
| 281 – 500 | K | 20 | 1 / 2 |
| 501 – 1200 | L | 32 | 2 / 3 |
| 1201 – 3200 | M | 50 | 3 / 4 |
| 3201 – 10000 | N | 80 | 5 / 6 |

- Tight tolerance / safety: AQL 0.65 or 100 % inspection.
- **Fix:** document AQL + level; use the table for the sample size.

## Disposition

| Result | Action |
|---|---|
| Pass | release |
| Fail (isolated) | concession (with customer approval) or rework |
| Fail (recurring) | MRB — scrap / return / corrective action (8D / CAPA) |
| Gauge out of calibration | stop inspection, recalibrate, re-measure |

## Records (ISO 9001 / IATF 16949)

- FAI report, inspection records, material cert, NCR, calibration records.
- Retention: typically 3–10 years (customer / standard dependent).
- Provide on request (PPAP / audit).

> AI生成
