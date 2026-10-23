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

services = [
    {
        "slug": "lechenie-kariesa-samarkand",
        "title": "Лечение кариеса в Самарканде — стоматология Lucky Smile",
        "h1": "Лечение кариеса в Самарканде",
        "short": "Безболезненное лечение кариеса, восстановление формы зуба и аккуратная эстетическая реставрация.",
        "price": "от 250 000 сум",
        "service_name": "Лечение кариеса",
        "keywords": "лечение кариеса Самарканд, стоматолог Самарканд, лечение зубов, пломба, реставрация зуба",
        "intro": [
            "В стоматологии Lucky Smile в Самарканде проводится лечение кариеса у взрослых и детей. Врач осматривает зуб, определяет глубину поражения, подбирает подходящий материал и восстанавливает естественную форму зуба.",
            "Если вы ищете стоматолога в Самарканде для лечения зубов без лишнего стресса, клиника Lucky Smile находится по адресу: ул. Шамсия, 23. Первичная консультация проводится бесплатно."
        ],
        "benefits": [
            "бережное лечение с современным обезболиванием",
            "восстановление формы и цвета зуба",
            "лечение поверхностного, среднего и глубокого кариеса",
            "понятный план лечения до начала процедуры"
        ],
        "steps": [
            "Осмотр и консультация стоматолога",
            "Диагностика состояния зуба",
            "Обезболивание при необходимости",
            "Удаление повреждённых тканей",
            "Восстановление зуба пломбировочным материалом",
            "Полировка и рекомендации по уходу"
        ],
        "faq": [
            ("Больно ли лечить кариес?", "В большинстве случаев лечение проходит комфортно. При необходимости врач использует современное обезболивание."),
            ("Сколько стоит лечение кариеса в Самарканде?", "Стоимость зависит от глубины кариеса и объёма восстановления. В Lucky Smile цена начинается от 250 000 сум."),
            ("Можно ли получить консультацию бесплатно?", "Да, первичная консультация в Lucky Smile указана отдельно как бесплатная.")
        ]
    },
    {
        "slug": "professionalnaya-chistka-zubov-samarkand",
        "title": "Профессиональная чистка зубов в Самарканде — Lucky Smile",
        "h1": "Профессиональная чистка зубов в Самарканде",
        "short": "Удаление зубного налёта и камня, ультразвуковая чистка, Air Flow и полировка зубов.",
        "price": "от 300 000 сум",
        "service_name": "Профессиональная чистка зубов",
        "keywords": "чистка зубов Самарканд, профессиональная гигиена, удаление зубного камня, Air Flow Самарканд",
        "intro": [
            "Профессиональная гигиена помогает сохранить здоровье зубов и дёсен, убрать зубной налёт, камень и неприятный запах. В Lucky Smile в Самарканде чистка проводится аккуратно и с учётом состояния эмали.",
            "Эта процедура подходит тем, кто хочет улучшить внешний вид улыбки, подготовиться к лечению, ортодонтии или просто поддерживать здоровье полости рта."
        ],
        "benefits": [
            "удаление мягкого налёта и зубного камня",
            "профилактика кариеса и воспаления дёсен",
            "полировка поверхности зубов",
            "рекомендации по домашнему уходу"
        ],
        "steps": [
            "Осмотр полости рта",
            "Ультразвуковое удаление зубного камня",
            "Удаление мягкого налёта",
            "Полировка зубов",
            "Рекомендации по щётке, пасте и уходу"
        ],
        "faq": [
            ("Как часто нужно делать чистку зубов?", "Обычно профессиональную гигиену рекомендуют проходить 1–2 раза в год, но точную частоту определяет стоматолог."),
            ("Чистка зубов отбеливает эмаль?", "Чистка возвращает естественный оттенок зубов за счёт удаления налёта, но не является полноценным отбеливанием."),
            ("Где сделать чистку зубов в Самарканде?", "Вы можете записаться в стоматологию Lucky Smile на ул. Шамсия, 23.")
        ]
    },
    {
        "slug": "udalenie-zuba-samarkand",
        "title": "Удаление зуба в Самарканде — хирургическая стоматология Lucky Smile",
        "h1": "Удаление зуба в Самарканде",
        "short": "Простое и сложное удаление зубов, хирургическая помощь и рекомендации после процедуры.",
        "price": "от 250 000 сум",
        "service_name": "Удаление зуба",
        "keywords": "удаление зуба Самарканд, хирург стоматолог Самарканд, удалить зуб, сложное удаление зуба",
        "intro": [
            "В Lucky Smile проводится простое и сложное удаление зубов. Врач оценивает состояние зуба, корней и окружающих тканей, объясняет план процедуры и даёт рекомендации по восстановлению.",
            "Удаление зуба выполняется только тогда, когда сохранить зуб невозможно или это необходимо для дальнейшего лечения, протезирования, имплантации или ортодонтии."
        ],
        "benefits": [
            "аккуратная хирургическая тактика",
            "обезболивание перед процедурой",
            "рекомендации после удаления",
            "подготовка к имплантации и протезированию"
        ],
        "steps": [
            "Консультация хирурга-стоматолога",
            "Оценка показаний к удалению",
            "Обезболивание",
            "Удаление зуба",
            "Обработка лунки",
            "Рекомендации по уходу после процедуры"
        ],
        "faq": [
            ("Когда нужно удалять зуб?", "Удаление может потребоваться при сильном разрушении зуба, воспалении, сложном положении зуба или перед ортодонтическим лечением."),
            ("Сколько стоит удаление зуба?", "Простое удаление начинается от 250 000 сум. Сложное удаление рассчитывается после осмотра."),
            ("Можно ли потом поставить имплант?", "Да, после удаления врач может предложить план восстановления зуба с помощью имплантации или протезирования.")
        ]
    },
    {
        "slug": "implantatsiya-zubov-samarkand",
        "title": "Имплантация зубов в Самарканде — стоматология Lucky Smile",
        "h1": "Имплантация зубов в Самарканде",
        "short": "Восстановление отсутствующих зубов с помощью имплантов и индивидуального плана лечения.",
        "price": "стоимость уточняется",
        "service_name": "Имплантация зубов",
        "keywords": "имплантация зубов Самарканд, зубные импланты Самарканд, восстановление зубов, имплантолог",
        "intro": [
            "Имплантация зубов — современный способ восстановить отсутствующий зуб без обточки соседних зубов. В Lucky Smile врач оценивает состояние костной ткани, прикус и общее состояние полости рта.",
            "Пациент получает понятный план лечения: диагностика, установка импланта, период приживления и дальнейшее протезирование. Стоимость имплантации зависит от системы имплантов и клинической ситуации."
        ],
        "benefits": [
            "восстановление одного или нескольких зубов",
            "индивидуальный план имплантации",
            "подготовка к протезированию",
            "консультация перед лечением"
        ],
        "steps": [
            "Консультация и диагностика",
            "Планирование имплантации",
            "Подготовка полости рта",
            "Установка импланта",
            "Контроль приживления",
            "Коронка или протезирование на импланте"
        ],
        "faq": [
            ("Сколько стоит имплантация зуба?", "Цена зависит от выбранной системы импланта, состояния костной ткани и необходимости дополнительных процедур."),
            ("Можно ли поставить имплант сразу после удаления?", "Иногда это возможно, но решение принимает врач после диагностики."),
            ("Где сделать имплантацию в Самарканде?", "Записаться на консультацию по имплантации можно в Lucky Smile на ул. Шамсия, 23.")
        ]
    },
    {
        "slug": "protezirovanie-zubov-samarkand",
        "title": "Протезирование зубов в Самарканде — коронки и протезы Lucky Smile",
        "h1": "Протезирование зубов в Самарканде",
        "short": "Коронки, съёмные протезы, восстановление жевательной функции и эстетики улыбки.",
        "price": "от 1 000 000 сум",
        "service_name": "Протезирование зубов",
        "keywords": "протезирование зубов Самарканд, коронки Самарканд, зубные протезы, циркониевая коронка",
        "intro": [
            "Протезирование помогает восстановить разрушенные или отсутствующие зубы, вернуть комфортное жевание и красивую улыбку. В Lucky Smile подбирают решение с учётом состояния зубов, прикуса и пожеланий пациента.",
            "В клинике доступны коронки и различные варианты протезирования. Точная стоимость зависит от материала, количества зубов и сложности работы."
        ],
        "benefits": [
            "восстановление формы и функции зубов",
            "металлокерамические и циркониевые коронки",
            "эстетический подбор оттенка",
            "индивидуальный план восстановления"
        ],
        "steps": [
            "Осмотр и консультация",
            "Диагностика и план лечения",
            "Подготовка зубов при необходимости",
            "Снятие слепков или цифровое планирование",
            "Изготовление конструкции",
            "Фиксация и рекомендации"
        ],
        "faq": [
            ("Какие коронки лучше?", "Выбор зависит от зоны улыбки, нагрузки, бюджета и эстетических требований. Врач объяснит варианты на консультации."),
            ("Сколько стоит коронка в Самарканде?", "Металлокерамическая коронка указана от 1 000 000 сум, циркониевая — от 1 700 000 сум."),
            ("Можно ли восстановить несколько зубов?", "Да, врач может предложить коронки, мостовидную конструкцию, съёмный протез или имплантацию.")
        ]
    },
    {
        "slug": "brekety-samarkand",
        "title": "Брекеты в Самарканде — ортодонтия Lucky Smile",
        "h1": "Брекеты в Самарканде",
        "short": "Исправление прикуса, металлические и керамические брекеты, консультация ортодонта.",
        "price": "от 5 500 000 сум",
        "service_name": "Брекеты и ортодонтия",
        "keywords": "брекеты Самарканд, ортодонт Самарканд, исправление прикуса, керамические брекеты",
        "intro": [
            "Ортодонтическое лечение помогает исправить положение зубов, улучшить прикус и эстетику улыбки. В Lucky Smile можно получить консультацию по брекетам и подобрать подходящую систему.",
            "Врач оценивает прикус, положение зубов и составляет план лечения. Стоимость зависит от вида брекетов и сложности случая."
        ],
        "benefits": [
            "консультация ортодонта",
            "металлические и керамические брекеты",
            "план исправления прикуса",
            "контроль лечения и ретенционный этап"
        ],
        "steps": [
            "Консультация ортодонта",
            "Диагностика прикуса",
            "План лечения",
            "Фиксация брекетов",
            "Регулярные активации",
            "Ретейнеры после лечения"
        ],
        "faq": [
            ("Сколько стоят брекеты в Самарканде?", "Металлические брекеты указаны от 5 500 000 сум, керамические — от 12 000 000 сум."),
            ("Сколько длится лечение на брекетах?", "Срок зависит от прикуса и сложности случая. Обычно план обсуждается после диагностики."),
            ("Можно ли взрослым ставить брекеты?", "Да, ортодонтическое лечение возможно не только детям и подросткам, но и взрослым пациентам.")
        ]
    },
    {
        "slug": "detskaya-stomatologiya-samarkand",
        "title": "Детская стоматология в Самарканде — Lucky Smile",
        "h1": "Детская стоматология в Самарканде",
        "short": "Лечение молочных зубов, профилактика кариеса, осмотры и бережный подход к детям.",
        "price": "от 50 000 сум",
        "service_name": "Детская стоматология",
        "keywords": "детская стоматология Самарканд, детский стоматолог, лечение молочных зубов, стоматолог для детей",
        "intro": [
            "Детская стоматология требует терпения, аккуратности и доверия. В Lucky Smile проводится лечение молочных зубов, профилактические осмотры и процедуры для защиты эмали.",
            "Родители могут записать ребёнка на консультацию, если появились жалобы, пятна на зубах, боль, чувствительность или нужен профилактический осмотр."
        ],
        "benefits": [
            "бережный подход к ребёнку",
            "лечение молочных зубов",
            "профилактика кариеса",
            "рекомендации родителям по уходу"
        ],
        "steps": [
            "Знакомство и осмотр",
            "Объяснение плана родителям",
            "Профилактика или лечение",
            "Контроль результата",
            "Рекомендации по домашней гигиене"
        ],
        "faq": [
            ("Когда ребёнка вести к стоматологу?", "Лучше не ждать боли. Профилактический осмотр помогает заметить проблемы раньше."),
            ("Нужно ли лечить молочные зубы?", "Да, молочные зубы важно лечить, потому что они влияют на здоровье постоянных зубов и прикус."),
            ("Сколько стоит детский осмотр?", "Профилактический осмотр указан от 50 000 сум, консультацию лучше уточнить у администратора.")
        ]
    }
]

