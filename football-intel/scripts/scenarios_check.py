"""D137-D138: build the weekend scenarios and the tickets once on a copy of the saved state.

Run by the read-only model-check workflow (study scenarios_check). Writes only
scenarios_check.json in the check folder; nothing goes to the site or by e-mail.
"""

import json
import sys

sys.path.insert(0, "src")
from footintel.api.dashboard import scenarios, tickets  # noqa: E402

sc = scenarios()
tk = tickets()
out = {"scenarios": sc, "tickets": [{"date": d["date"], "missing": d["missing"],
                                     "tickets": [{"tag": t["tag"], "odds": t["odds"], "prob": t["prob"],
                                                  "legs": [{"match": x["match"], "label": x["label"], "checks": x.get("checks"),
                                                            "reason": x.get("reason")} for x in t["legs"]]}
                                                 for t in d["tickets"]]} for d in tk["days"]]}
with open("scenarios_check.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1, default=str)
print(f"weekend {sc['from']} to {sc['to']}: {len(sc['matches'])} matches")
for m in sc["matches"][:40]:
    s = m["scenes"]
    win = next(x for x in s["main"] if x["code"] == "fav_win")
    back = next(x for x in s["turns"] if x["code"] == "comeback")
    print(f"{m['date']} {m['home']} - {m['away']} [{m['source']}] {s['band']}: fav wins now {win['now']:.2f}, "
          f"past {win['past']}; comeback past {back['past']}; timing {len(m['timing'])}; signals {len(m['signals'])}; "
          f"level {m['level']}")
for d in out["tickets"]:
    print(d["date"], [(t["tag"], t["odds"], round(t["prob"], 3), len(t["legs"])) for t in d["tickets"]], d["missing"])
    for t in d["tickets"]:
        if t["tag"] in ("R", "E"):
            for x in t["legs"]:
                print(f"  {t['tag']} {x['match']} : {x['label']} {x['checks']}\n     {x['reason']}")
passing = [x for d in tk["days"] for m in d["matches"] for x in m["alternatives"] if x.get("ok") and m["followed"]]
print(f"selections of the owner's teams passing the four checks: {len(passing)}")
for d in tk["days"]:
    ok = [(m["match"], x["key"], x["prob"], x["price"], m["ticket_ok"]) for m in d["matches"] if m["followed"]
          for x in m["alternatives"] if x.get("ok")]
    print(d["date"], len({o[0] for o in ok}), "matches with a passing selection")
    for o in ok:
        print("   ", o)
sys.exit(0 if sc["matches"] else 1)
