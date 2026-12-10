"""D134 (phase 2, step 2.4): how much does a model's live record move by chance over 30, 60 and
90 days? The answer sets the phase 3 rollback rule (a champion is dropped only if it does worse
than chance can explain), so no threshold is invented.

Walk-forward 2021-22 to 2025-26 (each season predicted by models trained on the seasons before):
Hermès (`routed_competition`), LightGBM (`lightgbm`) and the bookmakers' average price
(`market_implied`), on the matches all three priced. For every window of 30, 60 and 90 days
(sliding by 7 days, at least 30 matches), the mean paired log-loss difference and the difference
in right favourites per 100 matches. Reported: percentiles 5, 50 and 95 of each, so the reader
sees the range a model with no real change goes through.

Run from football-intel/: python scripts/variability_check.py
Writes variability_check.json and prints it.
"""

import json
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "src")
from footintel.db.session import get_engine  # noqa: E402
from footintel.evaluation import metrics as M  # noqa: E402
from footintel.evaluation.backtest import walk_forward  # noqa: E402
from footintel.features.builder import build_features  # noqa: E402
from footintel.features.dataset import load_matches  # noqa: E402
from footintel.models.base import PROB_COLS, encode_result  # noqa: E402

MODELS = ["routed_competition", "lightgbm", "market_implied"]
SEASONS = [2021, 2022, 2023, 2024, 2025]
WINDOWS, STEP, MIN_MATCHES = (30, 60, 90), 7, 30
PAIRS = (("routed_competition", "market_implied"), ("lightgbm", "market_implied"), ("lightgbm", "routed_competition"))


def main() -> None:
    feats = build_features(load_matches(get_engine()))
    preds = walk_forward(feats, MODELS, SEASONS).dropna(subset=PROB_COLS)
    frames = {m: f.set_index("match_id") for m, f in preds.groupby("model")}
    common = sorted(set.intersection(*(set(f.index) for f in frames.values())))
    base = frames[MODELS[0]].loc[common]
    y = encode_result(base)
    day = pd.to_datetime(base["kickoff_date"]).to_numpy()
    loss = {m: M.per_row_log_loss(frames[m].loc[common, PROB_COLS].to_numpy(), y) for m in MODELS}
    right = {m: (frames[m].loc[common, PROB_COLS].to_numpy().argmax(1) == y).astype(float) for m in MODELS}
    out = {"matches": len(common), "seasons": SEASONS, "windows": {}}
    start, end = day.min(), day.max()
    for w in WINDOWS:
        res = {}
        for a, b in PAIRS:
            ll, rf, ns = [], [], []
            t = start
            while t + np.timedelta64(w, "D") <= end + np.timedelta64(1, "D"):
                m = (day >= t) & (day < t + np.timedelta64(w, "D"))
                if m.sum() >= MIN_MATCHES:
                    ll.append(float((loss[a][m] - loss[b][m]).mean()))
                    rf.append(float(100 * (right[a][m] - right[b][m]).mean()))
                    ns.append(int(m.sum()))
                t = t + np.timedelta64(STEP, "D")
            q = lambda v: [round(float(x), 4) for x in np.percentile(v, [5, 50, 95])]  # noqa: E731
            res[f"{a} - {b}"] = {"windows": len(ll), "median_matches": int(np.median(ns)) if ns else 0,
                                 "log_loss_diff_p5_p50_p95": q(ll) if ll else None,
                                 "right_per_100_p5_p50_p95": q(rf) if rf else None,
                                 "whole_period_log_loss_diff": round(float((loss[a] - loss[b]).mean()), 4)}
        out["windows"][f"{w} days"] = res
    with open("variability_check.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
