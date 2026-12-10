"""D133: a team of experts, step 1 — one small expert per competition on top of Hermès.

Owner's idea (2026-12-10): next to the standard model, small models per competition and per
scenario, so each kind of match has its own expert. An expert here does not start from zero: it
corrects Hermès (the standard model) where its competition shows a steady bias, and stays silent
otherwise. Scenario experts were already tested one by one in D129 (only one signal confirmed);
they join the team later with the same rule.

Expert of one competition and one market, fitted only on that competition's past matches, on
Hermès's out-of-sample predictions (never on matches Hermès was trained on):
  - 1X2: p' ∝ exp(t · log p_k + b_k), b_home = 0 (a temperature and two shifts);
  - over 2.5 and BTTS: logit p' = t · logit p + b.
A penalty pulls t to 1 and b to 0 (PENALTY, worth about 50 matches), so a small competition
stays close to Hermès. Fewer than MIN_TRAIN past matches: no expert, Hermès alone.

Walk-forward: Hermès is predicted season by season from 2018-19; each expert of test season S
learns from Hermès's predictions of seasons before S. Test seasons 2021-22 to 2025-26.

Rule fixed before the run (D9): the team (every expert together) is kept for a market only if
its log loss is lower than Hermès's by 0.002 or more AND the 95 % interval is below 0. One
expert alone counts only under the same rule inside its competition; with about 24
competition-market pairs, one pass by chance is possible, so a lone pass is a lead, not a result.

Run from football-intel/: python scripts/experts_check.py
Writes experts_check.json and prints it.
"""

import json
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

sys.path.insert(0, "src")
from footintel.db.session import get_engine  # noqa: E402
from footintel.evaluation import metrics as M  # noqa: E402
from footintel.evaluation.backtest import walk_forward  # noqa: E402
from footintel.features.builder import build_features  # noqa: E402
from footintel.features.dataset import load_matches  # noqa: E402
from footintel.models.base import PROB_COLS, encode_result  # noqa: E402

REF = "routed_competition"
HISTORY = list(range(2018, 2026))
TESTS = [2021, 2022, 2023, 2024, 2025]
PENALTY, MIN_TRAIN, GAIN, SAMPLES = 50.0, 300, 0.002, 2000
EPS = 1e-9


def fit_1x2(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    lp = np.log(p.clip(EPS, 1))

    def loss(w):
        z = w[0] * lp + np.array([0.0, w[1], w[2]])
        z -= z.max(1, keepdims=True)
        q = np.exp(z) / np.exp(z).sum(1, keepdims=True)
        return -np.log(q[np.arange(len(y)), y].clip(EPS, 1)).sum() + PENALTY * ((w[0] - 1) ** 2 + w[1] ** 2 + w[2] ** 2)

    return minimize(loss, np.array([1.0, 0.0, 0.0]), method="L-BFGS-B").x


def apply_1x2(p: np.ndarray, w: np.ndarray) -> np.ndarray:
    z = w[0] * np.log(p.clip(EPS, 1)) + np.array([0.0, w[1], w[2]])
    z -= z.max(1, keepdims=True)
    return np.exp(z) / np.exp(z).sum(1, keepdims=True)


def _logit(p):
    p = p.clip(EPS, 1 - EPS)
    return np.log(p / (1 - p))


def fit_bin(p: np.ndarray, y: np.ndarray) -> np.ndarray:
    lg = _logit(p)

    def loss(w):
        q = 1 / (1 + np.exp(-(w[0] * lg + w[1])))
        q = q.clip(EPS, 1 - EPS)
        return -(y * np.log(q) + (1 - y) * np.log(1 - q)).sum() + PENALTY * ((w[0] - 1) ** 2 + w[1] ** 2)

    return minimize(loss, np.array([1.0, 0.0]), method="L-BFGS-B").x


def apply_bin(p: np.ndarray, w: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-(w[0] * _logit(p) + w[1])))


def outcomes(f: pd.DataFrame) -> dict:
    total = f["home_goals"] + f["away_goals"]
    return {"1x2": encode_result(f), "over25": (total > 2.5).astype(float).to_numpy(),
            "btts": ((f["home_goals"] > 0) & (f["away_goals"] > 0)).astype(float).to_numpy()}


def row_loss(market: str, p, y) -> np.ndarray:
    return M.per_row_log_loss(p, y) if market == "1x2" else M.binary_log_loss(p, y)


def verdict(diff: np.ndarray) -> dict:
    lo, hi = M.bootstrap_mean_ci(diff, samples=SAMPLES)
    mean = float(diff.mean())
    state = "better" if mean <= -GAIN and hi < 0 else "worse" if lo > 0 else "no proven difference"
    return {"n": int(len(diff)), "diff": round(mean, 4), "ci": [round(lo, 4), round(hi, 4)], "verdict": state}


def main() -> None:
    feats = build_features(load_matches(get_engine()))
    odds = set(feats.loc[feats["mkt_p_home"].notna(), "match_id"])
    preds = walk_forward(feats, [REF], HISTORY).dropna(subset=PROB_COLS + ["p_over_2_5", "p_btts"])
    preds = preds.reset_index(drop=True)
    cols = {"1x2": PROB_COLS, "over25": "p_over_2_5", "btts": "p_btts"}
    expert = {k: preds[c].to_numpy(copy=True) for k, c in cols.items()}
    tested = preds["season"].isin(TESTS).to_numpy()
    weights: dict = {}
    for s in TESTS:
        for comp in preds["competition"].unique():
            train = (preds["season"] < s) & (preds["competition"] == comp)
            test = ((preds["season"] == s) & (preds["competition"] == comp)).to_numpy()
            if train.sum() < MIN_TRAIN or not test.any():
                continue
            tr = preds[train]
            ys = outcomes(tr)
            w1 = fit_1x2(tr[PROB_COLS].to_numpy(), ys["1x2"])
            expert["1x2"][test] = apply_1x2(preds.loc[test, PROB_COLS].to_numpy(), w1)
            wb = {}
            for k in ("over25", "btts"):
                wb[k] = fit_bin(tr[cols[k]].to_numpy(), ys[k])
                expert[k][test] = apply_bin(preds.loc[test, cols[k]].to_numpy(), wb[k])
            if s == TESTS[-1]:
                weights[comp] = {"1x2": [round(float(v), 3) for v in w1],
                                 **{k: [round(float(v), 3) for v in wb[k]] for k in wb}, "train": int(train.sum())}
    t = preds[tested]
    ys = outcomes(t)
    has_odds = t["match_id"].isin(odds).to_numpy()
    out = {"matches": int(tested.sum()), "test_seasons": TESTS, "team": {}, "by_competition": {}, "weights_last_season": weights}
    for k, c in cols.items():
        base = row_loss(k, t[c].to_numpy(), ys[k])
        exp = row_loss(k, expert[k][tested], ys[k])
        d = exp - base
        out["team"][k] = {"all": verdict(d), "with_odds": verdict(d[has_odds]), "without_odds": verdict(d[~has_odds])}
        for comp in t["competition"].unique():
            m = (t["competition"] == comp).to_numpy()
            if m.sum() >= 150:
                out["by_competition"].setdefault(comp, {})[k] = verdict(d[m])
    with open("experts_check.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
