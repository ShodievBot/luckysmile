#!/usr/bin/env python3
"""Lucky Smile static site generator.

Texts:   _content/ru.py, _content/uz.py, _content/en.py   (one dict T per language)
Data:    _content/shared.py  (prices, service pages, doctors, reviews, domain)
Run:     python3 _build.py
Output:  index.html (language chooser + redirect by browser language),
         ru/ uz/ en/  (all pages), sitemap.xml, robots.txt
"""
import importlib.util
import json
import os
import posixpath
import re
import shutil
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
CONTENT = OUT / "_content"


def load(name):
    spec = importlib.util.spec_from_file_location(name, CONTENT / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S = load("shared")
L = {code: load(code).T for code in S.LANGS}

PAGE_FILES = {"index": "index.html", "services": "services.html", "about": "about.html",
              "doctors": "doctors.html", "reviews": "reviews.html", "faq": "faq.html",
              "contacts": "contacts.html"}
NAV_ORDER = ["index", "services", "about", "doctors", "reviews", "faq", "contacts"]
NBSP = " "


def e(s):
    return escape(str(s), quote=True)


def path_of(lang, key):
    """Site-root-relative path of a page. key = page name or ('service', slug)."""
    if isinstance(key, tuple) and key[0] == "doctor":
        return f"{lang}/doctors/{S.DOCTOR_SLUGS[key[1]]}.html"
    if isinstance(key, tuple):
        return f"{lang}/services/{key[1]}.html"
    return f"{lang}/{PAGE_FILES[key]}"


CLEAN = os.environ.get("CLEAN") == "1"   # production: absolute clean URLs (/ru/faq), matches Vercel cleanUrls


def rel(frm, to):
    if CLEAN:
        if to in (".", ""):
            return "/"
        if to.endswith(".html"):
            to = to[:-5]
            if to == "index":
                return "/"
            if to.endswith("/index"):
                to = to[:-6]
        return "/" + to
    return posixpath.relpath(to, posixpath.dirname(frm) or ".")


def canonical(path):
    if path.endswith("index.html"):
        path = path[: -len("index.html")].rstrip("/")
    elif path.endswith(".html"):
        path = path[:-5]
    return f"{S.SITE}/{path}"


# ------------------------------------------------------------------ prices
def money(n):
    return f"{n:,}".replace(",", NBSP)


def price_text(T, item):
    p = S.PRICES[item]
    f = T["price"]
    if p[0] == "range":
        return f["range"].format(a=money(p[1]), b=money(p[2]))
    if p[0] == "from":
        return f["from"].format(a=money(p[1]))
    return f[p[0]]


def price_cls(item):
    kind = S.PRICES[item][0]
    return {"ask": ' class="ask"', "free": ' class="free"'}.get(kind, "")


def min_price(items):
    vals = [S.PRICES[i][1] for i in items if S.PRICES[i][0] in ("range", "from")]
    return min(vals) if vals else None


def service_from(T, slug):
    # "from" = first priced row of the service (its main procedure), not the cheapest add-on
    m = next((S.PRICES[i][1] for i in S.SERVICES[slug][1] if S.PRICES[i][0] in ("range", "from")), None)
    return T["price"]["from_short"].format(a=money(m)) if m else T["ui"]["price_on_request"]


def offers_ld(items):
    lows = [S.PRICES[i][1] for i in items if S.PRICES[i][0] in ("range", "from")]
    highs = [S.PRICES[i][2] for i in items if S.PRICES[i][0] == "range"]
    if not lows:
        return None
    o = {"@type": "AggregateOffer", "priceCurrency": "UZS", "lowPrice": min(lows)}
    if highs:
        o["highPrice"] = max(highs + lows)
    return o


# ------------------------------------------------------------------ JSON-LD
def clinic_ld(T, lang):
    return {
        "@context": "https://schema.org", "@type": "Dentist", "@id": f"{S.SITE}/#clinic",
        "name": "Lucky Smile", "url": canonical(path_of(lang, "index")),
        "telephone": "+998915505777", "image": f"{S.SITE}/img/clinic-1600.webp",
        "logo": f"{S.SITE}/favicon.svg",
        "address": {"@type": "PostalAddress", "addressLocality": T["city"], "streetAddress": T["address"],
                    "addressCountry": "UZ"},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                       "opens": "09:00", "closes": "19:00"}],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": str(len(S.REVIEWS))},
        "areaServed": T["city"], "currenciesAccepted": "UZS", "sameAs": [S.MAPS, S.MAPS_2GIS, S.MAPS_GOOGLE], "hasMap": S.MAPS_GOOGLE,
    }


def breadcrumbs_ld(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u}
                                for i, (n, u) in enumerate(crumbs, 1)]}


def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}


def ld_tags(objs):
    return "\n".join('  <script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>"
                     for o in objs)


# ------------------------------------------------------------------ head / header / footer
THEME_INIT = ("<script>(function(){try{var t=localStorage.getItem('ls-theme');"
              "if(t==='dark'||t==='light')document.documentElement.dataset.theme=t;}catch(e){}})();</script>")

METRIKA = f"""<script>
    // Yandex.Metrika: calls are queued at once, the 90 KB script loads only after the first
    // interaction or 4 s after page load, so it never slows down the first screen.
    if (/luckysmile/.test(location.hostname)) {{
      window.ym = window.ym || function(){{(ym.a = ym.a || []).push(arguments)}}; ym.l = 1 * new Date();
      ym({S.METRIKA_ID},'init',{{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:true}});
      (function(){{var done=false;function load(){{if(done)return;done=true;var k=document.createElement('script');k.async=1;k.src='https://mc.yandex.ru/metrika/tag.js?id={S.METRIKA_ID}';document.head.appendChild(k);}}
        ['scroll','pointerdown','keydown','touchstart'].forEach(function(e){{addEventListener(e,load,{{once:true,passive:true}})}});
        addEventListener('load',function(){{setTimeout(load,4000)}});}})();
    }}
  </script>"""


_CSS_CACHE = {}


def asset_version(name):
    """Short content hash for cache-busting (?v=) so assets can be cached for a year."""
    import hashlib
    return hashlib.md5((OUT / name).read_bytes()).hexdigest()[:8]


def inline_css(up):
    """Whole stylesheet inlined (≈7 KB compressed): no render-blocking CSS request."""
    if up not in _CSS_CACHE:
        import re as _re
        css = (OUT / "assets" / "styles.css").read_text(encoding="utf-8")
        css = _re.sub(r"/\*.*?\*/", "", css, flags=_re.S)
        css = _re.sub(r"\s+", " ", css)
        css = _re.sub(r"\s*([{};:,>])\s*", r"\1", css).replace(";}", "}")
        fonts = (f"@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({up}assets/fonts/manrope-cyrillic.woff2) format('woff2');"
                 "unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}"
                 f"@font-face{{font-family:Manrope;font-style:normal;font-weight:200 800;font-display:swap;src:url({up}assets/fonts/manrope-latin.woff2) format('woff2');"
                 "unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}")
        _CSS_CACHE[up] = fonts + css.replace("url(../", f"url({up}")
    return _CSS_CACHE[up]


def head(lang, key, title, desc, lds):
    T = L[lang]
    path = path_of(lang, key)
    up = rel(path, ".")
    up = "/" if CLEAN else ("" if up == "." else up + "/")
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{c}" href="{canonical(path_of(c, key))}" />' for c in S.LANGS)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  {THEME_INIT}
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <meta name="theme-color" content="#f7fbfc" />
  <meta name="google-site-verification" content="kwuOR4ycp488-uDaNL_DF44S2cnKqhvE8qduZyx2_W8" />
  <meta name="yandex-verification" content="a38f17123308e751" />
  <link rel="canonical" href="{canonical(path)}" />
{alternates}
  <link rel="alternate" hreflang="x-default" href="{S.SITE}/" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Lucky Smile" />
  <meta property="og:locale" content="{T['og_locale']}" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{canonical(path)}" />
  <meta property="og:image" content="{S.SITE}/img/clinic-1600.webp" />
  <link rel="icon" href="{up}favicon.svg" type="image/svg+xml" />
  <link rel="preload" href="{up}assets/fonts/manrope-{'latin' if lang != 'ru' else 'cyrillic'}.woff2" as="font" type="font/woff2" crossorigin />
  <style>{inline_css(up)}</style>
{ld_tags(lds)}
  {METRIKA}