prices = [
    ("Первичная консультация", "Бесплатно"),
    ("Лечение кариеса", "250 000 – 420 000 сум"),
    ("Лечение пульпита", "350 000 – 600 000 сум"),
    ("Лечение периодонтита", "500 000 – 900 000 сум"),
    ("Наращивание зуба", "от 200 000 сум"),
    ("Реставрация фронтальных зубов", "от 500 000 сум"),
    ("Художественная реставрация", "1 000 000 – 2 000 000 сум"),
    ("Лечение молочного зуба", "200 000 – 500 000 сум"),
    ("Удаление зуба простое", "250 000 – 400 000 сум"),
    ("Удаление зуба сложное", "500 000 – 1 000 000 сум"),
    ("Удаление ретинированного зуба", "от 2 000 000 сум"),
    ("Ультразвуковая чистка", "300 000 – 400 000 сум"),
    ("Air Flow / удаление мягкого налёта", "от 350 000 сум"),
    ("Полировка зубов", "от 80 000 сум"),
    ("Металлокерамическая коронка", "от 1 000 000 сум"),
    ("Циркониевая коронка", "от 1 700 000 сум"),
    ("Съёмный протез", "1 500 000 – 3 000 000 сум"),
    ("Металлические брекеты", "5 500 000 – 6 500 000 сум"),
    ("Керамические брекеты", "12 000 000 – 13 000 000 сум"),
    ("Элайнеры", "15 000 000 – 30 000 000 сум"),
    ("Ретейнеры", "1 500 000 – 3 000 000 сум"),
]

