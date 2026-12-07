/* GRAWL ranking engine — shared by rankings, profiles and captain pages */
window.GR = (() => {
  const PTS = { Chapter: [25, 18, 12, 5, 2], State: [100, 70, 50, 20, 5], Regional: [200, 140, 100, 40, 10], National: [400, 280, 200, 80, 20], World: [800, 560, 400, 160, 40] };
  const K = { Chapter: 24, State: 32, Regional: 40, National: 48, World: 48 };
  const CLASSES = ["Lightweight", "Welterweight", "Middleweight", "Light heavy", "Heavyweight", "Super heavy", "Women's lightweight", "Women's middleweight", "Women's heavyweight", "Women's super heavy"];
  const pts = (tier, place) => { const t = PTS[tier] || PTS.Chapter; return place === 1 ? t[0] : place === 2 ? t[1] : place === 3 ? t[2] : place >= 4 && place <= 8 ? t[3] : t[4]; };
  const parse = (s) => { const [y, m, d] = String(s).split("-").map(Number); return new Date(y, (m || 1) - 1, d || 1); };

  async function load() {
    try { const r = await fetch("/api/league", { cache: "no-store" }); if (r.ok && (r.headers.get("content-type") || "").includes("json")) { const d = await r.json(); if (d.pullers && d.pullers.length) return { ...d, live: true }; } } catch (e) {}
    try { const r = await fetch("data/league.json", { cache: "no-store" }); if (r.ok) return { ...(await r.json()), live: false }; } catch (e) {}
    return { pullers: [], matches: [], placements: [], live: false };
  }

  function compute(L) {
    const P = {}; L.pullers.forEach((p) => (P[p.id] = { ...p, rating: { R: 1200, L: 1200 }, w: 0, l: 0, wa: { R: 0, L: 0 }, la: { R: 0, L: 0 }, points: {}, history: [], h2h: {} }));
    const get = (id) => P[id] || (P[id] = { id, name: id, rating: { R: 1200, L: 1200 }, w: 0, l: 0, wa: { R: 0, L: 0 }, la: { R: 0, L: 0 }, points: {}, history: [], h2h: {} });
    const yearAgo = new Date(); yearAgo.setFullYear(yearAgo.getFullYear() - 1);
    [...L.matches].sort((a, b) => a.date.localeCompare(b.date)).forEach((m) => {
      const W = get(m.w), Lo = get(m.l), a = m.arm || "R", k = K[m.tier] || 24;
      const ex = 1 / (1 + 10 ** ((Lo.rating[a] - W.rating[a]) / 400)), d = Math.round(k * (1 - ex));
      W.rating[a] += d; Lo.rating[a] -= d; W.w++; Lo.l++; W.wa[a]++; Lo.la[a]++;
      (W.h2h[m.l] = W.h2h[m.l] || { w: 0, l: 0 }).w++; (Lo.h2h[m.w] = Lo.h2h[m.w] || { w: 0, l: 0 }).l++;
      W.history.push({ ...m, kind: "match", result: "W", vs: m.l, delta: d }); Lo.history.push({ ...m, kind: "match", result: "L", vs: m.w, delta: -d });
    });
    L.placements.forEach((p) => {
      const X = get(p.p), v = pts(p.tier, p.place), key = (p.cls || "Open") + "|" + (p.arm || "R");
      if (parse(p.date) >= yearAgo) X.points[key] = (X.points[key] || 0) + v;
      X.history.push({ ...p, kind: "place", pts: v });
    });
    Object.values(P).forEach((x) => x.history.sort((a, b) => b.date.localeCompare(a.date)));
    return P;
  }

  function board(P, cls, arm) {
    return Object.values(P).map((p) => {
      const pt = cls === "All" ? Object.entries(p.points).filter(([k]) => k.endsWith("|" + arm)).reduce((s, [, v]) => s + v, 0) : p.points[cls + "|" + arm] || 0;
      return { ...p, pt, rt: p.rating[arm], rec: `${p.wa[arm]}-${p.la[arm]}` };
    }).filter((p) => p.pt > 0 || p.wa[arm] + p.la[arm] > 0).sort((a, b) => b.pt - a.pt || b.rt - a.rt);
  }
  const name = (P, id) => (P[id] ? P[id].name : id);
  return { load, compute, board, name, CLASSES, pts, parse };
})();