</head>
"""


SUN = '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON = '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'


def lang_switch(lang, key, extra_cls=""):
    path = path_of(lang, key)
    links = "".join(
        f'<a href="{rel(path, path_of(c, key))}" hreflang="{c}" lang="{c}" data-set-lang="{c}"'
        f'{" aria-current=" + chr(34) + "true" + chr(34) if c == lang else ""}>{L[c]["label"]}</a>'
        for c in S.LANGS)
    return f'<nav class="lang {extra_cls}" aria-label="{e(L[lang]["ui"]["lang_label"])}">{links}</nav>'


def header(lang, key):
    T = L[lang]
    u = T["ui"]
    path = path_of(lang, key)
    is_service = isinstance(key, tuple) and key[0] == "service"
    is_doctor = isinstance(key, tuple) and key[0] == "doctor"

    def link(k):
        cur = (k == key) or (k == "services" and is_service) or (k == "doctors" and is_doctor)
        return f'<a href="{rel(path, path_of(lang, k))}"{" aria-current=" + chr(34) + "page" + chr(34) if cur else ""}>{T["nav"][k]}</a>'

    svc_links = "".join(f'<a href="{rel(path, path_of(lang, ("service", s)))}"><img src="{rel(path, f"assets/icons/{s}.svg")}" alt="" width="30" height="30" loading="lazy" />{T["services"][s]["name"]}</a>'
                        for s in S.SERVICES)
    desktop = []
    mobile = []
    for k in NAV_ORDER:
        if k == "services":
            desktop.append(f'<div class="dd">{link(k)}<div class="dd-menu">{svc_links}</div></div>')
            mobile.append(f'{link(k)}<details><summary>{u["services"]} ({len(S.SERVICES)})</summary>{svc_links}</details>')
        else:
            desktop.append(link(k))
            mobile.append(link(k))
    contacts = rel(path, path_of(lang, "contacts"))
    return f"""<body>
<a class="skip" href="#main">{u['skip']}</a>
<div class="topbar"><div class="wrap">
  <span>📍 {T['city']}, {T['address']}<span class="hide-sm"> · {u['hours_short']}</span></span>
  <a href="{S.TEL}">{S.PHONE}</a>
</div></div>
<header class="header">
  <div class="wrap">
    <a class="logo" href="{rel(path, path_of(lang, 'index'))}" aria-label="{e(u['home_aria'])}">
      <img src="{rel(path, 'favicon.svg')}" alt="" width="42" height="42" />
      <span><strong>Lucky Smile</strong><small>{u['tagline']}</small></span>
    </a>
    <nav class="nav" aria-label="{e(T['nav']['index'])}">
      {''.join(desktop)}
    </nav>
    <div class="tools">
      {lang_switch(lang, key, 'lang--mobile-hidden')}
      <button class="icon-btn theme-toggle" type="button" data-label-dark="{e(u['theme_dark'])}" data-label-light="{e(u['theme_light'])}" aria-label="{e(u['theme_dark'])}">{SUN}{MOON}</button>
      <a class="btn btn--primary" href="{contacts}#booking">{u['book']}</a>
      <button class="burger" type="button" aria-label="{e(u['menu'])}" aria-expanded="false" aria-controls="mobileNav"><span></span><span></span><span></span></button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobileNav" aria-label="{e(u['menu'])}">
    {''.join(mobile)}
    {lang_switch(lang, key)}
    <a class="btn btn--primary" href="{contacts}#booking">{u['book_long']}</a>
  </nav>
</header>
<main id="main">
"""


def footer(lang, key):
    T = L[lang]
    u = T["ui"]
    path = path_of(lang, key)
    pages = "".join(f'<li><a href="{rel(path, path_of(lang, k))}">{T["nav"][k]}</a></li>' for k in NAV_ORDER)
    svcs = "".join(f'<li><a href="{rel(path, path_of(lang, ("service", s)))}">{T["services"][s]["name"].split(" (")[0]}</a></li>'
                   for s in S.SERVICES)
    contacts = rel(path, path_of(lang, "contacts"))
    return f"""</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="logo" href="{rel(path, path_of(lang, 'index'))}"><img src="{rel(path, 'favicon.svg')}" alt="" width="42" height="42" loading="lazy" /><span><strong>Lucky Smile</strong><small>{u['tagline']}</small></span></a>
        <p style="margin-top:16px">{u['footer_about']}</p>
      </div>
      <div><h4>{u['sections']}</h4><ul>{pages}</ul></div>
      <div><h4>{u['services']}</h4><ul>{svcs}</ul></div>
      <div><h4>{u['hours']}</h4><ul><li>{u['mon_sat']}</li><li>{u['break']}</li><li>{u['sunday_off']}</li></ul></div>
      <div><h4>{u['contacts']}</h4><ul>
        <li><a href="{S.TEL}">{S.PHONE}</a></li>
        <li>{T['city']}, {T['address']}</li>
        <li class="map-links"><a href="{S.MAPS}" target="_blank" rel="noopener">Yandex ↗</a><a href="{S.MAPS_GOOGLE}" target="_blank" rel="noopener">Google ↗</a><a href="{S.MAPS_2GIS}" target="_blank" rel="noopener">2GIS ↗</a></li>
      </ul></div>
    </div>
    <div class="footer-bottom"><span>{u['rights']}</span>{lang_switch(lang, key)}</div>
  </div>
</footer>
<div class="callbar">
  <a class="btn btn--dark" href="{S.TEL}">📞 {u['call']}</a>
  <a class="btn btn--primary" href="{contacts}#booking">{u['book']}</a>
</div>
<script src="{rel(path, 'assets/app.js')}?v={asset_version('assets/app.js')}" defer></script>
</body>
</html>
"""


# ------------------------------------------------------------------ components
def page_hero(lang, key, crumbs, eyebrow, h1, lead, extra=""):
    path = path_of(lang, key)
    items = []
    for i, (name, k) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{name}</li>')
        else:
            items.append(f'<li><a href="{rel(path, path_of(lang, k))}">{name}</a></li>')
    return f"""<section class="page-hero"><div class="wrap">
  <ol class="crumbs">{''.join(items)}</ol>
  <span class="eyebrow">{eyebrow}</span>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  {extra}
</div></section>
"""


def crumbs_ld(lang, crumbs):
    return breadcrumbs_ld([(n, canonical(path_of(lang, k))) for n, k in crumbs])


def price_rows(lang, key, items, link=False):
    T = L[lang]
    path = path_of(lang, key)
    rows = []
    for i in items:
        name = T["items"][i]
        if link:
            svc = next((s for s, v in S.SERVICES.items() if i in v[1]), None)
            if svc:
                name = f'<a href="{rel(path, path_of(lang, ("service", svc)))}">{name}</a>'
        rows.append(f"<li><span>{name}</span><b{price_cls(i)}>{price_text(T, i)}</b></li>")
    return f'<ul class="price-list">{"".join(rows)}</ul>'


def price_accordion(lang, key, cats, open_first=True):
    T = L[lang]
    path = path_of(lang, key)
    out = ['<div class="acc">']
    for n, (cat, items) in enumerate(cats, 1):
        title, desc = T["cats"][cat]
        links = "".join(f'<a href="{rel(path, path_of(lang, ("service", s)))}">{T["services"][s]["name"]} →</a>'
                        for s, v in S.SERVICES.items() if v[3] == cat)
        out.append(f"""<details{" open" if n == 1 and open_first else ""}>
  <summary><span class="num">{n:02d}</span><h3>{title}</h3><span class="plus" aria-hidden="true">+</span></summary>
  <p class="acc-desc">{desc}</p>
  {price_rows(lang, key, items, link=True)}
  <div class="acc-links">{links}</div>