def ensure_dir(path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)

def write(path, content):
    path = Path(path)
    ensure_dir(path)
    path.write_text(content, encoding="utf-8")
    print("Создано:", path)

def business_schema(path="/"):
    return {
        "@context": "https://schema.org",
        "@type": "Dentist",
        "name": "Lucky Smile",
        "url": SITE + path,
        "image": SITE + "/images/clinic-bg.jpg",
        "telephone": PHONE_TEL,
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Самарканд",
            "streetAddress": "ул. Шамсия, 23",
            "addressCountry": "UZ"
        },
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
            "opens": "09:00",
            "closes": "19:00"
        }],
        "sameAs": [MAP_URL]
    }

def service_schema(service, path):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": service["service_name"] + " в Самарканде",
        "description": service["short"],
        "areaServed": "Самарканд",
        "provider": {
            "@type": "Dentist",
            "name": "Lucky Smile",
            "telephone": PHONE_TEL,
            "address": ADDRESS
        },
        "url": SITE + path
    }

def metrika():
    return f'''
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
'''

def head(title, desc, path, schema):
    canonical = SITE + path
    schema_json = json.dumps(schema, ensure_ascii=False, indent=2)
    return f'''<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}" />
  <meta name="keywords" content="стоматология Самарканд, стоматолог Самарканд, лечение зубов Самарканд, Lucky Smile, стоматологическая клиника Самарканд" />

  <meta name="google-site-verification" content="{GOOGLE_VERIFY}" />
  <meta name="yandex-verification" content="{YANDEX_VERIFY}" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#07191c" />

  <link rel="canonical" href="{canonical}" />
  <link rel="alternate" hreflang="ru" href="https://luckysmile.vercel.app/ru/" />
  <link rel="alternate" hreflang="uz" href="https://luckysmile.vercel.app/uz/" />
  <link rel="alternate" hreflang="en" href="https://luckysmile.vercel.app/en/" />
  <link rel="alternate" hreflang="x-default" href="https://luckysmile.vercel.app/" />

  <meta property="og:title" content="{escape(title)}" />
  <meta property="og:description" content="{escape(desc)}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="https://luckysmile.vercel.app/images/clinic-bg.jpg" />

  <script type="application/ld+json">
{schema_json}
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />

  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="shortcut icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="stylesheet" href="/styles.css" />
{metrika()}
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
    return f'''
  <footer class="footer">
    <div class="container footer__inner">
      <p>© 2026 Lucky Smile — стоматология в Самарканде, ул. Шамсия, 23</p>
      <a href="/ru/contacts/">Записаться на консультацию</a>
    </div>
  </footer>
