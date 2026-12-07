// GET  /api/league            -> public league data (pullers, matches, placements)
// POST /api/league  (captain) -> {action, ...} add/remove pullers, matches, placements
import { getStore } from "@netlify/blobs";

const json = (b, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
const authed = (req) => { const pin = process.env.GRAWL_CAPTAIN_PIN; return pin && req.headers.get("x-captain-pin") === pin; };
const slug = (s) => String(s || "").toLowerCase().trim().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40);
const clean = (s, n = 80) => String(s ?? "").replace(/[<>]/g, "").trim().slice(0, n);
const EMPTY = { pullers: [], matches: [], placements: [], refs: [], updated: null };

export default async (req) => {
  const store = getStore("grawl");
  let league = (await store.get("league", { type: "json" })) || structuredClone(EMPTY);
  if (req.method === "GET") return json(league);
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  if (!authed(req)) return json({ error: "Captain PIN required" }, 401);
  let b; try { b = await req.json(); } catch { return json({ error: "Bad JSON" }, 400); }

  const ensure = (name, extra = {}) => {
    const id = slug(name); if (!id) return null;
    let p = league.pullers.find((x) => x.id === id);
    if (!p) { p = { id, name: clean(name, 40), chapter: "", cls: "", style: "", trade: "" }; league.pullers.push(p); }
    for (const k of ["chapter", "cls", "style", "trade"]) if (extra[k]) p[k] = clean(extra[k], 40);
    return id;
  };
  const base = { date: clean(b.date, 10), event: clean(b.event), tier: clean(b.tier, 12), cls: clean(b.cls, 30), arm: b.arm === "L" ? "L" : "R", div: clean(b.div, 20) };
  const id = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);

  switch (b.action) {
    case "puller": { const pid = ensure(b.name, b); if (!pid) return json({ error: "Name required" }, 400); break; }
    case "match": {
      const w = ensure(b.winner), l = ensure(b.loser);
      if (!w || !l || w === l) return json({ error: "Two different pullers required" }, 400);
      league.matches.push({ id: id(), ...base, w, l }); break;
    }
    case "placements": {
      const rows = Array.isArray(b.rows) ? b.rows.slice(0, 64) : [];
      for (const r of rows) { const pid = ensure(r.name); if (pid) league.placements.push({ id: id(), ...base, p: pid, place: Math.max(0, parseInt(r.place) || 0) }); }
      break;
    }
    case "ref": {
      const rid = slug(b.name); if (!rid) return json({ error: "Name required" }, 400);
      league.refs = (league.refs || []).filter((r) => r.id !== rid);
      league.refs.push({ id: rid, name: clean(b.name, 40), level: Math.min(3, Math.max(1, parseInt(b.level) || 1)), chapter: clean(b.chapter, 40), date: clean(b.date, 10) });
      break;
    }
    case "unref": { league.refs = (league.refs || []).filter((r) => r.id !== slug(b.name)); break; }
    case "delete": {
      league.matches = league.matches.filter((m) => m.id !== b.id);
      league.placements = league.placements.filter((m) => m.id !== b.id); break;
    }
    default: return json({ error: "Unknown action" }, 400);
  }
  league.updated = new Date().toISOString();
  await store.setJSON("league", league);
  return json(league);
};
export const config = { path: "/api/league" };
