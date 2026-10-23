#!/usr/bin/env python3
"""SEO check of the built pages -> SEO-audit.md. Run after _build.py."""
import glob, html, re
from collections import Counter, defaultdict

# main query per page (stem-like substrings so word forms match)
Q = {
 "ru": {"index": "стоматолог", "services": "цен", "about": "стоматологическ", "doctors": "стоматолог", "reviews": "отзыв",
        "faq": "вопрос", "contacts": "контакт",
        "caries-treatment": "кариес", "root-canal-treatment": "канал", "aesthetic-restoration": "реставрац",
        "kids-dentistry": "детск", "tooth-extraction": "удален", "dental-implants": "имплантац", "teeth-cleaning": "чистк",
        "dental-crowns": "коронк", "veneers": "винир", "dentures": "протез", "braces": "брекет", "aligners": "элайнер"},
 "uz": {"index": "stomatolog", "services": "narx", "about": "klinika", "doctors": "stomatolog", "reviews": "sharh",
        "faq": "savol", "contacts": "kontakt",
        "caries-treatment": "karies", "root-canal-treatment": "kanal", "aesthetic-restoration": "restavratsiya",
        "kids-dentistry": "bolalar", "tooth-extraction": "sug‘urish", "dental-implants": "implant", "teeth-cleaning": "tozalash",
        "dental-crowns": "toj", "veneers": "vinir", "dentures": "protez", "braces": "breket", "aligners": "elayner"},
 "en": {"index": "dental", "services": "price", "about": "clinic", "doctors": "dentist", "reviews": "review",
        "faq": "faq", "contacts": "contact",
        "caries-treatment": "caries", "root-canal-treatment": "root canal", "aesthetic-restoration": "restoration",
        "kids-dentistry": "children", "tooth-extraction": "extraction", "dental-implants": "implant", "teeth-cleaning": "cleaning",
        "dental-crowns": "crown", "veneers": "veneer", "dentures": "denture", "braces": "braces", "aligners": "aligner"},
}
CITY = {"ru": "самарканд", "uz": "samarqand", "en": "samarkand"}


def text(h):
    h = re.sub(r"<script.*?</script>|<style.*?</style>|<header.*?</header>|<footer.*?</footer>", " ", h, flags=re.S)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip().lower()


rows, titles, descs, problems = [], defaultdict(list), defaultdict(list), []
for p in sorted(glob.glob("*/**/*.html", recursive=True)):
    lang = p.split("/")[0]
    key = p.split("/")[-1][:-5]
    q, city = Q[lang].get(key, Q[lang]["doctors"]), CITY[lang]
    h = open(p, encoding="utf-8").read()
    title = html.unescape(re.search(r"<title>(.*?)</title>", h).group(1))
    desc = html.unescape(re.search(r'name="description" content="([^"]*)', h).group(1))
    h1 = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", h, re.S).group(1)))
    lead = html.unescape(re.sub(r"<[^>]+>", "", (re.search(r'<p class="lead">(.*?)</p>', h, re.S) or [None, ""])[1]))
    h2s = " ".join(re.sub(r"<[^>]+>", "", x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S)).lower()
    alts = " ".join(re.findall(r'alt="([^"]*)"', h)).lower()
    body = text(h)
    words = body.split()
    dens = 100 * body.count(q) / max(len(words), 1)
    chk = {
        "title": q in title.lower() and city in title.lower(),
        "desc": q in desc.lower() and city in desc.lower(),
        "h1": q in h1.lower() or key == "index",
        "lead": q in lead.lower() or q in body[:600],
        "h2": q in h2s,
    }
    titles[title].append(p); descs[desc].append(p)
    flags = []
    if len(title) > 65: flags.append(f"title {len(title)} симв.")
    if len(desc) > 160: flags.append(f"desc {len(desc)} симв.")
    if dens > 3: flags.append(f"плотность {dens:.1f}%")
    if len(words) < 300: flags.append(f"мало текста ({len(words)} слов)")
    for k, ok in chk.items():
        if not ok: flags.append(f"нет «{q}» в {k}")
    rows.append((p, q, len(title), len(desc), len(words), f"{dens:.1f}", "✓" if all(chk.values()) else "·", "; ".join(flags)))
    problems += [f"{p}: {f}" for f in flags]

dups = [f"title «{t}»: {', '.join(v)}" for t, v in titles.items() if len(v) > 1]
dups += [f"description: {', '.join(v)}" for d, v in descs.items() if len(v) > 1]

out = ["# SEO-аудит сайта Lucky Smile", "",
       "Проверка собранных страниц: главный запрос страницы в title / description / H1 / первом абзаце / H2, город в title и description, "
       "длина title (≤65) и description (≤160), объём текста (без шапки и подвала), плотность запроса (норма ≤3%), дубли.", "",
       "| Страница | Запрос | Title | Desc | Слов | Плотн. % | Всё ок | Замечания |", "|---|---|---|---|---|---|---|---|"]
out += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |" for r in rows]
out += ["", "## Дубли title/description", ""] + ([f"- {d}" for d in dups] or ["Нет."])
notes = open("_content/seo-notes.md", encoding="utf-8").read() if __import__("os").path.exists("_content/seo-notes.md") else ""
open("SEO-audit.md", "w", encoding="utf-8").write("\n".join(out) + "\n\n" + notes)
print(f"{len(rows)} pages, {len(problems)} remarks, {len(dups)} duplicates")
for x in problems: print(" ", x)