'''

def form_block(service="Консультация"):
    return f'''
<section class="section appointment-mini">
  <div class="container">
    <div class="appointment-box">
      <div>
        <span class="section__label">Запись</span>
        <h2>Запишитесь на бесплатную консультацию</h2>
        <p>Оставьте номер телефона — администратор Lucky Smile свяжется с вами, уточнит вопрос и подберёт удобное время приёма.</p>
      </div>

      <form class="form" id="leadForm">
        <input type="text" name="name" placeholder="Ваше имя" required />
        <input type="tel" name="phone" placeholder="+998 90 000 00 00" required />
        <input type="hidden" name="service" value="{escape(service)}" />
        <textarea name="message" rows="4" placeholder="Что вас беспокоит?"></textarea>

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

def layout(title, desc, path, content, schema=None):
    if schema is None:
        schema = business_schema(path)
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

def service_card(s):
    return f'''
<a class="seo-service-card" href="/ru/services/{s["slug"]}/">
  <span>{escape(s["service_name"])}</span>
  <h3>{escape(s["h1"])}</h3>
  <p>{escape(s["short"])}</p>
  <strong>{escape(s["price"])}</strong>
</a>
'''

def homepage(path="/ru/"):
    cards = "\n".join(service_card(s) for s in services)
    content = f'''
<section class="seo-hero">
  <div class="container seo-hero__grid">
    <div class="seo-hero__content reveal">
      <div class="breadcrumbs"><a href="/ru/">Главная</a></div>
      <span class="section__label">Стоматология в Самарканде</span>
      <h1>Lucky Smile — стоматологическая клиника в Самарканде</h1>
      <p>
        Lucky Smile — стоматология в Самарканде по адресу: ул. Шамсия, 23.
        Мы помогаем пациентам с лечением зубов, профилактикой кариеса, профессиональной чисткой,
        удалением зубов, протезированием, имплантацией и ортодонтическим лечением.
      </p>
      <div class="seo-actions">
        <a class="btn btn--primary" href="#appointment">Записаться бесплатно</a>
        <a class="btn btn--ghost" href="{MAP_URL}" target="_blank" rel="noopener">Открыть на Яндекс.Картах</a>
      </div>
    </div>

    <div class="seo-info-card reveal">
      <span>Первичная консультация</span>
      <strong>Бесплатно</strong>
      <p>Осмотр, определение проблемы и предварительные рекомендации по лечению зубов в Lucky Smile.</p>
      <ul>
        <li>Рейтинг на Яндекс.Картах: 5.0</li>
        <li>График: Пн–Сб 09:00–19:00</li>
        <li>Телефон: {PHONE}</li>
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="section__label">Услуги</span>
      <h2>Стоматологические услуги Lucky Smile</h2>
      <p>
        На этой странице собраны основные направления стоматологии Lucky Smile в Самарканде.
        Выберите услугу, чтобы узнать подробнее о лечении, этапах, стоимости и записи на приём.
      </p>
    </div>

    <div class="seo-services-grid">
      {cards}
    </div>
  </div>
</section>

<section class="section seo-text-section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Почему пациенты выбирают Lucky Smile</h2>
      <p>
        При выборе стоматологии в Самарканде пациентам важны не только цены, но и доверие к врачу,
        чистота, современный подход и понятный план лечения. В Lucky Smile мы стремимся сделать визит
        к стоматологу спокойным и предсказуемым: объясняем каждый этап, обсуждаем стоимость заранее
        и подбираем решение под конкретную ситуацию.
      </p>
      <p>
        Клиника принимает пациентов по адресу: {ADDRESS}. Вы можете записаться на бесплатную консультацию,
        уточнить стоимость лечения зубов и выбрать удобное время приёма.
      </p>
    </article>

    <article class="content-card reveal">
      <h2>Популярные запросы пациентов</h2>
      <ul class="keyword-list">
        <li>стоматология Самарканд</li>
        <li>стоматолог в Самарканде</li>
        <li>лечение зубов Самарканд</li>
        <li>лечение кариеса Самарканд</li>
        <li>чистка зубов Самарканд</li>
        <li>удаление зуба Самарканд</li>
        <li>брекеты Самарканд</li>
        <li>имплантация зубов Самарканд</li>
      </ul>
    </article>
  </div>
</section>

<section class="section" id="reviews">
  <div class="container">
    <div class="section__head reveal">
      <span class="section__label">Отзывы</span>
      <h2>Отзывы пациентов Lucky Smile</h2>
      <p>Реальные отзывы помогают новым пациентам выбрать стоматолога и быстрее решиться на консультацию.</p>
    </div>

    <div class="seo-two-col">
      <article class="content-card reveal">
        <h3>Яндекс.Карты</h3>
        <p>У Lucky Smile высокий рейтинг на Яндекс.Картах. Пациенты отмечают внимательное отношение, аккуратное лечение и чистоту в клинике.</p>
        <a class="btn btn--ghost" href="{MAP_URL}" target="_blank" rel="noopener">Посмотреть отзывы</a>
      </article>

      <article class="content-card reveal">
        <h3>Запись на приём</h3>
        <p>Если вы ищете стоматологию рядом в Самарканде, оставьте заявку на сайте или позвоните по номеру {PHONE}.</p>
        <a class="btn btn--primary" href="#appointment">Записаться</a>
      </article>
    </div>
  </div>
</section>

<div id="appointment">
{form_block("Бесплатная консультация")}
</div>
'''
    return layout(
        "Lucky Smile — стоматология в Самарканде | ул. Шамсия, 23",
        "Стоматология Lucky Smile в Самарканде: лечение зубов, кариес, чистка, удаление, имплантация, протезирование, брекеты. Бесплатная консультация. Адрес: ул. Шамсия, 23.",
        path,
        content,
        business_schema(path)
    )

