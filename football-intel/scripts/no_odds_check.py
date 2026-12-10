"""D132: a fallback model for matches without bookmaker odds (owner's request, 2026-12-10).

Hermès predicts a match without odds with its "without odds" branch: a logistic model on Elo and
competition trends for the 1X2, a Poisson model for the goals. Candidates, on exactly the same
matches without odds:
  - lightgbm_core: LightGBM for the 1X2 and the goals, trained with no bookmaker input;
  - blend: half Hermès, half lightgbm_core (geometric mean for the 1X2, average for the goals);
  - elo_poisson: the plain Elo model, as a floor.

Walk-forward: each season 2021-22 to 2025-26 is predicted by models trained on the seasons
before it. The rule is fixed before the run (D9): a candidate replaces Hermès on a market only if
its log loss is lower by 0.002 or more AND the 95 % interval of the paired difference is below 0.
A market where the candidate is worse beyond chance (interval above 0) is a failure for that market.

Run from football-intel/: python scripts/no_odds_check.py [--seasons 2021,2022,2023,2024,2025]
Writes no_odds_check.json and prints a summary.
"""

import argparse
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

REF = "routed_competition"
MODELS = [REF, "lightgbm_core", "elo_poisson"]
GAIN, SAMPLES = 0.002, 2000


def losses(f: pd.DataFrame) -> pd.DataFrame:
    """Per-match log loss of the 1X2, over 2.5 and BTTS."""
    y = encode_result(f)
    total = f["home_goals"] + f["away_goals"]
    over = (total > 2.5).astype(float).to_numpy()
    btts = ((f["home_goals"] > 0) & (f["away_goals"] > 0)).astype(float).to_numpy()
    return pd.DataFrame({"1x2": M.per_row_log_loss(f[PROB_COLS].to_numpy(), y),
                         "over25": M.binary_log_loss(f["p_over_2_5"].to_numpy(), over),
                         "btts": M.binary_log_loss(f["p_btts"].to_numpy(), btts)}, index=f.index)


def blend(a: pd.DataFrame, b: pd.DataFrame) -> pd.DataFrame:
    out = a.copy()
    z = np.exp(0.5 * np.log(a[PROB_COLS].clip(1e-12, 1).to_numpy()) + 0.5 * np.log(b[PROB_COLS].clip(1e-12, 1).to_numpy()))
    out[PROB_COLS] = z / z.sum(axis=1, keepdims=True)
    for c in ("p_over_2_5", "p_btts"):
        out[c] = (a[c] + b[c]) / 2
    return out


def verdict(diff: np.ndarray) -> dict:
    lo, hi = M.bootstrap_mean_ci(diff, samples=SAMPLES)
    mean = float(diff.mean())
    state = "better" if mean <= -GAIN and hi < 0 else "worse" if lo > 0 else "no proven difference"
    return {"n": int(len(diff)), "diff": round(mean, 4), "ci": [round(lo, 4), round(hi, 4)], "verdict": state}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seasons", default="2021,2022,2023,2024,2025")
    seasons = [int(s) for s in ap.parse_args().seasons.split(",")]
    feats = build_features(load_matches(get_engine()))
    no_odds = set(feats.loc[feats["mkt_p_home"].isna(), "match_id"])
    preds = walk_forward(feats, MODELS, seasons)
    preds = preds[preds["match_id"].isin(no_odds)].dropna(subset=PROB_COLS + ["p_over_2_5", "p_btts"])
    frames = {m: f.set_index("match_id") for m, f in preds.groupby("model")}
    common = sorted(set.intersection(*(set(f.index) for f in frames.values())))
    frames = {m: f.loc[common] for m, f in frames.items()}
    frames["blend"] = blend(frames[REF], frames["lightgbm_core"])
    ref = frames[REF]
    base = losses(ref)
    out = {"matches": len(common), "seasons": seasons,
           "competitions": ref["competition"].value_counts().to_dict(), "results": {}}
    for name, f in frames.items():
        lo = losses(f)
        acc = float((f[PROB_COLS].to_numpy().argmax(1) == encode_result(f)).mean())
        res = {"accuracy_1x2": round(acc, 4), "log_loss": {k: round(float(lo[k].mean()), 4) for k in lo}}
        if name != REF:
            res["vs_hermes"] = {k: verdict((lo[k] - base[k]).to_numpy()) for k in lo}
            res["by_season_1x2"] = {s: round(float((lo["1x2"] - base["1x2"])[ref["season"] == s].mean()), 4)
                                    for s in seasons if (ref["season"] == s).any()}
            res["by_competition_1x2"] = {c: verdict((lo["1x2"] - base["1x2"])[ref["competition"] == c].to_numpy())
                                         for c in ref["competition"].unique() if (ref["competition"] == c).sum() >= 100}
        out["results"][name] = res
    with open("no_odds_check.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
