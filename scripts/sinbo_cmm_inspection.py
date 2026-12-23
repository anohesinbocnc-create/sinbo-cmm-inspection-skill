#!/usr/bin/env python3
"""
sinbo_cmm_inspection.py — quick CMM inspection planning calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_cmm_inspection.py stack    --items 0.1 0.1 0.05
    python sinbo_cmm_inspection.py tol      --nominal 45.6 --class m
    python sinbo_cmm_inspection.py gauge    --tol 0.1 --gauge-mmc 0.02
    python sinbo_cmm_inspection.py sample   --lot 500 --aql 1.0 --level II
    python sinbo_cmm_inspection.py checklist
    python sinbo_cmm_inspection.py list
"""
from __future__ import annotations

import argparse
import json
import math
import sys

# ISO 2768-1 linear deviations: (upper_bound, deviation)
ISO2768_1 = {
    "f": [(3, 0.05), (6, 0.05), (30, 0.1), (120, 0.15), (400, 0.2), (1000, 0.3), (2000, 0.5)],
    "m": [(3, 0.1), (6, 0.1), (30, 0.2), (120, 0.3), (400, 0.5), (1000, 0.8), (2000, 1.2), (4000, 2.0)],
    "c": [(3, 0.2), (6, 0.3), (30, 0.5), (120, 0.8), (400, 1.2), (1000, 2.0), (2000, 3.0), (4000, 4.0)],
    "v": [(3, None), (6, 0.5), (30, 1.0), (120, 1.5), (400, 2.5), (1000, 4.0), (2000, 6.0), (4000, 8.0)],
}

# ANSI Z1.4 sample size for AQL 1.0, level II: lot range -> (code, n, Ac, Re)
SAMPLE = [
    (150, ("J", 13, 0, 1)),
    (280, ("K", 20, 1, 2)),
    (500, ("L", 32, 2, 3)),
    (1200, ("M", 50, 3, 4)),
    (3200, ("N", 80, 5, 6)),
    (10000, ("P", 125, 7, 8)),
]

CHECKLIST = [
    ("IN-01", "Datum simulation", "surface plate / mandrel / ring gauge"),
    ("IN-02", "Feature order", "datums first, then critical, then general"),
    ("IN-03", "Measurement strategy", "CMM / gauge / indicator per feature"),
    ("IN-04", "Tolerance source", "ISO 2768 / ISO 286 / explicit FCF"),
    ("IN-05", "Critical features 100 %", "FAI, fits, sealing, threads"),
    ("IN-06", "Sampling plan", "AQL + inspection level; documented"),
    ("IN-07", "Gauge design", "functional gauge at MMC; pin / ring"),
    ("IN-08", "Measurement uncertainty", "gauge tolerance ≤ 10 % of part tolerance"),
    ("IN-09", "Environment", "20 ±2 °C; clean; stable"),
    ("IN-10", "Report format", "FAI report with measured vs nominal"),
    ("IN-11", "Disposition", "pass / fail / concession / MRB"),
    ("IN-12", "Traceability", "part number, serial, date, operator"),
]


def _r(x, nd=3):
    return round(float(x), nd)


def stack(items):
    if not items:
        raise SystemExit("need at least one tolerance item")
    vals = [abs(float(x)) for x in items]
    wc = sum(vals)
    rss = math.sqrt(sum(v * v for v in vals))
    return {"items": [_r(v, 3) for v in vals], "n": len(vals),
            "worst_case_half_band": _r(wc, 3), "worst_case_band": _r(2 * wc, 3),
            "rss_half_band": _r(rss, 3), "rss_band": _r(2 * rss, 3)}


def tol(nominal, cls="m"):
    cls = (cls or "m").strip().lower()
    if cls not in ISO2768_1:
        raise SystemExit("class must be one of f / m / c / v")
    for hi, dev in ISO2768_1[cls]:
        if nominal <= hi:
            if dev is None:
                return None
            return {"class": cls, "nominal": _r(nominal, 3), "deviation": _r(dev, 3),
                    "low": _r(nominal - dev, 3), "high": _r(nominal + dev, 3)}
    return None


def gauge(part_tol, gauge_uncertainty):
    if part_tol <= 0 or gauge_uncertainty < 0:
        raise SystemExit("part_tol must be > 0")
    ratio = (gauge_uncertainty / part_tol) * 100.0
    ok = gauge_uncertainty <= 0.1 * part_tol
    return {"part_tolerance_mm": _r(part_tol), "gauge_uncertainty_mm": _r(gauge_uncertainty, 4),
            "uncertainty_ratio_pct": _r(ratio, 1),
            "guard_band_mm": _r(part_tol - gauge_uncertainty, 4),
            "verdict": "ok" if ok else "too loose",
            "warnings": [] if ok else [f"gauge uncertainty {gauge_uncertainty:g} mm is > 10 % of part tolerance {part_tol:g} mm — use a finer gauge"]}


def sample(lot, aql=1.0, level="II"):
    if lot <= 0:
        raise SystemExit("lot must be > 0")
    for hi, (code, n, ac, re) in SAMPLE:
        if lot <= hi:
            return {"lot_size": int(lot), "aql": aql, "level": level,
                    "code": code, "sample_size": n, "accept": ac, "reject": re}
    return {"lot_size": int(lot), "aql": aql, "level": level,
            "code": "P+", "sample_size": 315, "accept": 10, "reject": 11}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_cmm_inspection.py",
                                description="Sinbo Precision — CMM inspection planning calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("stack", "worst-case and RSS tolerance stack")
    s.add_argument("--items", type=float, nargs="+", required=True)

    s = add("tol", "ISO 2768-1 linear general tolerance")
    s.add_argument("--nominal", type=float, required=True)
    s.add_argument("--class", dest="cls", default="m", choices=list("fmcv"))

    s = add("gauge", "measurement uncertainty vs part tolerance")
    s.add_argument("--tol", type=float, required=True, help="part tolerance (± mm)")
    s.add_argument("--gauge-mmc", type=float, required=True, help="gauge uncertainty (± mm)")

    s = add("sample", "ANSI Z1.4 sampling plan")
    s.add_argument("--lot", type=float, required=True)
    s.add_argument("--aql", type=float, default=1.0)
    s.add_argument("--level", default="II")

    add("checklist", "print the 12-point inspection screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "stack":
        r = stack(args.items)
        txt = f"{r['n']} contributions → worst case ±{r['worst_case_half_band']:g} (band {r['worst_case_band']:g}) · RSS ±{r['rss_half_band']:g} (band {r['rss_band']:g})"
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "tol":
        r = tol(args.nominal, args.cls)
        if r is None:
            print(f"ISO 2768-{args.cls} is NOT defined for {args.nominal:g} mm")
            return 0
        txt = f"ISO 2768-{r['class']} · {r['nominal']:g} mm → ±{r['deviation']:g} mm | accepted {r['low']:g} … {r['high']:g} mm"
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "gauge":
        r = gauge(args.tol, args.gauge_mmc)
        txt = f"part tol ±{r['part_tolerance_mm']:g} mm · gauge unc ±{r['gauge_uncertainty_mm']:g} mm → {r['verdict'].upper()} (guard band ±{r['guard_band_mm']:g})"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "sample":
        r = sample(args.lot, args.aql, args.level)
        txt = f"lot {r['lot_size']} · AQL {r['aql']:g} · level {r['level']} → code {r['code']}, n={r['sample_size']}, Ac{r['accept']} / Re{r['reject']}"
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<28} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo CMM inspection quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"iso2768_1": ISO2768_1, "sample_z14": [list(x) for x in SAMPLE]}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())