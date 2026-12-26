"""Собирает лендинг Top Round: python3 build.py -> docs/ (её и отдаёт GitHub Pages)."""
import html, json
from pathlib import Path

# --- Настройки -------------------------------------------------------------
SITE = "https://my-dev-track.github.io/top-round/"   # адрес сайта, со слэшем в конце
APP_STORE = "https://apps.apple.com/app/id6757392598"
PLAY = "https://play.google.com/store/apps/details?id=com.devtrack.trigubCoach"
YOUTUBE = "https://www.youtube.com/@Trigub_Coach"
CONTACT = "https://contact-us-dev-track.blogspot.com"
LEGAL = "https://dev-track-platform.web.app/top-round/"
# ---------------------------------------------------------------------------

OUT = Path(__file__).parent / "docs"
PATHS = {"en": "", "ru": "ru/", "uk": "uk/"}
NAMES = {"en": "English", "ru": "Русский", "uk": "Українська"}
KEYS = ["one-two", "left-hook", "liver", "three"]

T = {
"en": dict(
  title="Top Round: Boxing Timer and Combo Coach App",
  desc="Boxing workout app with a voice coach: 65 punch combinations called out loud, round timer, shadow boxing, defense, footwork, heavy bag and Tabata.",
  h1=("Boxing coach", "in your phone"),
  get="Download", on_a="Download on the", on_g="Get it on",
  call_h=("The coach calls.", "You throw."), bag_h=("65 combinations.", "Zero guessing."),
  bag_p="Pick one combo and drill it, or let the coach call random ones. Attack, counter, or both.",
  pause="Pause", exit="Exit", rnd="Round",
  lead="65 combinations called out loud, a round timer, shadow boxing and defense. At home or in the gym.",
  demo_p='Tap a combo. The coach calls it, the boxer shows it.',
  combos=["One-two to head", "Left hook to head", "Left hook to liver", "Three-punch combo to head"],
  train=("Train", "like in the gym"), groups=[
   ("bag", "Combinations", "Punches and series on the bag, called out loud."),
   ("shadow", "Shadow boxing", "With voice prompts, or just the timer."),
   ("power", "Punch power", "Power rounds and endurance intervals."),
   ("rope", "Jump rope", "Sprint, skill and marathon rounds.")],
  extra=[("5","Footwork"),("12","Defense"),("6","Dumbbells"),("7","Tabata")],
  app=("Your corner", "in one app"), shots=[
   ("home","Every workout in one place"),("combo","Build your own rounds"),("levels","From beginner to pro"),("calories","Calories for your goal")],
  levels=("Rounds that match", "your level"), lv_head=["Level", "Rounds, up to", "Round", "Rest"],
  lv=[("Beginner","6","2 min","1 min"),("Intermediate","8","3 min","1 min"),("Pro","12","3 min","1 min")],
  lv_p="Beginners start with single punches. Pros can switch the coach to numbers: 1-2-3 instead of punch names.",
  faq=("Questions", "before the bell"), qa=[
   ("Can I train at home without a heavy bag?", "Yes. Shadow boxing, defense, footwork and Tabata need no bag. Heavy bag rounds are there for when you have one."),
   ("Is it suitable for beginners?", "Yes. The beginner level uses single punches, two-minute rounds and a minute of rest. You can change the level at any time."),
   ("Does it work for southpaws?", "Yes. Choose your stance and the combinations and technique videos follow it."),
   ("Is Top Round free?", "There is a free version. Full access is Top Round PRO: an auto-renewing subscription you can cancel anytime, or a one-time pass."),
   ("Which languages does the coach speak?", "English, Russian and Ukrainian.")],
  end=("Your first round", "starts now"), yt="Watch the coach on YouTube",
  privacy="Privacy policy", terms="Terms of use", contact="Contact",
  note="Top Round is a sports app, not a medical one. Talk to a doctor before you start training.", lang="Language"),
"ru": dict(
  title="Top Round: таймер для бокса и комбинации под голос",
  desc="Приложение для тренировок по боксу: тренер называет 65 комбинаций вслух, таймер раундов, бой с тенью, защита, работа ног, груша и табата.",
  h1=("Тренер по боксу", "в твоём телефоне"),
  get="Скачать", on_a="Загрузите в", on_g="Доступно в",
  call_h=("Тренер называет.", "Ты бьёшь."), bag_h=("65 комбинаций.", "Без раздумий."),
  bag_p="Выбери одно комбо и отрабатывай его или доверься случайному выбору. Атака, контратака или всё вместе.",
  pause="Пауза", exit="Выход", rnd="Раунд",
  lead="65 комбинаций под голос, таймер раундов, бой с тенью и защита. Дома или в зале.",
  demo_p='Нажми на комбо. Тренер назовёт его, боец покажет.',
  combos=["Двойка в голову", "Левый боковой в голову", "Левый в печень", "Тройка в голову"],
  train=("Тренируйся", "как в зале"), groups=[
   ("bag", "Комбинации", "Удары и серии на мешке под голос тренера."),
   ("shadow", "Бой с тенью", "С подсказками тренера или только по таймеру."),
   ("power", "Сила удара", "Силовые раунды и интервалы на выносливость."),
   ("rope", "Скакалка", "Спринт, техника и марафон.")],
  extra=[("5","Футворк"),("12","Защита"),("6","Гантели"),("7","Табата")],
  app=("Твой угол ринга", "в одном приложении"), shots=[
   ("home","Все тренировки в одном месте"),("combo","Собери свои раунды"),("levels","От новичка до профи"),("calories","Калории под твою цель")],
  levels=("Раунды", "под твой уровень"), lv_head=["Уровень", "Раундов, до", "Раунд", "Отдых"],
  lv=[("Начинающий","6","2 мин","1 мин"),("Средний","8","3 мин","1 мин"),("Профи","12","3 мин","1 мин")],
  lv_p="Новички начинают с одиночных ударов. Профи могут включить озвучку цифрами: 1-2-3 вместо названий ударов.",
  faq=("Вопросы", "перед гонгом"), qa=[
   ("Можно тренироваться дома без груши?", "Да. Для боя с тенью, защиты, работы ног и табаты груша не нужна. Раунды на мешке пригодятся, когда он есть."),
   ("Подойдёт ли новичку?", "Да. На начальном уровне удары одиночные, раунды по две минуты и минута отдыха. Уровень можно сменить в любой момент."),
   ("Подходит ли для левшей?", "Да. Выбери стойку, и комбинации с видео техники подстроятся под неё."),
   ("Top Round бесплатный?", "Есть бесплатная версия. Полный доступ даёт Top Round PRO: подписка с автопродлением и отменой в любой момент или разовый пропуск."),
   ("На каких языках говорит тренер?", "На русском, украинском и английском.")],
  end=("Твой первый раунд", "начинается сейчас"), yt="Канал тренера на YouTube",
  privacy="Политика конфиденциальности", terms="Условия использования", contact="Связаться",
  note="Top Round - спортивное приложение, а не медицинское. Перед началом тренировок посоветуйтесь с врачом.", lang="Язык"),
"uk": dict(
  title="Top Round: таймер для боксу та комбінації під голос",
  desc="Застосунок для тренувань з боксу: тренер називає 65 комбінацій уголос, таймер раундів, бій з тінню, захист, робота ніг, груша і табата.",
  h1=("Тренер з боксу", "у твоєму телефоні"),
  get="Завантажити", on_a="Завантажте в", on_g="Доступно в",
  call_h=("Тренер називає.", "Ти б'єш."), bag_h=("65 комбінацій.", "Без роздумів."),
  bag_p="Обери одне комбо і відпрацьовуй його або довірся випадковому вибору. Атака, контратака чи все разом.",
  pause="Пауза", exit="Вихід", rnd="Раунд",
  lead="65 комбінацій під голос, таймер раундів, бій з тінню і захист. Вдома чи в залі.",
  demo_p='Натисни на комбо. Тренер назве його, боєць покаже.',
  combos=["Двійка в голову", "Лівий бічний в голову", "Лівий в печінку", "Трійка в голову"],
  train=("Тренуйся", "як у залі"), groups=[
   ("bag", "Комбінації", "Удари та серії на мішку під голос тренера."),
   ("shadow", "Бій з тінню", "З підказками тренера або лише за таймером."),
   ("power", "Сила удару", "Силові раунди та інтервали на витривалість."),
   ("rope", "Скакалка", "Спринт, техніка і марафон.")],
  extra=[("5","Футворк"),("12","Захист"),("6","Гантелі"),("7","Табата")],
  app=("Твій кут рингу", "в одному застосунку"), shots=[
   ("home","Усі тренування в одному місці"),("combo","Збери свої раунди"),("levels","Від новачка до профі"),("calories","Калорії під твою ціль")],
  levels=("Раунди", "під твій рівень"), lv_head=["Рівень", "Раундів, до", "Раунд", "Відпочинок"],
  lv=[("Початківець","6","2 хв","1 хв"),("Середній","8","3 хв","1 хв"),("Профі","12","3 хв","1 хв")],
  lv_p="Початківці стартують з поодиноких ударів. Профі можуть увімкнути озвучку цифрами: 1-2-3 замість назв ударів.",
  faq=("Запитання", "перед гонгом"), qa=[
   ("Чи можна тренуватися вдома без груші?", "Так. Для бою з тінню, захисту, роботи ніг і табати груша не потрібна. Раунди на мішку стануть у пригоді, коли він є."),
   ("Чи підійде початківцю?", "Так. На початковому рівні удари поодинокі, раунди по дві хвилини і хвилина відпочинку. Рівень можна змінити будь-коли."),
   ("Чи підходить для шульг?", "Так. Обери стійку, і комбінації з відео техніки підлаштуються під неї."),
   ("Top Round безкоштовний?", "Є безкоштовна версія. Повний доступ дає Top Round PRO: підписка з автопоновленням і скасуванням будь-коли або разовий пропуск."),
   ("Якими мовами говорить тренер?", "Українською, російською та англійською.")],
  end=("Твій перший раунд", "починається зараз"), yt="Канал тренера на YouTube",
  privacy="Політика конфіденційності", terms="Умови використання", contact="Зв'язатися",
  note="Top Round - спортивний застосунок, а не медичний. Перед початком тренувань порадьтеся з лікарем.", lang="Мова"),
}
e = html.escape
APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.05 12.54c-.03-2.6 2.12-3.85 2.22-3.91-1.21-1.77-3.09-2.01-3.76-2.04-1.6-.16-3.12.94-3.93.94-.81 0-2.06-.92-3.39-.89-1.74.03-3.35 1.01-4.25 2.57-1.81 3.14-.46 7.79 1.3 10.34.86 1.25 1.89 2.65 3.24 2.6 1.3-.05 1.79-.84 3.36-.84s2.01.84 3.39.81c1.4-.02 2.29-1.27 3.14-2.53.99-1.45 1.4-2.85 1.42-2.93-.03-.01-2.72-1.04-2.74-4.12zM14.46 4.9c.72-.87 1.2-2.08 1.07-3.28-1.03.04-2.28.69-3.02 1.55-.66.77-1.24 2-1.09 3.17 1.15.09 2.33-.58 3.04-1.44z"/></svg>'
GPLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#00d2ff" d="M3.6 1.9c-.3.3-.4.7-.4 1.2v17.8c0 .5.1.9.4 1.2L13.4 12z"/><path fill="#00f076" d="M16.7 8.7 5.2 2.1c-.6-.4-1.2-.4-1.6-.2L13.4 12z"/><path fill="#ff3a44" d="M3.6 22.1c.4.2 1 .2 1.6-.2l11.5-6.6L13.4 12z"/><path fill="#ffd500" d="m20.6 10.9-3.9-2.2L13.4 12l3.3 3.3 3.9-2.2c1.1-.6 1.1-1.6 0-2.2z"/></svg>'
ROPES = '<svg class="ropes" viewBox="0 0 1440 300" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30Q720 90 1440 30"/><path d="M0 130Q720 190 1440 130"/><path d="M0 230Q720 290 1440 230"/></svg>'