def services_index():
    cards = "\n".join(service_card(s) for s in services)
    content = f'''
<section class="seo-hero seo-hero--compact">
  <div class="container">
    <div class="breadcrumbs"><a href="/ru/">Главная</a> / Услуги</div>
    <span class="section__label">Услуги стоматологии</span>
    <h1>Стоматологические услуги в Самарканде</h1>
    <p>
      Lucky Smile оказывает основные стоматологические услуги в Самарканде: лечение кариеса,
      профессиональная гигиена, удаление зубов, имплантация, протезирование, брекеты и детская стоматология.
    </p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="seo-services-grid">
      {cards}
    </div>
  </div>
</section>

{form_block("Консультация по стоматологическим услугам")}
'''
    return layout(
        "Услуги стоматологии в Самарканде — Lucky Smile",
        "Стоматологические услуги Lucky Smile в Самарканде: лечение кариеса, чистка зубов, удаление, имплантация, протезирование, брекеты и детская стоматология.",
        "/ru/services/",
        content,
        business_schema("/ru/services/")
    )

def service_page(s):
    benefits = "\n".join(f"<li>{escape(x)}</li>" for x in s["benefits"])
    steps = "\n".join(f"<li><span>{i:02}</span>{escape(x)}</li>" for i, x in enumerate(s["steps"], 1))
    faq = "\n".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in s["faq"])
    intro = "\n".join(f"<p>{escape(p)}</p>" for p in s["intro"])
    path = f"/ru/services/{s['slug']}/"

    content = f'''
<section class="seo-hero seo-hero--service">
  <div class="container seo-hero__grid">
    <div class="seo-hero__content reveal">
      <div class="breadcrumbs"><a href="/ru/">Главная</a> / <a href="/ru/services/">Услуги</a> / {escape(s["service_name"])}</div>
      <span class="section__label">Стоматология Самарканд</span>
      <h1>{escape(s["h1"])}</h1>
      <p>{escape(s["short"])}</p>
      <div class="seo-actions">
        <a class="btn btn--primary" href="#appointment">Записаться на консультацию</a>
        <a class="btn btn--ghost" href="/ru/prices/">Смотреть цены</a>
      </div>
    </div>

    <aside class="seo-info-card reveal">
      <span>Стоимость</span>
      <strong>{escape(s["price"])}</strong>
      <p>Точная цена зависит от клинической ситуации. Первичная консультация в Lucky Smile — бесплатно.</p>
      <ul>
        <li>Самарканд, ул. Шамсия, 23</li>
        <li>Телефон: {PHONE}</li>
        <li>Пн–Сб 09:00–19:00</li>
      </ul>
    </aside>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>{escape(s["service_name"])} в Lucky Smile</h2>
      {intro}
      <p><strong>Ключевые направления:</strong> {escape(s["keywords"])}.</p>
    </article>

    <article class="content-card reveal">
      <h2>Преимущества</h2>
      <ul class="check-list">
        {benefits}
      </ul>
    </article>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Как проходит приём</h2>
      <ol class="steps-list">
        {steps}
      </ol>
    </article>

    <article class="content-card reveal">
      <h2>Частые вопросы</h2>
      <div class="faq-list">
        {faq}
      </div>
    </article>
  </div>
</section>

<section class="section seo-text-section">
  <div class="container">
    <article class="content-card reveal">
      <h2>Записаться на {escape(s["service_name"].lower())} в Самарканде</h2>
      <p>
        Если вы ищете, где пройти {escape(s["service_name"].lower())} в Самарканде, оставьте заявку на сайте Lucky Smile.
        Администратор свяжется с вами, уточнит жалобы, подскажет ближайшее свободное время и поможет записаться на бесплатную консультацию.
      </p>
    </article>
  </div>
</section>

<div id="appointment">
{form_block(s["service_name"])}
</div>
'''
    return layout(s["title"], s["short"] + " Адрес: Самарканд, ул. Шамсия, 23. Бесплатная консультация.", path, content, service_schema(s, path))

