const $ = (s, r = document) => r.querySelector(s);
const demo = $('.demo'), video = $('video', demo), call = $('.call', demo);
const buttons = [...demo.querySelectorAll('button')];
const { lang, assets } = demo.dataset;
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const pop = (el, text) => {
  el.textContent = text;
  el.classList.remove('hit'); void el.offsetWidth; el.classList.add('hit');
};

// Нажатие на комбо: голос тренера и видео техники.
let voice;
for (const b of buttons) b.addEventListener('click', () => {
  const k = b.dataset.k;
  buttons.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  pop(call, b.textContent);
  if (voice) voice.pause();
  voice = new Audio(`${assets}${lang}-${k}.mp3`);
  voice.play().catch(() => {});
  video.poster = `${assets}${k}.webp`;
  video.src = `${assets}${k}.mp4`;
  video.play().catch(() => {});
});

if (!calm) {
  // Видео играют только на экране: не тратим трафик и батарею.
  const seen = new IntersectionObserver(list => list.forEach(({ target, isIntersecting }) => {
    if (isIntersecting) target.play().catch(() => {}); else target.pause();
  }), { threshold: 0.25 });
  document.querySelectorAll('video').forEach(v => seen.observe(v));

  // Живой таймер в телефоне на первом экране.
  const clock = $('.clock'), now = $('.now'), names = buttons.map(b => b.textContent);
  let left = 173, n = 0;
  setInterval(() => {
    if (document.hidden) return;
    left = left > 0 ? left - 1 : 180;
    clock.textContent = `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}`;
    if (left % 4 === 0) pop(now, names[++n % names.length]);
  }, 1000);
}

// Выбранный вручную язык запоминаем, чтобы главная не переключала его обратно.
document.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => {
  try { localStorage.setItem('lang', a.lang); } catch (e) {}
}));

// Меню языков: открывается поверх страницы, закрывается по нажатию мимо и по Esc.
const langBtn = document.querySelector('nav button');
const langMenu = langBtn.nextElementSibling;
const showLangs = on => { langMenu.hidden = !on; langBtn.setAttribute('aria-expanded', on); };
langBtn.addEventListener('click', () => showLangs(langMenu.hidden));
document.addEventListener('click', e => { if (!langBtn.parentElement.contains(e.target)) showLangs(false); });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && !langMenu.hidden) { showLangs(false); langBtn.focus(); }
});
