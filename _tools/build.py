"""Build every page of weatherswirl.com.

    python3 _tools/build.py

Words live in words.py, legal texts in legal_en.py and legal_ro.py, addresses and the LIVE switch in site.py.
The script ends with checks and stops on anything that must not be published.
"""
import html
import importlib.util
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load(name):
    """By path: `site` is also the name of a module of Python itself."""
    spec = importlib.util.spec_from_file_location(f"swirl_{name}", f"{HERE}/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


S = load("site")
WORDS = load("words").WORDS
LEGAL = {"en": load("legal_en"), "ro": load("legal_ro")}
LAYERS = ("temperature", "rain", "radar", "wind")
SHOT_RATIO = (1206, 2622)


# Small pieces

def e(text):
    return html.escape(text, quote=True)


def has(shot):
    return os.path.exists(f"{ROOT}/img/shot-{shot}-760.webp")


def picture(name, widths, sizes, size, alt="", lazy=True, extra=""):
    def sources(kind):
        return ", ".join(f"/img/{name}-{w}.{kind} {w}w" for w in widths)

    loading = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<picture{extra}><source type="image/avif" srcset="{sources("avif")}" sizes="{sizes}">'
            f'<img src="/img/{name}-{widths[0]}.webp" srcset="{sources("webp")}" sizes="{sizes}" '
            f'width="{size[0]}" height="{size[1]}" alt="{e(alt)}"{loading} decoding="async"></picture>')


FRAME_SIZES = "(min-width: 900px) 360px, 300px"


def phone(shots, extra=""):
    """Apple's own frame over one or more captures. `shots` is a list of (name, alt, attributes)."""
    screens = "".join(picture(f"shot-{name}", (360, 760), FRAME_SIZES, SHOT_RATIO, alt, extra=f' class="screen" {attributes}')
                      for name, alt, attributes in shots)
    frame = picture("frame-iphone", (490, 980), FRAME_SIZES, (1470, 3000), extra=' class="frame"')
    return f'<div class="phone{extra}">{screens}{frame}</div>'


def store(w, where, lazy=False):
    """The badge once the app is out, and the plain truth before."""
    if S.LIVE:
        return (f'<div class="store"><a class="badge" href="{S.APP_STORE_URL}?pt=127986706&amp;ct=web-{where}&amp;mt=8">'
                f'<img src="/img/{w["badge_file"]}" width="180" height="60" alt="{e(w["badge_alt"])}"></a>'
                f'<p class="store-sub">{e(w["live_sub"])}</p></div>')
    icon = picture("icon", (64, 128), "56px", (56, 56), lazy=lazy)
    return f'<div class="store soon">{icon}<p><strong>{e(w["soon"])}</strong><span>{e(w["soon_sub"])}</span></p></div>'


def lines(items):
    return "".join(f"<li>{e(i)}</li>" for i in items)


# Shared parts

def token(page):
    """The campaign names every site of ours shares."""
    return {"home": "web-home", "support": "web-support"}.get(page, "web-legal")


def head(lang, page, title, desc, extra=""):
    w = WORDS[lang]
    here = S.SITE + S.url(page, lang)
    alternates = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{S.SITE}{S.url(page, l)}">' for l in S.LANGS)
    banner = f'\n<meta name="apple-itunes-app" content="app-id={S.APP_ID}">' if S.LIVE else ""
    ground = "#061A2C"
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{banner}
<meta name="theme-color" content="{ground}">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{here}">{alternates}
<link rel="alternate" hreflang="x-default" href="{S.SITE}{S.url(page, "en")}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Weather Swirl">
<meta property="og:locale" content="{w["locale"]}">
<meta property="og:locale:alternate" content="{WORDS[w["other"][0]]["locale"]}">
<meta property="og:url" content="{here}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{S.SITE}/img/og-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(w["og_alt"])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/mona-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={S.VERSION}">{extra}"""


def header(lang, page):
    w = WORDS[lang]
    home = S.url("home", lang)
    other, name = w["other"]
    get = f'<a class="get" href="{S.APP_STORE_URL}?pt=127986706&amp;ct={token(page)}&amp;mt=8">{e(w["get"])}</a>' if S.LIVE else f'<a class="get mid" href="{home}#plans">{e(w["see_plans"])}</a>'
    current = ' aria-current="page"' if page == "support" else ""
    return f"""<header class="top">