def prices_page():
    rows = "\n".join(f'<div class="price-row"><span>{escape(name)}</span><strong>{escape(price)}</strong></div>' for name, price in prices)
    content = f'''
<section class="seo-hero seo-hero--compact">
  <div class="container">
    <div class="breadcrumbs"><a href="/ru/">Главная</a> / Цены</div>
    <span class="section__label">Прайс</span>
    <h1>Цены на стоматологические услуги в Самарканде</h1>
    <p>
      Ниже указаны ориентировочные цены Lucky Smile. Первичная консультация — бесплатно.
      Точная стоимость лечения зубов зависит от диагноза, объёма работы и выбранных материалов.
    </p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="price-page-card reveal">
      <div class="free-consult">
        <span>Первичная консультация</span>
        <strong>Бесплатно</strong>
      </div>
      <div class="price-page-list">
        {rows}
      </div>
    </div>
  </div>
</section>

<section class="section seo-text-section">
  <div class="container">
    <article class="content-card reveal">
      <h2>От чего зависит стоимость лечения зубов</h2>
      <p>
        Цена стоматологического лечения в Самарканде зависит от сложности случая, состояния зубов,
        необходимости диагностики, выбранного материала и объёма работы. В Lucky Smile пациент сначала
        проходит консультацию, после чего врач объясняет возможные варианты лечения и ориентировочную стоимость.
      </p>
    </article>
  </div>
</section>

{form_block("Уточнение стоимости лечения")}
'''
    return layout(
        "Цены стоматологии Lucky Smile в Самарканде — консультация бесплатно",
        "Прайс стоматологии Lucky Smile в Самарканде: лечение кариеса, чистка зубов, удаление, коронки, брекеты. Первичная консультация бесплатно.",
        "/ru/prices/",
        content,
        business_schema("/ru/prices/")
    )

