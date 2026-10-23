const form = document.querySelector('#leadForm');
const statusEl = document.querySelector('#formStatus');

function setStatus(message, isError = false) {
  if (!statusEl) return;
  statusEl.textContent = message;
  statusEl.classList.toggle('error', isError);
}

form?.addEventListener('submit', async (event) => {
  event.preventDefault();

  const submitButton = form.querySelector('button[type="submit"]');
  const formData = new FormData(form);

  const payload = {
    name: formData.get('name'),
    phone: formData.get('phone'),
    service: formData.get('service'),
    message: formData.get('message'),
    agree: formData.get('agree') === 'on',
    website: formData.get('website')
  };

  setStatus('');
  submitButton.disabled = true;
  submitButton.textContent = 'Отправляем...';

  try {
    const response = await fetch('/api/lead', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(payload)
    });

    const result = await response.json();

    if (!response.ok || !result.ok) {
      setStatus(result.message || 'Не удалось отправить заявку.', true);
      return;
    }

    setStatus(result.message || 'Спасибо! Мы скоро свяжемся с вами.');
    sendMetrikaGoal('lead_form_submit');
    form.reset();
  } catch (error) {
    setStatus('Ошибка отправки. Попробуйте позже.', true);
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = 'Отправить заявку';
  }
});

/**
 * Плавный скролл по ссылкам #section
 */
function easeInOutCubic(t) {
  return t < 0.5
    ? 4 * t * t * t
    : 1 - Math.pow(-2 * t + 2, 3) / 2;
}

function smoothScrollTo(targetY, duration = 850) {
  const startY = window.scrollY;
  const distance = targetY - startY;
  const startTime = performance.now();

  function frame(currentTime) {
    const progress = Math.min((currentTime - startTime) / duration, 1);
    const eased = easeInOutCubic(progress);

    window.scrollTo(0, startY + distance * eased);

    if (progress < 1) {
      requestAnimationFrame(frame);
    }
  }

  requestAnimationFrame(frame);
}

document.querySelectorAll('a[href^="#"]').forEach((link) => {
  link.addEventListener('click', (event) => {
    const href = link.getAttribute('href');

    if (!href || href === '#') {
      event.preventDefault();
      smoothScrollTo(0, 700);
      return;
    }

    const target = document.querySelector(href);
    if (!target) return;

    event.preventDefault();

    const headerOffset = 82;
    const targetY = target.getBoundingClientRect().top + window.scrollY - headerOffset;

    smoothScrollTo(targetY, 900);
  });
});

/**
 * Мягкая прокрутка колесом на desktop.
 * На мобильных не включаем, чтобы не ломать естественный touch-scroll.
 */
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const isTouchDevice = window.matchMedia('(pointer: coarse)').matches;

if (!prefersReducedMotion && !isTouchDevice) {
  let targetScroll = window.scrollY;
  let currentScroll = window.scrollY;
  let isAnimating = false;

  function maxScroll() {
    return document.documentElement.scrollHeight - window.innerHeight;
  }

  function animateWheelScroll() {
    currentScroll += (targetScroll - currentScroll) * 0.13;

    if (Math.abs(targetScroll - currentScroll) < 0.5) {
      currentScroll = targetScroll;
      isAnimating = false;
    } else {
      requestAnimationFrame(animateWheelScroll);
    }

    window.scrollTo(0, currentScroll);
  }

  window.addEventListener('wheel', (event) => {
    const tagName = event.target?.tagName?.toLowerCase();
    const isEditableArea = ['input', 'textarea', 'select'].includes(tagName);

    if (isEditableArea || event.ctrlKey) return;

    event.preventDefault();

    targetScroll += event.deltaY;
    targetScroll = Math.max(0, Math.min(targetScroll, maxScroll()));

    if (!isAnimating) {
      isAnimating = true;
      currentScroll = window.scrollY;
      requestAnimationFrame(animateWheelScroll);
    }
  }, { passive: false });

  window.addEventListener('scroll', () => {
    if (!isAnimating) {
      targetScroll = window.scrollY;
      currentScroll = window.scrollY;
    }
  });
}

/**
 * Анимация появления блоков
 */
const revealElements = document.querySelectorAll('.reveal');

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('is-visible');
      revealObserver.unobserve(entry.target);
    }
  });
}, {
  threshold: 0.12,
  rootMargin: '0px 0px -40px 0px'
});

revealElements.forEach((element) => {
  revealObserver.observe(element);
});

/**
 * RU / UZ / EN translations
 */