</details>""")
    out.append("</div>")
    return "\n".join(out)


def faq_accordion(qas):
    return '<div class="acc acc--faq">' + "".join(
        f'<details><summary><h3>{e(q)}</h3><span class="plus" aria-hidden="true">+</span></summary>'
        f'<div class="answer"><p>{e(a)}</p></div></details>' for q, a in qas) + "</div>"


def why_cards(T):
    return "".join(f'<article class="card reveal"><div class="ico" aria-hidden="true">{i}</div><h3>{t}</h3><p>{d}</p></article>'
                   for i, t, d in T["why"])


def service_cards(lang, key, slugs=None):
    T = L[lang]
    path = path_of(lang, key)
    slugs = slugs or list(S.SERVICES)
    return "".join(f"""<a class="card reveal" href="{rel(path, path_of(lang, ('service', s)))}">
  <img class="svc-ico" src="{rel(path, f'assets/icons/{s}.svg')}" alt="" width="76" height="76" loading="lazy" /><h3>{T['services'][s]['name']}</h3>
  <p>{T['services'][s]['short']}</p><span class="from">{service_from(T, s)}</span></a>""" for s in slugs)


def services_block(lang, key):
    """All service pages as cards — content + internal links for short pages."""
    h = L[lang]["home"]
    return (f'<section class="section"><div class="wrap"><div class="head head--split">'
            f'<div><span class="eyebrow">{h["services_eyebrow"]}</span><h2>{h["services_h2"]}</h2></div>'
            f'<p class="lead">{h["services_lead"]}</p></div>'
            f'<div class="grid grid--4">{service_cards(lang, key)}</div></div></section>')


def doctor_alt(T, d):
    return f"{d['full']} — {d['role']}, Lucky Smile, {T['city']}"


def doctor_card(lang, key, slug):
    T = L[lang]
    d = T["doctors"][slug]
    path = path_of(lang, key)
    lis = "".join(f"<li>{x}</li>" for x in d["short"])
    return f"""<article class="doc reveal">
  <a class="doc-photo" href="{rel(path, path_of(lang, ('doctor', slug)))}" tabindex="-1" aria-hidden="true"><img src="{rel(path, f'img/doctors/{slug}-card.webp')}" alt="" loading="lazy" width="600" height="800" /></a>
  <div class="doc-body">
    <span class="tag">{d['tag']}</span>
    <h3><a href="{rel(path, path_of(lang, ('doctor', slug)))}" style="text-decoration:none">{d['name']}</a></h3>
    <p class="role">{d['role']}</p>
    <p class="exp">{T['ui']['experience']}: {d['exp']}</p>
    <ul>{lis}</ul>
    <a class="link-arrow" href="{rel(path, path_of(lang, ('doctor', slug)))}" style="margin-top:auto;padding-top:12px">{T['ui']['about_doctor']}</a>
  </div>
</article>"""


def doctor_full(lang, slug):
    T = L[lang]
    u = T["ui"]
    d = T["doctors"][slug]
    path = path_of(lang, "doctors")

    def ul(xs):
        return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"

    meta = f'<span><b>{u["experience"]}:</b> {d["exp"]}</span>'
    if d["langs"]:
        meta += f'<span><b>{u["languages"]}:</b> {d["langs"]}</span>'
    more = f"<h4>{u['education']}</h4>{ul(d['edu'])}"
    for k, label in (("work", "work"), ("certs", "certs"), ("achv", "achv")):
        if d[k]:
            more += f"<h4>{u[label]}</h4>{ul(d[k])}"
    summary = u["edu_more"] if (d["work"] or d["certs"]) else u["edu_only"]
    paras = "".join(f"<p>{p}</p>" for p in d["about"])
    return f"""<article class="doc doc-full reveal" id="{slug}">
  <div class="doc-photo"><img src="{rel(path, f'img/doctors/{slug}-card.webp')}" alt="{e(doctor_alt(T, d))}" loading="lazy" /></div>
  <div class="doc-body">
    <span class="tag">{d['tag']}</span>
    <h2>{d['full']}</h2>
    <p class="role">{d['role']}</p>
    <div class="doc-meta">{meta}</div>
    {paras}
    <h4 style="margin:4px 0 6px">{u['main_areas']}</h4>
    {ul(d['areas'])}
    <details class="doc-more"><summary>{summary}</summary>{more}</details>
    <div class="btn-row" style="margin-top:16px"><a class="btn btn--primary" href="{rel(path, path_of(lang, 'contacts'))}?doctor={slug}#booking">{u['book_doctor']}</a></div>
  </div>
</article>"""


def person_ld(lang, slug):
    T = L[lang]
    d = T["doctors"][slug]
    o = {"@context": "https://schema.org", "@type": "Person", "@id": f"{S.SITE}/#doctor-{slug}",
         "name": d["full"], "jobTitle": d["role"], "image": f"{S.SITE}/img/doctors/{slug}-card.webp",
         "url": canonical(path_of(lang, ("doctor", slug))),
         "worksFor": {"@id": f"{S.SITE}/#clinic"}, "knowsAbout": d["areas"]}
    if d["langs"]:
        o["knowsLanguage"] = [x.strip() for x in d["langs"].split("—")[0].split(",")]
    return o


def review(T, name, text):
    return f"""<figure class="review reveal">
  <div class="stars" aria-label="{e(T['ui']['stars'])}">★★★★★</div>
  <blockquote lang="ru">«{text}»</blockquote>
  <figcaption><span class="avatar" aria-hidden="true">{name[0]}</span><span>{name}<small>{T['ui']['yandex_review']}</small></span></figcaption>
</figure>"""


def hours_list(T):
    order = [1, 2, 3, 4, 5, 6, 0]
    return '<ul class="hours">' + "".join(
        f'<li data-day="{n}"{" class=" + chr(34) + "off" + chr(34) if n == 0 else ""}><span>{d}</span>'
        f'<b>{T["ui"]["day_off"] if n == 0 else "09:00–19:00"}</b></li>'
        for d, n in zip(T["days"], order)) + "</ul>"


def contact_bar(lang, key):
    T = L[lang]
    u = T["ui"]
    path = path_of(lang, key)
    return f"""<section class="section"><div class="wrap">
  <div class="cbar reveal">
    <div><span class="eyebrow">{u['cbar_eyebrow']}</span><h2>{u['cbar_title']}</h2></div>
    <a class="btn btn--primary" href="{rel(path, path_of(lang, 'contacts'))}#booking">{u['cbar_btn']}</a>
    <div class="cbar-items">
      <div><span>{u['phone']}</span><a href="{S.TEL}">{S.PHONE}</a></div>
      <div><span>{u['address']}</span><a href="{S.MAPS}" target="_blank" rel="noopener">{T['city']}, {T['address']}</a></div>
      <div><span>{u['schedule']}</span><strong>{u['hours_short']}</strong></div>
    </div>
  </div>
