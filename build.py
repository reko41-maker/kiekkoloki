#!/usr/bin/env python3
"""Builds the Kiekkoloki website into plain HTML files.

Run:  python3 build.py
Finnish pages go to public/, English pages to public/en/. Only public/ is published.
All copy lives in this file; lines marked  # EDIT  are drafts for Reko to check.
Set DRAFT = False to remove the yellow "draft" banner before going live.
"""
from pathlib import Path

DRAFT = True
ROOT = Path(__file__).parent / "public"
EMAIL = "info@kiekkoloki.fi"          # EDIT: create in Google Workspace
PRIVACY_EMAIL = "privacy@kiekkoloki.fi"
SITE_URL = "https://kiekkoloki.fi"
APP_URL = "https://app.kiekkoloki.fi"  # the check-in app will live here later
YEAR = 2026

# Page slugs per language, in nav order. The key is shared so the language switch can map pages.
PAGES = {
    "fi": {"home": "index.html", "service": "palvelu.html", "about": "meista.html", "pricing": "hinnat.html", "pilot": "pilotti.html", "privacy": "tietosuoja.html"},
    "en": {"home": "index.html", "service": "service.html", "about": "about.html", "pricing": "pricing.html", "pilot": "pilot.html", "privacy": "privacy.html"},
}
NAV = {
    "fi": [("service", "Palvelu"), ("about", "Meistä"), ("pricing", "Hinnat"), ("pilot", "Pilotti & yhteystiedot")],
    "en": [("service", "Service"), ("about", "About"), ("pricing", "Pricing"), ("pilot", "Pilot & contact")],
}
UI = {
    "fi": {"cta": "Liity pilottiin", "menu": "Valikko", "skip": "Siirry sisältöön", "switch": "EN", "switch_label": "In English",
           "draft": "Esikatselu: sivuston tekstit ovat vielä luonnoksia.",
           "tagline": "Pelaajan päivä kahdessa minuutissa.",
           "f_company": "Yritys", "f_info": "Tietoa", "f_contact": "Yhteystiedot",
           "f_privacy": "Tietosuoja", "f_app": "Sovellus (tulossa)", "f_rights": "Kaikki oikeudet pidätetään.",
           "f_made": "Tehty Suomessa juniorikiekolle."},
    "en": {"cta": "Join the pilot", "menu": "Menu", "skip": "Skip to content", "switch": "FI", "switch_label": "Suomeksi",
           "draft": "Preview: the text on this site is still a draft.",
           "tagline": "A player's day in two minutes.",
           "f_company": "Company", "f_info": "Info", "f_contact": "Contact",
           "f_privacy": "Privacy", "f_app": "App (coming)", "f_rights": "All rights reserved.",
           "f_made": "Made in Finland for junior hockey."},
}

ICONS = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/></svg>',
    "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    "flag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V4M5 4h11l-2 4 2 4H5"/></svg>',
    "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="10.5" width="16" height="10.5" rx="2.5"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/></svg>',
    "team": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.4 3-5.5 6-5.5s5.4 2.1 6 5.5"/><circle cx="17" cy="9" r="2.4"/><path d="M16.5 14.6c2.3.3 3.9 2 4.5 5.4"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
}


def page_url(lang, key):
    return SITE_URL + "/" + ("" if lang == "fi" else "en/") + ("" if key == "home" else PAGES[lang][key].replace(".html", ""))


def page(lang, key, title, description, body):
    p = "" if lang == "fi" else "../"          # path prefix back to root
    other = "en" if lang == "fi" else "fi"
    other_href = (f"en/{PAGES['en'][key]}" if lang == "fi" else f"../{PAGES['fi'][key]}")
    canonical = page_url(lang, key)
    u = UI[lang]
    nav = "".join(
        f'<li><a href="{PAGES[lang][k]}"{" aria-current=page" if k == key else ""}>{label}</a></li>'
        for k, label in NAV[lang])
    draft = f'<div class="draft">{u["draft"]}</div>' if DRAFT else ""
    L = PAGES[lang]
    full_title = "Kiekkoloki" if key == "home" else f"{title} | Kiekkoloki"
    if key == "home":
        full_title = f"Kiekkoloki | {u['tagline'].rstrip('.')}"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="{lang}" href="{canonical}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{SITE_URL}/assets/og-image.png">
<meta property="og:type" content="website">
<meta name="theme-color" content="#12224D">
<link rel="icon" href="{p}favicon.ico" sizes="any">
<link rel="icon" href="{p}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<link rel="preload" href="{p}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
{draft}
<header class="site-header">
  <nav class="wrap nav" aria-label="Main">
    <a class="brand" href="{L['home']}" aria-label="Kiekkoloki">
      <img class="mark" src="{p}assets/icon.svg" alt="" width="34" height="34">
      <img class="word" src="{p}assets/wordmark-navy.png" alt="Kiekkoloki" width="830" height="202">
    </a>
    <ul class="nav-links" id="nav-links">{nav}</ul>
    <div class="nav-tools">
      <a class="lang" href="{other_href}" hreflang="{other}" lang="{other}" title="{u['switch_label']}">{u['switch']}</a>
      <a class="btn btn-primary btn-sm" href="{L['pilot']}">{u['cta']}</a>
    </div>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="{u['menu']}">{ICONS['menu']}</button>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <img class="word" src="{p}assets/wordmark-white.png" alt="Kiekkoloki" width="830" height="202">
      <p>{u['tagline']}</p>
    </div>
    <div>
      <h4>{u['f_company']}</h4>
      <ul>{"".join(f'<li><a href="{L[k]}">{label}</a></li>' for k, label in NAV[lang][:3])}</ul>
    </div>
    <div>
      <h4>{u['f_info']}</h4>
      <ul>
        <li><a href="{L['pilot']}">{NAV[lang][3][1]}</a></li>
        <li><a href="{L['privacy']}">{u['f_privacy']}</a></li>
      </ul>
    </div>
    <div>
      <h4>{u['f_contact']}</h4>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Helsinki</li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>© {YEAR} Kiekkoloki. {u['f_rights']}</span>
    <span>{u['f_made']}</span>
  </div>
</footer>
<script src="{p}assets/site.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- shared blocks

