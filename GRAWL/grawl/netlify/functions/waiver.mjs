// POST /api/waiver            -> public: sign a waiver, returns {id, code}
// GET  /api/waiver?id=        -> public: verify a pass (name, signed date, check-in status)
// GET  /api/waiver?list=1     -> captain: all waivers (optionally &event=)
// PATCH /api/waiver           -> captain: {id, weight, cls, arm} check in
import { getStore } from "@netlify/blobs";

const json = (b, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
const authed = (req) => { const pin = process.env.GRAWL_CAPTAIN_PIN; return pin && req.headers.get("x-captain-pin") === pin; };
const clean = (s, n = 80) => String(s ?? "").replace(/[<>]/g, "").trim().slice(0, n);

export default async (req) => {
  const store = getStore("grawl-waivers");
  const url = new URL(req.url);

  if (req.method === "POST") {
    let b; try { b = await req.json(); } catch { return json({ error: "Bad JSON" }, 400); }
    if (!b.name || !b.adult || !b.agree || !String(b.signature || "").startsWith("data:image/png")) return json({ error: "Name, age confirmation, agreement and signature are required" }, 400);
    if (String(b.signature).length > 200000) return json({ error: "Signature too large" }, 400);
    const id = Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
    const code = id.slice(-6).toUpperCase();
    const rec = { id, code, name: clean(b.name, 60), email: clean(b.email), phone: clean(b.phone, 30), emergency: clean(b.emergency, 100),
      event: clean(b.event), chapter: clean(b.chapter, 40), version: clean(b.version, 20), signature: b.signature,
      signedAt: new Date().toISOString(), ip: req.headers.get("x-nf-client-connection-ip") || "", ua: clean(req.headers.get("user-agent"), 200), checkin: null };
    await store.setJSON("w/" + id, rec);
    return json({ id, code, name: rec.name, signedAt: rec.signedAt });
  }

  if (req.method === "GET" && url.searchParams.get("id")) {
    const rec = await store.get("w/" + url.searchParams.get("id"), { type: "json" });
    if (!rec) return json({ error: "Not found" }, 404);
    return json({ id: rec.id, code: rec.code, name: rec.name, event: rec.event, signedAt: rec.signedAt, checkin: rec.checkin });
  }

  if (!authed(req)) return json({ error: "Captain PIN required" }, 401);

  if (req.method === "GET") {
    const { blobs } = await store.list({ prefix: "w/" });
    const ev = url.searchParams.get("event");
    const out = [];
    for (const b of blobs) { const r = await store.get(b.key, { type: "json" }); if (r && (!ev || r.event === ev)) { const { signature, ...rest } = r; out.push(url.searchParams.get("sig") ? r : rest); } }
    out.sort((a, b) => b.signedAt.localeCompare(a.signedAt));
    return json(out);
  }

  if (req.method === "PATCH") {
    let b; try { b = await req.json(); } catch { return json({ error: "Bad JSON" }, 400); }
    let key = "w/" + clean(b.id, 40);
    let rec = await store.get(key, { type: "json" });
    if (!rec && b.code) { const { blobs } = await store.list({ prefix: "w/" }); const hit = blobs.find((x) => x.key.toUpperCase().endsWith(String(b.code).toUpperCase())); if (hit) { key = hit.key; rec = await store.get(key, { type: "json" }); } }
    if (!rec) return json({ error: "Waiver not found" }, 404);
    rec.checkin = { at: new Date().toISOString(), weight: clean(b.weight, 8), cls: clean(b.cls, 30), arm: clean(b.arm, 6) };
    await store.setJSON(key, rec);
    const { signature, ...rest } = rec; return json(rest);
  }
  return json({ error: "Method not allowed" }, 405);
};
export const config = { path: "/api/waiver" };