const translations = {
  ru: {
    htmlLang: 'ru',
    title: 'Lucky Smile — стоматология в Самарканде | ул. Шамсия, 23',
    description: 'Lucky Smile — стоматологическая клиника в Самарканде. Лечение зубов, профилактика, эстетическая стоматология, профессиональная гигиена, хирургия и имплантология. Адрес: ул. Шамсия, 23.',
    texts: {
      '.logo__text small': 'Dental clinic',
      '.nav a:nth-child(1)': 'Услуги',
      '.nav a:nth-child(2)': 'Цены',
      '.nav a:nth-child(3)': 'Отзывы',
      '.nav a:nth-child(4)': 'График',
      '.nav a:nth-child(5)': 'Контакты',

      '.hero .badge': 'Стоматология в Самарканде · рейтинг 5.0',
      '.hero h1': 'Lucky Smile — стоматология премиального уровня',
      '.hero__content p': 'Комфортное лечение зубов, профилактика, эстетическая стоматология и внимательный подход к каждому пациенту в современной клинике Самарканда.',
      '.hero__actions .btn--primary': 'Записаться на приём',
      '.hero__actions .btn--secondary': 'Открыть в Яндекс.Картах',
      '.hero__features li:nth-child(1)': 'Самарканд',
      '.hero__features li:nth-child(2)': '5 отзывов',
      '.hero__features li:nth-child(3)': 'до 19:00',

      '.rating-card span': 'Рейтинг на Яндекс.Картах',
      '.hero__glass p': 'Современное оснащение, чистота, уютная атмосфера и комплексный подход: от терапии и профилактики до эстетической стоматологии.',
      '.stats div:nth-child(1) span': 'отзывов',
      '.stats div:nth-child(2) span': 'начало работы',
      '.stats div:nth-child(3) span': 'закрытие',
      '.stats div:nth-child(4) span': 'дней в неделю',

      '.advantages .section__label': 'Преимущества',
      '.advantages h2': 'Здесь заботятся о деталях',
      '.advantages .section__head p': 'Пациенты отмечают качественную работу специалистов, чистоту, уют и внимательное отношение.',

      '#services .section__label': 'Услуги',
      '#services h2': 'Стоматология для всей семьи',
      '#services .section__head p': 'Добавили основные направления, которые обычно нужны пациентам стоматологии. При необходимости позже заменим на точный прайс клиники.',

      '#prices .section__label': 'Стоимость',
      '#prices h2': 'Уточняйте цены перед визитом',
      '#prices .section__head p': 'Точная стоимость зависит от диагноза, сложности случая и выбранного плана лечения. Администратор подскажет актуальную информацию при записи.',

      '#reviews .section__label': 'Отзывы',
      '#reviews h2': 'Реальные отзывы пациентов',
      '#reviews .section__head p': 'Отзывы из карточки Lucky Smile на Яндекс.Картах.',
      '.reviews__action .btn': 'Смотреть в Яндекс.Картах',

      '#schedule .section__label': 'График',
      '#schedule h2': 'Время работы',
      '#schedule p': 'Клиника открыта с понедельника по субботу. В нерабочие и праздничные дни график может меняться — лучше уточнить перед визитом.',

      '#appointment .section__label': 'Запись',
      '#appointment h2': 'Оставьте заявку на приём',
      '#appointment p': 'Администратор Lucky Smile свяжется с вами, уточнит вопрос и подберёт удобное время.',
      '.form button[type="submit"]': 'Отправить заявку',

      '#contacts .section__label': 'Контакты',
      '#contacts h2': 'Как нас найти',
      '.map-btn': 'Построить маршрут',
      '.map-card span': 'Яндекс.Карты',
      '.map-card p': 'Самарканд, ул. Шамсия, 23',
      '.map-card em': 'Нажмите, чтобы открыть маршрут',

      '.footer a': 'Записаться на приём'
    },
    placeholders: {
      'input[name="name"]': 'Например, Иван',
      'input[name="phone"]': '+998 90 000 00 00',
      'textarea[name="message"]': 'Опишите вопрос, если нужно'
    }
  },

  uz: {
    htmlLang: 'uz',
    title: 'Lucky Smile — Samarqanddagi stomatologiya | Shamsiya ko‘chasi, 23',
    description: 'Lucky Smile — Samarqanddagi stomatologik klinika. Tish davolash, profilaktika, estetik stomatologiya, professional gigiyena, jarrohlik va implantologiya.',
    texts: {
      '.logo__text small': 'Stomatologik klinika',
      '.nav a:nth-child(1)': 'Xizmatlar',
      '.nav a:nth-child(2)': 'Narxlar',
      '.nav a:nth-child(3)': 'Sharhlar',
      '.nav a:nth-child(4)': 'Ish vaqti',
      '.nav a:nth-child(5)': 'Kontaktlar',

      '.hero .badge': 'Samarqanddagi stomatologiya · reyting 5.0',
      '.hero h1': 'Lucky Smile — premium darajadagi stomatologiya',
      '.hero__content p': 'Samarqanddagi zamonaviy klinikada qulay tish davolash, profilaktika, estetik stomatologiya va har bir bemorga e’tiborli yondashuv.',
      '.hero__actions .btn--primary': 'Qabulga yozilish',
      '.hero__actions .btn--secondary': 'Yandex Xaritalarda ochish',
      '.hero__features li:nth-child(1)': 'Samarqand',
      '.hero__features li:nth-child(2)': '5 ta sharh',
      '.hero__features li:nth-child(3)': '19:00 gacha',

      '.rating-card span': 'Yandex Xaritalardagi reyting',
      '.hero__glass p': 'Zamonaviy jihozlar, tozalik, qulay muhit va kompleks yondashuv: terapiya va profilaktikadan estetik stomatologiyagacha.',
      '.stats div:nth-child(1) span': 'sharhlar',
      '.stats div:nth-child(2) span': 'ish boshlanishi',
      '.stats div:nth-child(3) span': 'yopilish vaqti',
      '.stats div:nth-child(4) span': 'haftada kun',

      '.advantages .section__label': 'Afzalliklar',
      '.advantages h2': 'Bu yerda har bir detalga e’tibor beriladi',
      '.advantages .section__head p': 'Bemorlar mutaxassislar sifati, tozalik, shinamlik va e’tiborli munosabatni alohida ta’kidlashadi.',

      '#services .section__label': 'Xizmatlar',
      '#services h2': 'Butun oila uchun stomatologiya',
      '#services .section__head p': 'Stomatologiya bemorlariga kerak bo‘ladigan asosiy yo‘nalishlar. Keyinroq klinikaning aniq praysi bilan almashtiramiz.',

      '#prices .section__label': 'Narxlar',
      '#prices h2': 'Narxlarni tashrifdan oldin aniqlashtiring',
      '#prices .section__head p': 'Aniq narx tashxis, holat murakkabligi va davolash rejasiga bog‘liq. Administrator yozilish vaqtida ma’lumot beradi.',

      '#reviews .section__label': 'Sharhlar',
      '#reviews h2': 'Bemorlarning haqiqiy sharhlari',
      '#reviews .section__head p': 'Lucky Smile klinikasining Yandex Xaritalardagi sharhlari.',
      '.reviews__action .btn': 'Yandex Xaritalarda ko‘rish',

      '#schedule .section__label': 'Ish vaqti',
      '#schedule h2': 'Ish tartibi',
      '#schedule p': 'Klinika dushanbadan shanbagacha ishlaydi. Bayram va dam olish kunlari jadval o‘zgarishi mumkin — tashrifdan oldin aniqlashtiring.',

      '#appointment .section__label': 'Yozilish',
      '#appointment h2': 'Qabulga ariza qoldiring',
      '#appointment p': 'Lucky Smile administratori siz bilan bog‘lanadi, savolingizni aniqlashtiradi va qulay vaqtni tanlaydi.',
      '.form button[type="submit"]': 'Ariza yuborish',

      '#contacts .section__label': 'Kontaktlar',
      '#contacts h2': 'Bizni qanday topish mumkin',
      '.map-btn': 'Yo‘nalish qurish',
      '.map-card span': 'Yandex Xaritalar',
      '.map-card p': 'Samarqand, Shamsiya ko‘chasi, 23',
      '.map-card em': 'Yo‘nalishni ochish uchun bosing',

      '.footer a': 'Qabulga yozilish'
    },
    placeholders: {
      'input[name="name"]': 'Masalan, Ali',
      'input[name="phone"]': '+998 90 000 00 00',
      'textarea[name="message"]': 'Savolingizni yozing'
    }
  },

  en: {
    htmlLang: 'en',
    title: 'Lucky Smile — Dental clinic in Samarkand | Shamsiya St, 23',
    description: 'Lucky Smile is a dental clinic in Samarkand. Dental treatment, prevention, aesthetic dentistry, professional hygiene, surgery and implantology.',
    texts: {
      '.logo__text small': 'Dental clinic',
      '.nav a:nth-child(1)': 'Services',
      '.nav a:nth-child(2)': 'Prices',
      '.nav a:nth-child(3)': 'Reviews',
      '.nav a:nth-child(4)': 'Hours',
      '.nav a:nth-child(5)': 'Contacts',

      '.hero .badge': 'Dental clinic in Samarkand · rating 5.0',
      '.hero h1': 'Lucky Smile — premium dental care',
      '.hero__content p': 'Comfortable dental treatment, prevention, aesthetic dentistry and attentive care for every patient in a modern clinic in Samarkand.',
      '.hero__actions .btn--primary': 'Book an appointment',
      '.hero__actions .btn--secondary': 'Open in Yandex Maps',
      '.hero__features li:nth-child(1)': 'Samarkand',
      '.hero__features li:nth-child(2)': '5 reviews',
      '.hero__features li:nth-child(3)': 'open until 19:00',

      '.rating-card span': 'Rating on Yandex Maps',
      '.hero__glass p': 'Modern equipment, cleanliness, a cozy atmosphere and a comprehensive approach: from therapy and prevention to aesthetic dentistry.',
      '.stats div:nth-child(1) span': 'reviews',
      '.stats div:nth-child(2) span': 'opening time',
      '.stats div:nth-child(3) span': 'closing time',
      '.stats div:nth-child(4) span': 'days a week',

      '.advantages .section__label': 'Benefits',
      '.advantages h2': 'Attention to every detail',
      '.advantages .section__head p': 'Patients highlight qualified specialists, cleanliness, comfort and attentive service.',

      '#services .section__label': 'Services',
      '#services h2': 'Dentistry for the whole family',
      '#services .section__head p': 'The key dental services patients usually need. We can update this later with the clinic’s exact price list.',

      '#prices .section__label': 'Prices',
      '#prices h2': 'Please confirm prices before your visit',
      '#prices .section__head p': 'The final cost depends on diagnosis, case complexity and the selected treatment plan. The administrator will provide up-to-date information.',

      '#reviews .section__label': 'Reviews',
      '#reviews h2': 'Real patient reviews',
      '#reviews .section__head p': 'Reviews from the Lucky Smile listing on Yandex Maps.',
      '.reviews__action .btn': 'View on Yandex Maps',

      '#schedule .section__label': 'Hours',
      '#schedule h2': 'Working hours',
      '#schedule p': 'The clinic is open Monday to Saturday. Hours may change on holidays — please contact us before your visit.',

      '#appointment .section__label': 'Appointment',
      '#appointment h2': 'Request an appointment',
      '#appointment p': 'A Lucky Smile administrator will contact you, clarify your request and offer a convenient time.',
      '.form button[type="submit"]': 'Send request',

      '#contacts .section__label': 'Contacts',
      '#contacts h2': 'How to find us',
      '.map-btn': 'Get directions',
      '.map-card span': 'Yandex Maps',
      '.map-card p': 'Samarkand, Shamsiya St, 23',
      '.map-card em': 'Click to open directions',

      '.footer a': 'Book an appointment'
    },
    placeholders: {
      'input[name="name"]': 'For example, John',
      'input[name="phone"]': '+998 90 000 00 00',
      'textarea[name="message"]': 'Describe your question'
    }
  }
};

