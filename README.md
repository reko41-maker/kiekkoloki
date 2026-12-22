# Kiekkoloki website

Public website for Kiekkoloki: daily load and wellbeing check-ins for Finnish junior hockey teams.
Plain HTML and CSS, no framework. Finnish pages in `public/`, English pages in `public/en/`. Only `public/` is published.

## Editing copy
All text is in `build.py`. Lines marked `EDIT` are drafts for Reko to check.
After editing, run `python3 build.py` to regenerate the HTML files.
Set `DRAFT = False` in `build.py` to remove the yellow preview banner before launch.

## Pages
| Finnish | English | Content |
|---|---|---|
| index.html | en/index.html | Home |
| palvelu.html | en/service.html | What Kiekkoloki does |
| meista.html | en/about.html | Story and founder |
| hinnat.html | en/pricing.html | Pricing |
| pilotti.html | en/pilot.html | Pilot sign-up and contact forms |
| tietosuoja.html | en/privacy.html | Privacy notice (draft) |

## Brand
- Navy `#12224D` primary, white secondary. Green / amber / red are reserved for player flags.
- Font: Inter (self-hosted in `public/assets/fonts`, SIL Open Font License). No Google requests, no cookies.
- Logo files in `public/assets/`: `logo-original.png`, `logo-badge.png`, `logo-navy.png`, `logo-white.png`,
  `wordmark-*.png`, `puck-*.png`, square icon `icon.svg` + PNGs, `favicon.ico`.

## Forms
`public/assets/site.js` posts form data as JSON to `/api/lead`. The Worker in `src/index.js` checks it and
stores it in the Supabase table `leads` (EU region). Create the table by running the SQL in
`supabase/migrations/` in the Supabase SQL editor. No email is sent yet; sign-ups are read in Supabase.

The Worker needs one secret, `SUPABASE_SECRET_KEY`: a Supabase secret key (`sb_secret_...`). Set it in Cloudflare
under the Worker's Settings > Variables and Secrets. Never put it in this repository. The project address
`SUPABASE_URL` is in `wrangler.jsonc`.

Run the tests with `node --test`.

## Hosting
Cloudflare Workers with static assets, configured in `wrangler.jsonc`. Connected to GitHub: every push to
`main` publishes the site. No build command; deploy command `npx wrangler deploy`.
The check-in app will live at `app.kiekkoloki.fi`.