def doctors_page():
    content = f'''
<section class="seo-hero seo-hero--compact">
  <div class="container">
    <div class="breadcrumbs"><a href="/ru/">Главная</a> / Врачи</div>
    <span class="section__label">Специалисты</span>
    <h1>Врачи стоматологии Lucky Smile</h1>
    <p>
      На этой странице будут размещены специалисты Lucky Smile: стоматологи-терапевты, хирурги,
      ортопеды, ортодонты и детские стоматологи. Для каждого врача мы добавим фото, опыт работы,
      образование, сертификаты, достижения и направления лечения.
    </p>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card doctor-empty reveal">
      <h2>Анкеты врачей готовятся</h2>
      <p>
        Мы добавим реальные данные специалистов клиники Lucky Smile после подготовки анкет:
        ФИО, специализация, опыт, образование, курсы, сертификаты, достижения, языки общения и фото врача.
      </p>
      <p>
        Такой формат поможет пациентам выбрать стоматолога в Самарканде и повысит доверие к клинике.
      </p>
    </article>

    <article class="content-card reveal">
      <h2>Что будет на странице врача</h2>
      <ul class="check-list">
        <li>краткая биография и специализация</li>
        <li>опыт работы и основные направления лечения</li>
        <li>сертификаты и дипломы врача</li>
        <li>отзывы пациентов</li>
        <li>кнопка записи к конкретному врачу</li>
      </ul>
    </article>
  </div>
</section>

{form_block("Запись к врачу")}
'''
    return layout(
        "Врачи стоматологии Lucky Smile в Самарканде",
        "Врачи стоматологии Lucky Smile в Самарканде: специалисты клиники, опыт, направления лечения, сертификаты и запись на консультацию.",
        "/ru/doctors/",
        content,
        business_schema("/ru/doctors/")
    )