</div></section>
"""


def lead_form(lang):
    T = L[lang]
    u = T["ui"]
    opts = f'<option value="">{u["form_service_ph"]}</option><option>{u["form_consult"]}</option>' + "".join(
        f'<option data-slug="{s}">{T["services"][s]["name"]}</option>' for s in S.SERVICES)
    prefill = "".join(f'<span hidden data-prefill="{s}" data-text="{e(u["want_doctor"].format(name=T["doctors"][s]["name"]))}"></span>'
                      for s in S.DOCTORS)
    return f"""<form class="form" id="leadForm" novalidate data-sending="{e(u['form_sending'])}" data-ok="{e(u['form_ok'])}" data-fail="{e(u['form_fail'])}" data-local="{e(u['form_local'])}">
  <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" />
  <label>{u['form_name']}<input type="text" name="name" autocomplete="name" placeholder="{e(u['form_name_ph'])}" required /></label>
  <label>{u['form_phone']}<input type="tel" name="phone" autocomplete="tel" placeholder="+998 90 000 00 00" required /></label>
  <label>{u['form_service']}<select name="service">{opts}</select></label>
  <label>{u['form_msg']}<textarea name="message" rows="4" placeholder="{e(u['form_msg_ph'])}"></textarea></label>
  <label class="check"><input type="checkbox" name="agree" required /><span>{u['form_agree']}</span></label>
  <button class="btn btn--primary" type="submit">{u['form_send']}</button>
  <p class="form-status" id="formStatus" aria-live="polite"></p>
  {prefill}
</form>"""


def clinic_img(path, alt, sizes, extra=""):
    return (f'<img src="{rel(path, "img/clinic-1600.webp")}" srcset="{rel(path, "img/clinic-800.webp")} 800w, '
            f'{rel(path, "img/clinic-1600.webp")} 1600w" sizes="{sizes}" alt="{e(alt)}" {extra} />')


GALLERY_FILE = CONTENT / "gallery.json"   # filled by _photos.py
GALLERY = json.loads(GALLERY_FILE.read_text()) if GALLERY_FILE.exists() else []
GALLERY_LABELS = {
    "ru": {"title": "Фото клиники", "exterior": "Здание и вход", "reception": "Ресепшн и холл", "rooms": "Кабинет",
           "equipment": "Оборудование", "team": "Команда", "other": "Клиника",
           "alt": "{label} — стоматология Lucky Smile, Самарканд, ул. Шамсия, 23 (фото {n})"},
    "uz": {"title": "Klinika suratlari", "exterior": "Bino va kirish", "reception": "Qabulxona va zal", "rooms": "Kabinet",
           "equipment": "Jihozlar", "team": "Jamoa", "other": "Klinika",
           "alt": "{label} — Lucky Smile stomatologiyasi, Samarqand, Shamsiya koʻchasi, 23 ({n}-surat)"},
    "en": {"title": "Clinic photos", "exterior": "Building and entrance", "reception": "Reception and lobby", "rooms": "Treatment room",
           "equipment": "Equipment", "team": "Team", "other": "Clinic",
           "alt": "{label} — Lucky Smile dental clinic, Samarkand, Shamsiya St, 23 (photo {n})"},
}


def gallery(lang, key):
    """Photo grid from _content/gallery.json; empty until photos are added with _photos.py."""
    if not GALLERY:
        return ""
    g = GALLERY_LABELS[lang]
    path = path_of(lang, key)
    imgs = []
    for n, ph in enumerate(GALLERY, 1):
        base = f"img/gallery/{ph['category']}/{ph['name']}"
        alt = g["alt"].format(label=g[ph["category"]], n=n)
        imgs.append(f'<figure class="reveal"><img src="{rel(path, base + "-1600.webp")}" srcset="{rel(path, base + "-800.webp")} 800w, '
                    f'{rel(path, base + "-1600.webp")} 1600w" sizes="(min-width:1000px) 400px, (min-width:640px) 50vw, 100vw" '
                    f'width="{ph["w"]}" height="{ph["h"]}" alt="{e(alt)}" loading="lazy" /><figcaption>{g[ph["category"]]}</figcaption></figure>')
    return (f'<section class="section"><div class="wrap"><div class="head"><span class="eyebrow">Lucky Smile</span>'
            f'<h2>{g["title"]}</h2></div><div class="gallery">{"".join(imgs)}</div></div></section>')


CLINIC_ALT = {
    "ru": "Врач-стоматолог Lucky Smile лечит пациентку в современном кабинете клиники в Самарканде",
    "uz": "Lucky Smile stomatologi Samarqanddagi zamonaviy klinika kabinetida bemorni davolamoqda",
    "en": "A Lucky Smile dentist treating a patient in the clinic's modern treatment room in Samarkand",
}


# ------------------------------------------------------------------ pages
def page_index(lang):
    T = L[lang]
    h = T["home"]
    u = T["ui"]
    key = "index"
    path = path_of(lang, key)
    faq_pick = [T["faq"][0][2][1], T["faq"][1][2][0], T["faq"][2][2][0], T["faq"][3][2][0], T["faq"][5][2][0], T["faq"][6][2][0]]
    body = f"""<section class="hero"><div class="wrap">
  <div>
    <div class="rating-pill"><b>★ 5.0</b> {u['rating_maps']}</div>
    <h1>{h['h1']}</h1>
    <p class="lead">{h['lead']}</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="{rel(path, path_of(lang, 'contacts'))}#booking">{u['book_long']}</a>
      <a class="btn btn--ghost" href="{rel(path, path_of(lang, 'services'))}">{T['nav']['services']}</a>
    </div>
    <ul class="hero-facts"><li>{u['free_consult']}</li><li>{u['hours_short']}</li><li>{T['address']}</li></ul>
  </div>
  <div class="hero-media">
    {clinic_img(path, CLINIC_ALT[lang], "(min-width:1000px) 560px, 100vw", 'width="1600" height="1067" fetchpriority="high"')}
    <div class="float-card float-card--a"><strong>5.0 ★</strong>{u['reviews_word']}</div>
    <div class="float-card float-card--b"><strong>6/7</strong>{u['days_week']}</div>
  </div>
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="head head--split">
    <div><span class="eyebrow">{h['services_eyebrow']}</span><h2>{h['services_h2']}</h2></div>
    <p class="lead">{h['services_lead']}</p>
  </div>
  <div class="grid grid--4">{service_cards(lang, key)}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head head--split">
    <div><span class="eyebrow">{h['prices_eyebrow']}</span><h2>{h['prices_h2']}</h2></div>
    <p class="lead">{h['prices_lead']}</p>
  </div>
  {price_accordion(lang, key, S.CATEGORIES[:4])}
  <p style="margin-top:28px"><a class="link-arrow" href="{rel(path, path_of(lang, 'services'))}">{h['prices_more']}</a></p>
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="head"><span class="eyebrow">{h['why_eyebrow']}</span><h2>{h['why_h2']}</h2>
  <p class="lead">{h['why_lead']}</p></div>
  <div class="grid grid--4">{why_cards(T)}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head head--split">
    <div><span class="eyebrow">{h['about_eyebrow']}</span><h2>{h['about_h2']}</h2></div>
    <p class="lead">{h['about_lead']}</p>
  </div>
  <div class="strip">
    {clinic_img(path, CLINIC_ALT[lang], "(min-width:1000px) 600px, 100vw", 'class="main reveal" loading="lazy"')}
    <img class="small reveal" src="{rel(path, 'img/doctors/firdavs-card.webp')}" alt="{e(doctor_alt(T, T['doctors']['firdavs']))}" loading="lazy" />
    <img class="small reveal" src="{rel(path, 'img/doctors/tatyana-card.webp')}" alt="{e(doctor_alt(T, T['doctors']['tatyana']))}" loading="lazy" />
    <div class="strip-note reveal"><strong>5.0</strong><span>{h['note_rating']}</span><a class="link-arrow" href="{rel(path, path_of(lang, 'about'))}">{T['nav']['about']}</a></div>
    <div class="strip-note strip-note--soft reveal"><strong>{h['zero']}</strong><span>{h['note_free']}</span><a class="link-arrow" href="{rel(path, path_of(lang, 'contacts'))}#booking">{u['book']}</a></div>
  </div>
</div></section>