def demo(lang):
    if lang == "fi":
        t = dict(hi="Iltaa, P07", sub="Päivän kirjaus · kysymys 4/6", q=[("Unen laatu", 4), ("Väsymys", 2), ("Lihaskipu", 3), ("Mieliala", 4)],
                 next="Seuraava", head="Viikkoyhteenveto", meta="U18 · viikko 6",
                 k=[("92 %", "kirjauksista tehty"), ("6,8 h", "unta keskimäärin"), ("3", "pelaajaa huomioitavaksi")],
                 rows=[("P12", "red", "Uni alle 6 h kolmena yönä, kuorma +40 %"), ("P07", "amber", "Lihaskipu noussut kolme päivää"),
                       ("P21", "amber", "Kaksi kirjausta puuttuu"), ("P03", "green", "Palautunut hyvin")],
                 note="Esimerkkinäkymä. Valmentaja näkee nimet omalla laitteellaan, Kiekkoloki näkee vain pelaajanumerot.")
    else:
        t = dict(hi="Evening, P07", sub="Daily check-in · question 4/6", q=[("Sleep quality", 4), ("Fatigue", 2), ("Soreness", 3), ("Mood", 4)],
                 next="Next", head="Weekly summary", meta="U18 · week 6",
                 k=[("92%", "check-ins done"), ("6.8 h", "average sleep"), ("3", "players to look at")],
                 rows=[("P12", "red", "Under 6 h sleep three nights, load +40%"), ("P07", "amber", "Soreness rising for three days"),
                       ("P21", "amber", "Two check-ins missing"), ("P03", "green", "Recovered well")],
                 note="Example view. The coach sees names on their own device; Kiekkoloki only ever sees player numbers.")
    qs = "".join(
        f'<div class="q"><div class="q-label"><span>{name}</span><span>{v}/5</span></div><div class="scale">'
        + "".join(f'<span class="{"on" if i == v else ""}">{i}</span>' for i in range(1, 6)) + "</div></div>"
        for name, v in t["q"])
    ks = "".join(f'<div class="kpi"><b>{a}</b><small>{b}</small></div>' for a, b in t["k"])
    rs = "".join(f'<li><span class="flag flag-{c}" aria-label="{c}"></span><span class="code">{code}</span><span class="why">{why}</span></li>' for code, c, why in t["rows"])
    return f"""<div class="demo" aria-label="{t['head']}">
  <div class="phone"><div class="screen">
    <div class="status"><span>20:34</span><span>app.kiekkoloki.fi</span></div>
    <h4>{t['hi']}</h4><div class="sub">{t['sub']}</div>
    {qs}
    <div class="progress"><i></i></div>
    <span class="go">{t['next']}</span>
  </div></div>
  <div class="card summary">
    <div class="summary-head"><strong>{t['head']}</strong><span>{t['meta']}</span></div>
    <div class="kpis">{ks}</div>
    <ul class="rows">{rs}</ul>
  </div>
  <p class="demo-note">{t['note']}</p>
</div>"""


def keypic(lang):
    if lang == "fi":
        a, b, c, d = "Valmentajan laite", "Kiekkoloki näkee", "Nimiavain", "Vain numerot"
        names = ["Aleksi", "Eetu", "Joona"]
    else:
        a, b, c, d = "Coach's device", "What Kiekkoloki sees", "Name key", "Numbers only"
        names = ["Aleksi", "Eetu", "Joona"]
    codes = ["P03", "P07", "P12"]
    left = "".join(f"<tr><td>{n}</td><td>{cd}</td></tr>" for n, cd in zip(names, codes))
    right = "".join(f'<tr><td><span class="blur">••••••</span></td><td>{cd}</td></tr>' for cd in codes)
    return f"""<div class="keypic">
  <div class="keybox"><h3>{a} · {c}</h3><table>{left}</table></div>
  <div class="arrow" aria-hidden="true">→</div>
  <div class="keybox"><h3>{b} · {d}</h3><table>{right}</table></div>
</div>"""


def features(items):
    return '<div class="grid-3">' + "".join(
        f'<div class="card feature"><div class="ico">{ICONS[i]}</div><h3>{h}</h3><p>{t}</p></div>' for i, h, t in items) + "</div>"


def cta(lang):
    L = PAGES[lang]
    if lang == "fi":
        h, t, b = "Kevään 2027 pilotti on maksuton.", "Etsin 3–5 U15–U20-joukkuetta kokeilemaan Kiekkolokia keväällä 2027. Pilotti ei maksa mitään eikä sido mihinkään.", "Ilmoita joukkue"  # EDIT
    else:
        h, t, b = "The spring 2027 pilot is free.", "I am looking for 3–5 U15–U20 teams to try Kiekkoloki in spring 2027. The pilot costs nothing and commits you to nothing.", "Sign up your team"
    return f"""<section class="band navy tight"><div class="wrap cta">
  <div><h2>{h}</h2><p>{t}</p></div>
  <a class="btn btn-white" href="{L['pilot']}">{b}</a>
</div></section>"""


# ---------------------------------------------------------------- pages: Finnish

def fi_home():
    L = PAGES["fi"]
    return f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <span class="pill"><span class="dot"></span>Pilotti keväällä 2027</span>
    <h1>Pelaajan päivä kahdessa minuutissa.</h1>
    <p class="lead">Kiekkoloki on juniorikiekkojoukkueiden päivittäinen kuormitus- ja hyvinvointiseuranta. Pelaajat vastaavat illalla puhelimella kuuteen kysymykseen. Valmentaja näkee viikon yhteenvedosta, kuka tarvitsee huomiota, ennen kuin se näkyy jäällä.</p><!-- EDIT -->
    <div class="btns">
      <a class="btn btn-primary" href="{L['pilot']}">Liity kevään pilottiin</a>
      <a class="btn btn-ghost" href="{L['service']}">Näin se toimii</a>
    </div>
  </div>
  {demo('fi')}
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>Suomessa harjoitellaan hyvin. Palautumista seurataan vähän.</h2>
  </div>
  <div>
    <p class="lead">Valmentaja näkee pelaajan pari tuntia päivässä. Huonosti nukuttu viikko, koeviikon stressi tai pitkään jatkunut lihaskipu jäävät helposti huomaamatta, kunnes tulee loukkaantuminen tai motivaatio katoaa.</p>
    <p class="muted">Keski-Euroopan ammattilaisjoukkueissa päivittäinen kuormitusseuranta on arkea. Kiekkoloki tuo saman tavan suomalaiseen juniorikiekkoon niin kevyenä, että se oikeasti tehdään joka päivä.</p><!-- EDIT -->
  </div>
</div></section>

<section class="band ice"><div class="wrap">
  <div class="section-head"><h2>Kolme vaihetta, joka päivä</h2><p class="lead">Ei sovelluskauppaa, ei laitteita. Toimii puhelimen selaimessa.</p></div>
  {features([
    ("phone", "Pelaaja kirjaa", "Illalla kuusi kysymystä: uni, väsymys, lihaskipu, mieliala ja päivän harjoituksen rasitus. Aikaa menee alle kaksi minuuttia."),
    ("chart", "Kiekkoloki vertaa", "Jokaista pelaajaa verrataan hänen omaan tavalliseen tasoonsa, ei joukkueen keskiarvoon. Näin pienetkin muutokset näkyvät."),
    ("flag", "Valmentaja reagoi", "Maanantaiaamuna valmentaja saa joukkueen viikkoyhteenvedon, jossa huomioitavat pelaajat on nostettu esiin syineen."),
  ])}
</div></section>

