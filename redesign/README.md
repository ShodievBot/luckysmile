# Lucky Smile — новый сайт (RU / UZ / EN)

Статический сайт, оригинальные файлы в ~/lucky-smile/public не тронуты.

## Структура
- index.html — выбор языка: автоматически открывает ru/, uz/ или en/ по языку браузера (или по ранее выбранному).
- ru/, uz/, en/ — по 19 страниц: index, services, about, doctors, reviews, faq, contacts + services/<услуга>.html (12 услуг).
- sitemap.xml, robots.txt — для Google Search Console и Яндекс.Вебмастера.
- img/ — WebP без EXIF/GPS; assets/ — стили и скрипт.

## Тема
Светлая/тёмная — по настройке устройства (prefers-color-scheme). Кнопка ☀/☾ в шапке переключает вручную и запоминает выбор.

## Как менять контент
- Цены, список услуг, врачи, отзывы, домен: _content/shared.py
- Тексты: _content/ru.py, _content/uz.py, _content/en.py
- После правок: `python3 _build.py`

## Перед публикацией
- Домен для canonical/hreflang/sitemap: SITE в _content/shared.py (сейчас https://luckysmile.vercel.app).
- Форма отправляет на /api/lead (Telegram) — работает на Vercel вместе с папкой api/.