<a class="brand" href="{home}">{picture("icon", (64, 128), "32px", (32, 32), lazy=False).replace(' fetchpriority="high"', "")}<span>Weather Swirl</span></a>
<nav aria-label="{w["nav_label"]}">
<a class="wide" href="{home}#map">{w["nav_map"]}</a>
<a class="wide" href="{home}#storms">{w["nav_storms"]}</a>
<a class="wide" href="{home}#advice">{w["nav_advice"]}</a>
<a class="mid" href="{S.url("support", lang)}"{current}>{w["nav_support"]}</a>
<a href="{S.url(page, other)}" lang="{other}" hreflang="{other}">{name}</a>{get}
</nav>
</header>"""


def footer(lang, page):
    w = WORDS[lang]
    home = S.url("home", lang)
    other, name = w["other"]
    shop = f'<a href="{S.APP_STORE_URL}?pt=127986706&amp;ct={token(page)}&amp;mt=8">App Store</a>' if S.LIVE else ""
    return f"""<footer class="foot">
<div class="wrap">
<p class="foot-warn">{e(w["foot_warn"])}</p>
<div class="foot-grid">
<div class="foot-who"><p class="foot-name">Weather Swirl</p><p>{e(w["foot_line"])}</p><p><a href="mailto:{S.CONTACT}">{S.CONTACT}</a></p></div>
<nav aria-label="{w["foot_label"]}">
<div><p>{e(w["foot_app"])}</p><a href="{home}#map">{w["nav_map"]}</a><a href="{home}#storms">{w["nav_storms"]}</a><a href="{home}#advice">{w["nav_advice"]}</a><a href="{home}#plans">{e(w["foot_plans"])}</a>{shop}</div>
<div><p>{e(w["foot_legal"])}</p><a href="{S.url("privacy", lang)}">{w["privacy"]}</a><a href="{S.url("terms", lang)}">{w["terms"]}</a></div>
<div><p>{e(w["foot_help"])}</p><a href="{S.url("support", lang)}">{e(w["ask_more"])}</a><a href="{S.url(page, other)}" lang="{other}" hreflang="{other}">{name}</a></div>
</nav>
</div>
<p class="foot-small">{w["foot_data"]}</p>
<p class="foot-small">&copy; 2026 {S.DEVELOPER}. {e(w["foot_mark"])}</p>
</div>
</footer>"""


def document(lang, page, title, desc, main, extra="", script=False, body=""):
    tail = f'\n<script src="/script.js?v={S.VERSION}" defer></script>' if script else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
{head(lang, page, title, desc, extra)}{tail}
</head>
<body{body}>
<a class="skip" href="#main">{WORDS[lang]["skip"]}</a>
{header(lang, page)}
{main}
{footer(lang, page)}
</body>
</html>
"""


def ld(data):
    return '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"


# The home page