def contacts_page():
    content = f'''
<section class="seo-hero seo-hero--compact">
  <div class="container">
    <div class="breadcrumbs"><a href="/ru/">Главная</a> / Контакты</div>
    <span class="section__label">Контакты</span>
    <h1>Контакты стоматологии Lucky Smile в Самарканде</h1>
    <p>
      Стоматологическая клиника Lucky Smile находится в Самарканде по адресу:
      {ADDRESS}. Вы можете позвонить, построить маршрут через Яндекс.Карты или оставить заявку на сайте.
    </p>
  </div>
</section>

<section class="section">
  <div class="container seo-two-col">
    <article class="content-card reveal">
      <h2>Адрес и график</h2>
      <ul class="check-list">
        <li>Адрес: {ADDRESS}</li>
        <li>Телефон: {PHONE}</li>
        <li>Понедельник–суббота: 09:00–19:00</li>
        <li>Перерыв: 12:30–13:30</li>
        <li>Воскресенье: выходной</li>
      </ul>
      <a class="btn btn--primary" href="{MAP_URL}" target="_blank" rel="noopener">Открыть маршрут</a>
    </article>

    <article class="content-card reveal">
      <h2>Как записаться</h2>
      <p>
        Для записи в стоматологию Lucky Smile можно позвонить по номеру {PHONE}
        или оставить заявку на сайте. Администратор свяжется с вами и подберёт удобное время.
      </p>
      <a class="btn btn--ghost" href="tel:{PHONE_TEL}">Позвонить</a>
    </article>
  </div>
</section>

{form_block("Контакты / запись")}
'''
    return layout(
        "Контакты Lucky Smile — стоматология в Самарканде",
        "Адрес и телефон стоматологии Lucky Smile в Самарканде: ул. Шамсия, 23. График работы, маршрут и запись на бесплатную консультацию.",
        "/ru/contacts/",
        content,
        business_schema("/ru/contacts/")
    )

# Generate pages
write("public/index.html", homepage("/"))
write("public/ru/index.html", homepage("/ru/"))
write("public/ru/services/index.html", services_index())
write("public/ru/prices/index.html", prices_page())
write("public/ru/doctors/index.html", doctors_page())
write("public/ru/contacts/index.html", contacts_page())

for s in services:
    write(f"public/ru/services/{s['slug']}/index.html", service_page(s))

# Robots
write("public/robots.txt", f"""User-agent: *
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

# Sitemap
urls = [
    "/",
    "/ru/",
    "/uz/",
    "/en/",
    "/ru/services/",
    "/ru/prices/",
    "/ru/doctors/",
    "/ru/contacts/",
]
urls += [f"/ru/services/{s['slug']}/" for s in services]

sitemap_items = []
for url in urls:
    priority = "1.0" if url in ["/", "/ru/"] else "0.8"
    sitemap_items.append(f"""  <url>
    <loc>{SITE}{url}</loc>
    <lastmod>2026-10-12</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{priority}</priority>
  </url>""")

write("public/sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(sitemap_items)}
</urlset>
""")

print("Готово: многостраничный RU SEO-сайт пересобран.")
