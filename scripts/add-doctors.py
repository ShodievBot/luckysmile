from pathlib import Path
import json
from html import escape

SITE = "https://luckysmile.vercel.app"
PHONE = "+998 91 550 57 77"
PHONE_TEL = "+998915505777"
ADDRESS = "Самарканд, махаллинский сход граждан Хожа Ахрор Валий, ул. Шамсия, 23"
MAP_URL = "https://yandex.uz/maps/-/CXUmyCNL"
GOOGLE_VERIFY = "kwuOR4ycp488-uDaNL_DF44S2cnKqhvE8qduZyx2_W8"
YANDEX_VERIFY = "a38f17123308e751"
METRIKA_ID = "113463847"

doctors = [
    {
        "slug": "shaxzod-baxronov",
        "image": "/images/doctors/shaxzod.webp",
        "fio": "Бахронов Шахзод Ильхомович",
        "short_name": "Шахзод Бахронов",
        "position": "Стоматолог-ортодонт, ортопед",
        "experience": "с 2020 года",
        "badge": "Ортодонтия и ортопедия",
        "directions": [
            "Исправление прикуса любой сложности у детей и взрослых",
            "Установка и ведение брекет-систем",
            "Ортопедическое лечение и протезирование",
            "Комплексное восстановление эстетики и функции улыбки"
        ],
        "education": [
            "2013–2018 гг. — Самаркандский государственный медицинский университет, факультет стоматологии",
            "2018–2020 гг. — Самаркандский государственный медицинский университет, клиническая ординатура"
        ],
        "career": [
            "2020–2022 гг. — Самаркандский государственный медицинский университет, кафедра терапевтической стоматологии",
            "С 2022 г. по настоящее время — самостоятельная клиническая практика"
        ],
        "certificates": [
            "Диплом о высшем медицинском образовании по специальности «Стоматология», СамГМУ, 2018 г.",
            "Удостоверение / диплом об окончании клинической ординатуры, СамГМУ, 2020 г."
        ],
        "achievements": [
            "Совмещает ортодонтический и ортопедический подход",
            "Работает с детьми и взрослыми пациентами",
            "Использует индивидуальное планирование лечения"
        ],
        "description": "Квалифицированный специалист, совмещающий ортодонтическое и ортопедическое лечение для достижения не только эстетичной, но и функционально здоровой улыбки. В работе отдаёт приоритет индивидуальному подходу к каждому пациенту — от самых маленьких до взрослых. Благодаря опыту преподавательской работы на кафедре СамГМУ и активной частной практике применяет современные, проверенные и бережные методики лечения.",
        "languages": "русский, узбекский, таджикский",
        "seo_title": "Ортодонт и ортопед в Самарканде — Бахронов Шахзод | Lucky Smile",
        "seo_desc": "Бахронов Шахзод Ильхомович — стоматолог-ортодонт и ортопед в Lucky Smile, Самарканд. Брекеты, исправление прикуса, протезирование, консультация."
    },
    {
        "slug": "firdavs-djuraev",
        "image": "/images/doctors/firdavs.webp",
        "fio": "Джураев Фирдавс Абдурахмонович",
        "short_name": "Фирдавс Джураев",
        "position": "Врач-стоматолог",
        "experience": "11 лет",
        "badge": "Комплексная стоматология",
        "directions": [
            "Терапевтическая стоматология",
            "Хирургическая стоматология",
            "Ортопедическая стоматология",
            "Имплантология",
            "Ортодонтия"
        ],
        "education": [
            "2010–2015 гг. — бакалавриат по направлению «Стоматология»",
            "2015–2017 гг. — клиническая ординатура по специальности «Терапевтическая стоматология»"
        ],
        "career": [
            "11 лет клинической практики в стоматологии",
            "Комплексный подход к лечению, восстановлению функции и эстетики зубов"
        ],
        "certificates": [
            "Диплом по направлению «Стоматология»",
            "Клиническая ординатура по специальности «Терапевтическая стоматология»"
        ],
        "achievements": [
            "Опыт в терапии, хирургии, ортопедии, имплантологии и ортодонтии",
            "Комплексное планирование стоматологического лечения",
            "Внимание к функциональности и эстетике результата"
        ],
        "description": "Джураев Фирдавс Абдурахмонович — врач-стоматолог с 11-летним опытом работы. Специализируется на терапевтической и хирургической стоматологии, ортопедии, имплантологии и ортодонтии. В своей практике придерживается комплексного подхода к лечению, уделяя особое внимание индивидуальным потребностям пациентов, функциональности и эстетике результата. Стремится обеспечить качественное лечение и комфорт пациента на каждом этапе стоматологической помощи.",
        "languages": "узбекский, русский, таджикский, немецкий — свободно",
        "seo_title": "Врач-стоматолог в Самарканде — Джураев Фирдавс | Lucky Smile",
        "seo_desc": "Джураев Фирдавс Абдурахмонович — врач-стоматолог в Lucky Smile, Самарканд. Терапия, хирургия, ортопедия, имплантология, ортодонтия."
    },
    {
        "slug": "dilmurod-absalamov",
        "image": "/images/doctors/dilmurod.webp",
        "fio": "Абсаламов Дилмурод",
        "short_name": "Дилмурод Абсаламов",
        "position": "Врач-стоматолог-терапевт",
        "experience": "с 2023 года",
        "badge": "Терапия и реставрация",
        "directions": [
            "Терапевтическая стоматология",
            "Лечение кариеса и его осложнений",
            "Эстетическая и художественная реставрация зубов",
            "Восстановление анатомической формы и функции зубов",
            "Эндодонтическое лечение корневых каналов",
            "Диагностика и индивидуальный план лечения",
            "Профилактика стоматологических заболеваний"
        ],
        "education": [
            "2023 г. — Самаркандский государственный медицинский университет, стоматологический факультет, бакалавриат",
            "2023–2025 гг. — клиническая ординатура по направлению дентальной имплантологии"
        ],
        "career": [
            "Практический опыт работы с 2023 года",
            "Терапевтическое лечение зубов, эстетическая реставрация и восстановление функции зубов"
        ],
        "certificates": [
            "Диплом бакалавра по стоматологии — 2023 г.",
            "Документ об окончании клинической ординатуры — 2025 г.",
            "Курсы / сертификаты: информация уточняется"
        ],
        "achievements": [
            "Сохранение естественных зубов",
            "Качественная диагностика и индивидуальный подход",
            "Эстетическое восстановление формы зубов"
        ],
        "description": "Дилмурод Абсаламов — врач-стоматолог-терапевт с практическим опытом работы с 2023 года. Окончил стоматологический факультет Самаркандского государственного медицинского университета. Специализируется на терапевтическом лечении зубов, эстетической реставрации и восстановлении их естественной анатомической формы и функции. В своей работе уделяет особое внимание качественной диагностике, сохранению естественных зубов, эстетике улыбки и индивидуальному подходу к каждому пациенту.",
        "languages": "узбекский — свободно",
        "seo_title": "Стоматолог-терапевт в Самарканде — Абсаламов Дилмурод | Lucky Smile",
        "seo_desc": "Абсаламов Дилмурод — стоматолог-терапевт Lucky Smile в Самарканде. Лечение кариеса, реставрация зубов, эндодонтия, профилактика."
    }
]