<section class="section section--alt"><div class="wrap">
  <div class="head head--split">
    <div><span class="eyebrow">{h['doctors_eyebrow']}</span><h2>{h['doctors_h2']}</h2></div>
    <p class="lead">{h['doctors_lead']}</p>
  </div>
  <div class="grid grid--4">{''.join(doctor_card(lang, key, s) for s in S.DOCTORS)}</div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head head--split">
    <div><span class="eyebrow">{h['reviews_eyebrow']}</span><h2>{h['reviews_h2']}</h2></div>
    <p class="lead">{h['reviews_lead']} {u['reviews_lang_note']} <a class="link-arrow" href="{rel(path, path_of(lang, 'reviews'))}">{h['reviews_all']}</a></p>
  </div>
  <div class="grid grid--3">{''.join(review(T, n, t) for n, t in S.REVIEWS[:3])}</div>
</div></section>

<section class="section section--alt"><div class="wrap split">
  <div><span class="eyebrow">{h['faq_eyebrow']}</span><h2>{h['faq_h2']}</h2>
    <p><a class="link-arrow" href="{rel(path, path_of(lang, 'faq'))}">{u['faq_all']}</a></p></div>
  {faq_accordion(faq_pick)}
</div></section>
{contact_bar(lang, key)}"""
    title, desc = T["pages"]["index"]
    lds = [clinic_ld(T, lang), faq_ld(faq_pick)]
    return head(lang, key, title, desc, lds) + header(lang, key) + body + footer(lang, key)


def page_services(lang):
    T = L[lang]
    p = T["services_page"]
    key = "services"
    path = path_of(lang, key)
    crumbs = [(T["ui"]["breadcrumb_home"], "index"), (T["nav"]["services"], key)]
    body = page_hero(lang, key, crumbs, p["eyebrow"], p["h1"], p["lead"]) + f"""
<section class="section section--alt"><div class="wrap">
  <div class="banner reveal">
    <div><span class="eyebrow">{p['banner_label']}</span><br /><strong>{p['banner_value']}</strong>
    <p class="muted" style="margin:6px 0 0">{p['banner_text']}</p></div>
    <a class="btn btn--primary" href="{rel(path, path_of(lang, 'contacts'))}#booking">{T['ui']['book']}</a>
  </div>
  <h2>{p['list_h2']}</h2>
  <div class="grid grid--4" style="margin-bottom:56px">{service_cards(lang, key)}</div>
  <h2>{p['prices_h2']}</h2>
  {price_accordion(lang, key, S.CATEGORIES)}
  <p class="note">{p['note']}</p>
</div></section>
{contact_bar(lang, key)}"""
    title, desc = T["pages"]["services"]
    lds = [clinic_ld(T, lang), crumbs_ld(lang, crumbs)]
    return head(lang, key, title, desc, lds) + header(lang, key) + body + footer(lang, key)


def page_service(lang, slug):
    T = L[lang]
    u = T["ui"]
    sv = T["services"][slug]
    icon, items, docs, cat = S.SERVICES[slug]
    key = ("service", slug)
    path = path_of(lang, key)
    crumbs = [(u["breadcrumb_home"], "index"), (T["nav"]["services"], "services"), (sv["name"], key)]
    contacts = rel(path, path_of(lang, "contacts"))
    has_price = any(S.PRICES[i][0] in ("range", "from") for i in items)
    chip = (f'<div class="price-chip">{u["prices_title"]}: <b>{service_from(T, slug)}</b></div>' if has_price
            else f'<div class="price-chip"><b>{service_from(T, slug)}</b></div>')
    actions = (f'<div class="btn-row"><a class="btn btn--primary" href="{contacts}?service={slug}#booking">{u["book_long"]}</a>'
               f'<a class="btn btn--ghost" href="{S.TEL}">📞 {S.PHONE}</a></div>')
    intro = "".join(f"<p>{x}</p>" for x in sv["intro"])
    when = "".join(f"<li>{x}</li>" for x in sv["when"])
    steps = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in sv["steps"])
    if docs:
        doc_html = '<div class="mini-docs">' + "".join(
            f'<a class="mini-doc" href="{rel(path, path_of(lang, ("doctor", d)))}"><img src="{rel(path, f"img/doctors/{d}-thumb.webp")}" alt="{e(doctor_alt(T, T["doctors"][d]))}" width="64" height="64" loading="lazy" />'
            f'<span><strong>{T["doctors"][d]["name"]}</strong><span>{T["doctors"][d]["role"]}</span></span></a>' for d in docs) + "</div>"
    else:
        doc_html = f'<p class="muted">{u["doctors_none"]}</p>'
    same_cat = [s for s, v in S.SERVICES.items() if v[3] == cat and s != slug]
    others = [s for s in S.SERVICES if s != slug and s not in same_cat]
    related = (same_cat + others)[:4]
    hero_icon = f'<img class="hero-icon" src="{rel(path, f"assets/icons/{slug}.svg")}" alt="" width="200" height="200" />'
    body = page_hero(lang, key, crumbs, T["cats"][cat][0], sv["h1"], sv["lead"], chip + actions + hero_icon) + f"""
<section class="section section--alt"><div class="wrap split split--aside">
  <div class="prose">
    {intro}
    <h2>{u['when_title']}</h2>
    <ul class="checks">{when}</ul>
  </div>
  <aside class="aside-card sticky">
    <h3>{u['prices_title']}</h3>
    {price_rows(lang, key, items)}
    <p class="muted" style="font-size:.9rem">{u['price_note']}</p>
    <a class="btn btn--primary" style="width:100%" href="{contacts}?service={slug}#booking">{u['book']}</a>
  </aside>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><span class="eyebrow">{sv['name']}</span><h2>{sv['name']}: {u['steps_title'][0].lower() + u['steps_title'][1:]}</h2></div>
  <ol class="steps">{steps}</ol>
</div></section>

<section class="section section--alt"><div class="wrap split">
  <div>
    <span class="eyebrow">{T['nav']['doctors']}</span><h2>{u['doctors_title']}</h2>
    {doc_html}
  </div>
  <div>
    <span class="eyebrow">FAQ</span><h2>{sv['name']}: {u['faq_title'][0].lower() + u['faq_title'][1:]}</h2>
    {faq_accordion(sv['faq'])}
    <p style="margin-top:20px"><a class="link-arrow" href="{rel(path, path_of(lang, 'faq'))}">{u['faq_all']}</a></p>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><h2>{u['related']}</h2></div>
  <div class="grid grid--4">{service_cards(lang, key, related)}</div>
</div></section>
{contact_bar(lang, key)}"""
    service = {"@context": "https://schema.org", "@type": "Service", "name": sv["name"], "description": sv["desc"],
               "serviceType": sv["name"], "url": canonical(path), "provider": {"@id": f"{S.SITE}/#clinic"},
               "areaServed": {"@type": "City", "name": T["city"]}}
    off = offers_ld(items)
    if off:
        service["offers"] = off
    lds = [clinic_ld(T, lang), service, crumbs_ld(lang, crumbs), faq_ld(sv["faq"])]
    return head(lang, key, sv["title"], sv["desc"], lds) + header(lang, key) + body + footer(lang, key)


def page_about(lang):
    T = L[lang]
    p = T["about_page"]
    key = "about"
    path = path_of(lang, key)
    crumbs = [(T["ui"]["breadcrumb_home"], "index"), (T["nav"]["about"], key)]
    body = page_hero(lang, key, crumbs, p["eyebrow"], p["h1"], p["lead"]) + f"""