<section class="band navy"><div class="wrap split">
  <div>
    <h2>Me näemme vain numerot.</h2>
    <p>Pelaajat kirjautuvat joukkuekoodilla, pelaajanumerolla ja PIN-koodilla. Nimiä tai sähköposteja ei kerätä. Nimiavain, eli kuka on P07, on vain valmentajan laitteella.</p>
    <ul class="checks">
      <li>Ei pelaajien nimiä Kiekkolokin palvelimilla</li>
      <li>Tiedot säilytetään EU:ssa</li>
      <li>Seura voi viedä tai poistaa tiedot milloin tahansa</li>
    </ul>
  </div>
  {keypic('fi')}
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Tehty juniorijoukkueen arkeen</h2></div>
  {features([
    ("team", "Joukkue päättää säännöt", "Kirjausaste näkyy listana. Joukkue sopii itse, mitä unohtuneesta kirjauksesta seuraa, samaan tapaan kuin myöhästymisistä."),
    ("clock", "Muistutus illalla", "Pelaaja saa muistutuksen joukkueen valitsemaan aikaan, oletuksena 20.30. Kirjaus lasketaan tehdyksi, kun se on valmis ennen puoltayötä."),  # EDIT: check deadline
    ("lock", "Ei diagnooseja", "Kiekkoloki ei ole lääkinnällinen laite. Se kertoo, kenen kanssa kannattaa jutella, ja päätökset jäävät valmentajalle."),
  ])}
</div></section>
{cta('fi')}
"""


def fi_service():
    rows = [
        ("Unen määrä", "tunteina", "Montako tuntia nukuit viime yönä?"),
        ("Unen laatu", "1–5", "Miten hyvin nukuit?"),
        ("Väsymys", "1–5", "Kuinka väsynyt olet nyt?"),
        ("Lihaskipu", "1–5", "Kuinka kipeät lihakset ovat?"),
        ("Mieliala ja stressi", "1–5", "Miltä koulu, kotielämä ja jaksaminen tuntuvat?"),
        ("Päivän rasitus", "1–10 × minuutit", "Kuinka raskas tämän päivän harjoitus tai peli oli? Kesto tulee joukkueen kalenterista."),
    ]  # EDIT: final wording of daily questions
    table = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    flags = [
        ("red", "Uni alle 6 tuntia kolmena yönä viikon aikana"),
        ("red", "Kipu tai sairastuminen ilmoitettu"),
        ("amber", "Viikon kuorma yli 30 % suurempi kuin pelaajan neljän viikon keskiarvo"),
        ("amber", "Väsymys, lihaskipu tai mieliala heikentynyt kolme päivää peräkkäin"),
        ("amber", "Kaksi tai useampi kirjaus puuttuu viikolta"),
    ]  # EDIT: default rules, each team can adjust
    fl = "".join(f'<li><span class="flag flag-{c}"></span><span class="code"></span><span>{t}</span></li>' for c, t in flags)
    return f"""
<section class="hero"><div class="wrap">
  <div class="section-head" style="margin-bottom:0">
    <h1>Mitä Kiekkoloki tekee</h1>
    <p class="lead">Kiekkoloki kerää joka ilta kahdessa minuutissa tiedot jokaiselta pelaajalta ja muuttaa ne valmentajalle selkeäksi yhteenvedoksi. Tavoite on yksinkertainen: huomata väsymys, ylikuorma ja jaksamisen ongelmat ajoissa.</p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>Joukkueen arki viikon aikana</h2>
    <p class="muted">Kiekkoloki toimii osoitteessa app.kiekkoloki.fi. Pelaaja lisää sen puhelimen kotinäytölle kerran, ja sen jälkeen se toimii kuin sovellus.</p>
  </div>
  <div class="steps">
    <div class="card step"><div class="num">Joka<br>ilta</div><div><h3>Pelaaja kirjaa</h3><p>Muistutus tulee joukkueen valitsemaan aikaan, oletuksena 20.30. Kuusi kysymystä, joihin menee alle kaksi minuuttia.</p></div></div>
    <div class="card step"><div class="num">Joka<br>päivä</div><div><h3>Valmentaja näkee kirjausasteen</h3><p>Lista näyttää, kuka on kirjannut ja kuka ei. Joukkue sopii itse, mitä puuttuvasta kirjauksesta seuraa.</p></div></div>
    <div class="card step"><div class="num">Ma<br>8.00</div><div><h3>Viikkoyhteenveto</h3><p>Joukkueen trendit ja huomioitavat pelaajat syineen. Kuukauden yhteenveto tulee kuun ensimmäisenä päivänä.</p></div></div>
  </div>
</div></section>

<section class="band ice"><div class="wrap">
  <div class="section-head"><h2>Päivän kuusi kysymystä</h2><p class="lead">Kysymykset perustuvat urheilussa laajasti käytettyihin hyvinvointikyselyihin ja harjoituksen koettuun rasitukseen (session-RPE).</p></div>
  <div class="table-wrap"><table class="data"><thead><tr><th>Aihe</th><th>Asteikko</th><th>Kysymys pelaajalle</th></tr></thead><tbody>{table}</tbody></table></div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>Milloin pelaaja nostetaan esille</h2>
    <p class="muted">Vihreä, keltainen ja punainen tarkoittavat Kiekkolokissa aina samaa. Vihreä on hyvä, keltainen on seuraa ja punainen on huomio. Oletussäännöt ovat vieressä, ja jokainen joukkue voi säätää niitä.</p>
    <p class="small muted">Kiekkoloki ei tee diagnooseja eikä ole lääkinnällinen laite. Se kertoo, kenen kanssa kannattaa jutella.</p>
  </div>
  <div class="card summary"><ul class="rows">{fl}</ul></div>
</div></section>

<section class="band navy"><div class="wrap split">
  <div>
    <h2>Tietosuoja rakennettu sisään</h2>
    <p>Kiekkoloki ei tiedä, kuka pelaaja on. Valmentaja jakaa harjoituksissa jokaiselle pelaajanumeron ja PIN-koodin, ja nimiavain säilyy vain valmentajan laitteella.</p>
    <ul class="checks">
      <li>Pelaajista ei kerätä nimiä, sähköposteja eikä puhelinnumeroita</li>
      <li>Tiedot säilytetään EU:ssa ja poistetaan 24 kuukautta kauden päättymisen jälkeen</li>
      <li>Seuran kanssa tehdään tietojenkäsittelysopimus</li>
    </ul>
  </div>
  {keypic('fi')}
</div></section>
{cta('fi')}
"""


def shots(lang, items):
    """Clickable career photos under a timeline stop. items: (file stem, caption)."""
    pre = "" if lang == "fi" else "../"
    who = "Reko Pohjamo"
    items = [(n, c.replace(" 20", "\u00a020").replace("–", "–\u2060")) for n, c in items]  # keep the season on one line
    out = "".join(
        f'<a class="shot" href="{pre}assets/ura/{n}-iso.jpg" data-caption="{c}">'
        f'<img src="{pre}assets/ura/{n}.jpg" alt="{who}, {c}" width="600" height="800" loading="lazy"><span>{c}</span></a>'
        for n, c in items)
    return f'<div class="shots">{out}</div>'


def fi_about():
    return f"""
