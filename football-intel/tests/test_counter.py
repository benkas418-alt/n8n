"""D129: scenario and counter-scenario."""

from datetime import date, timedelta

import numpy as np
import pandas as pd

from footintel.analysis import counter as C


def _matches(n_days: int = 12) -> pd.DataFrame:
    """Two teams that play each other every day; 'A' always wins 2-1 with a first-half goal."""
    rows = []
    for i in range(n_days):
        rows.append({"match_id": i, "kickoff_date": date(2026, 9, 1) + timedelta(days=i), "season": 2026,
                     "competition": "GER-BL", "home": "A", "away": "B", "home_goals": 2.0, "away_goals": 1.0,
                     "ht_home_goals": 1.0, "ht_away_goals": 0.0, "home_sot": 6.0, "away_sot": 3.0,
                     "p1": 0.6, "px": 0.22, "p2": 0.18})
    rows[-1] |= {"home_goals": np.nan, "away_goals": np.nan, "ht_home_goals": np.nan, "ht_away_goals": np.nan}
    return pd.DataFrame(rows)


def test_team_facts_use_earlier_days_only():
    f = C.team_facts(_matches()).set_index("match_id")
    assert np.isnan(f.loc[0, "form5_h"])  # no history yet
    assert f.loc[5, "form5_h"] == 3.0 and f.loc[5, "form5_a"] == 0.0
    assert np.isnan(f.loc[5, "fh_scored8_h"]) and f.loc[8, "fh_scored8_h"] == 8
    assert f.loc[11, "ga8_a"] == 2.0  # the unplayed last match still gets facts from the days before


def test_signals_and_reading_carry_their_record():
    f = C.team_facts(_matches()).set_index("match_id")
    row = f.loc[11].to_dict() | {"p1": 0.6, "px": 0.22, "p2": 0.18, "p_over": 0.55}
    codes = {c for c, _ in C.active(row)}
    assert "fav_slow_start" not in codes and "dog_hot" not in codes  # A scores early, B never wins
    records = {"fav_lucky": {"fav_win": {"status": "piste", "effect": -0.034, "n": 238}}}
    row_lucky = row | {"sotdiff5_h": -1.0}
    rd = C.reading(row_lucky, {"h": "A", "a": "B"}, records)
    item = next(s for s in rd["signals"] if s["code"] == "fav_lucky")
    assert item["best"] == "piste" and "3 points de moins" in item["records"][0]["text"]
    assert rd["level"] == "possible" and rd["signals"][0]["code"] == "fav_lucky"  # measured signals first
    assert C.email_lines(rd)[0] == "   Contre-scénario possible : Un signal va dans ce sens, sans preuve solide."


def test_journal_settles_a_counter_scenario(tmp_path):
    rd = {"level": "possible", "prices": {"p1": 0.6, "px": 0.22, "p2": 0.18, "p_over": 0.55},
          "signals": [{"code": "fav_lucky", "side": "h", "text": "A gagne plus qu'il ne joue",
                       "records": [{"outcome": "fav_win", "status": "piste", "effect": -0.034, "n": 238}]}]}
    e = C.entry(7, "2026-12-05", "A", "B", rd)
    assert C.archive(tmp_path, [e], date(2026, 12, 5)) == 1
    assert C.archive(tmp_path, [e | {"level": "aucun"}], date(2026, 12, 5)) == 0  # first version wins
    score = {"home_goals": 1, "away_goals": 1, "ht_home_goals": 0, "ht_away_goals": 0}
    case = C.settle(e, score)[0]
    assert case["happened"] and not case["towards"] and abs(case["chance"] - 0.4) < 1e-9
    lines = C.week_lines(tmp_path, {7: score}, "2026-11-29", "2026-12-05")
    assert "1 réalisé(s)" in lines[1] and "A – B (1-1)" in lines[2]
