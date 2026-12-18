"""D138: Scénarios du week-end."""

from datetime import date

import pandas as pd

from footintel.analysis import weekend as W


def _past(n=200):
    # A strong home favourite (60-70 % band): leads at the break 2 times in 4, wins 3 times in 4;
    # once in 4 the away side leads at the break, and the home side still draws.
    scores = [(2, 0, 1, 0), (1, 0, 0, 0), (3, 1, 2, 0), (1, 1, 0, 1)]
    rows = []
    for i in range(n):
        hg, ag, hh, ha = scores[i % 4]
        rows.append({"competition": "ENG-PL", "p1": 0.65, "p2": 0.12, "home_goals": hg, "away_goals": ag,
                     "ht_home_goals": hh, "ht_away_goals": ha})
    return pd.DataFrame(rows)


def test_history_counts_scenes_by_competition_and_strength():
    h = W.history(_past())
    row = h[("ENG-PL", W.band_of(0.65))]
    assert row["n"] == 200 and row["fav_win"] == 150 and row["fav_ht_lead"] == 100
    assert row["dog_ht_lead"] == 50 and row["comeback"] == 50 and row["ht_00"] == 50
    assert h[(None, W.band_of(0.65))]["n"] == 200


def test_scenes_read_now_and_past_and_name_the_teams():
    h = W.history(_past())
    sc = W.scenes(0.66, 0.13, 0.55, "ENG-PL", {"h": "Arsenal", "a": "Everton"}, h)
    assert sc["fav"] == "h" and sc["band"] == "net favori" and sc["where"] == "dans ce championnat"
    win = next(x for x in sc["main"] if x["code"] == "fav_win")
    assert win["text"] == "Arsenal gagne le match" and abs(win["past"]["rate"] - 0.75) < 1e-9
    back = next(x for x in sc["turns"] if x["code"] == "comeback")
    assert back["past"] == {"rate": 1.0, "n": 50} and "Everton mène" in back["given"]
    assert 0 < next(x for x in sc["counter"] if x["code"] == "dog_ht_lead")["now"] < 0.3
    # Another league with no history falls back to the five leagues.
    assert W.scenes(0.66, 0.13, 0.55, "ITA-SA", {"h": "A", "a": "B"}, h)["where"] == "dans les 5 grands championnats"


def test_timing_and_weekend_window():
    lines = W.timing({"fh_scored8_h": 6.0, "fh_conceded8_h": 2.0, "fh_scored8_a": float("nan"),
                      "fh_conceded8_a": float("nan")}, {"h": "Arsenal", "a": "Everton"})
    assert lines == ["Arsenal a marqué avant la pause dans 6 de ses 8 derniers matchs et a encaissé avant la pause dans 2."]
    assert W.weekend_days(date(2026, 12, 17)) == (date(2026, 12, 18), date(2026, 12, 20))  # Thursday
    assert W.weekend_days(date(2026, 12, 19)) == (date(2026, 12, 19), date(2026, 12, 20))  # Saturday