<section class="hero"><div class="wrap split">
  <div>
    <h1>Pelaajalta pelaajille</h1>
    <p class="lead">Olen Reko Pohjamo, entinen ammattijääkiekkoilija ja Kiekkolokin perustaja. Urani aikana pelasin jääkiekkoa Suomessa, Itävallassa ja Saksassa. Saksassa pelatessa huomasin, miten päivittäistä seurantaa hyödynnettiin pelaajien väsymyksen seurannassa ja rasitusvammojen ennaltaehkäisyssä. Kiekkolokin avulla haluan tuoda samanlaisen seurannan osaksi suomalaisten juniorijoukkueiden arkea ja edistää suomalaista pelaajakehitystä.</p>
  </div>
  <div class="portrait"><img src="assets/reko.jpg" alt="Reko Pohjamo" width="960" height="1200"></div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Tie tähän</h2><p class="lead">Napauta kuvaa, niin näet sen isompana.</p></div>
  <div class="tl-group">
    <h3 class="tl-label">Jääkiekko</h3>
    <div class="timeline cols-3">
      <div class="stop"><div class="when">2019–2025</div><div class="place">Juniorivuodet kilpatasolla</div><p>U16–U20 Itävallassa, Suomessa ja Saksassa.</p>
        {shots('fi', [("2023-24", "Kausi 2023–24"), ("2024-25", "Pudotuspelit 2024–25")])}</div>
      <div class="stop"><div class="when">2025–2027</div><div class="place">Ammattivuodet</div><p>Ammattilaisena Saksassa. Päivittäinen rasitusseuranta oli osa joukkueen arkea.</p>
        {shots('fi', [("2025-26", "Kausi 2025–26"), ("2026-27", "Harjoituskausi 2026–27")])}</div>
      <div class="stop now"><div class="when">2027–</div><div class="place">Kiekkoloki</div><p>Suomalaisen pelaajakehityksen edistäminen päivittäisen rasitusseurannan avulla.</p></div>
    </div>
  </div>
  <div class="tl-group">
    <h3 class="tl-label">Koulutus</h3>
    <div class="timeline cols-2">
      <div class="stop"><div class="when">2023–2026</div><div class="place">Tradenomi, data-analytiikka</div><p>Opiskelin data-analytiikkaa Kaakkois-Suomen ammattikorkeakoulussa (Xamk) kilpa- ja ammattijääkiekon ohella.</p></div>
      <div class="stop now"><div class="when">2026–</div><div class="place">KTM, Business Analytics</div><p>Opiskelen parhaillaan Aalto-yliopistossa Business Analytics -maisteriohjelmassa, jossa syvennyn analytiikan käyttömahdollisuuksiin.</p></div>
    </div>
  </div>
</div></section>

<section class="band ice"><div class="wrap split">
  <p class="quote">”Suomessa korkea harjoittelumäärä ja harjoitusten laatu ovat tuoneet jääkiekossa menestystä. Mutta harvoin pysähdytään miettimään, onko treenimäärä kohtuullinen vai uhkaako rasitusvamma tai uupumus jo kulman takana. Keski-Euroopassa seuranta on yleistä, ja sen avulla minimoidaan turhat rasitusvammat ja niihin liittyvät pitkät poissaolot.”</p>
  <div>
    <h2>Miksi Kiekkoloki</h2>
    <p>Seurantajärjestelmiä on jo olemassa, mutta ne on suunnattu joukkueille, joilla on päätoiminen fysiikkavalmentaja ja suuri budjetti. Juniorijoukkueissa ei usein ole päätoimisia valmentajia eikä suurta budjettia, joten valmentajilla ei ole aikaa tarkkailla kaikkea itse eikä resursseja ulkoistaa tätä.</p>
    <p>Kiekkoloki tarjoaa tähän kevyen ratkaisun: kaksi minuuttia päivässä pelaajalle, yksi yhteenveto valmentajalle viikossa ja hinta, joka mahtuu junioriseuran budjettiin.</p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div><h2>Missä mennään</h2><p class="muted">Kiekkoloki on vasta alussa. Rakennan sitä yhdessä ensimmäisten joukkueiden kanssa.</p></div>
  <div class="steps">
    <div class="card step"><div class="num">Talvi<br>2027</div><div><h3>Keskustelut valmentajien kanssa</h3><p>Haastattelen valmentajia, pelaajia ja seurojen toimihenkilöitä.</p></div></div>
    <div class="card step"><div class="num">Kevät<br>2027</div><div><h3>Maksuton pilotti</h3><p>3–5 joukkuetta käyttää Kiekkolokia kuuden viikon ajan.</p></div></div>
    <div class="card step"><div class="num">Kausi<br>27–28</div><div><h3>Ensimmäinen kokonainen kausi</h3><p>Perustajahinta kymmenelle ensimmäiselle joukkueelle.</p></div></div>
  </div>
</div></section>
{cta('fi')}
"""


def fi_pricing():
    L = PAGES["fi"]
    inc = "".join(f"<li>{x}</li>" for x in [
        "Enintään 25 pelaajaa", "Päivittäiset kirjaukset ja muistutukset", "Viikko- ja kuukausiyhteenvedot",
        "Valmentaja ja enintään 3 muuta taustahenkilöä", "Tuki suomeksi ja englanniksi"])
    return f"""
<section class="hero"><div class="wrap">
  <div class="section-head" style="margin-bottom:36px">
    <h1>Yksi hinta joukkuetta kohden</h1>
    <p class="lead">Seura maksaa joukkueesta kerran kaudessa. Pelaajilta ei peritä mitään, eikä pelaajamäärä nosta hintaa 25 pelaajaan asti.</p>
  </div>
  <div class="prices">
    <div class="card price"><span class="tag">Kevät 2027</span><div class="amount">0 €</div><div class="per">Pilotti, 6 viikkoa</div>
      <ul class="checks"><li>3–5 joukkuetta</li><li>Kaikki ominaisuudet</li><li>Ei sitoumusta</li><li>Palautteesi muokkaa tuotetta</li></ul>
      <a class="btn btn-ghost" href="{L['pilot']}">Ilmoittaudu pilottiin</a></div>
    <div class="card price featured"><span class="tag">10 ensimmäistä joukkuetta</span><div class="amount">190 €</div><div class="per">joukkue / kausi, hinta lukittu kahdeksi kaudeksi</div>
      <ul class="checks">{inc}</ul>
      <a class="btn btn-primary" href="{L['pilot']}">Varaa perustajahinta</a></div>
    <div class="card price"><span class="tag">Normaalihinta</span><div class="amount">290 €</div><div class="per">joukkue / kausi</div>
      <ul class="checks">{inc}</ul>
      <a class="btn btn-ghost" href="{L['pilot']}">Ota yhteyttä</a></div>
  </div>
  <p class="small muted" style="margin-top:20px">Normaalihinnalla noin 1,20 € pelaajaa kohden kuukaudessa, kun kausi on 10 kuukautta ja joukkueessa 25 pelaajaa. Laskutetaan seuralta kauden alussa.</p><!-- EDIT -->
</div></section>