def hero(lang, w):
    tall = ", ".join(f"/img/storm-tall-{x}.{{k}} {x}w" for x in (640, 860))
    still = (f'<picture><source media="(min-width: 800px)" type="image/avif" srcset="/img/storm-wide-1080.avif" width="1080" height="1500">'
             f'<source media="(min-width: 800px)" type="image/webp" srcset="/img/storm-wide-1080.webp" width="1080" height="1500">'
             f'<source type="image/avif" srcset="{tall.format(k="avif")}" sizes="100vw">'
             f'<img src="/img/storm-tall-640.webp" srcset="{tall.format(k="webp")}" sizes="100vw" width="1320" height="2868" alt="" fetchpriority="high"></picture>')
    return f"""<section class="hero">
<div class="sky" aria-hidden="true">{still}<video muted playsinline loop preload="none" data-tall="/media/storm-tall.mp4" data-wide="/media/storm-wide.mp4"></video></div>
<div class="hero-words">
<h1>{e(w["h1"])}</h1>
<p class="lead">{e(w["hero_lead"])}</p>
<div class="hero-act">{store(w, "home")}<a class="more-link" href="#plans">{e(w["see_plans"])}</a></div>
</div>
<div class="hero-phone">{phone([(f"{lang}-map-rain", w["map_alt"].format(layer=w["layers"]["rain"][0].lower()), "data-on")])}</div>
<div class="time">
<div class="time-bar" hidden>
<button type="button" class="play" data-play="{e(w["film_play"])}" data-pause="{e(w["film_pause"])}" aria-label="{e(w["film_play"])}"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path class="i-play" d="M7 4.5v15l12.5-7.5z"/><path class="i-pause" d="M6.5 5h4v14h-4zM13.5 5h4v14h-4z"/></svg></button>
<input type="range" min="0" max="1000" value="0" step="1" aria-label="{e(w["film_label"])}">
</div>
<p>{e(w["film_note"])} <span class="with-phone">{e(w["hero_sample"])}</span></p>
</div>
</section>"""


def map_section(lang, w):
    layers = [x for x in LAYERS if has(f"{lang}-map-{x}")]
    tabs, notes, shots = "", "", []
    for i, key in enumerate(layers):
        name, text, low, high = w["layers"][key]
        on = i == 0
        tabs += (f'<button type="button" role="tab" id="tab-{key}" aria-controls="layer-{key}" aria-selected="{str(on).lower()}"'
                 f'{"" if on else " tabindex=-1"} data-layer="{key}">{e(name)}</button>')
        notes += (f'<div class="layer{" on" if on else ""}" role="tabpanel" id="layer-{key}" aria-labelledby="tab-{key}" data-layer="{key}">'
                  f'<p>{e(text)}</p><div class="key" aria-hidden="true"><i class="k-{key}"></i><span>{e(low)}</span><span>{e(high)}</span></div></div>')
        shots.append((f"{lang}-map-{key}", w["map_alt"].format(layer=name.lower()), f'data-layer="{key}"' + (' data-on' if on else "")))
    return f"""<section class="map" id="map">
<div class="wrap map-grid">
<div class="map-top"><h2>{e(w["map_h"])}</h2><p class="lead">{e(w["map_lead"])}</p></div>
<div class="tabs" role="tablist" aria-label="{e(w["map_tabs"])}">{tabs}</div>
<figure class="map-phone">{phone(shots)}<figcaption>{e(w["sample"])}</figcaption></figure>
<div class="notes">{notes}<p class="more">{e(w["map_more"])}</p></div>
</div>
</section>"""


def storm_section(lang, w):
    rows = ""
    first = S.GRADES[1][w["grade_index"]]
    for name, grade in zip(w["grade_names"], S.GRADES):
        sign, colour, light, *_ = grade
        speed = grade[w["grade_index"]]
        text = w["grade_from"].format(v=speed) if speed else w["grade_below"].format(v=first)
        rows += (f'<li class="g-{sign.lower()}{" light" if light else ""}">'
                 f'<b aria-hidden="true">{sign}</b><span>{e(name)}</span><small>{e(text)}</small></li>')
    # Without its own capture the place stays out: another picture of the map would only repeat the ones above.
    art = (f'<figure>{phone([(f"{lang}-storms", w["storm_alt"], "data-on")])}<figcaption>{e(w["samples"])}</figcaption></figure>'
           if has(f"{lang}-storms") else "")
    facts = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in w["storm_facts"])
    return f"""<section class="storms" id="storms">
<div class="wrap">
<h2>{e(w["storm_h"])}</h2>
<p class="lead">{e(w["storm_lead"])}</p>
<ol class="grades" aria-label="{e(w["grades_label"])}">{rows}</ol>
<div class="storm-grid{"" if art else " bare"}">
{art}
<div><dl>{facts}</dl><p class="warn">{e(w["storm_warn"])}</p></div>
</div>
</div>
</section>"""