def list_items(items):
    return "\n".join(f"<li>{escape(item)}</li>" for item in items)

def doctor_card(d):
    return f'''
<a class="doctor-premium-card reveal" href="/ru/doctors/{d["slug"]}/">
  <div class="doctor-photo-wrap">
    <img src="{d["image"]}" alt="{escape(d["fio"])} — {escape(d["position"])} в стоматологии Lucky Smile Самарканд" loading="lazy" />
  </div>
  <div class="doctor-card-content">
    <span class="doctor-badge">{escape(d["badge"])}</span>
    <h3>{escape(d["short_name"])}</h3>
    <p class="doctor-position">{escape(d["position"])}</p>
    <p class="doctor-exp">Опыт: {escape(d["experience"])}</p>
    <ul>
      {list_items(d["directions"][:3])}
    </ul>
    <strong>Сертификаты и достижения</strong>
  </div>
</a>
'''

def head(title, desc, path, schema):
    schema_json = json.dumps(schema, ensure_ascii=False, indent=2)
    canonical = SITE + path
    return f'''<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}" />
  <meta name="keywords" content="стоматолог Самарканд, стоматология Самарканд, врач стоматолог Самарканд, Lucky Smile, стоматологическая клиника Самарканд, лечение зубов Самарканд" />

  <meta name="google-site-verification" content="{GOOGLE_VERIFY}" />
  <meta name="yandex-verification" content="{YANDEX_VERIFY}" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#07191c" />

  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="ru" href="{canonical}" />
  <link rel="alternate" hreflang="x-default" href="{canonical}" />

  <meta property="og:title" content="{escape(title)}" />
  <meta property="og:description" content="{escape(desc)}" />
  <meta property="og:type" content="profile" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{SITE}/images/clinic-bg.jpg" />

  <script type="application/ld+json">
{schema_json}
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />

  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="shortcut icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="stylesheet" href="/styles.css" />

  <!-- Yandex.Metrika counter -->
  <script type="text/javascript">
      (function(m,e,t,r,i,k,a){{
          m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};
          m[i].l=1*new Date();
          for (var j = 0; j < document.scripts.length; j++) {{if (document.scripts[j].src === r) {{ return; }}}}
          k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
      }})(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id={METRIKA_ID}', 'ym');

      ym({METRIKA_ID}, 'init', {{ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true}});
  </script>
  <!-- /Yandex.Metrika counter -->
</head>'''

