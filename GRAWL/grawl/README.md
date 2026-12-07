# GRAWL — Grip & Rig Arm Wrestling League

Static site + two small Netlify Functions (rankings and waivers). No build step for the pages.

## Deploy
**Use Git or the Netlify CLI** (`netlify deploy --prod` from this folder) — drag-and-drop deploys don't install the function dependency, so live rankings and online waivers won't work that way. Everything else still does.
1. Push this folder to a GitHub repo and import it in Netlify (or run `netlify deploy --prod`). Netlify installs `@netlify/blobs` from package.json automatically.
2. Site configuration → Environment variables → add `GRAWL_CAPTAIN_PIN` (a PIN only captains and refs know). Redeploy.
3. Site settings → Forms → enable form detection. Redeploy once so Netlify picks up the forms.
4. Forms → Form notifications → add email/Slack alerts for each form.
5. Domain: grawlpull.com (Namecheap) — see "Domain setup" below.

## Forms (Netlify Forms, auto-detected)
| Form | Page | Purpose |
|---|---|---|
| join | join.html | Membership sign-up → redirects to thanks.html with downloads |
| rsvp | events.html | Meetup RSVPs |
| host-event | events.html | Venues/companies requesting an event |
| chapter-application | leagues.html | Start a chapter |
| certification | academy.html | Referee / coach / clinic requests |
| challenge | community.html | Booked callout matches |
| puller-profile | community.html | Puller wall submissions (with photo upload) |
| sponsor | community.html | Sponsorship leads |
| contact | community.html | General contact |

All forms have a honeypot spam field.

## Things to edit before launch
- **events.html** — the `EVENTS` list at the bottom (dates, venues). Placeholder dates are marked on the page.
- **community.html** — the `CHAT` object (WhatsApp / Discord / Instagram links) and the sample `P` puller profiles.
- **downloads/GRAWL-Waiver-Template.pdf** — have a Florida attorney review; fill in the league entity name.
- **tools.html** — sample bracket names.

## What saves on the visitor's device (localStorage)
Bracket, training log + streak, academy rank checklist, drill filter, class finder inputs, member flag (shows "welcome back" + downloads link).

## Rebuilding the PDFs
`build_pdfs.py` (in the zip's `_source/` folder) regenerates all six PDFs: `python3 build_pdfs.py downloads`.

## Live rankings + waivers (Netlify Functions + Blobs)
- `netlify/functions/league.mjs` → `/api/league` — public GET of pullers, matches and placings; captain-only POST to add/delete.
- `netlify/functions/waiver.mjs` → `/api/waiver` — public sign + verify; captain-only list and check-in.
- Data lives in Netlify Blobs (stores `grawl` and `grawl-waivers`) — nothing else to set up.
- Until the first live result is entered, rankings show the sample data in `data/league.json`.
- Every signed waiver is also copied to the Netlify Forms inbox (form `waiver`) as a backup.

### Night-of flow
1. Pullers sign at **/waiver** on their phone → get a QR pass.
2. Captain opens **/captain**, enters the PIN. Scanning a pass with the phone camera opens the console with that puller loaded → enter weigh-in → class auto-fills → Check in.
3. After each match, enter winner/loser on the **Enter results** tab; at the end, paste final placings. Rankings and profiles update immediately.
4. Waivers tab → **Download CSV** for your records.

### Ranking rules (in rank.js)
- Points: placings from the last 12 months, by class + arm (table on leagues.html).
- Rating: Elo per arm, start 1200, K = 24 chapter / 32 state / 40 regional / 48 national + world.

## Domain setup — grawlpull.com (Namecheap → Netlify)
1. Netlify → Domain management → Add a domain → `grawlpull.com`. Netlify shows your site's `.netlify.app` name.
2. Namecheap → Domain List → grawlpull.com → Advanced DNS. Delete the default parking records, then add:
   - ALIAS Record · Host `@` · Value `apex-loadbalancer.netlify.com`
   - CNAME Record · Host `www` · Value `<your-site>.netlify.app`
3. Back in Netlify, wait for DNS to verify, then HTTPS → Provision certificate (Let's Encrypt, free).
4. Optional: Namecheap → Domain → Redirect Email → forward `steve@` / `info@grawlpull.com` to your Gmail.
