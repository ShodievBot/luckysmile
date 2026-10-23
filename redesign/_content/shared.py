"""Language-independent data: prices, which price rows belong to which service page,
which doctor does what. Texts for each language live in ru.py / uz.py / en.py."""

SITE = "https://luckysmile.vercel.app"   # change to the final domain before publishing
PHONE = "+998 91 550 57 77"
TEL = "tel:+998915505777"
MAPS = "https://yandex.uz/maps/-/CXUmyCNL"
MAPS_2GIS = "https://2gis.ru/samarkand/geo/70000001079868069"
MAPS_GOOGLE = "https://share.google/mWmeQVdRrPpjldBkG"
METRIKA_ID = 113463847
LANGS = ["ru", "uz", "en"]

# Price of every row in the clinic price list.
# ("range", a, b) | ("from", a) | ("ask",) | ("free",)
PRICES = {
    "caries": ("range", 250000, 420000),
    "pulpitis": ("range", 350000, 600000),
    "periodontitis": ("range", 500000, 900000),
    "buildup": ("from", 200000),
    "front_resto": ("from", 500000),
    "art_resto": ("range", 1000000, 2000000),
    "baby_tooth": ("range", 200000, 500000),
    "sealing": ("from", 100000),
    "remin": ("from", 50000),
    "kids_check": ("from", 50000),
    "ext_simple": ("range", 250000, 400000),
    "ext_complex": ("range", 500000, 1000000),
    "ext_impacted": ("from", 2000000),
    "implant": ("ask",),
    "sinus": ("ask",),
    "ultrasonic": ("range", 300000, 400000),
    "airflow": ("from", 350000),
    "polish": ("from", 80000),
    "pfm": ("from", 1000000),
    "zirconia": ("from", 1700000),
    "veneers": ("ask",),
    "removable": ("range", 1500000, 3000000),
    "clasp": ("ask",),
    "ortho_consult": ("free",),
    "metal_braces": ("range", 5500000, 6500000),
    "ceramic_braces": ("range", 12000000, 13000000),
    "aligners": ("range", 15000000, 30000000),
    "retainers": ("range", 1500000, 3000000),
}

# Price-list categories (same order as the clinic's price list)
CATEGORIES = [
    ("therapy", ["caries", "pulpitis", "periodontitis", "buildup", "front_resto", "art_resto"]),
    ("kids", ["baby_tooth", "sealing", "remin", "kids_check"]),
    ("surgery", ["ext_simple", "ext_complex", "ext_impacted", "implant", "sinus"]),
    ("hygiene", ["ultrasonic", "airflow", "polish"]),
    ("prosthetics", ["pfm", "zirconia", "veneers", "removable", "clasp"]),
    ("ortho", ["ortho_consult", "metal_braces", "ceramic_braces", "aligners", "retainers"]),
]

# One SEO page per service: slug -> (icon, price rows, doctors who do it, category)
SERVICES = {
    "caries-treatment": ("🦷", ["caries", "buildup"], ["dilmurod", "tatyana", "firdavs"], "therapy"),
    "root-canal-treatment": ("🩺", ["pulpitis", "periodontitis"], ["tatyana", "dilmurod", "firdavs"], "therapy"),
    "aesthetic-restoration": ("✨", ["front_resto", "art_resto", "buildup"], ["dilmurod"], "therapy"),
    "kids-dentistry": ("🧸", ["baby_tooth", "sealing", "remin", "kids_check"], [], "kids"),
    "tooth-extraction": ("🦷", ["ext_simple", "ext_complex", "ext_impacted"], ["firdavs"], "surgery"),
    "dental-implants": ("🔩", ["implant", "sinus"], ["firdavs"], "surgery"),
    "teeth-cleaning": ("🫧", ["ultrasonic", "airflow", "polish"], ["tatyana", "dilmurod"], "hygiene"),
    "dental-crowns": ("👑", ["zirconia", "pfm"], ["shaxzod", "firdavs"], "prosthetics"),
    "veneers": ("💎", ["veneers"], ["shaxzod", "firdavs"], "prosthetics"),
    "dentures": ("😁", ["removable", "clasp"], ["shaxzod", "firdavs"], "prosthetics"),
    "braces": ("😬", ["ortho_consult", "metal_braces", "ceramic_braces", "retainers"], ["shaxzod", "firdavs"], "ortho"),
    "aligners": ("🪥", ["aligners", "ortho_consult", "retainers"], ["shaxzod", "firdavs"], "ortho"),
}

# Doctors in display order: slug -> photo
DOCTORS = ["shaxzod", "firdavs", "dilmurod", "tatyana"]
# URL of each doctor's page: /<lang>/doctors/<slug> (first three = same URLs as on the old site)
DOCTOR_SLUGS = {"shaxzod": "shaxzod-baxronov", "firdavs": "firdavs-djuraev",
                "dilmurod": "dilmurod-absalamov", "tatyana": "tatyana-taranenko"}

# Real reviews from the Yandex Maps listing (kept in the original language)
REVIEWS = [
    ("Dilmurod Absalamov", "Стоматологический кабинет премиального уровня с современным оснащением и удобным расположением. Здесь созданы комфортные условия для комплексного стоматологического лечения — от терапии и профилактики до хирургической стоматологии и имплантологии. Современное оборудование, безупречная чистота, эстетичный интерьер и индивидуальный подход к каждому пациенту создают атмосферу доверия и высокого уровня сервиса."),
    ("Ленуля", "Качественная работа квалифицированных специалистов! Обслуживание на высшем уровне! Уютно! Чисто! Стерильно! Отличная клиника! Успехов в дальнейшем процветании!"),
    ("Азиз Мустафакулов", "Хорошие специалисты!"),
    ("Klubnika Malina", "Профессионалы своего дела."),
    ("Толиб", "Работа на совесть, молодцы 👍"),
]