function applyLanguage(lang) {
  const dict = translations[lang] || translations.ru;

  document.documentElement.lang = dict.htmlLang;
  document.title = dict.title;

  const metaDescription = document.querySelector('meta[name="description"]');
  if (metaDescription) {
    metaDescription.setAttribute('content', dict.description);
  }

  Object.entries(dict.texts).forEach(([selector, value]) => {
    const element = document.querySelector(selector);
    if (element) element.textContent = value;
  });

  Object.entries(dict.placeholders).forEach(([selector, value]) => {
    const element = document.querySelector(selector);
    if (element) element.setAttribute('placeholder', value);
  });

  document.querySelectorAll('.lang-switch button').forEach((button) => {
    button.classList.toggle('is-active', button.dataset.lang === lang);
  });

  localStorage.setItem('luckySmileLang', lang);
}

document.querySelectorAll('.lang-switch button').forEach((button) => {
  button.addEventListener('click', () => {
    const lang = button.dataset.lang;

    if (lang === 'ru') {
      window.location.href = '/ru/';
      return;
    }

    window.location.href = `/${lang}/`;
  });
});

function getInitialLanguage() {
  const path = window.location.pathname;

  if (path.startsWith('/ru')) return 'ru';
  if (path.startsWith('/uz')) return 'uz';
  if (path.startsWith('/en')) return 'en';

  return localStorage.getItem('luckySmileLang') || 'ru';
}

applyLanguage(getInitialLanguage());

/**
 * Yandex.Metrika goals
 */
function sendMetrikaGoal(goalName) {
  if (typeof window.ym === 'function') {
    window.ym(113463847, 'reachGoal', goalName);
  }
}

document.querySelectorAll('a[href^="tel:"]').forEach((link) => {
  link.addEventListener('click', () => {
    sendMetrikaGoal('phone_click');
  });
});

document.querySelectorAll('a[href*="yandex.uz/maps"]').forEach((link) => {
  link.addEventListener('click', () => {
    sendMetrikaGoal('map_click');
  });
});

/* ===== Language switch hard routing ===== */
document.querySelectorAll('.lang-switch button').forEach((button) => {
  button.addEventListener('click', () => {
    const lang = button.dataset.lang;
    if (lang === 'ru') window.location.href = '/ru/';
    if (lang === 'uz') window.location.href = '/uz/';
    if (lang === 'en') window.location.href = '/en/';
  });
});
