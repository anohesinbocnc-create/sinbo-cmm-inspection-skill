# Sinbo Precision — CMM Inspection Rule Book

Rule IDs `IN-01` … `IN-14`. Shop defaults for CMM inspection planning on machined
parts. Confirm with the quality engineer: equipment, gauge and environment change
the limits.

**Severity scale:** `BLOCKER` = cannot measure / datum undefined ·
`WARNING` = uncertainty, sampling, gauge risk · `NOTE` = suggestion.

---

### IN-01 — Datum simulation

- Datum features are **simulated** by physical tools: surface plate (plane),
  mandrel (cylinder axis), ring gauge, V-blocks, sine plate.
- Primary datum: largest, flattest, most stable face — simulate on a surface plate.
- Secondary / tertiary: perpendicular edges simulated on the plate or a mandrel.
- **Fix:** state the datum simulator on the drawing / plan; fixture the part accordingly.

### IN-02 — Measurement sequence

- Measure **datums first**, then critical features, then general features.
- A datum measured out of tolerance invalidates later measurements.
- **Fix:** sequence the CMM program datums → critical → general.

### IN-03 — Measurement strategy per feature

| Feature | Method |
|---|---|
| Flat face | CMM plane (points cloud) / surface plate + indicator |
| Bore / hole | CMM bore (circle fit) / bore gauge / pin gauge |
| Shaft / pin | CMM cylinder / micrometer / ring gauge |
| Position / FCF | CMM (construct datum frame) / functional gauge |
| Surface finish | profilometer (Ra) / surface plate + indicator |
| Threads | thread gauge (GO / NO-GO) / CMM pitch (rough) |
| Angle | sine plate + indicator / CMM |

- **Fix:** pick the method that matches the feature and the tolerance.

### IN-04 — Tolerance source

- Read tolerance from the drawing: explicit FCF, ISO 286 fit, or ISO 2768 general.
- A feature with no tolerance → apply the title-block general tolerance.
- **Fix:** state the tolerance source in the plan; don't guess.

### IN-05 — Critical features measured 100 %

- **First article (FAI):** every dimension measured once.
- **Production:** fit-critical features (bores, shafts, sealing faces) measured 100 %;
  general dims sampled.
- **Fix:** flag critical features; don't sample what must be 100 %.

### IN-06 — Sampling plan

- ANSI Z1.4 / ISO 2859: AQL + inspection level (I / II / III).
- Typical: **AQL 1.0, general level II** for general features.
- Tight tolerance / safety: AQL 0.65 or 100 %.
- **Fix:** document the sampling plan; state AQL + level in the report.

### IN-07 — Gauge design

- **Functional gauge** checks the worst case at MMC: a pin gauge for a hole (checks
  the smallest hole), a ring gauge for a shaft (checks the largest shaft).
- GO gauge = MMC (must fit); NO-GO = LMC (must not fit).
- Gauge tolerance: **≤ 10 % of the part tolerance** (guard band).
- **Fix:** design the gauge at MMC; add a guard band.

### IN-08 — Measurement uncertainty

- Gauge / CMM uncertainty should be **≤ 10 % of the part tolerance** (guard band).
- If uncertainty ≥ tolerance → the measurement can't prove pass/fail.
- **Fix:** use a finer gauge / more CMM points; or widen the tolerance.

### IN-09 — Environment

- Temperature **20 ±2 °C** (thermal expansion matters for long parts).
- Clean, stable, vibration-free setup; calibrated equipment.
- **Fix:** state the environment; thermal compensation for large parts.

### IN-10 — Report format

- First-article report: measured value vs nominal, tolerance, pass/fail, method,
  datum, date, operator, equipment.
- Production report: pass/fail counts, sampling plan, disposition.
- **Fix:** use a standard FAI template; keep records traceable.

### IN-11 — Disposition

- **Pass** — within tolerance.
- **Fail** — out of tolerance → concession (with approval) or MRB (rework / scrap / return).
- **Fix:** document the disposition; concessions need sign-off.

### IN-12 — Traceability

- Part number, serial / lot, date, operator, equipment, calibration status.
- **Fix:** keep the report linked to the part and lot.

### IN-13 — Non-conformance

- Record the non-conformance, root cause, corrective action, effectiveness check.
- **Fix:** NCR with 8D / CAPA for recurring issues.

### IN-14 — Certification & records

- Material cert, FAI report, inspection records kept per ISO 9001 / IATF 16949.
- **Fix:** keep records for the retention period; provide on request.

> AI生成