def header():
    return f'''
  <header class="header">
    <div class="container header__inner">
      <a href="/ru/" class="logo" aria-label="Lucky Smile">
        <span class="logo__mark">LS</span>
        <span class="logo__text">
          <strong>Lucky Smile</strong>
          <small>Dental clinic</small>
        </span>
      </a>

      <nav class="nav" aria-label="Навигация">
        <a href="/ru/services/">Услуги</a>
        <a href="/ru/prices/">Цены</a>
        <a href="/ru/doctors/">Врачи</a>
        <a href="/ru/#reviews">Отзывы</a>
        <a href="/ru/contacts/">Контакты</a>
      </nav>

      <div class="header__right">
        <a class="header__phone" href="tel:{PHONE_TEL}">{PHONE}</a>
        <div class="lang-switch" aria-label="Выбор языка">
          <button type="button" data-lang="ru" class="is-active">RU</button>
          <button type="button" data-lang="uz" onclick="location.href='/uz/'">UZ</button>
          <button type="button" data-lang="en" onclick="location.href='/en/'">EN</button>
        </div>
      </div>
    </div>
  </header>
'''

def footer():
    return '''
  <footer class="footer">
    <div class="container footer__inner">
      <p>© 2026 Lucky Smile — стоматология в Самарканде, ул. Шамсия, 23</p>
      <a href="/ru/contacts/">Записаться на консультацию</a>
    </div>
  </footer>
'''

def form_block(service):
    return f'''
<section class="section appointment-mini" id="appointment">
  <div class="container">
    <div class="appointment-box">
      <div>
        <span class="section__label">Запись</span>
        <h2>Записаться к врачу</h2>
        <p>Оставьте заявку — администратор Lucky Smile свяжется с вами и поможет выбрать удобное время приёма.</p>
      </div>

      <form class="form" id="leadForm">
        <input type="text" name="name" placeholder="Ваше имя" required />
        <input type="tel" name="phone" placeholder="+998 90 000 00 00" required />
        <input type="hidden" name="service" value="{escape(service)}" />
        <textarea name="message" rows="4" placeholder="Ваш вопрос или удобное время"></textarea>

        <label class="checkbox">
          <input type="checkbox" name="agree" required />
          <span>Я согласен на обработку персональных данных</span>
        </label>

        <input class="website-field" type="text" name="website" tabindex="-1" autocomplete="off" />
        <button class="btn btn--primary" type="submit">Отправить заявку</button>
        <p class="form-status" id="formStatus"></p>
      </form>
    </div>
  </div>
</section>
'''

def layout(title, desc, path, content, schema):
    return f'''<!doctype html>
<html lang="ru">
{head(title, desc, path, schema)}
<body>
  <noscript><div><img src="https://mc.yandex.ru/watch/{METRIKA_ID}" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
  <div class="page-bg"></div>
  <div class="page-overlay"></div>
{header()}
  <main>
{content}
  </main>
{footer()}
  <script src="/app.js"></script>
</body>
</html>
'''