def stores(t):
    return (f'<div class="stores"><a class="store" href="{APP_STORE}">{APPLE}<span><small>{t["on_a"]}</small>App Store</span></a>'
            f'<a class="store" href="{PLAY}">{GPLAY}<span><small>{t["on_g"]}</small>Google Play</span></a></div>')

def two(pair, tag="h2"):
    """Заголовок в две строки: белая и неоновая, как на скриншотах."""
    return f"<{tag}>{e(pair[0])} <b>{e(pair[1])}</b></{tag}>"

# Только на главной: язык телефона, если человек не выбрал язык сам. Прямые ссылки на /ru/ и /uk/ не трогаем.
AUTO_LANG = """<script>(function(){var s;try{s=localStorage.getItem("lang")}catch(e){}
var l=s||(navigator.languages||[navigator.language]).map(function(x){return x.slice(0,2).toLowerCase()}).find(function(x){return/^(en|ru|uk)$/.test(x)});
if(l==="ru"||l==="uk")location.replace(l+"/"+location.search+location.hash)})()</script>
"""

def page(l):
    t, up = T[l], "../" if PATHS[l] else ""
    a, url, lp = up + "assets/", SITE + PATHS[l], PATHS[l]
    app = {"@type": "MobileApplication", "name": "Top Round", "url": url, "description": t["desc"], "inLanguage": l,
           "operatingSystem": "iOS, Android", "applicationCategory": "HealthApplication", "image": SITE + "assets/icon.png",
           "screenshot": [f"{SITE}assets/{l}-screen-{k}.webp" for k, _ in t["shots"]], "installUrl": [APP_STORE, PLAY]}
    faq = {"@type": "FAQPage", "inLanguage": l, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in t["qa"]]}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [app, faq]}, ensure_ascii=False).replace("<", "\\u003c")
    alts = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{p}">' for k, p in PATHS.items())
    langs = "".join(f'<a href="{up}{p or ("./" if not up else "")}" hreflang="{k}" lang="{k}" aria-label="{NAMES[k]}"{" aria-current=page" if k == l else ""}>{dict(en="EN", ru="RU", uk="UA")[k]}</a>' for k, p in PATHS.items())
    btns = "".join(f'<li><button type="button" data-k="{k}" aria-pressed="{"true" if k == KEYS[0] else "false"}"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 4.5v15l12-7.5z"/></svg>{e(n)}</button></li>' for k, n in zip(KEYS, t["combos"]))
    clips = "".join(f'<article class="clip"><video class="loop" src="{a}gym-{k}.mp4" poster="{a}gym-{k}.webp" width="1280" height="720" muted loop playsinline preload="none" aria-hidden="true"></video><div><h3>{e(n)}</h3><p>{e(p)}</p></div></article>' for k, n, p in t["groups"])
    extra = "".join(f'<li><img src="{a}neon-{k}.webp" alt="" width="800" height="446" loading="lazy"><h3>{e(n)}</h3></li>' for k, n in t["extra"])
    shots = "".join(f'<figure><div class="phone"><img src="{a}{l}-screen-{k}.webp" alt="Top Round: {e(n)}" width="640" height="1391" loading="lazy"></div><figcaption>{e(n)}</figcaption></figure>' for k, n in t["shots"])
    rows = "".join("<tr><th scope=row>" + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in t["lv"])
    qa = "".join(f"<details><summary>{e(q)}</summary><p>{e(x)}</p></details>" for q, x in t["qa"])
    bag = "".join(f'<img src="{a}neon-bag-{i}.webp" alt="" width="800" height="446" loading="lazy">' for i in (1, 4))
    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{"" if PATHS[l] else AUTO_LANG}<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta name="theme-color" content="#01070b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Top Round">
