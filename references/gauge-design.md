# Sinbo Precision — Gauge Design & Measurement Uncertainty

## Gauge types

| Gauge | Use | Checks |
|---|---|---|
| Pin gauge (GO / NO-GO) | hole | GO = min hole (MMC); NO-GO = max hole (LMC) |
| Ring gauge (GO / NO-GO) | shaft | GO = max shaft (MMC); NO-GO = min shaft (LMC) |
| Plug gauge | hole / thread | GO / NO-GO per feature |
| Snap gauge | shaft | GO / NO-GO |
| Caliper / micrometer | general dims | direct measurement |
| Height / depth gauge | height / depth | direct measurement |
| Surface plate + indicator | flatness / runout | datum reference |
| Sine plate | angle | sin(angle) offset |
| Thread gauge (GO / NO-GO) | threads | pitch / major dia |

## Functional gauge rule

- Design the gauge at **MMC** (worst case):
  - Hole: GO pin = smallest allowed hole; NO-GO = largest allowed hole.
  - Shaft: GO ring = largest allowed shaft; NO-GO = smallest allowed shaft.
- A GO gauge that fits = the part is within tolerance at MMC.
- A NO-GO gauge that does not fit = the part is not too big / too small.

## Measurement uncertainty & guard band

- Gauge / CMM uncertainty **≤ 10 % of the part tolerance**.
- If uncertainty is large → the measurement can't prove pass/fail.
- Guard band: accept only if measured value is inside tolerance minus the uncertainty.

Example: part tolerance ±0.1 mm; gauge uncertainty ±0.01 mm → guard band ±0.09 mm.
Measured 10.095 → within guard band → PASS; measured 10.096 → borderline → re-measure.

## Calibration

- Gauges calibrated per ISO 9001 / IATF 16949; record the calibration.
- Gauge out of calibration → stop, recalibrate, re-measure affected parts.

## Environment

- 20 ±2 °C (thermal expansion); clean, stable, vibration-free.
- Calibrated equipment; CMM probe calibrated per the machine manual.

> AI生成