<section class="band"><div class="wrap split">
  <div><h2>Kysyttyä</h2></div>
  <div class="faq">
    <details><summary>Mikä lasketaan kaudeksi?</summary><p>Kausi kestää elokuusta toukokuun loppuun. Kesäharjoittelun voi lisätä samaan hintaan.</p></details>
    <details><summary>Tarvitaanko sovellusta tai laitteita?</summary><p>Ei. Kiekkoloki toimii puhelimen selaimessa, ja pelaaja lisää sen kotinäytölle. Sykemittareita tai muita laitteita ei tarvita.</p></details>
    <details><summary>Entä jos pelaajia on yli 25?</summary><p>Jokainen 10 pelaajan lisäerä maksaa 50 € kaudessa.</p></details><!-- EDIT: confirm extra-player pricing -->
    <details><summary>Kenelle tiedot kuuluvat?</summary><p>Seuralle. Seura voi viedä tiedot milloin tahansa, ja ne poistetaan 24 kuukautta kauden päättymisen jälkeen.</p></details>
    <details><summary>Voiko seura ottaa useamman joukkueen?</summary><p>Kyllä. Kerro joukkueiden määrä lomakkeella, niin teemme seuralle yhteisen tarjouksen.</p></details>
  </div>
</div></section>
{cta('fi')}
"""


def pilot_form(lang):
    if lang == "fi":
        t = dict(h="Ilmoita joukkue pilottiin", name="Nimi", club="Seura", team="Joukkue tai ikäluokka", role="Roolisi", email="Sähköposti", phone="Puhelin",
                 players="Pelaajia noin", msg="Lisätietoja (vapaaehtoinen)", consent="Kiekkoloki saa käyttää tietojani yhteydenottoon pilotista. Lue",
                 privacy="tietosuojaseloste", send="Lähetä ilmoittautuminen", choose="Valitse",
                 roles=["Päävalmentaja", "Apuvalmentaja", "Fysiikkavalmentaja", "Joukkueenjohtaja", "Valmennuspäällikkö", "Seuran toimihenkilö", "Muu"],
                 teams=["U13", "U14", "U15", "U16", "U17", "U18", "U20", "Edustus", "Muu"])
    else:
        t = dict(h="Sign up your team for the pilot", name="Name", club="Club", team="Team or age group", role="Your role", email="Email", phone="Phone",
                 players="Approx. players", msg="Anything else (optional)", consent="Kiekkoloki may use my details to contact me about the pilot. Read the",
                 privacy="privacy notice", send="Send sign-up", choose="Choose",
                 roles=["Head coach", "Assistant coach", "S&amp;C coach", "Team manager", "Head of coaching", "Club staff", "Other"],
                 teams=["U13", "U14", "U15", "U16", "U17", "U18", "U20", "Senior", "Other"])
    L = PAGES[lang]
    opt = lambda xs: f'<option value="">{t["choose"]}</option>' + "".join(f"<option>{x}</option>" for x in xs)
    r = '<span class="req">*</span>'
    return f"""<form class="card form" data-form="pilot" data-mail="{EMAIL}" novalidate>
  <h2 style="font-size:26px">{t['h']}</h2>
  <div class="fields">
    <div class="field"><label for="p-name">{t['name']} {r}</label><input id="p-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="p-club">{t['club']} {r}</label><input id="p-club" name="club" autocomplete="organization" required></div>
    <div class="field"><label for="p-team">{t['team']} {r}</label><select id="p-team" name="team" required>{opt(t['teams'])}</select></div>
    <div class="field"><label for="p-role">{t['role']} {r}</label><select id="p-role" name="role" required>{opt(t['roles'])}</select></div>
    <div class="field"><label for="p-email">{t['email']} {r}</label><input id="p-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="p-phone">{t['phone']}</label><input id="p-phone" name="phone" type="tel" autocomplete="tel"></div>
    <div class="field"><label for="p-players">{t['players']}</label><input id="p-players" name="players" type="number" min="1" max="60" inputmode="numeric"></div>
    <div class="field full"><label for="p-msg">{t['msg']}</label><textarea id="p-msg" name="message"></textarea></div>
    <div class="field full"><label class="consent"><input id="p-consent" type="checkbox" name="consent" value="yes" required><span>{t['consent']} <a href="{L['privacy']}">{t['privacy']}</a>. {r}</span></label></div>
    <div class="hp" aria-hidden="true"><label for="p-website">Website</label><input id="p-website" name="website" tabindex="-1" autocomplete="off"></div>
  </div>
  <div class="btns" style="margin-top:20px"><button class="btn btn-primary" type="submit">{t['send']}</button></div>
  <div class="form-status" role="status" aria-live="polite" hidden></div>
</form>"""


def contact_form(lang):
    if lang == "fi":
        t = dict(h="Kysy mitä tahansa", name="Nimi", email="Sähköposti", msg="Viesti", send="Lähetä viesti")
    else:
        t = dict(h="Ask anything", name="Name", email="Email", msg="Message", send="Send message")
    r = '<span class="req">*</span>'
    return f"""<form class="card form" data-form="contact" data-mail="{EMAIL}" novalidate>
  <h3>{t['h']}</h3>
  <div class="fields">
    <div class="field full"><label for="c-name">{t['name']} {r}</label><input id="c-name" name="name" autocomplete="name" required></div>
    <div class="field full"><label for="c-email">{t['email']} {r}</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field full"><label for="c-msg">{t['msg']} {r}</label><textarea id="c-msg" name="message" required></textarea></div>
    <div class="hp" aria-hidden="true"><label for="c-website">Website</label><input id="c-website" name="website" tabindex="-1" autocomplete="off"></div>
  </div>
  <div class="btns" style="margin-top:20px"><button class="btn btn-ghost" type="submit">{t['send']}</button></div>
  <div class="form-status" role="status" aria-live="polite" hidden></div>
</form>"""


def fi_pilot():
    return f"""
<section class="hero"><div class="wrap">
  <div class="section-head">
    <h1>Pilotti ja yhteystiedot</h1>
    <p class="lead">Kevään 2027 pilottiin otetaan 3–5 U15–U20-joukkuetta. Pilotti kestää kuusi viikkoa ja on maksuton. Täytä lomake, niin otan yhteyttä kahden arkipäivän sisällä.</p>
  </div>
  <div class="split">
    {pilot_form('fi')}
    <div>
      <h3>Mitä sen jälkeen tapahtuu</h3>
      <div class="steps" style="margin-bottom:28px">
        <div class="card step"><div class="num">1</div><div><h3>Lyhyt puhelu</h3><p>20 minuuttia joukkueen arjesta ja siitä, mitä haluat seurata.</p></div></div>
        <div class="card step"><div class="num">2</div><div><h3>Käyttöönotto</h3><p>30 minuutin perehdytys valmentajalle. Pelaajat saavat koodit harjoituksissa.</p></div></div>
        <div class="card step"><div class="num">3</div><div><h3>Kuusi viikkoa käytössä</h3><p>Lyhyt tarkistus kahden viikon välein. Korjaan suurimman ongelman saman viikon aikana.</p></div></div>
      </div>
      {contact_form('fi')}
      <ul class="contact-list" style="margin-top:20px">
        <li><b>Sähköposti</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><b>Sijainti</b>Helsinki</li>
      </ul>
    </div>
  </div>
</div></section>
"""


def fi_privacy():
    return f"""