def proof(w):
    names = "".join(f"<li>{e(n)}</li>" for n in w["proof"])
    return f'<section class="proof"><div class="wrap"><p>{e(w["proof_label"])}</p><ul>{names}</ul></div></section>'


def ask_section(lang, w):
    items = "".join(f"<details><summary>{e(q)}</summary><div><p>{e(a)}</p></div></details>" for q, a in w["ask"])
    return f"""<section class="ask">
<div class="wrap ask-grid">
<div><h2>{e(w["ask_h"])}</h2><p><a href="{S.url("support", lang)}">{e(w["ask_more"])}</a></p></div>
<div class="faq">{items}</div>
</div>
</section>"""


def advice_section(lang, w):
    def panel(kind, text, inner="", shot=None):
        art = f'<div class="peek">{phone([(shot, w[f"{kind}_alt"], "data-on")])}</div>' if shot and has(shot) else ""
        return (f'<article class="panel p-{kind}{"" if art else " bare"}">{picture(kind, (640,), "(min-width: 900px) 620px, 100vw", (640, 860), extra=" class=film")}'
                f'<div class="panel-words"><h3>{e(w[f"{kind}_h"])}</h3><p>{e(text)}</p>{inner}</div>{art}</article>')

    activities = f'<ul>{lines(w["wind_list"])}</ul>'
    return f"""<section class="advice" id="advice">
<div class="wrap">
<h2>{e(w["advice_h"])}</h2>
<div class="panels">
{panel("frost", w["frost_p"], shot=f"{lang}-frost")}
{panel("wind", w["wind_p"], activities, f"{lang}-wind")}
{panel("rain", w["rain_p"], shot=f"{lang}-rain")}
</div>
</div>
</section>"""


def alerts_section(w):
    notes = "".join(f'<li><p class="when"><b>{e(at)}</b><span>{e(why)}</span></p>'
                    f'<div class="note">{picture("icon", (64, 128), "38px", (38, 38))}<p><strong>{e(title)}</strong>{e(text)}</p></div></li>'
                    for at, why, title, text in w["alerts"])
    return f"""<section class="day">
<div class="wrap">
<h2>{e(w["alerts_h"])}</h2>
<p class="lead">{e(w["alerts_lead"])}</p>
<ol>{notes}</ol>
</div>
</section>"""


def plan_section(w):
    def cell(value, name):
        if value is True or value is False:
            mark = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>' if value else '<i aria-hidden="true"></i>'
            value = f'{mark}<span class="heard">{e(w["yes" if value else "no"])}</span>'
        else:
            value = e(value)
        return f'<td data-name="{e(name)}">{value}</td>'

    what, free, paid = w["col"]
    rows = "".join(f'<tr><th scope="row">{e(name)}</th>{cell(a, free)}{cell(b, paid)}</tr>' for name, a, b in w["compare"])
    steps = "".join(f"<li><b>{e(day)}</b><p>{e(text)}</p></li>" for day, text in w["trial"])
    return f"""<section class="plans" id="plans">
<div class="wrap">
<h2>{e(w["plan_h"])}</h2>
<p class="lead">{e(w["plan_lead"])}</p>
<table class="compare"><thead><tr><th scope="col">{e(what)}</th><th scope="col">{e(free)}</th><th scope="col">{e(paid)}</th></tr></thead><tbody>{rows}</tbody></table>
<div class="trial"><h3>{e(w["trial_h"])}</h3><ol>{steps}</ol><p>{e(w["trial_note"])}</p></div>
</div>
</section>"""


def trust_section(lang, w):
    rows = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in w["sources"])
    return f"""<section class="trust" id="sources">
<div class="wrap trust-grid">
<div><h2>{e(w["trust_h"])}</h2><p>{e(w["trust_p"])}</p><p><a href="{S.url("privacy", lang)}">{e(w["trust_link"])}</a></p></div>
<dl>{rows}</dl>
</div>
</section>"""