<section class="section section--alt"><div class="wrap split">
  {clinic_img(path, CLINIC_ALT[lang], "(min-width:1000px) 520px, 100vw", 'class="reveal" loading="lazy" style="border-radius:var(--radius-lg);box-shadow:var(--shadow);aspect-ratio:4/3.3;object-fit:cover"')}
  <div>
    <span class="eyebrow">{p['approach_eyebrow']}</span>
    <h2>{p['approach_h2']}</h2>
    <p class="lead">{p['approach_text']}</p>
    <div class="stats" style="margin-top:28px">
      <div class="stat"><strong>5.0</strong><span>{p['stat_rating']}</span></div>
      <div class="stat"><strong>09:00</strong><span>{p['stat_open']}</span></div>
      <div class="stat"><strong>19:00</strong><span>{p['stat_close']}</span></div>
      <div class="stat"><strong>6/7</strong><span>{T['ui']['days_week']}</span></div>
    </div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="head"><span class="eyebrow">{p['why_eyebrow']}</span><h2>{p['why_h2']}</h2></div>
  <div class="grid grid--4">{why_cards(T)}</div>
</div></section>

{gallery(lang, key)}
<section class="section section--alt"><div class="wrap split split--even">
  <div>
    <span class="eyebrow">{p['hours_eyebrow']}</span><h2>{p['hours_h2']}</h2>
    <p class="lead">{p['hours_text']}</p>
    <p><b>{T['ui']['break']}</b></p>
  </div>
  <div class="form-card">{hours_list(T)}</div>
</div></section>
{services_block(lang, key)}
{contact_bar(lang, key)}"""
    title, desc = T["pages"]["about"]
    return head(lang, key, title, desc, [clinic_ld(T, lang), crumbs_ld(lang, crumbs)]) + header(lang, key) + body + footer(lang, key)


def page_doctors(lang):
    T = L[lang]
    p = T["doctors_page"]
    key = "doctors"
    crumbs = [(T["ui"]["breadcrumb_home"], "index"), (T["nav"]["doctors"], key)]
    body = page_hero(lang, key, crumbs, p["eyebrow"], p["h1"], p["lead"]) + f"""
<section class="section section--alt"><div class="wrap">
  <div class="grid grid--4">{''.join(doctor_card(lang, key, s) for s in S.DOCTORS)}</div>
</div></section>
{contact_bar(lang, key)}"""
    title, desc = T["pages"]["doctors"]
    lds = [clinic_ld(T, lang), crumbs_ld(lang, crumbs)]
    return head(lang, key, title, desc, lds) + header(lang, key) + body + footer(lang, key)


DP = {
    "ru": {"back": "Назад", "call": "Позвонить", "route": "Маршрут", "clinic_rating": "рейтинг клиники",
           "consult": "Первичная консультация", "free": "Бесплатно", "reception": "Часы приёма", "reception_val": "Пн–Сб 9–19",
           "exp": "Опыт", "langs": "Языки", "areas_n": "Направлений", "choose": "Выберите дату и время",
           "note": "Это заявка: администратор позвонит и подтвердит точное время.",
           "pick_first": "Выберите день и время приёма.", "msg": "Запись к врачу {name}. Желаемое время: {date}, {time}",
           "services": "Услуги врача", "other": "Другие врачи", "about": "О враче",
           "days": ["Вс", "Пн", "Вт", "Ср", "Чт", "Пт", "Сб"],
           "title": "{full} — {role} в Самарканде | Lucky Smile",
           "desc": "{role} {name}, стоматология Lucky Smile в Самарканде. Опыт: {exp}. {areas}. Запись онлайн, консультация бесплатно."},
    "uz": {"back": "Orqaga", "call": "Qoʻngʻiroq", "route": "Yoʻnalish", "clinic_rating": "klinika reytingi",
           "consult": "Birlamchi konsultatsiya", "free": "Bepul", "reception": "Qabul vaqti", "reception_val": "Du–Sha 9–19",
           "exp": "Tajriba", "langs": "Tillar", "areas_n": "Yoʻnalishlar", "choose": "Sana va vaqtni tanlang",
           "note": "Bu ariza: administrator qoʻngʻiroq qilib, aniq vaqtni tasdiqlaydi.",
           "pick_first": "Qabul kuni va vaqtini tanlang.", "msg": "Shifokorga yozilish: {name}. Istalgan vaqt: {date}, {time}",
           "services": "Shifokor xizmatlari", "other": "Boshqa shifokorlar", "about": "Shifokor haqida",
           "days": ["Ya", "Du", "Se", "Ch", "Pa", "Ju", "Sh"],
           "title": "{full} — {role}, Samarqand | Lucky Smile",
           "desc": "{role} {name}, Samarqanddagi Lucky Smile stomatologiyasi. Tajriba: {exp}. {areas}. Onlayn yozilish, konsultatsiya bepul."},
    "en": {"back": "Back", "call": "Call", "route": "Directions", "clinic_rating": "clinic rating",
           "consult": "First consultation", "free": "Free", "reception": "Hours", "reception_val": "Mon–Sat 9am–7pm",
           "exp": "Experience", "langs": "Languages", "areas_n": "Areas", "choose": "Select a date & time",
           "note": "This is a request: our administrator will call you to confirm the exact time.",
           "pick_first": "Please choose a day and time.", "msg": "Appointment with {name}. Preferred time: {date}, {time}",
           "services": "Treatments", "other": "Other doctors", "about": "About the doctor",
           "days": ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
           "title": "{full} — {role} in Samarkand | Lucky Smile",
           "desc": "{role} {name} at Lucky Smile dental clinic in Samarkand. Experience: {exp}. {areas}. Book online, free consultation."},
}
SLOTS = ["09:00", "10:00", "11:00", "12:00", "14:00", "15:00", "16:00", "17:00", "18:00"]
ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>'
ICON_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
ICON_CAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 10h18"/></svg>'
ICON_LANG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0zM3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
ICON_LIST = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/></svg>'


def page_doctor(lang, slug):
    T = L[lang]
    u = T["ui"]
    dp = DP[lang]
    d = T["doctors"][slug]
    key = ("doctor", slug)
    path = path_of(lang, key)
    crumbs = [(u["breadcrumb_home"], "index"), (T["nav"]["doctors"], "doctors"), (d["name"], key)]
    parts = d["full"].split(" ")
    main_name, patronymic = " ".join(parts[:2]), " ".join(parts[2:])
    if d["langs"]:
        third = (ICON_LANG, dp["langs"], d["langs"].split("—")[0].strip().rstrip(","))
    else:
        third = (ICON_LIST, dp["areas_n"], str(len(d["areas"])))
    tiles = "".join(f'<div class="dp-tile"><span class="dp-ico">{i}</span><small>{l}</small><b>{v}</b></div>'
                    for i, l, v in [(ICON_CLOCK, dp["reception"], dp["reception_val"]), (ICON_CAL, dp["exp"], d["exp"]), third])
    slots = "".join(f'<label class="dp-chip dp-time"><input type="radio" name="slot_time" value="{t}" /><span>{t}</span></label>' for t in SLOTS)
    sections = f"<h2>{dp['about']}</h2>" + "".join(f"<p>{x}</p>" for x in d["about"])
    sections += f"<h3>{u['main_areas']}</h3><ul class=\"checks\">" + "".join(f"<li>{x}</li>" for x in d["areas"]) + "</ul>"
    for k in ("edu", "work", "certs", "achv"):
        label = {"edu": u["education"], "work": u["work"], "certs": u["certs"], "achv": u["achv"]}[k]
        if d[k]:
            sections += f"<h3>{label}</h3><ul>" + "".join(f"<li>{x}</li>" for x in d[k]) + "</ul>"
    my_services = [s for s, v in S.SERVICES.items() if slug in v[2]]
    if my_services:
        sections += f"<h3>{dp['services']}</h3><div class=\"acc-links\">" + "".join(
            f'<a href="{rel(path, path_of(lang, ("service", s)))}">{T["services"][s]["name"]} →</a>' for s in my_services) + "</div>"
    others = "".join(
        f'<a class="mini-doc" href="{rel(path, path_of(lang, ("doctor", o)))}"><img src="{rel(path, f"img/doctors/{o}-thumb.webp")}" alt="{e(doctor_alt(T, T["doctors"][o]))}" width="64" height="64" loading="lazy" />'
        f'<span><strong>{T["doctors"][o]["name"]}</strong><span>{T["doctors"][o]["role"]}</span></span></a>' for o in S.DOCTORS if o != slug)
    days_json = e(json.dumps(dp["days"], ensure_ascii=False))
    form = f"""<form class="form dp-form" id="leadForm" novalidate data-booking data-days="{days_json}" data-msg="{e(dp['msg'].format(name=d['full'], date='{date}', time='{time}'))}" data-pick="{e(dp['pick_first'])}"
      data-sending="{e(u['form_sending'])}" data-ok="{e(u['form_ok'])}" data-fail="{e(u['form_fail'])}" data-local="{e(u['form_local'])}">
  <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" />
  <input type="hidden" name="service" value="{e(u['book_doctor'] + ': ' + d['full'])}" />
  <input type="hidden" name="message" value="" />
  <h2 class="dp-h">{dp['choose']}</h2>
  <div class="dp-days" role="radiogroup" aria-label="{e(dp['choose'])}"><noscript><a class="link-arrow" href="{rel(path, path_of(lang, 'contacts'))}#booking">{u['book_long']}</a></noscript></div>
  <div class="dp-times" role="radiogroup">{slots}</div>
  <div class="dp-fields">
    <label>{u['form_name']}<input type="text" name="name" autocomplete="name" placeholder="{e(u['form_name_ph'])}" required /></label>
    <label>{u['form_phone']}<input type="tel" name="phone" autocomplete="tel" placeholder="+998 90 000 00 00" required /></label>
  </div>
  <label class="check"><input type="checkbox" name="agree" required /><span>{u['form_agree']}</span></label>
  <button class="btn btn--primary dp-submit" type="submit">{u['book_doctor']}</button>
  <p class="form-status" id="formStatus" aria-live="polite"></p>
  <p class="muted dp-note">{dp['note']}</p>