<section class="hero"><div class="wrap prose">
  <h1>Tietosuoja</h1>
  <p class="lead">Tämä seloste kertoo, miten Kiekkoloki käsittelee verkkosivun lomakkeilla annettuja tietoja. Sovelluksen pelaajatietojen käsittelystä sovitaan erikseen jokaisen seuran kanssa.</p>
  <p class="small muted">Päivitetty 4.12.2026. Luonnos, tarkistetaan ennen julkaisua.</p><!-- EDIT -->

  <h2>Rekisterinpitäjä</h2>
  <p>Kiekkoloki / Reko Pohjamo<br>Sähköposti: <a href="mailto:{PRIVACY_EMAIL}">{PRIVACY_EMAIL}</a></p><!-- EDIT: add business ID once the toiminimi exists -->

  <h2>Mitä tietoja keräämme</h2>
  <ul>
    <li>Pilottilomake: nimi, seura, joukkue, rooli, sähköposti, puhelinnumero (vapaaehtoinen), pelaajamäärä ja vapaa viesti.</li>
    <li>Yhteydenottolomake: nimi, sähköposti ja viesti.</li>
  </ul>
  <p>Sivusto ei käytä evästeitä, analytiikkaa eikä mainosseurantaa. Fontit ladataan omalta palvelimeltamme.</p>

  <h2>Miksi ja millä perusteella</h2>
  <p>Käytämme tietoja vain vastataksemme yhteydenottoon ja sopiaksemme pilotista tai tilauksesta. Käsittelyperuste on oikeutettu etu ja sopimusta edeltävät toimet (EU:n yleinen tietosuoja-asetus, 6 artikla 1 b ja f).</p>

  <h2>Kuinka kauan tietoja säilytetään</h2>
  <p>Poistamme yhteydenottotiedot 12 kuukauden kuluttua viimeisestä yhteydenpidosta, ellei niistä ole tullut asiakassuhdetta.</p>

  <h2>Kenelle tiedot luovutetaan</h2>
  <p>Tietoja ei myydä eikä luovuteta markkinointiin. Käytämme palveluntarjoajia, jotka käsittelevät tietoja puolestamme: sivuston ylläpito (Cloudflare), tietokanta (Supabase, EU-alue) ja sähköposti (Google Workspace).</p>

  <h2>Pelaajatiedot sovelluksessa</h2>
  <ul>
    <li>Pelaajista ei kerätä nimiä, sähköposteja eikä puhelinnumeroita. Pelaaja tunnistetaan vain joukkuekoodilla ja pelaajanumerolla.</li>
    <li>Nimiavain säilyy vain valmentajan laitteella. Kiekkoloki ei näe sitä.</li>
    <li>Tiedot säilytetään EU:ssa ja poistetaan 24 kuukautta kauden päättymisen jälkeen. Seura voi viedä tai poistaa tiedot milloin tahansa.</li>
    <li>Seuran kanssa tehdään tietojenkäsittelysopimus ennen käyttöönottoa.</li>
  </ul>

  <h2>Oikeutesi</h2>
  <p>Sinulla on oikeus tarkastaa tietosi, korjata ne, pyytää niiden poistamista ja vastustaa käsittelyä. Lähetä pyyntö osoitteeseen <a href="mailto:{PRIVACY_EMAIL}">{PRIVACY_EMAIL}</a>. Voit myös tehdä valituksen tietosuojavaltuutetulle (<a href="https://tietosuoja.fi">tietosuoja.fi</a>).</p>
</div></section>
"""


# ---------------------------------------------------------------- pages: English

def en_home():
    L = PAGES["en"]
    return f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <span class="pill"><span class="dot"></span>Pilot in spring 2027</span>
    <h1>A player's day in two minutes.</h1>
    <p class="lead">Kiekkoloki is daily load and wellbeing monitoring for junior hockey teams. Players answer six questions on their phone each evening. The coach's weekly summary shows who needs attention before it shows on the ice.</p>
    <div class="btns">
      <a class="btn btn-primary" href="{L['pilot']}">Join the spring pilot</a>
      <a class="btn btn-ghost" href="{L['service']}">How it works</a>
    </div>
  </div>
  {demo('en')}
</div></section>

<section class="band"><div class="wrap split">
  <div><h2>Finland trains well. It monitors recovery very little.</h2></div>
  <div>
    <p class="lead">A coach sees a player for a couple of hours a day. A week of bad sleep, exam stress or soreness that won't go away is easy to miss until an injury happens or motivation is gone.</p>
    <p class="muted">In Central European pro teams, daily load monitoring is routine. Kiekkoloki brings the same habit to Finnish junior hockey, light enough that it actually gets done every day.</p>
  </div>
</div></section>

<section class="band ice"><div class="wrap">
  <div class="section-head"><h2>Three steps, every day</h2><p class="lead">No app store, no devices. It runs in the phone's browser.</p></div>
  {features([
    ("phone", "The player checks in", "Six questions each evening: sleep, fatigue, soreness, mood and the day's training load. It takes under two minutes."),
    ("chart", "Kiekkoloki compares", "Each player is compared with their own normal level, not the team average, so small changes stand out."),
    ("flag", "The coach acts", "Every Monday morning the coach gets a weekly team summary that lists the players to look at, with the reason."),
  ])}
</div></section>

<section class="band navy"><div class="wrap split">
  <div>
    <h2>We only see numbers.</h2>
    <p>Players sign in with a team code, a player number and a PIN. No names or emails are collected. The name key, who P07 is, lives only on the coach's device.</p>
    <ul class="checks">
      <li>No player names on Kiekkoloki's servers</li>
      <li>Data stored in the EU</li>
      <li>The club can export or delete its data at any time</li>
    </ul>
  </div>
  {keypic('en')}
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>Built for a junior team's routine</h2></div>
  {features([
    ("team", "The team sets the rules", "Check-in compliance is shown as a list. The team agrees what a missed check-in means, just like being late."),
    ("clock", "An evening reminder", "Players get a reminder at the time the team picks, 20:30 by default. A check-in counts when it is done before midnight."),
    ("lock", "No diagnoses", "Kiekkoloki is not a medical device. It tells you who to talk to; decisions stay with the coach."),
  ])}
</div></section>
{cta('en')}
"""