def end_section(w):
    return f"""<section class="end">
{picture("night", (720, 1320), "100vw", (1320, 1500), extra=' class="film" aria-hidden="true"')}
<div class="wrap"><h2>{e(w["end_h"])}</h2>{store(w, "home", lazy=True)}</div>
</section>"""


def home(lang):
    w = WORDS[lang]
    app = {"@type": "MobileApplication", "@id": f"{S.SITE}/#app", "name": "Weather Swirl", "operatingSystem": "iOS 18.0 or later",
           "applicationCategory": "WeatherApplication", "description": w["home_desc"], "image": f"{S.SITE}/img/icon-512.png",
           "url": S.SITE + S.url("home", lang), "inLanguage": ["en", "ro"], "author": {"@type": "Person", "name": S.DEVELOPER}}
    if S.LIVE:
        app["installUrl"] = S.APP_STORE_URL
        app["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{S.SITE}/#site", "name": "Weather Swirl", "url": f"{S.SITE}/", "inLanguage": lang}, app]}
    main = "\n".join(['<main id="main">', hero(lang, w), proof(w), map_section(lang, w), storm_section(lang, w), advice_section(lang, w),
                      alerts_section(w), plan_section(w), trust_section(lang, w), ask_section(lang, w), end_section(w), "</main>"])
    return document(lang, "home", w["home_title"], w["home_desc"], main, ld(data), script=True, body=' class="home"')


# The other pages