def person_schema(d, path):
    return {
        "@context": "https://schema.org",
        "@type": "Physician",
        "name": d["fio"],
        "jobTitle": d["position"],
        "description": d["description"],
        "image": SITE + d["image"],
        "url": SITE + path,
        "worksFor": {
            "@type": "Dentist",
            "name": "Lucky Smile",
            "telephone": PHONE_TEL,
            "address": ADDRESS
        },
        "knowsLanguage": d["languages"],
        "medicalSpecialty": d["position"]
    }

def clinic_schema(path):
    return {
        "@context": "https://schema.org",
        "@type": "Dentist",
        "name": "Lucky Smile",
        "url": SITE + path,
        "telephone": PHONE_TEL,
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Самарканд",
            "streetAddress": "ул. Шамсия, 23",
            "addressCountry": "UZ"
        },
        "sameAs": [MAP_URL]
    }

def doctors_index():
    cards = "\n".join(doctor_card(d) for d in doctors)

    content = f'''
<section class="seo-hero seo-hero--compact doctors-hero">
  <div class="container">
    <div class="breadcrumbs"><a href="/ru/">Главная</a> / Врачи</div>
    <span class="section__label">Специалисты Lucky Smile</span>
    <h1>Врачи стоматологии Lucky Smile в Самарканде</h1>
    <p>
      В Lucky Smile принимают стоматологи по ключевым направлениям: терапевтическая стоматология,
      лечение кариеса, художественная реставрация зубов, хирургическая стоматология, имплантология,
      ортодонтия, брекеты, ортопедия и протезирование зубов.
    </p>
  </div>
</section>

<section class="section doctors-showcase">
  <div class="container">
    <div class="section__head reveal">
      <span class="section__label">Команда</span>
      <h2>Выберите специалиста</h2>
      <p>
        На странице каждого врача указаны специализация, опыт, образование, основные направления,
        сертификаты, достижения и языки общения. Это помогает пациенту заранее выбрать стоматолога
        в Самарканде и записаться на консультацию.
      </p>
    </div>

    <div class="doctor-premium-grid">
      {cards}
    </div>
  </div>
</section>

<section class="section seo-text-section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Почему важно выбрать своего стоматолога</h2>
      <p>
        Для качественного лечения зубов важны опыт врача, направление специализации и доверие пациента.
        В Lucky Smile каждый специалист работает по своему профилю: терапия, ортодонтия, ортопедия,
        хирургия, имплантология и эстетическая стоматология.
      </p>
    </article>

    <article class="content-card reveal">
      <h2>Запись к врачу</h2>
      <p>
        Вы можете записаться к конкретному врачу Lucky Smile или оставить заявку на бесплатную консультацию.
        Администратор уточнит ваш вопрос и подберёт подходящего специалиста.
      </p>
      <a class="btn btn--primary" href="#appointment">Записаться</a>
    </article>
  </div>
</section>

{form_block("Запись к врачу Lucky Smile")}
'''
    return layout(
        "Врачи стоматологии Lucky Smile в Самарканде — специалисты клиники",
        "Врачи стоматологии Lucky Smile в Самарканде: стоматолог-терапевт, ортодонт, ортопед, хирургия, имплантология, лечение зубов и консультация.",
        "/ru/doctors/",
        content,
        clinic_schema("/ru/doctors/")
    )