def en_service():
    rows = [
        ("Sleep duration", "hours", "How many hours did you sleep last night?"),
        ("Sleep quality", "1–5", "How well did you sleep?"),
        ("Fatigue", "1–5", "How tired are you right now?"),
        ("Muscle soreness", "1–5", "How sore are your muscles?"),
        ("Mood and stress", "1–5", "How do school, home and energy feel?"),
        ("Today's load", "1–10 × minutes", "How hard was today's practice or game? Duration comes from the team calendar."),
    ]
    table = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    flags = [
        ("red", "Under 6 hours of sleep on three nights in a week"),
        ("red", "Pain or illness reported"),
        ("amber", "Weekly load more than 30% above the player's four-week average"),
        ("amber", "Fatigue, soreness or mood worse three days in a row"),
        ("amber", "Two or more check-ins missing in a week"),
    ]
    fl = "".join(f'<li><span class="flag flag-{c}"></span><span class="code"></span><span>{t}</span></li>' for c, t in flags)
    return f"""
<section class="hero"><div class="wrap">
  <div class="section-head" style="margin-bottom:0">
    <h1>What Kiekkoloki does</h1>
    <p class="lead">Every evening Kiekkoloki collects two minutes of data from each player and turns it into a clear summary for the coach. The goal is simple: catch fatigue, overload and wellbeing problems early.</p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>A team's week</h2>
    <p class="muted">Kiekkoloki runs at app.kiekkoloki.fi. A player adds it to the phone's home screen once, and from then on it works like an app.</p>
  </div>
  <div class="steps">
    <div class="card step"><div class="num">Every<br>evening</div><div><h3>The player checks in</h3><p>A reminder arrives at the team's chosen time, 20:30 by default. Six questions, under two minutes.</p></div></div>
    <div class="card step"><div class="num">Every<br>day</div><div><h3>The coach sees compliance</h3><p>A list shows who has checked in and who hasn't. The team decides what a missed check-in means.</p></div></div>
    <div class="card step"><div class="num">Mon<br>8:00</div><div><h3>Weekly summary</h3><p>Team trends and the players to look at, with reasons. A monthly summary arrives on the 1st.</p></div></div>
  </div>
</div></section>

<section class="band ice"><div class="wrap">
  <div class="section-head"><h2>The six daily questions</h2><p class="lead">Based on wellness questionnaires widely used in sport and on session rating of perceived exertion (session-RPE).</p></div>
  <div class="table-wrap"><table class="data"><thead><tr><th>Topic</th><th>Scale</th><th>Question to the player</th></tr></thead><tbody>{table}</tbody></table></div>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>When a player is flagged</h2>
    <p class="muted">Green, amber and red always mean the same thing in Kiekkoloki. Green is good, amber means keep an eye on it, and red means act. The default rules are alongside, and every team can adjust them.</p>
    <p class="small muted">Kiekkoloki does not diagnose and is not a medical device. It tells you who to talk to.</p>
  </div>
  <div class="card summary"><ul class="rows">{fl}</ul></div>
</div></section>

<section class="band navy"><div class="wrap split">
  <div>
    <h2>Privacy built in</h2>
    <p>Kiekkoloki does not know who a player is. At practice the coach hands each player a number and a PIN, and the name key stays on the coach's device only.</p>
    <ul class="checks">
      <li>No player names, emails or phone numbers are collected</li>
      <li>Data is stored in the EU and deleted 24 months after the season ends</li>
      <li>A data processing agreement is signed with each club</li>
    </ul>
  </div>
  {keypic('en')}
</div></section>
{cta('en')}
"""


def en_about():
    return f"""
<section class="hero"><div class="wrap split">
  <div>
    <h1>From a player, for players</h1>
    <p class="lead">I'm Reko Pohjamo, a former professional hockey player and the founder of Kiekkoloki. During my career I played in Finland, Austria and Germany. Playing in Germany, I saw how daily monitoring was used to track player fatigue and to prevent overuse injuries. With Kiekkoloki I want to make the same kind of monitoring part of everyday life in Finnish junior teams and support Finnish player development.</p>
  </div>
  <div class="portrait"><img src="../assets/reko.jpg" alt="Reko Pohjamo" width="960" height="1200"></div>
</div></section>

<section class="band"><div class="wrap">
  <div class="section-head"><h2>How I got here</h2><p class="lead">Tap a photo to see it larger.</p></div>
  <div class="tl-group">
    <h3 class="tl-label">Hockey</h3>
    <div class="timeline cols-3">
      <div class="stop"><div class="when">2019–2025</div><div class="place">Competitive junior years</div><p>U16–U20 in Austria, Finland and Germany.</p>
        {shots('en', [("2023-24", "Season 2023–24"), ("2024-25", "Playoffs 2024–25")])}</div>
      <div class="stop"><div class="when">2025–2027</div><div class="place">Professional years</div><p>Professional in Germany. Daily load monitoring was part of team life.</p>
        {shots('en', [("2025-26", "Season 2025–26"), ("2026-27", "Preseason 2026–27")])}</div>
      <div class="stop now"><div class="when">2027–</div><div class="place">Kiekkoloki</div><p>Supporting Finnish player development through daily load monitoring.</p></div>
    </div>
  </div>
  <div class="tl-group">
    <h3 class="tl-label">Education</h3>
    <div class="timeline cols-2">
      <div class="stop"><div class="when">2023–2026</div><div class="place">BBA, data analytics</div><p>Studied data analytics at South-Eastern Finland University of Applied Sciences (Xamk) alongside competitive and professional hockey.</p></div>
      <div class="stop now"><div class="when">2026–</div><div class="place">MSc, Business Analytics</div><p>Currently studying in the Business Analytics master's programme at Aalto University, focusing on how analytics can be put to use.</p></div>
    </div>
  </div>
</div></section>

<section class="band ice"><div class="wrap split">
  <p class="quote">"In Finland, high training volume and quality have brought success in hockey. But we rarely stop to ask whether the training load is reasonable, or whether an overuse injury or burnout is already around the corner. In Central Europe monitoring is common, and it is used to minimise needless overuse injuries and the long absences that come with them."</p>
  <div>
    <h2>Why Kiekkoloki</h2>
    <p>Monitoring systems already exist, but they are aimed at teams with a full-time S&amp;C coach and a big budget. Junior teams often have neither, so coaches have no time to watch everything themselves and no resources to outsource it.</p>
    <p>Kiekkoloki offers a light solution: two minutes a day per player, one summary a week for the coach, and a price that fits a junior club's budget.</p>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <div><h2>Where we are</h2><p class="muted">Kiekkoloki is just getting started. I'm building it together with the first teams.</p></div>
  <div class="steps">
    <div class="card step"><div class="num">Winter<br>2027</div><div><h3>Talking to coaches</h3><p>Interviews with coaches, players and club staff.</p></div></div>
    <div class="card step"><div class="num">Spring<br>2027</div><div><h3>Free pilot</h3><p>3–5 teams use Kiekkoloki for six weeks.</p></div></div>
    <div class="card step"><div class="num">Season<br>27–28</div><div><h3>First full season</h3><p>Founding price for the first ten teams.</p></div></div>
  </div>
</div></section>
{cta('en')}
"""


def en_pricing():
    L = PAGES["en"]
    inc = "".join(f"<li>{x}</li>" for x in [
        "Up to 25 players", "Daily check-ins and reminders", "Weekly and monthly summaries",
        "Coach plus up to 3 staff", "Support in Finnish and English"])
    return f"""
<section class="hero"><div class="wrap">
  <div class="section-head" style="margin-bottom:36px">
    <h1>One price per team</h1>
    <p class="lead">The club pays once per season per team. Players pay nothing, and the price stays the same up to 25 players.</p>
  </div>
  <div class="prices">
    <div class="card price"><span class="tag">Spring 2027</span><div class="amount">0 €</div><div class="per">Pilot, 6 weeks</div>
      <ul class="checks"><li>3–5 teams</li><li>All features</li><li>No commitment</li><li>Your feedback shapes the product</li></ul>
      <a class="btn btn-ghost" href="{L['pilot']}">Join the pilot</a></div>
    <div class="card price featured"><span class="tag">First 10 teams</span><div class="amount">190 €</div><div class="per">per team / season, locked for two seasons</div>
      <ul class="checks">{inc}</ul>
      <a class="btn btn-primary" href="{L['pilot']}">Reserve founding price</a></div>
    <div class="card price"><span class="tag">Standard</span><div class="amount">290 €</div><div class="per">per team / season</div>
      <ul class="checks">{inc}</ul>
      <a class="btn btn-ghost" href="{L['pilot']}">Get in touch</a></div>
  </div>
  <p class="small muted" style="margin-top:20px">At the standard price that is about €1.20 per player per month over a 10-month season with 25 players. Invoiced to the club at the start of the season.</p>
</div></section>

<section class="band"><div class="wrap split">
  <div><h2>Questions</h2></div>
  <div class="faq">
    <details><summary>What counts as a season?</summary><p>August to the end of May. Summer training can be added at no extra cost.</p></details>
    <details><summary>Do we need an app or devices?</summary><p>No. Kiekkoloki runs in the phone's browser and players add it to their home screen. No heart-rate monitors or other devices needed.</p></details>
    <details><summary>What if we have more than 25 players?</summary><p>Each extra block of 10 players costs €50 per season.</p></details>
    <details><summary>Who owns the data?</summary><p>The club. It can export the data at any time, and data is deleted 24 months after the season ends.</p></details>
    <details><summary>Can a club sign up several teams?</summary><p>Yes. Tell us the number of teams in the form and we'll make the club one offer.</p></details>
  </div>
</div></section>
{cta('en')}
"""


