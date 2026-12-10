/* D135: reads the text of a betPawa events page that the owner copied by hand (select all, copy).
   Nothing here fetches betPawa: the owner pastes, the page shows what it read, the owner saves.
   Kept apart from site.js so the same function runs in the browser and in a Node test. */
(function (root) {
  // Selections of each market, in betPawa's display order, and the journal's market code.
  const MARKETS = {
    "1X2": { code: "1X2", sels: ["H", "D", "A"], labels: { "1": "H", X: "D", "2": "A" } },
    DC: { code: "DC", sels: ["1X", "12", "X2"], labels: { "1X": "1X", "12": "12", X2: "X2" } },
    "1UP": { code: "1UP", sels: ["1", null, "2"], labels: { "1": "1", X: null, "2": "2" } },
    "2UP": { code: "2UP", sels: ["1", null, "2"], labels: { "1": "1", X: null, "2": "2" } },
    BTTS: { code: "BTTS", sels: ["Y", "N"], labels: { oui: "Y", yes: "Y", gg: "Y", non: "N", no: "N", ng: "N" } },
    "OU1.5": { code: "OU1.5", sels: ["O", "U"], labels: { plus: "O", over: "O", moins: "U", under: "U" } },
    "OU2.5": { code: "OU2.5", sels: ["O", "U"], labels: { plus: "O", over: "O", moins: "U", under: "U" } },
    "OU3.5": { code: "OU3.5", sels: ["O", "U"], labels: { plus: "O", over: "O", moins: "U", under: "U" } },
    FG: { code: "FG", sels: ["1", null, "2"], labels: { "1": "1", aucun: null, none: null, "2": "2" } },
  };
  const DAYWORDS = /^(aujourd'?hui|today|demain|tomorrow|lun|mar|mer|jeu|ven|sam|dim|mon|tue|wed|thu|fri|sat|sun)/i;
  const ODD = /^\d{1,3}[.,]\d{2}$/;
  const DATE = /(\d{1,2})[/.](\d{1,2})(?:[/.](\d{2,4}))?/;
  const TIME = /(\d{1,2}):(\d{2})/;
  // Lines that are page furniture, never a team.
  const NOISE = /^(football|soccer|live|en direct|1x2|double chance|both teams|les deux|over|under|plus|moins|\+?\d+|cotes|odds|paris|bet|sport|toutes|all|filtrer|trier|sort|chargement|loading)$/i;

  function isoDay(d, m, y, today) {
    let year = y ? Number(y.length === 2 ? "20" + y : y) : today.getFullYear();
    // A date without year that already passed by more than a month belongs to next year.
    if (!y && new Date(year, m - 1, d) < new Date(today.getFullYear(), today.getMonth() - 1, today.getDate())) year += 1;
    return `${year}-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
  }

  function relDay(word, today) {
    const t = new Date(today);
    if (/^(demain|tomorrow)/i.test(word)) t.setDate(t.getDate() + 1);
    return t.toISOString().slice(0, 10);
  }

  // Returns { rows: [{ date, time, home, away, market, selection, price }], skipped: [text] }.
  function parse(text, market, today = new Date()) {
    const spec = MARKETS[market];
    if (!spec) throw new Error("marché inconnu");
    const lines = text.split(/\r?\n/).map((l) => l.replace(/\s+/g, " ").trim()).filter(Boolean);
    const rows = [], skipped = [];
    let day = null, time = null, teams = [], odds = [], labels = [];
    const flush = () => {
      if (teams.length >= 2 && odds.length >= spec.sels.length) {
        const picks = odds.slice(0, spec.sels.length);
        const lab = labels.slice(0, spec.sels.length).map((l) => (l == null ? undefined : spec.labels[l.toLowerCase()] ?? spec.labels[l]));
        picks.forEach((p, i) => {
          const sel = lab.length === picks.length && lab.every((x) => x !== undefined) ? lab[i] : spec.sels[i];
          if (sel) rows.push({ date: day, time, home: teams[0], away: teams[1], market: spec.code, selection: sel, price: p });
        });
      } else if (teams.length) {
        skipped.push(teams.join(" – "));
      }
      teams = []; odds = []; labels = [];
    };
    for (const line of lines) {
      const dm = line.match(DATE), tm = line.match(TIME);
      const looksDate = (dm || DAYWORDS.test(line) || tm) && line.length <= 40 && !/[a-z]{4,}.*[a-z]{4,}.*\d{2}:\d{2}/i.test(line) && !ODD.test(line);
      if (looksDate) {
        flush();
        if (dm) day = isoDay(Number(dm[1]), Number(dm[2]), dm[3], today);
        else if (DAYWORDS.test(line) && /^(aujourd|today|demain|tomorrow)/i.test(line)) day = relDay(line, today);
        time = tm ? `${tm[1].padStart(2, "0")}:${tm[2]}` : time;
        continue;
      }
      if (ODD.test(line)) { odds.push(Number(line.replace(",", "."))); continue; }
      const lower = line.toLowerCase();
      if (line.length <= 4 && (spec.labels[line] !== undefined || spec.labels[lower] !== undefined)) { labels.push(line); continue; }
      if (NOISE.test(line) || !/[a-zA-ZÀ-ÿ]{2}/.test(line)) continue;
      if (odds.length) flush();  // a new name after the prices starts the next match
      if (teams.length < 2) teams.push(line);
      else { flush(); teams.push(line); }
    }
    flush();
    return { rows: rows.filter((r) => r.date && r.price > 1 && r.price < 1000), skipped };
  }

  const api = { parse, MARKETS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.fiBetpawa = api;
})(typeof window !== "undefined" ? window : globalThis);