def support(lang):
    w = WORDS[lang]
    items = "".join(f'<details id="{key}"><summary>{e(q)}</summary><div>{"".join(f"<p>{a}</p>" for a in answers)}</div></details>'
                    for key, q, answers in w["faq"])
    plain = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(answers)}} for _, q, answers in w["faq"]]
    main = f"""<main id="main" class="doc"><div class="column">
<h1>{e(w["support_h"])}</h1>
<p class="lead">{e(w["support_p"])} <a href="mailto:{S.CONTACT}">{S.CONTACT}</a>.</p>
<div class="faq">{items}</div>
<h2>{e(w["contact_h"])}</h2>
<p>{e(w["contact_p"])}</p>
<p><a class="button" href="mailto:{S.CONTACT}?subject=Weather%20Swirl">{e(w["contact_b"])}</a></p>
</div></main>"""
    return document(lang, "support", w["support_title"], w["support_desc"], main,
                    ld({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": plain}))


def legal(lang, page):
    w = WORDS[lang]
    text = getattr(LEGAL[lang], page.upper()).replace("{dev}", S.DEVELOPER).replace("{mail}", S.CONTACT)
    title = w[f"{page}_title"]
    main = f"""<main id="main" class="doc"><div class="column">
<h1>{e(title.split(" | ")[0])}</h1>
<p class="meta">{e(w["byline"].format(dev=S.DEVELOPER))}<br>{e(w["updated"].format(date=S.UPDATED[lang]))}</p>
{text.strip()}
</div></main>"""
    return document(lang, page, title, w[f"{page}_desc"], main)


def lost():
    """GitHub serves this one page for every wrong address, so it speaks both languages."""
    w = WORDS["en"]
    main = f"""<main id="main" class="doc lost"><div class="column">
<h1>{e(w["lost_h"])}</h1>
<p class="lead">{e(w["lost_p"])}</p>
<p><a class="button" href="/">{e(w["lost_b"])}</a></p>
<div lang="ro"><p class="lead">Pagina aceasta nu există. Poate că adresa e veche sau scrisă greșit.</p>
<p><a class="button" href="/ro/">Mergi la prima pagină</a></p></div>
</div></main>"""
    page = document("en", "home", "Page not found | Weather Swirl", w["lost_p"], main)
    page = re.sub(r'\n<link rel="(canonical|alternate)"[^>]*>', "", page)
    return re.sub(r'\n<meta property="og:[^>]*>|\n<meta name="twitter[^>]*>', "", page).replace(
        '<meta name="color-scheme"', '<meta name="robots" content="noindex">\n<meta name="color-scheme"')


def sitemap():
    rows = ""
    for page in S.PAGES:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{S.SITE}{S.url(page, l)}"/>' for l in S.LANGS)
        links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{S.SITE}{S.url(page, "en")}"/>'
        rows += "".join(f"<url><loc>{S.SITE}{S.url(page, l)}</loc><lastmod>{S.LASTMOD}</lastmod>{links}</url>\n" for l in S.LANGS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{rows}</urlset>\n')


# Checks

FORBIDDEN = [("an em or en dash", r"[\u2014\u2013]|&[mn]dash;"), ("Pro or Premium", r"\bPro\b|(?i:premium)"),
             ("a price", r"[$€£]\s?\d|\d\s?(?:USD|EUR|RON|lei)\b"), ("a promise about ads", r"(?i)\bno ads\b|fără reclame|nu are reclame|tracking across"), ("a garden", r"(?i)garden|grădin"),
             ("a script or style from elsewhere", r'(?:src|srcset|data-\w+)="(?:https?:)?//|<link rel="(?:stylesheet|preload)" href="http')]


def check(files):
    faults = []
    for path, text in files.items():
        if not path.endswith(".html"):
            continue
        # "No ads" may stand in one place: the row of the table that says only a plan gives it.
        plain = re.sub(r'<tr><th scope="row">(?:No ads|Fără reclame)</th><td[^>]*><i ', "", text)
        faults += [f"{path}: {name}" for name, pattern in FORBIDDEN if re.search(pattern, plain)]
        if not S.LIVE and re.search(r"apps\.apple\.com|apple-itunes-app|app-store-black", text):
            faults.append(f"{path}: a store link while the app is not out")
        for said in re.findall(r"<(?:li|p|dd|th)\b[^>]*>(.*?)</(?:li|p|dd|th)>", text, re.S):
            if re.search(r"(?i)\bradar", said) and not (re.search("United States|Statele Unite", said) and re.search("Germany|Germania", said)):
                faults.append(f"{path}: radar without its two countries: {re.sub('<[^>]+>', '', said)[:80]}")
        ids = set(re.findall(r'\bid="([^"]+)"', text))
        for link in re.findall(r'(?:href|src)="(/[^"]*|#[^"]*)"', text):
            address, _, anchor = link.partition("#")
            address = address.split("?")[0]
            target = (address + "index.html" if address.endswith("/") else address).lstrip("/")
            if address and target not in files and not os.path.exists(f"{ROOT}/{target}"):
                faults.append(f"{path}: {link} leads nowhere")
            elif anchor and anchor not in (ids if not address else set(re.findall(r'\bid="([^"]+)"', files.get(target, "")))):
                faults.append(f"{path}: no #{anchor}")
        for shot in re.findall(r"/img/[\w-]+\.\w+", text):
            if not os.path.exists(ROOT + shot):
                faults.append(f"{path}: {shot} is missing")
    if faults:
        raise SystemExit("\n".join(sorted(set(faults))))


def main():
    files = {"404.html": lost(), "sitemap.xml": sitemap(), "robots.txt": f"User-agent: *\nAllow: /\n\nSitemap: {S.SITE}/sitemap.xml\n"}
    for lang in S.LANGS:
        base = S.PREFIX[lang].lstrip("/")
        files[base + "index.html"] = home(lang)
        files[base + "support.html"] = support(lang)
        for page in ("privacy", "terms"):
            files[f"{base}{page}.html"] = legal(lang, page)
    check(files)
    for path, text in files.items():
        with open(f"{ROOT}/{path}", "w", encoding="utf-8") as f:
            f.write(text)
    print(f"{len(files)} files, LIVE={S.LIVE}")


if __name__ == "__main__":
    main()