</form>"""
    body = f"""<section class="dp-hero"><div class="wrap">
  <div class="dp-top">
    <a class="dp-pill" href="{rel(path, path_of(lang, 'doctors'))}"><span aria-hidden="true">←</span> {dp['back']}</a>
    <div class="dp-actions">
      <a class="dp-round" href="{rel(path, path_of(lang, 'contacts'))}#maps" aria-label="{e(dp['route'])}" title="{e(dp['route'])}">{ICON_PIN}</a>
      <a class="dp-round" href="{S.TEL}" aria-label="{e(dp['call'])}" title="{e(dp['call'])}">{ICON_PHONE}</a>
    </div>
  </div>
  <div class="dp-head">
    <div class="dp-info">
      <span class="dp-rating"><b>★ 5.0</b> {dp['clinic_rating']}</span>
      <h1>{main_name}{f' <small>{patronymic}</small>' if patronymic else ''}</h1>
      <p class="dp-role">{d['role']}</p>
      <span class="tag">{d['tag']}</span>
    </div>
    <img class="dp-photo" src="{rel(path, f'img/doctors/{slug}-hero.webp')}" alt="{e(doctor_alt(T, d))}" width="682" height="1100" fetchpriority="high" />
  </div>
</div></section>

<section class="dp-main"><div class="wrap dp-grid">
  <div class="dp-card" id="booking">
    <div class="dp-price">
      <span class="muted">{dp['consult']}</span>
      <strong>{dp['free']}</strong>
      <div class="dp-tiles">{tiles}</div>
    </div>
    {form}
  </div>
  <div class="dp-about prose">
    {sections}
    <h3>{dp['other']}</h3>
    <div class="mini-docs">{others}</div>
  </div>
</div></section>
{contact_bar(lang, key)}"""
    areas = ", ".join(d["areas"][:2]).lower() if lang != "en" else ", ".join(d["areas"][:2])
    areas = areas[0].upper() + areas[1:]
    title = dp["title"].format(full=d["name"], role=d["role"].lower() if lang != "uz" else d["role"])
    desc = dp["desc"].format(role=d["role"], name=d["full"], exp=d["exp"], areas=areas)
    if len(desc) > 160:
        desc = dp["desc"].format(role=d["role"], name=d["full"], exp=d["exp"], areas=d["areas"][0])
    if len(desc) > 160:
        desc = dp["desc"].replace(" {areas}.", "").format(role=d["role"], name=d["name"], exp=d["exp"])
    if len(title) > 65:
        title = f"{d['name']} — {d['role'] if lang == 'uz' else d['role'].lower()} | Lucky Smile"
    phys = person_ld(lang, slug)
    lds = [clinic_ld(T, lang), crumbs_ld(lang, crumbs), phys]
    return head(lang, key, title, desc, lds) + header(lang, key) + body + footer(lang, key)


def page_reviews(lang):
    T = L[lang]
    p = T["reviews_page"]
    key = "reviews"
    crumbs = [(T["ui"]["breadcrumb_home"], "index"), (T["nav"]["reviews"], key)]
    lead = p["lead"] + (" " + T["ui"]["reviews_lang_note"] if T["ui"]["reviews_lang_note"] else "")
    body = page_hero(lang, key, crumbs, p["eyebrow"], p["h1"], lead) + f"""
<section class="section section--alt"><div class="wrap">
  <div class="stats" style="margin-bottom:28px">
    <div class="stat"><strong>5.0</strong><span>{p['avg']}</span></div>
    <div class="stat"><strong>{len(S.REVIEWS)}</strong><span>{p['count']}</span></div>
    <div class="stat"><strong>100%</strong><span>{p['five']}</span></div>
    <div class="stat"><strong>★★★★★</strong><span>{T['ui']['maps']}</span></div>
  </div>
  <div class="grid grid--2">{''.join(review(T, n, t) for n, t in S.REVIEWS)}</div>
  <div class="btn-row" style="margin-top:32px"><a class="btn btn--ghost" href="{S.MAPS}" target="_blank" rel="noopener">{p['cta']}</a></div>
</div></section>
{services_block(lang, key)}
{contact_bar(lang, key)}"""
    title, desc = T["pages"]["reviews"]
    return head(lang, key, title, desc, [clinic_ld(T, lang), crumbs_ld(lang, crumbs)]) + header(lang, key) + body + footer(lang, key)


def page_faq(lang):
    T = L[lang]
    p = T["faq_page"]
    u = T["ui"]
    key = "faq"
    path = path_of(lang, key)
    crumbs = [(u["breadcrumb_home"], "index"), (T["nav"]["faq"], key)]
    nav = "".join(f'<a href="#{gid}">{gt}</a>' for gid, gt, _ in T["faq"])
    groups = "".join(f'<section class="faq-group" id="{gid}"><h2>{gt}</h2>{faq_accordion(qas)}</section>'
                     for gid, gt, qas in T["faq"])
    svc_links = "".join(f'<li><a class="link-arrow" href="{rel(path, path_of(lang, ("service", s)))}">{T["services"][s]["name"]}</a></li>'
                        for s in S.SERVICES)
    body = page_hero(lang, key, crumbs, p["eyebrow"], p["h1"], p["lead"]) + f"""
<section class="section section--alt"><div class="wrap split split--aside">
  <div>
    <nav class="faq-nav" aria-label="{e(p['eyebrow'])}">{nav}</nav>
    {groups}
  </div>
  <aside class="aside-card sticky">
    <h3>{p['aside_title']}</h3>
    <p class="muted">{p['aside_text']}</p>
    <div class="btn-row" style="margin-bottom:22px"><a class="btn btn--primary" href="{rel(path, path_of(lang, 'contacts'))}#booking">{u['book']}</a><a class="btn btn--ghost" href="{S.TEL}">{S.PHONE}</a></div>
    <h3>{u['services']}</h3>
    <ul style="list-style:none;padding:0;margin:0;display:grid;gap:8px">{svc_links}</ul>
  </aside>