def en_pilot():
    return f"""
<section class="hero"><div class="wrap">
  <div class="section-head">
    <h1>Pilot and contact</h1>
    <p class="lead">The spring 2027 pilot takes 3–5 U15–U20 teams. It lasts six weeks and is free. Fill in the form and I'll get back to you within two working days.</p>
  </div>
  <div class="split">
    {pilot_form('en')}
    <div>
      <h3>What happens next</h3>
      <div class="steps" style="margin-bottom:28px">
        <div class="card step"><div class="num">1</div><div><h3>A short call</h3><p>20 minutes about your team's routine and what you want to follow.</p></div></div>
        <div class="card step"><div class="num">2</div><div><h3>Onboarding</h3><p>A 30-minute walkthrough for the coach. Players get their codes at practice.</p></div></div>
        <div class="card step"><div class="num">3</div><div><h3>Six weeks of use</h3><p>A short check-in every two weeks. I fix the biggest problem within the same week.</p></div></div>
      </div>
      {contact_form('en')}
      <ul class="contact-list" style="margin-top:20px">
        <li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><b>Location</b>Helsinki</li>
      </ul>
    </div>
  </div>
</div></section>
"""


def en_privacy():
    return f"""
<section class="hero"><div class="wrap prose">
  <h1>Privacy</h1>
  <p class="lead">This notice explains how Kiekkoloki handles details given in the website's forms. Processing of player data in the app is agreed separately with each club.</p>
  <p class="small muted">Updated 4 December 2026. Draft, to be reviewed before launch.</p>

  <h2>Controller</h2>
  <p>Kiekkoloki / Reko Pohjamo<br>Email: <a href="mailto:{PRIVACY_EMAIL}">{PRIVACY_EMAIL}</a></p>

  <h2>What we collect</h2>
  <ul>
    <li>Pilot form: name, club, team, role, email, phone (optional), number of players and a free message.</li>
    <li>Contact form: name, email and message.</li>
  </ul>
  <p>The site uses no cookies, analytics or ad tracking. Fonts are served from our own server.</p>

  <h2>Why, and on what basis</h2>
  <p>We use the details only to answer you and to arrange a pilot or subscription. The legal basis is legitimate interest and steps prior to a contract (GDPR Article 6(1)(b) and (f)).</p>

  <h2>How long we keep it</h2>
  <p>Contact details are deleted 12 months after the last contact unless a customer relationship follows.</p>

  <h2>Who receives it</h2>
  <p>We never sell data or share it for marketing. Service providers process it on our behalf: hosting (Cloudflare), database (Supabase, EU region) and email (Google Workspace).</p>

  <h2>Player data in the app</h2>
  <ul>
    <li>No player names, emails or phone numbers are collected. A player is identified only by team code and player number.</li>
    <li>The name key stays on the coach's device. Kiekkoloki cannot see it.</li>
    <li>Data is stored in the EU and deleted 24 months after the season ends. The club can export or delete it at any time.</li>
    <li>A data processing agreement is signed with each club before use.</li>
  </ul>

  <h2>Your rights</h2>
  <p>You can access, correct or delete your data and object to processing. Email <a href="mailto:{PRIVACY_EMAIL}">{PRIVACY_EMAIL}</a>. You can also complain to the Finnish Data Protection Ombudsman (<a href="https://tietosuoja.fi/en">tietosuoja.fi</a>).</p>
</div></section>
"""


SITE = {
    "fi": {
        "home": ("Etusivu", "Kiekkoloki on juniorikiekkojoukkueiden päivittäinen kuormitus- ja hyvinvointiseuranta. Kaksi minuuttia pelaajalle, viikkoyhteenveto valmentajalle.", fi_home),
        "service": ("Palvelu", "Miten Kiekkoloki toimii: päivän kuusi kysymystä, viikkoyhteenveto ja huomioitavat pelaajat.", fi_service),
        "about": ("Meistä", "Kiekkolokin tarina ja perustaja Reko Pohjamo: jääkiekkoura Suomessa, Itävallassa ja Saksassa sekä analytiikan opinnot.", fi_about),
        "pricing": ("Hinnat", "Kiekkolokin hinta: 290 € joukkue / kausi, perustajahinta 190 € kymmenelle ensimmäiselle joukkueelle.", fi_pricing),
        "pilot": ("Pilotti & yhteystiedot", "Ilmoita joukkueesi Kiekkolokin maksuttomaan kevään 2027 pilottiin.", fi_pilot),
        "privacy": ("Tietosuoja", "Kiekkolokin tietosuojaseloste.", fi_privacy),
    },
    "en": {
        "home": ("Home", "Kiekkoloki is daily load and wellbeing monitoring for junior hockey teams. Two minutes per player, one weekly summary for the coach.", en_home),
        "service": ("Service", "How Kiekkoloki works: six daily questions, a weekly summary and flagged players.", en_service),
        "about": ("About", "The story behind Kiekkoloki and its founder Reko Pohjamo.", en_about),
        "pricing": ("Pricing", "Kiekkoloki pricing: €290 per team per season, founding price €190 for the first ten teams.", en_pricing),
        "pilot": ("Pilot & contact", "Sign up your team for Kiekkoloki's free spring 2027 pilot.", en_pilot),
        "privacy": ("Privacy", "Kiekkoloki privacy notice.", en_privacy),
    },
}


def main():
    for lang, pages in SITE.items():
        out = ROOT if lang == "fi" else ROOT / "en"
        out.mkdir(exist_ok=True)
        for key, (title, desc, fn) in pages.items():
            (out / PAGES[lang][key]).write_text(page(lang, key, title, desc, fn()), encoding="utf-8")
    urls = "".join(f"  <url><loc>{page_url(lang, key)}</loc></url>\n" for lang, pages in SITE.items() for key in pages)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n",
        encoding="utf-8")
    print("Built", sum(len(p) for p in SITE.values()), "pages")


if __name__ == "__main__":
    main()
