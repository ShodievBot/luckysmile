// Theme: follows the browser (prefers-color-scheme) until the visitor picks one.
// The initial data-theme is applied by an inline script in <head> to avoid a flash.
const root = document.documentElement;
const darkQuery = window.matchMedia('(prefers-color-scheme: dark)');
function currentTheme() {
  return root.dataset.theme || (darkQuery.matches ? 'dark' : 'light');
}
function syncThemeButtons() {
  const dark = currentTheme() === 'dark';
  document.querySelectorAll('.theme-toggle').forEach((b) => {
    b.setAttribute('aria-pressed', String(dark));
    b.setAttribute('aria-label', dark ? b.dataset.labelLight : b.dataset.labelDark);
    b.title = b.getAttribute('aria-label');
  });
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.content = dark ? '#07191c' : '#f7fbfc';
}
document.querySelectorAll('.theme-toggle').forEach((b) => b.addEventListener('click', () => {
  const next = currentTheme() === 'dark' ? 'light' : 'dark';
  root.dataset.theme = next;
  try { localStorage.setItem('ls-theme', next); } catch (e) {}
  syncThemeButtons();
}));
darkQuery.addEventListener?.('change', syncThemeButtons);
syncThemeButtons();

// Remember the language the visitor picked in the switcher
document.querySelectorAll('[data-set-lang]').forEach((a) => a.addEventListener('click', () => {
  try { localStorage.setItem('ls-lang', a.dataset.setLang); } catch (e) {}
}));

// Mobile menu
const header = document.querySelector('.header');
const burger = document.querySelector('.burger');
burger?.addEventListener('click', () => {
  const open = header.classList.toggle('menu-open');
  burger.setAttribute('aria-expanded', String(open));
});

// Highlight today in schedule
const day = new Date().getDay(); // 0 = Sunday
document.querySelectorAll('.hours li[data-day="' + day + '"]').forEach((li) => li.classList.add('today'));

// Reveal on scroll
const revealEls = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  revealEls.forEach((el) => io.observe(el));
} else {
  revealEls.forEach((el) => el.classList.add('in'));
}

// Yandex.Metrika goal helper (counter loads only on the live domain)
function sendGoal(name) {
  if (typeof window.ym === 'function') window.ym(113463847, 'reachGoal', name);
}
document.querySelectorAll('a[href^="tel:"]').forEach((a) => a.addEventListener('click', () => sendGoal('phone_click')));

// Lead form -> /api/lead (same endpoint as the current site, sends to Telegram).
// Status texts come from data-* attributes so the script works for every language.
const form = document.querySelector('#leadForm');
const statusEl = document.querySelector('#formStatus');
function setStatus(msg, isError = false) {
  if (!statusEl) return;
  statusEl.textContent = msg;
  statusEl.classList.toggle('error', isError);
}
if (form) {
  // Pre-fill from ?doctor= / ?service= links
  const params = new URLSearchParams(location.search);
  const ta = form.querySelector('textarea');
  const pre = params.get('doctor') || params.get('service');
  if (pre && ta) {
    const label = document.querySelector('[data-prefill="' + CSS.escape(pre) + '"]');
    if (label) ta.value = label.dataset.text;
  }
  const svc = params.get('service');
  const select = form.querySelector('select');
  if (svc && select) {
    const opt = select.querySelector('option[data-slug="' + CSS.escape(svc) + '"]');
    if (opt) opt.selected = true;
  }

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const d = form.dataset;
    if (!form.reportValidity()) return;
    const btn = form.querySelector('button[type="submit"]');
    const fd = new FormData(form);
    const payload = {
      name: fd.get('name'),
      phone: fd.get('phone'),
      service: fd.get('service'),
      message: fd.get('message'),
      agree: fd.get('agree') === 'on',
      website: fd.get('website')
    };
    if (location.protocol === 'file:') { setStatus(d.local, true); return; }
    setStatus('');
    btn.disabled = true;
    const label = btn.textContent;
    btn.textContent = d.sending;
    try {
      const res = await fetch('/api/lead', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const result = await res.json();
      if (!res.ok || !result.ok) { setStatus(d.fail, true); return; }
      setStatus(d.ok);
      sendGoal('lead_form_submit');
      form.reset();
    } catch (e) {
      setStatus(d.fail, true);
    } finally {
      btn.disabled = false;
      btn.textContent = label;
    }
  });
}