</div></section>
{contact_bar(lang, key)}"""
    all_qas = [qa for _, _, qas in T["faq"] for qa in qas]
    title, desc = T["pages"]["faq"]
    lds = [clinic_ld(T, lang), crumbs_ld(lang, crumbs), faq_ld(all_qas)]
    return head(lang, key, title, desc, lds) + header(lang, key) + body + footer(lang, key)


def page_contacts(lang):
    T = L[lang]
    p = T["contacts_page"]
    u = T["ui"]
    key = "contacts"
    path = path_of(lang, key)
    crumbs = [(u["breadcrumb_home"], "index"), (T["nav"]["contacts"], key)]
    map_bg = rel(path, "img/clinic-800.webp")
    body = page_hero(lang, key, crumbs, p["eyebrow"], p["h1"], p["lead"]) + f"""
<section class="section section--alt"><div class="wrap split split--even">
  <div class="grid" style="gap:18px">
    <div class="grid grid--2">
      <div class="card"><div class="ico" aria-hidden="true">📍</div><h3>{u['address']}</h3><p>{T['address_full']}</p></div>
      <div class="card"><div class="ico" aria-hidden="true">📞</div><h3>{u['phone']}</h3><p><a href="{S.TEL}" style="font-weight:700;color:var(--text)">{S.PHONE}</a></p></div>
    </div>
    <a class="map-card" href="{S.MAPS}" target="_blank" rel="noopener" style="background-image:linear-gradient(180deg, rgba(7,25,28,.1), rgba(7,25,28,.85)), url('{map_bg}')"><span>{u['maps']}</span><strong>Lucky Smile</strong><p style="margin:0">{T['city']}, {T['address']} · {u['route']}</p></a>
    <div class="map-buttons" id="maps">
      <a class="btn btn--ghost" href="{S.MAPS}" target="_blank" rel="noopener">Yandex Maps ↗</a>
      <a class="btn btn--ghost" href="{S.MAPS_GOOGLE}" target="_blank" rel="noopener">Google Maps ↗</a>
      <a class="btn btn--ghost" href="{S.MAPS_2GIS}" target="_blank" rel="noopener">2GIS ↗</a>
    </div>
    <div class="form-card"><h3>{u['hours']}</h3>{hours_list(T)}<p class="muted" style="margin:12px 0 0">{u['break']}</p></div>
  </div>
  <div class="form-card sticky" id="booking" style="scroll-margin-top:100px">
    <span class="eyebrow">{p['form_eyebrow']}</span>
    <h2 style="font-size:1.9rem">{p['form_h2']}</h2>
    <p class="muted">{p['form_text']}</p>
    {lead_form(lang)}
  </div>
</div></section>
{services_block(lang, key)}
"""
    title, desc = T["pages"]["contacts"]
    return head(lang, key, title, desc, [clinic_ld(T, lang), crumbs_ld(lang, crumbs)]) + header(lang, key) + body + footer(lang, key)


def root_chooser():
    """x-default page: sends visitors to their browser language (or remembered choice)."""
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{c}" href="{canonical(path_of(c, "index"))}" />' for c in S.LANGS)
    links = "".join(f'<a class="btn {"btn--primary" if c == "ru" else "btn--ghost"}" href="{('/' + c) if CLEAN else (c + '/index.html')}" hreflang="{c}" lang="{c}" data-set-lang="{c}">{L[c]["name"]}</a>' for c in S.LANGS)
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  {THEME_INIT}
  <script>
    // Language by remembered choice, then by browser language; Russian for CIS languages, English otherwise.
    (function () {{
      var supported = {json.dumps(S.LANGS)};
      var lang = null;
      try {{ lang = localStorage.getItem('ls-lang'); }} catch (e) {{}}
      if (supported.indexOf(lang) === -1) {{
        lang = null;
        var prefs = navigator.languages || [navigator.language || 'ru'];
        for (var i = 0; i < prefs.length && !lang; i++) {{
          var p = String(prefs[i]).toLowerCase().slice(0, 2);
          if (supported.indexOf(p) !== -1) lang = p;
          else if (['kk', 'ky', 'tg', 'be', 'uk', 'tk', 'az', 'hy', 'ka'].indexOf(p) !== -1) lang = 'ru';
        }}
        lang = lang || 'en';
      }}
      location.replace({'"/" + lang' if CLEAN else "lang + '/index.html'"} + location.search + location.hash);
    }})();
  </script>
  <title>Lucky Smile — стоматология в Самарканде | Samarqanddagi stomatologiya | Dental clinic in Samarkand</title>
  <meta name="description" content="Lucky Smile — стоматология в Самарканде, ул. Шамсия, 23. Samarqanddagi stomatologiya. Dental clinic in Samarkand." />
  <link rel="canonical" href="{S.SITE}/" />
{alternates}
  <link rel="alternate" hreflang="x-default" href="{S.SITE}/" />
  <meta name="google-site-verification" content="kwuOR4ycp488-uDaNL_DF44S2cnKqhvE8qduZyx2_W8" />
  <meta name="yandex-verification" content="a38f17123308e751" />
  <link rel="icon" href="favicon.svg" type="image/svg+xml" />
  <style>{inline_css("")}</style>
</head>
<body style="padding-bottom:0">
  <main class="chooser">
    <div>
      <img src="favicon.svg" alt="Lucky Smile" width="72" height="72" style="margin:0 auto 18px" />
      <h1 style="font-size:2rem">Lucky Smile</h1>
      <p class="muted">Выберите язык · Tilni tanlang · Choose a language</p>
      <div class="btn-row">{links}</div>
    </div>
  </main>
  <script src="assets/app.js?v={asset_version('assets/app.js')}" defer></script>
</body>
</html>
"""


BUILD_DATE = __import__("datetime").date.today().isoformat()


def sitemap(all_keys):
    rows = []
    for c in S.LANGS:
        for k in all_keys:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{canonical(path_of(a, k))}"/>' for a in S.LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{S.SITE}/"/>'
            prio = "1.0" if k == "index" else ("0.9" if isinstance(k, tuple) or k == "services" else "0.7")
            rows.append(f"  <url><loc>{canonical(path_of(c, k))}</loc><lastmod>{BUILD_DATE}</lastmod>{alts}<priority>{prio}</priority></url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def main():
    # remove pages from the previous single-language version of the redesign
    for old in ["uslugi.html", "o-klinike.html", "vrachi.html", "otzyvy.html", "kontakty.html"]:
        (OUT / old).unlink(missing_ok=True)
    for c in S.LANGS:
        shutil.rmtree(OUT / c, ignore_errors=True)

    builders = {"index": page_index, "services": page_services, "about": page_about, "doctors": page_doctors,
                "reviews": page_reviews, "faq": page_faq, "contacts": page_contacts}
    all_keys = NAV_ORDER + [("service", s) for s in S.SERVICES] + [("doctor", d) for d in S.DOCTORS]
    count = 0
    for lang in S.LANGS:
        for k in all_keys:
            if isinstance(k, tuple):
                html = page_doctor(lang, k[1]) if k[0] == "doctor" else page_service(lang, k[1])
            else:
                html = builders[k](lang)
            dest = OUT / path_of(lang, k)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html, encoding="utf-8")
            count += 1
    (OUT / "index.html").write_text(root_chooser(), encoding="utf-8")
    (OUT / "sitemap.xml").write_text(sitemap(all_keys), encoding="utf-8")
    key_file = OUT / "indexnow-key.txt"   # IndexNow ownership file: /<key>.txt
    if key_file.exists():
        key = key_file.read_text().strip()
        for old in OUT.glob("*.txt"):
            if re.fullmatch(r"[0-9a-f]{32}\.txt", old.name):
                old.unlink()
        (OUT / f"{key}.txt").write_text(key, encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {S.SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"built {count} pages in {len(S.LANGS)} languages + index.html, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