def doctor_page(d):
    path = f"/ru/doctors/{d['slug']}/"

    directions = list_items(d["directions"])
    education = list_items(d["education"])
    career = list_items(d["career"])
    certificates = list_items(d["certificates"])
    achievements = list_items(d["achievements"])

    content = f'''
<section class="seo-hero doctor-profile-hero">
  <div class="container doctor-profile-grid">
    <div class="doctor-profile-content reveal">
      <div class="breadcrumbs"><a href="/ru/">Главная</a> / <a href="/ru/doctors/">Врачи</a> / {escape(d["short_name"])}</div>
      <span class="section__label">{escape(d["badge"])}</span>
      <h1>{escape(d["fio"])}</h1>
      <p class="doctor-profile-position">{escape(d["position"])}</p>
      <p>
        {escape(d["description"])}
      </p>

      <div class="seo-actions">
        <a class="btn btn--primary" href="#appointment">Записаться к врачу</a>
        <a class="btn btn--ghost" href="/ru/doctors/">Все врачи</a>
      </div>
    </div>

    <aside class="doctor-profile-card reveal">
      <img src="{d["image"]}" alt="{escape(d["fio"])} — врач стоматологии Lucky Smile Самарканд" />
      <div>
        <span>Опыт</span>
        <strong>{escape(d["experience"])}</strong>
        <p>{escape(d["languages"])}</p>
      </div>
    </aside>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Основные направления</h2>
      <ul class="check-list">
        {directions}
      </ul>
    </article>

    <article class="content-card reveal">
      <h2>Образование</h2>
      <ul class="check-list">
        {education}
      </ul>
    </article>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Опыт работы</h2>
      <ul class="check-list">
        {career}
      </ul>
    </article>

    <article class="content-card reveal">
      <h2>Сертификаты и дипломы</h2>
      <ul class="check-list">
        {certificates}
      </ul>
    </article>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Достижения</h2>
      <ul class="check-list">
        {achievements}
      </ul>
    </article>

    <article class="content-card reveal">
      <h2>Записаться к {escape(d["short_name"])}</h2>
      <p>
        Если вы ищете стоматолога в Самарканде по направлению «{escape(d["position"])}»,
        оставьте заявку на сайте Lucky Smile. Администратор уточнит ваш вопрос и запишет
        на удобное время.
      </p>
      <a class="btn btn--primary" href="#appointment">Записаться</a>
    </article>
  </div>
</section>

{form_block("Запись к врачу: " + d["fio"])}
'''
    return layout(d["seo_title"], d["seo_desc"], path, content, person_schema(d, path))

# 1. Создаём страницу врачей
Path("public/ru/doctors").mkdir(parents=True, exist_ok=True)
Path("public/ru/doctors/index.html").write_text(doctors_index(), encoding="utf-8")
print("Обновлено: public/ru/doctors/index.html")

# 2. Создаём страницы каждого врача
for d in doctors:
    folder = Path(f"public/ru/doctors/{d['slug']}")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(doctor_page(d), encoding="utf-8")
    print(f"Создано: public/ru/doctors/{d['slug']}/index.html")

# 3. Добавляем блок врачей на главную / и /ru/
home_section = f'''
<section class="section doctors-showcase" id="doctors">
  <div class="container">
    <div class="section__head reveal">
      <span class="section__label">Врачи</span>
      <h2>Специалисты Lucky Smile</h2>
      <p>
        В клинике Lucky Smile в Самарканде принимают стоматологи по направлениям:
        терапия, ортодонтия, ортопедия, хирургия, имплантология и эстетическая реставрация зубов.
      </p>
    </div>

    <div class="doctor-premium-grid">
      {"".join(doctor_card(d) for d in doctors)}
    </div>

    <div class="section-action reveal">
      <a class="btn btn--primary" href="/ru/doctors/">Смотреть всех врачей</a>
    </div>
  </div>
</section>
'''

for file in ["public/index.html", "public/ru/index.html"]:
    path = Path(file)
    if not path.exists():
        continue

    html = path.read_text(encoding="utf-8")

    if 'id="doctors"' in html or "Специалисты Lucky Smile" in html:
        print(f"Блок врачей уже есть: {file}")
        continue

    marker = '<div id="appointment">'
    if marker in html:
        html = html.replace(marker, home_section + "\n" + marker, 1)
    else:
        html = html.replace("</main>", home_section + "\n</main>", 1)

    path.write_text(html, encoding="utf-8")
    print(f"Добавлен блок врачей: {file}")

# 4. Обновляем sitemap
sitemap_path = Path("public/sitemap.xml")
if sitemap_path.exists():
    sitemap = sitemap_path.read_text(encoding="utf-8")
else:
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n</urlset>\n'

new_urls = [
    "/ru/doctors/",
    *[f"/ru/doctors/{d['slug']}/" for d in doctors]
]

items = ""
for url in new_urls:
    full = SITE + url
    if full not in sitemap:
        items += f"""  <url>
    <loc>{full}</loc>
    <lastmod>2026-10-13</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
"""

if items:
    sitemap = sitemap.replace("</urlset>", items + "</urlset>")
    sitemap_path.write_text(sitemap, encoding="utf-8")
    print("Sitemap обновлён")
else:
    print("Sitemap уже содержит страницы врачей")

print("Готово: врачи добавлены.")
