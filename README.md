# Kiekkoloki website

Public website for Kiekkoloki: daily load and wellbeing check-ins for Finnish junior hockey teams.
Plain HTML and CSS, no framework. Finnish pages at the root, English pages in `en/`.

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
- Font: Inter (self-hosted in `assets/fonts`, SIL Open Font License). No Google requests, no cookies.
- Logo files in `assets/`: `logo-original.png`, `logo-badge.png`, `logo-navy.png`, `logo-white.png`,
  `wordmark-*.png`, `puck-*.png`, square icon `icon.svg` + PNGs, `favicon.ico`.

## Forms
`assets/site.js` posts form data as JSON to `FORM_ENDPOINT`. It is empty for now, so forms show a
notice and a ready-made email instead of sending. Next step: a Cloudflare Pages Function that stores
sign-ups in Supabase (EU) and emails info@kiekkoloki.fi.

## Hosting
Cloudflare Pages, no build command, output directory `/`. The check-in app will live at `app.kiekkoloki.fi`.