<meta property="og:locale" content="{dict(en="en_US", ru="ru_RU", uk="uk_UA")[l]}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/og-{l}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{a}icon.png">
<link rel="apple-touch-icon" href="{a}icon.png">
<link rel="preload" href="{a}russo-one.ttf" as="font" type="font/ttf" crossorigin>
<link rel="preload" href="{a}coach.webp" as="image">
<link rel="stylesheet" href="{a}style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header><a class="brand" href="./"><img src="{a}icon.png" alt="" width="40" height="40">Top Round</a><nav aria-label="{t["lang"]}">{langs}</nav><a class="get" href="#get">{t["get"]}</a></header>
<div class="hero">
<img class="arena" src="{a}arena.webp" alt="" width="1152" height="768">
{ROPES}
<img class="coach" src="{a}coach.webp" alt="" width="1200" height="1389" fetchpriority="high">
<div class="intro">{two(t["h1"], "h1")}<p class="lead">{e(t["lead"])}</p>{stores(t)}</div>
<div class="phone timer" aria-hidden="true"><div class="screen"><p class="rd">01<small>/12</small></p><p class="now">{e(t["combos"][0])}</p><p class="clock">2:53</p><p class="keys"><span>{t["pause"]}</span><span>{t["exit"]}</span></p></div></div>
</div>
<main>
<section class="demo" data-lang="{l}" data-assets="{a}">
<div class="ring"><video src="{a}one-two.mp4" poster="{a}one-two.webp" width="540" height="960" muted playsinline preload="metadata" aria-hidden="true"></video><p class="call" aria-live="polite">{e(t["combos"][0])}</p></div>
<div>{two(t["call_h"])}<p class="sub">{e(t["demo_p"])}</p><ul class="combos">{btns}</ul></div>
</section>
<section class="bag"><div>{two(t["bag_h"])}<p class="sub">{e(t["bag_p"])}</p></div><div class="puncher" aria-hidden="true">{bag}</div></section>
<section class="train">{two(t["train"])}<div class="clips">{clips}</div><ul class="extra">{extra}</ul></section>
<section class="app">{two(t["app"])}<div class="shots" tabindex="0">{shots}</div></section>
<section class="levels"><div>{two(t["levels"])}<p class="sub">{t["lv_p"]}</p></div>
<table><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in t["lv_head"])}</tr></thead><tbody>{rows}</tbody></table></section>
<section class="faq">{two(t["faq"])}<div>{qa}</div></section>
</main>
<section class="end" id="get"><img class="arena" src="{a}arena.webp" alt="" width="1152" height="768" loading="lazy">{two(t["end"])}{stores(t)}<p><a href="{YOUTUBE}">{t["yt"]}</a></p></section>
<footer><p>{t["note"]}</p><p class="links"><a href="{LEGAL}privacy/{lp}">{t["privacy"]}</a><a href="{LEGAL}terms/{lp}">{t["terms"]}</a><a href="{CONTACT}">{t["contact"]}</a></p></footer>
<script src="{a}demo.js" defer></script>
</body>
</html>
'''

for l, p in PATHS.items():
    (OUT / p).mkdir(parents=True, exist_ok=True)
    (OUT / p / "index.html").write_text(page(l), encoding="utf-8")
links = "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{SITE}{p}"/>' for k, p in PATHS.items())
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + "".join(f"<url><loc>{SITE}{p}</loc>{links}</url>\n" for p in PATHS.values()) + "</urlset>\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
(OUT / ".nojekyll").touch()
