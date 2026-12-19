"""BTTS correction (D141): fix the site's "both teams score" chance.

The site derives BTTS from two independent Poisson goal rates fitted to the 1X2 and the over 2.5.
D140 found "yes" under-announced by about 3 points in every band (18,637 matches). Rules fixed
before the run (19/12/2026):
- Data: Premier League, Bundesliga, Serie A, Liga, Ligue 1, 2016-17 to 2026-27 (to 17/12/2026),
  football-data.co.uk, average prices before kick-off, power method (as leg_calibration_check).
- Correction: p' = 1 / (1 + exp(-(a + b * logit(p)))) on the independent-Poisson BTTS "yes",
  fitted by maximum likelihood on 2016-17 to 2022-23 only.
- Test on 2023-24 to 2026-27: the correction is kept only if (1) its log loss is lower, with the
  95 % interval of the paired difference (bootstrap over matches) entirely below 0, and (2) no
  10-point band of the corrected chance is "surestimé" or "sous-estimé" (95 % interval of
  won - announced entirely on one side of 0, bands of 200 matches or more).
- If kept, the coefficients used on the site are refitted on all seasons and written to
  reference/btts_fix.json.

Run from football-intel/: python scripts/btts_fix_check.py <folder of SSSS_DIV.csv files>
"""

import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from footintel.analysis.value import _fit_lambdas

sys.path.insert(0, str(Path(__file__).parent))
import leg_calibration_check as lc

OUT = Path(__file__).resolve().parents[1] / "reference" / "btts_fix.json"
TEST_FROM = "2324"


def raw_btts(m: dict) -> float:
    lh, la = _fit_lambdas(m["p1"], m["p2"], (1.4, 1.1), m["p_over"])
    return float((1 - np.exp(-lh)) * (1 - np.exp(-la)))


def logit(p):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def apply(ab, p):
    return 1 / (1 + np.exp(-(ab[0] + ab[1] * logit(p))))


def nll(ab, p, y):
    q = np.clip(apply(ab, p), 1e-9, 1 - 1e-9)
    return -np.mean(y * np.log(q) + (1 - y) * np.log(1 - q))


def fit(p, y):
    return minimize(nll, x0=[0.0, 1.0], args=(p, y), method="Nelder-Mead").x


def boot(x, n=2000, seed=0):
    rng = np.random.default_rng(seed)
    m = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(n)]
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def main(folder: str) -> None:
    rows = lc.load(Path(folder))
    p = np.array([raw_btts(m) for m in rows])
    y = np.array([float(m["hg"] > 0 and m["ag"] > 0) for m in rows])
    season = np.array([m["season"] for m in rows])
    train, test = season < TEST_FROM, season >= TEST_FROM
    ab = fit(p[train], y[train])
    print(f"{train.sum()} training matches, {test.sum()} test matches; a={ab[0]:.4f} b={ab[1]:.4f}")
    q = apply(ab, p[test])
    yt, pt = y[test], p[test]
    ll_raw = -(yt * np.log(pt) + (1 - yt) * np.log(1 - pt))
    ll_fix = -(yt * np.log(q) + (1 - yt) * np.log(1 - q))
    d = ll_fix - ll_raw
    lo, hi = boot(d)
    better = hi < 0
    print(f"test log loss: raw {ll_raw.mean():.5f}, corrected {ll_fix.mean():.5f}, diff {d.mean():+.5f} [{lo:+.5f}, {hi:+.5f}]")
    bands_ok = True
    for name, pr in (("raw", pt), ("corrected", q)):
        for lo_b in range(0, 100, 10):
            sel = (pr * 100 >= lo_b) & (pr * 100 < lo_b + 10)
            if sel.sum() < 200:
                continue
            diff = yt[sel] - pr[sel]
            a, b = boot(diff)
            verdict = "surestimé" if b < 0 else "sous-estimé" if a > 0 else "conforme"
            if name == "corrected" and verdict != "conforme":
                bands_ok = False
            print(f"  {name:9s} {lo_b:2d}-{lo_b + 10:3d} % : {sel.sum():5d} matches, announced {pr[sel].mean()*100:5.1f}, "
                  f"won {yt[sel].mean()*100:5.1f} -> {verdict}")
    keep = better and bands_ok
    print("KEEP" if keep else "REJECT", f"(log loss better: {better}, bands conforme: {bands_ok})")
    if keep:
        ab_all = fit(p, y)
        OUT.write_text(json.dumps({"made": "2026-12-19", "matches": int(len(p)), "a": round(float(ab_all[0]), 5),
                                   "b": round(float(ab_all[1]), 5), "test_log_loss_diff": round(float(d.mean()), 6),
                                   "test_ci": [round(lo, 6), round(hi, 6)]}, indent=1))
        print(f"all seasons: a={ab_all[0]:.4f} b={ab_all[1]:.4f}; written {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
