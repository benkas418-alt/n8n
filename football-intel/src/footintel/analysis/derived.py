"""Derived markets (D131, phase 1): one formula for every selection the owner plays.

From a 1X2 and an over 2.5 probability, independent Poisson goal rates give the double chance,
1UP, 2UP, double chance 1UP and 2UP, first goal, BTTS and over/under 1.5, 2.5 and 3.5.
The early-payout markets and the first goal rest on ASSUMPTION: the history has no goal
minutes, so these markets are derived, never checked on their own.
"""

import numpy as np
from scipy.stats import poisson

from footintel.analysis.value import _fit_lambdas, path_markets

ASSUMPTION = ("1UP, 2UP and first goal: goals of each team come from independent Poisson rates fitted "
              "to the 1X2 and the over 2.5, in random order (D58, D66). Not checked on goal minutes.")


def dc_up(lh: float, la: float, need: int, n_max: int = 16) -> tuple[float, float, float]:
    """P(1X), P(X2), P(12) with betPawa's early payout: paid as soon as a covered team leads
    by `need` goals, else settled on the final result. Goals in random order."""
    q = lh / (lh + la)
    pn = poisson.pmf(np.arange(n_max), lh + la)
    dp = {(0, False, False): 1.0}  # score difference, home led by `need`, away led by `need`
    out = np.zeros(3)
    for n in range(n_max):
        for (s, h, a), p in dp.items():
            w = pn[n] * p
            out += w * np.array([h or s >= 0, a or s <= 0, h or a or s != 0])
        new: dict = {}
        for (s, h, a), p in dp.items():
            for step, pr in ((1, q), (-1, 1 - q)):
                t = s + step
                key = (t, h or t >= need, a or t <= -need)
                new[key] = new.get(key, 0.0) + p * pr
        dp = new
    return float(out[0]), float(out[1]), float(out[2])


def selections(p1: float, p2: float, p_over: float | None) -> dict[str, float]:
    """Every selection's probability from a fair 1X2 and over 2.5. See ASSUMPTION."""
    lh, la = _fit_lambdas(p1, p2, (1.4, 1.1), p_over)
    pm = path_markets(lh, la)
    goals = np.arange(11)
    grid = np.outer(poisson.pmf(goals, lh), poisson.pmf(goals, la))
    total = goals[:, None] + goals[None, :]
    px = 1 - p1 - p2
    # The goal rates match the 1X2 only approximately: an early-payout market is the exact
    # 1X2 or double chance plus what the early payout adds under those rates.
    f1, fx = float(np.tril(grid, -1).sum()), float(np.trace(grid))
    f2 = 1 - f1 - fx
    btts = (1 - np.exp(-lh)) * (1 - np.exp(-la))
    out = {"1": p1, "X": px, "2": p2, "1X": p1 + px, "X2": px + p2, "12": p1 + p2,
           "1UP_1": p1 + pm["up1_home"] - f1, "1UP_2": p2 + pm["up1_away"] - f2,
           "2UP_1": p1 + pm["up2_home"] - f1, "2UP_2": p2 + pm["up2_away"] - f2,
           "FG_1": pm["first_home"], "FG_2": pm["first_away"], "BTTS_Y": btts, "BTTS_N": 1 - btts}
    for need, tag in ((1, "DC1UP"), (2, "DC2UP")):
        d1x, dx2, d12 = dc_up(lh, la, need)
        out[f"{tag}_1X"] = p1 + px + d1x - (f1 + fx)
        out[f"{tag}_X2"] = px + p2 + dx2 - (fx + f2)
        out[f"{tag}_12"] = p1 + p2 + d12 - (f1 + f2)
    out = {k: min(max(v, 0.0), 1.0) for k, v in out.items()}
    for line in (1.5, 2.5, 3.5):
        over = float(grid[total > line].sum())
        out[f"+{line}"], out[f"-{line}"] = over, 1 - over
    return {k: float(v) for k, v in out.items()}
