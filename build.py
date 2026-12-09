#!/usr/bin/env python3
"""Builds the static CEA site: shared header/footer + page bodies -> dist/."""
import os, shutil, pathlib

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT / os.environ.get("OUT", "dist")

NAV = [
    ("index.html", "Нүүр"),
    ("about.html", "Бидний тухай"),
    ("station.html", "Станцын тухай"),
    ("sustainability.html", "Тогтвортой хөгжил"),
    ("procurement.html", "Худалдан авалт"),
    ("news.html", "Мэдээ"),
    ("careers.html", "Ажлын байр"),
    ("contact.html", "Холбоо барих"),
]

SUBNAV = {"about.html": [("structure.html", "Бүтэц, хаяг"), ("iso.html", "ISO стандарт")]}

NAV_EN = [
    ("index.html", "Home"),
    ("about.html", "About Us"),
    ("station.html", "Wind Farm"),
    ("sustainability.html", "Sustainability"),
    ("procurement.html", "Procurement"),
    ("news.html", "News"),
    ("careers.html", "Careers"),
    ("contact.html", "Contact"),
]
SUBNAV_EN = {"about.html": [("structure.html", "Structure & Address"), ("iso.html", "ISO Standards")]}

T = {
    "mn": dict(skip="Үндсэн агуулга руу шилжих", home_aria="Клин Энержи Ази – Нүүр хуудас", nav_aria="Үндсэн цэс", partner="Хамтран ажиллах",
               menu_open="Цэс нээх", submenu="дэд цэс", intro="Компанийн танилцуулга", home="Нүүр",
               switch_label="EN", switch_title="English version", switch_lang="en"),
    "en": dict(skip="Skip to main content", home_aria="Clean Energy Asia – Home", nav_aria="Main menu", partner="Partner with Us",
               menu_open="Open menu", submenu="submenu", intro="Company Overview", home="Home",
               switch_label="МН", switch_title="Монгол хувилбар", switch_lang="mn"),
}

ARROW = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="13 6 19 12 13 18"/></svg>'

TURBINES = '''<svg aria-hidden="true" viewBox="0 0 1440 800" preserveAspectRatio="xMidYMax slice">
<rect width="1440" height="800" fill="#0E3B49"/>
<circle cx="1120" cy="600" r="160" fill="#1B5466"/>
<rect y="680" width="1440" height="120" fill="#0B1F24"/>
<g stroke="#3F7584" stroke-width="6" stroke-linecap="round"><line x1="980" y1="260" x2="980" y2="680"/><line x1="1240" y1="350" x2="1240" y2="680"/><line x1="770" y1="420" x2="770" y2="680"/></g>
<g class="rotor" style="transform-origin:980px 260px" stroke="#6FA3B0" stroke-width="7" stroke-linecap="round"><line x1="980" y1="260" x2="980" y2="105"/><line x1="980" y1="260" x2="1114" y2="337"/><line x1="980" y1="260" x2="846" y2="337"/></g>
<g class="rotor slow" style="transform-origin:1240px 350px" stroke="#5A8F9D" stroke-width="5" stroke-linecap="round"><line x1="1240" y1="350" x2="1240" y2="243"/><line x1="1240" y1="350" x2="1333" y2="403"/><line x1="1240" y1="350" x2="1147" y2="403"/></g>
<g class="rotor fast" style="transform-origin:770px 420px" stroke="#4E8291" stroke-width="4" stroke-linecap="round"><line x1="770" y1="420" x2="770" y2="338"/><line x1="770" y1="420" x2="841" y2="461"/><line x1="770" y1="420" x2="699" y2="461"/></g>
<circle cx="980" cy="260" r="9" fill="#C8F31D"/><circle cx="1240" cy="350" r="7" fill="#C8F31D"/><circle cx="770" cy="420" r="6" fill="#C8F31D"/>
</svg>'''

DECO = '''<svg class="deco" aria-hidden="true" viewBox="0 0 400 400" fill="none" stroke="#2E5562" stroke-width="6" stroke-linecap="round"><line x1="200" y1="160" x2="200" y2="400"/><g class="rotor slow" style="transform-origin:200px 160px"><line x1="200" y1="160" x2="200" y2="20"/><line x1="200" y1="160" x2="321" y2="230"/><line x1="200" y1="160" x2="79" y2="230"/></g><circle cx="200" cy="160" r="10" fill="#C8F31D" stroke="none"/></svg>'''


def img(src, alt, cls=""):
    return f'<img src="images/{src}" alt="{alt}" loading="lazy" data-fallback class="{cls}">'


def header(active, lang="mn"):
    t = T[lang]
    nav, subnav = (NAV, SUBNAV) if lang == "mn" else (NAV_EN, SUBNAV_EN)
    _n = "" if active == "index.html" else active[:-5]
    switch_href = ("/en/" + _n) if lang == "mn" else ("/" + _n)
    def a(href, label, cls=""):
        cur = ' aria-current="page"' if href == active else ""
        return f'<a href="{href}"{cur}{cls}>{label}</a>'
    parts = []
    for href, label in nav[1:]:
        if href in subnav:
            group = [href] + [h for h, _ in subnav[href]]
            on = " is-active" if active in group else ""
            sub = "".join(a(h, l, ' class="sub"') for h, l in subnav[href])
            parts.append(f'<div class="nav-group{on}">{a(href, label)}<button class="sub-toggle" type="button" aria-expanded="false" aria-label="{label} {t['submenu']}"><svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><polyline points="6 9 12 15 18 9"/></svg></button><div class="submenu">{a(href, t["intro"], ' class="sub"')}{sub}</div></div>')
        else:
            parts.append(a(href, label))
    links = "\n".join(parts)
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="{t['home_aria']}">
      <img src="images/logo.gif" alt="" width="44" height="44" data-fallback>
      <span class="brand-name">CLEAN ENERGY ASIA</span>
    </a>
    <nav id="main-nav" class="main-nav" aria-label="{t['nav_aria']}">
      {links}
      <a class="lang-switch lang-mobile" href="{switch_href}" hreflang="{t['switch_lang']}" lang="{t['switch_lang']}" title="{t['switch_title']}">{t['switch_title']}</a>
      <a class="btn btn-lime nav-cta-mobile" href="partnership.html">{t["partner"]}</a>
    </nav>
    <div class="header-cta">
      <a class="lang-switch" href="{switch_href}" hreflang="{t['switch_lang']}" lang="{t['switch_lang']}" title="{t['switch_title']}" aria-label="{t['switch_title']}">{t['switch_label']}</a>
      <a class="btn btn-lime" href="partnership.html">{t["partner"]}</a>
      <button class="menu-toggle" type="button" aria-controls="main-nav" aria-expanded="false" aria-label="{t['menu_open']}">
        <svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg>
      </button>
    </div>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <span class="brand-name" style="color:#fff;font-size:20px">CLEAN ENERGY ASIA</span>
        <p>Сөүлийн гудамж 21, Найман зовхис барилга, 10-р давхар<br>Сүхбаатар дүүрэг, 1-р хороо, Улаанбаатар 14251</p>
        <p>Утас: <a href="tel:+97670003183">(976) 7000-3183</a><br>И-мэйл: <a href="mailto:info@cea.mn">info@cea.mn</a></p>
      </div>
      <nav class="footer-nav" aria-label="Доод цэс">
        <a href="about.html">Бидний тухай</a>
        <a href="station.html">Станцын тухай</a>
        <a href="sustainability.html">Тогтвортой хөгжил</a>
        <a href="procurement.html">Худалдан авах ажиллагаа</a>
        <a href="news.html">Мэдээ</a>
        <a href="careers.html">Ажлын байр</a>
        <a href="partnership.html">Хамтран ажиллах</a>
        <a href="contact.html">Холбоо барих</a>
        <a href="contact.html#feedback">Санал хүсэлт</a>
      </nav>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Клин Энержи Ази ХХК. Бүх эрх хуулиар хамгаалагдсан.</span>
      <div class="social">
        <a href="https://www.facebook.com/TsetsiiWindFarm" aria-label="Facebook – Цэций салхин парк">
          <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>
        </a>
      </div>
    </div>
  </div>
</footer>'''


FOOTER_EN = f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <span class="brand-name" style="color:#fff;font-size:20px">CLEAN ENERGY ASIA</span>
        <p>10th Floor, Naiman Zovkhis Building, 21 Seoul Street<br>Sukhbaatar District, 1st Khoroo, Ulaanbaatar 14251</p>
        <p>Phone: <a href="tel:+97670003183">(976) 7000-3183</a><br>Email: <a href="mailto:info@cea.mn">info@cea.mn</a></p>
      </div>
      <nav class="footer-nav" aria-label="Footer menu">
        <a href="about.html">About Us</a>
        <a href="station.html">Wind Farm</a>
        <a href="sustainability.html">Sustainability</a>
        <a href="procurement.html">Procurement</a>
        <a href="news.html">News</a>
        <a href="careers.html">Careers</a>
        <a href="partnership.html">Partnership</a>
        <a href="contact.html">Contact</a>
        <a href="contact.html#feedback">Feedback</a>
      </nav>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Clean Energy Asia LLC. All rights reserved.</span>
      <div class="social">
        <a href="https://www.facebook.com/TsetsiiWindFarm" aria-label="Facebook – Tsetsii Wind Farm">
          <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>
        </a>
      </div>
    </div>
  </div>
</footer>'''


def page(filename, title, description, body, lang="mn"):
    extra = ('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>\n<script src="assets/turbines3d.js"></script>\n') if filename == "index.html" else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}" class="no-js" data-base="/">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="alternate" hreflang="mn" href="https://cea.mn/{filename}">
<link rel="alternate" hreflang="en" href="https://cea.mn/en/{filename}">
<meta property="og:image" content="images/hero.jpg">
<link rel="icon" href="images/logo.gif">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Oswald:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
{header(filename, lang)}
<main id="main">
{body}
</main>
{FOOTER if lang == "mn" else FOOTER_EN}
<script src="assets/main.js"></script>
{extra}</body>
</html>
'''


def page_hero(eyebrow, h1, lead="", lang="mn"):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<section class="page-hero">
  <div class="container">
    {DECO}
    <p class="breadcrumb"><a href="index.html">{T[lang]["home"]}</a> / {eyebrow}</p>
    <h1>{h1}</h1>
    {lead_html}
  </div>
</section>'''


def cta_pair(lang="mn"):
    if lang == "en":
        return f'''<section class="section-tight">
  <div class="container cta-pair">
    <div class="cta cta-teal reveal">
      <h2>Job Vacancies</h2>
      <p>Join us in Mongolia's renewable energy sector.</p>
      <a class="btn btn-white" href="careers.html">View vacancies {ARROW}</a>
    </div>
    <div class="cta cta-lime reveal">
      <h2>Have a question?</h2>
      <p>Get in touch with our team.</p>
      <a class="btn btn-dark" href="contact.html">Contact us {ARROW}</a>
    </div>
  </div>
</section>'''
    return f'''<section class="section-tight">
  <div class="container cta-pair">
    <div class="cta cta-teal reveal">
      <h2>Нээлттэй ажлын байр</h2>
      <p>Монголын сэргээгдэх эрчим хүчний салбарт бидэнтэй хамт ажиллаарай.</p>
      <a class="btn btn-white" href="careers.html">Ажлын байр харах {ARROW}</a>
    </div>
    <div class="cta cta-lime reveal">
      <h2>Асуулт байна уу?</h2>
      <p>Бидэнтэй холбогдоорой. 24 цагийн дотор хариу өгнө.</p>
      <a class="btn btn-dark" href="contact.html">Холбоо барих {ARROW}</a>
    </div>
  </div>
</section>'''


# ---------------- Shared data ----------------
NEWS = [
    # (date, category, title, summary, image)
    ("2026.02.25", "community", "Цагаан сарын дэмжлэг үзүүллээ", "Нутгийн 70-аас дээш насны ахмад настантай 50 өрхөд баярын дэмжлэг үзүүлэв.", "news-elders.jpg"),
    ("2025.09.15", "community", "Сургалтын төлбөрийн тэтгэлэг олголоо", "Цогтцэций сумын сурлагаар тэргүүлэгч таван оюутанд 2025–2026 оны хичээлийн жилийн тэтгэлэг олгов.", "news-scholarship.jpg"),
    ("2025.06", "company", "Японы талын хөрөнгө оруулагчид ирлээ", "Хөрөнгө оруулагч захирлууд Цэций салхин паркийн үйл ажиллагаатай танилцаж, хамтын ажиллагааны талаар ярилцав.", "news-investors.jpg"),
    ("2025.05.19", "safety", "Диспетчерийн төвийн хяналтаар 99% үнэлгээ авлаа", "Алсын зайн хяналт шалгалтаар станцын эрсдэлийг бага гэж үнэлж, нийт үнэлгээ 99% гарав.", "nacelle.jpg"),
    ("2025.05.08", "company", "Ажилтнуудын тасралтгүй сургалт", "4–5-р сард 40 ажилтан зургаан төрлийн сургалтад хамрагдав.", "news-training.jpg"),
    ("2025.05.08", "community", "Нүүдэлчин шувуудын өдөр 2025", "Сурагчид сургалт, шувуу ажиглах аялалд оролцож, зургийн уралдаанд 61 бүтээл ирүүлэв.", "news-birds.jpg"),
    ("2025.04.25", "community", "Хаврын мод тарих өдөр", "Үндэсний мод тарих өдөрт нэгдэж, орон нутгийн цэцэрлэгт хүрээлэнд мод тарив.", "news-trees.jpg"),
    ("2025", "company", "Үйлдвэрлэлийн төлөвлөгөөг 111.6%-иар биелүүллээ", "2024 онд ослын тохиолдолгүй ажиллаж, 184.4 сая кВт·ц цахилгаан нийлүүлэв.", "turbines-desert.jpg"),
    ("2024.12.26", "safety", "Аюулгүй, эрүүл ажлын байрны шагнал", "Хөдөлмөрийн яамнаас ажлын байрны эрүүл мэнд, аюулгүй байдлын үндэсний шагнал хүртэв.", "news-safety-award.jpg"),
    ("2024.12.04", "safety", "ISO гэрчилгээгээ дахин баталгаажууллаа", "ISO 9001, 45001, 14001 стандартын давтан баталгаажуулалтын аудитыг амжилттай давав.", "iso4.jpg"),
]
CAT = {"company": "Компани", "community": "Орон нутаг", "safety": "Аюулгүй ажиллагаа"}


def news_card(n):
    date, cat, title, summary, image = n
    return f'''<a class="news-card reveal" href="news.html" data-news-cat="{cat}">
      <div class="media">{img(image, "")}</div>
      <div class="news-body">
        <div class="news-meta">{CAT[cat]} <time>{date}</time></div>
        <h3 class="h3">{title}</h3>
        <p>{summary}</p>
      </div>
    </a>'''


# ---------------- Pages ----------------
PAGES = {}

ticker_items = "".join(
    f'<a href="news.html">{n[2]} <span>| {n[0]}</span></a>' for n in NEWS[:5]
)

PLUS = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>'

FAQ = [
    ("Цэций салхин цахилгаан станц хаана байрладаг вэ?", "Өмнөговь аймгийн Цогтцэций сумын төвөөс өмнө зүгт 22 км, Улаанбаатар хотоос өмнө зүгт ойролцоогоор 542 км-т байрладаг."),
    ("Станц хэдэн турбинтэй, хүчин чадал нь хэд вэ?", "Данийн Vestas компанийн V110-2.0 МВт загварын 25 турбинтэй, нийт суурилагдсан хүчин чадал нь 50 МВт."),
    ("Цахилгааныг сүлжээнд хэрхэн нийлүүлдэг вэ?", "110 кВ-ын хос хэлхээт агаарын шугамаар Таван толгойн дэд станцад нийлүүлж, Төвийн эрчим хүчний нэгдсэн сүлжээнд зэрэгцээ ажилладаг."),
    ("Компанийг хэн үүсгэн байгуулсан бэ?", "2012 онд “Ньюком” ХХК (51%), “Эс Би Энержи Корп” (49%) хамтран үүсгэн байгуулсан."),
    ("Нийлүүлэгчээр хэрхэн бүртгүүлэх вэ?", "Холбоо барих хуудасны маягтаар “Нийлүүлэгчээр бүртгүүлэх” сэдвийг сонгон илгээх, эсвэл info@cea.mn хаягаар холбогдоно уу."),
]

def faq_html():
    return "".join(f'<details><summary>{q}<span class="pm">{PLUS}</span></summary><p>{a}</p></details>' for q, a in FAQ)

SCENE_SVG = TURBINES.replace('<svg ', '<svg class="scene" ', 1)

PAGES["index.html"] = ("Клин Энержи Ази ХХК – Цэций салхин цахилгаан станц",
"Клин Энержи Ази ХХК нь Өмнөговь аймгийн Цэций салхин цахилгаан станцыг ажиллуулдаг. Бид Монголын салхиар баялаг бүтээнэ.",
f'''<section class="hero" data-slider>
  <div class="hero-media">
    <div class="hero-photo"></div>
  </div>
  <button class="hero-play" type="button" aria-label="Слайдыг зогсоох" aria-pressed="false">
    <svg class="i-pause" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4" height="14"/><rect x="14" y="5" width="4" height="14"/></svg>
    <svg class="i-play" aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" style="display:none"><path d="M8 5v14l11-7z"/></svg>
  </button>
  <div class="hero-stats-col" aria-label="Гол үзүүлэлт">
    <div class="hs"><span>Суурилагдсан хүчин чадал</span><strong>50 МВт</strong></div>
    <div class="hs"><span>Салхин турбин</span><strong>25</strong></div>
    <div class="hs"><span>Хөрөнгө оруулалт</span><strong>$130 сая</strong></div>
  </div>
  <a class="scroll-cue" href="#about-home"><i></i>Доош гүйлгэх</a>
  <div class="container hero-inner">
    <div class="slides" aria-live="polite">
      <div class="slide active" id="slide-1">
        <div class="slide-text">
          <p class="eyebrow" style="color:#C8F31D;margin-bottom:14px">Клин Энержи Ази ХХК</p>
          <h1 class="words">Монголын салхины эрчим</h1>
          <p>Бид Монголын салхиар баялаг бүтээж, Говийн бүсийн анхны салхин цахилгаан станцыг ажиллуулж байна.</p>
        </div>
        <div class="hero-actions"><a class="btn btn-lime" href="about.html">Бидний тухай {ARROW}</a><a class="btn btn-ghost" href="station.html">Станцтай танилцах</a></div>
      </div>
      <div class="slide" id="slide-2" aria-hidden="true">
        <div class="slide-text">
          <p class="eyebrow" style="color:#C8F31D;margin-bottom:14px">Цэций салхин цахилгаан станц</p>
          <h2 class="slide-title words">50 МВт цэвэр эрчим хүч</h2>
          <p>25 салхин турбин Төвийн эрчим хүчний нэгдсэн сүлжээнд тасралтгүй цахилгаан нийлүүлдэг.</p>
        </div>
        <div class="hero-actions"><a class="btn btn-lime" href="station.html" tabindex="-1">Станцтай танилцах {ARROW}</a></div>
      </div>
      <div class="slide" id="slide-3" aria-hidden="true">
        <div class="slide-text">
          <p class="eyebrow" style="color:#C8F31D;margin-bottom:14px">Тогтвортой хөгжил</p>
          <h2 class="slide-title words">Ирээдүйн төлөөх эрчим хүч</h2>
          <p>ISO 9001, 14001, 45001 стандартаар баталгаажсан нэгдсэн удирдлагын тогтолцоотой ажилладаг.</p>
        </div>
        <div class="hero-actions"><a class="btn btn-lime" href="sustainability.html" tabindex="-1">Дэлгэрэнгүй {ARROW}</a></div>
      </div>
    </div>
    <div class="slide-nav" role="group" aria-label="Слайд сонгох">
      <button class="slide-tab active" type="button" data-slide="0" aria-controls="slide-1" aria-current="true"><span class="bar"></span>Бидний тухай</button>
      <button class="slide-tab" type="button" data-slide="1" aria-controls="slide-2"><span class="bar"></span>Цэций салхин парк</button>
      <button class="slide-tab" type="button" data-slide="2" aria-controls="slide-3"><span class="bar"></span>Тогтвортой хөгжил</button>
    </div>
  </div>
</section>

<section class="section" id="about-home">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Бидний тухай</span>
      <h2 class="h2 reveal">Монголын салхийг <em>цэвэр эрчим хүч</em> болгоно</h2>
    </div>
    <div class="about-split">
      <div class="about-photo reveal">
        {SCENE_SVG}
        <div class="media">{img("station-team.jpg", "Цэций салхин цахилгаан станц")}</div>
        <div class="float-stat"><strong>111.6%</strong><span>2024 оны үйлдвэрлэлийн төлөвлөгөөний биелэлт</span></div>
      </div>
      <div class="about-text reveal">
        <p class="lead">2012 онд “Ньюком” ХХК (51%), “Эс Би Энержи Корп” (49%) хамтран үүсгэн байгуулсан. 2017 онд Говийн бүсийн анхны салхин цахилгаан станцыг ашиглалтад оруулж, Монголд сэргээгдэх эрчим хүчний олон улсын шилдэг туршлагыг нутагшуулж байна.</p>
        <ul class="check-list">
          <li>130 сая ам.долларын хөрөнгө оруулалт, EBRD ба JICA-ийн санхүүжилт</li>
          <li>Барилгын үеэр 300 гаруй ажлын байр</li>
          <li>ISO 9001, 14001, 45001 нэгдсэн гэрчилгээ</li>
        </ul>
        <div><a class="btn btn-dark" href="about.html">Дэлгэрэнгүй {ARROW}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Бидний үр дүн</span>
      <h2 class="h2 reveal">Хэмжигдэхүйц, <em>бодит</em> үр дүн</h2>
    </div>
    <div class="globe-wrap reveal">
      <canvas id="globe" aria-hidden="true"></canvas>
      <div class="gcard g1"><strong>50 МВт</strong><span>Суурилагдсан хүчин чадал</span></div>
      <div class="gcard g2"><strong>184.4 сая</strong><span>кВт·ц цахилгаан, 2024 онд</span></div>
      <div class="gcard g3"><strong>0</strong><span>Ослын тохиолдол, 2024 онд</span></div>
      <div class="gcard g4"><strong>99%</strong><span>Диспетчерийн хяналтын үнэлгээ, 2025</span></div>
    </div>
    <p class="tagline reveal"><b>Аюулгүй.</b> Цэвэр. Тогтвортой.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Яагаад CEA гэж</span>
      <h2 class="h2 reveal">Хариуцлагатай, <em>тогтвортой</em> эрчим хүч</h2>
    </div>
    <div class="stack-cards">
      <article class="scard">
        <div class="scard-body"><span class="n">01</span><p class="kicker">Чанар ба стандарт</p><h3>Нэгдсэн удирдлагын тогтолцоо</h3><p>2024 оноос ISO 9001, 14001, 45001 стандартын нэгдсэн удирдлагын тогтолцоог нэвтрүүлж, жил бүр баталгаажуулж байна.</p></div>
        <div class="media">{img("g-team.jpg", "Клин Энержи Ази-ийн баг")}</div>
      </article>
      <article class="scard">
        <div class="scard-body"><span class="n">02</span><p class="kicker">Аюулгүй ажиллагаа</p><h3>Аюулгүй байдал нэгдүгээрт</h3><p>Аюулгүй, эрүүл ажлын байрны үндэсний шагналыг 2024 онд хүртсэн бөгөөд осол, зөрчлөөс урьдчилан сэргийлэхийг эрхэмлэдэг.</p></div>
        <div class="media">{img("g-orange.jpg", "Аюулгүй ажиллагааны хувцастай ажилтнууд")}</div>
      </article>
      <article class="scard">
        <div class="scard-body"><span class="n">03</span><p class="kicker">Байгаль орчин</p><h3>Говийн байгальд ээлтэй</h3><p>Биологийн олон янз байдал, бэлчээрийн хяналт хийж, байгаль орчны үнэлгээгээ 5 жил тутам шинэчилдэг.</p></div>
        <div class="media">{img("green.jpg", "")}</div>
      </article>
      <article class="scard">
        <div class="scard-body"><span class="n">04</span><p class="kicker">Орон нутаг</p><h3>Цогтцэций сумтай хамт</h3><p>Оюутны тэтгэлэг, ахмадын дэмжлэг, малчдад тэжээлийн тусламж зэргээр орон нутгийн хөгжилд тогтмол хувь нэмэр оруулдаг.</p></div>
        <div class="media">{img("news-scholarship.jpg", "")}</div>
      </article>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Мэдээ</span>
      <div class="reveal" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap"><h2 class="h2">Шинэ <em>мэдээ</em></h2><a class="btn btn-dark" href="news.html">Бүх мэдээ {ARROW}</a></div>
    </div>
    <div class="grid-3">
      <!--NEWS_MN_HOME-->
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Түгээмэл асуулт</span>
      <h2 class="h2 reveal">Асуулт <em>хариулт</em></h2>
    </div>
    <div class="faq-grid">
      <div class="faq reveal">{faq_html()}</div>
      <div class="mosaic reveal" aria-hidden="true">
        <div class="media tall">{img("station-team.jpg", "")}</div>
        <div class="media">{img("turbines-desert.jpg", "")}</div>
        <div class="media">{img("nacelle.jpg", "")}</div>
        <div class="media wide">{img("powerlines.jpg", "", "pos-lines")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="final-cta reveal">
      {TURBINES}
      <h2 class="words">Монголын ирээдүйг салхиар хамтдаа бүтээе</h2>
      <p>Хамтын ажиллагаа, нийлүүлэлт, ажлын байрны талаар бидэнтэй холбогдоорой.</p>
      <div style="display:flex;gap:14px;justify-content:center;flex-wrap:wrap"><a class="btn btn-lime" href="partnership.html">Хамтран ажиллах {ARROW}</a><a class="btn btn-ghost" href="contact.html">Холбоо барих</a></div>
    </div>
  </div>
</section>''')


PAGES["about.html"] = ("Бидний тухай – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн танилцуулга, алсын хараа, эрхэм зорилго, үнэт зүйлс, түүхэн замнал.",
f'''{page_hero("Бидний тухай", "Монголын салхиар <span style=\"color:#C8F31D\">баялаг бүтээнэ</span>", "Бид Өмнөговь аймагт байрлах Цэций салхин цахилгаан станцыг ажиллуулж, Монголд сэргээгдэх эрчим хүчний олон улсын шилдэг туршлагыг нутагшуулж байна.")}

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Компанийн <em>танилцуулга</em></h2>
      <p class="lead reveal">Цэций салхин паркийн 130 сая ам.долларын санхүүжилтийн 30 орчим хувийг хувьцаа эзэмшигчид, 70 орчим хувийг Европын сэргээн босголт, хөгжлийн банк (EBRD) болон Японы олон улсын хамтын ажиллагааны агентлаг (JICA)-ийн зээлээр бүрдүүлсэн. Барилгын ажлын үеэр 300 гаруй ажлын байр бий болгосон. Энэ нь JICA-аас сэргээгдэх эрчим хүчний салбарт хувийн хэвшлийн төслийг санхүүжүүлсэн, мөн EBRD-тэй хамтран санхүүжүүлсэн анхны төсөл юм.</p>
    </div>
    <div class="stats light reveal">
      <div class="stat"><strong>$130 <small>сая</small></strong><span>Хөрөнгө оруулалт</span></div>
      <div class="stat"><strong>300<small>+</small></strong><span>Барилгын үеийн ажлын байр</span></div>
      <div class="stat"><strong>100<small>%</small></strong><span>Сэргээгдэх эрчим хүч</span></div>
    </div>
  </div>
</section>

<section class="section section-white" id="ceo">
  <div class="container ceo-grid">
    <div class="ceo-photo reveal">
      <div class="media ratio-portrait round">{img("ceo.jpg", "Гүйцэтгэх захирал Д.Ганхуяг")}</div>
      <p class="ceo-name">Д.Ганхуяг<span>Гүйцэтгэх захирал</span></p>
    </div>
    <div class="ceo-letter reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Гүйцэтгэх захирлын <em>мэндчилгээ</em></h2>
      <p class="ceo-hello">Эрхэм танд энэ өдрийн мэнд хүргэе!</p>
      <p>2017 онд Монголын говь нутаг дах анхны салхин цахилгаан станц баригдсанаар Монгол Улс говийн салхийг ашиглан эрчим хүч үйлдвэрлэж, сэргээгдэх эрчим хүчнийхээ хүчин чадлыг 50 МВт-аар нэмэгдүүлсэн. Тус станцыг барьж байгуулсан “Клин Энержи Ази” компани нь шинэ бүтээмж, шинэ санааг эрчим хүчний суурь ойлголтод нэвтрүүлэн дараагийн түвшинд хүргэхээр салхины эрчмийг ашиглан цэвэр цахилгаан эрчим хүч үйлдвэрлэж, технологийн процессыг илүү дэвшилтэт байдлаар хүн бүрийн хэрэгцээнд хүргэхээр ажиллаж байна.</p>
      <p>Цэций салхин цахилгаан станц жилд 218.4 сая кВт.ц цахилгаан үйлдвэрлэж, эрчим хүчний системд нийлүүлэх хүчин чадалтай. Өөрөөр хэлбэл, 113 мянган айлыг цахилгаан эрчим хүчээр хангах боломжтой гэсэн үг юм. 2017 оноос өнөөдрийг хүртэл Төвийн бүсийн эрчим хүчний системийн жилийн нийт хэрэглээний 2-3%-ийг “Цэций” станц хангаж байна. Мөн жил бүр 145 мянган тонн хүлэмжийн хийн ялгаруулалтыг бууруулж, 85 мянган тонн нүүрс, 1.0 сая тонн ус хэмнэж, байгаль орчинд төдий хэмжээний эерэг нөлөө үзүүлж байна. Цахилгаан эрчим хүч үйлдвэрлэж эхэлснээс хойш нийт 650 мянган тонн хүлэмжийн хийн ялгарлыг бууруулжээ. “Клин Энержи Ази” компани нийгмийн хариуцлагын хүрээнд орон нутгийн хөгжлийг дэмжихэд чиглэсэн, байгаль орчинд ээлтэй олон төсөл хөтөлбөрийг хэрэгжүүлдэг.</p>
      <p>Түүнчлэн 2017 онд Өмнөговь аймгийн Цогтцэций сумын сум, Сийрст багийн удирдлагуудтай хамтран ажиллах санамж бичиг байгуулж, уг санамж бичгийн хүрээнд жил бүр амьжиргааны түвшнээс доогуур орлоготой өрхийн таван оюутан, малчдын өвөлжилтийн бэлтгэл ажилд зориулж өвс тэжээлийн туслалцаа үзүүлэх, орон нутгийн байгууллага болон хүүхэд залуучуудын хөгжлийг дэмжих зэрэг 10 орчим ажлын хүрээнд үйл ажиллагаанд дэмжлэг үзүүлэх ажлыг тогтмол хэрэгжүүлдэг. Цахилгаан эрчим хүч нь хоол хүнстэй адил бидний амьдралын зайлшгүй нэг хэсэг болсон бөгөөд энэхүү хэрэглээг байгальд ээлтэй технологиор хэрхэн хангах вэ гэдэг асуултын гол хариулт нь сэргээгдэх эрчим хүч юм. Түүнчлэн дэлхийн дулаарал, уур амьсгалын өөрчлөлтөд хүн төрөлхтний үзүүлж буй нөлөөг багасгахын төлөө манай станц бүхий л нөөц боломж, хүчин чармайлтаа дайчилж ажиллах болно.</p>
      <p class="ceo-sign">Хүндэтгэсэн,<br><b>Гүйцэтгэх захирал Д.Ганхуяг</b></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid-2">
    <div class="card reveal" style="padding:44px">
      <p class="eyebrow" style="color:#0E6B75">Алсын хараа</p>
      <h3 class="h3" style="font-size:28px">Дэлхийд тэргүүлэгч салхин станц болно</h3>
    </div>
    <div class="card reveal" style="padding:44px;background:#0B1F24;color:#fff">
      <p class="eyebrow" style="color:#C8F31D">Эрхэм зорилго</p>
      <h3 class="h3" style="font-size:28px">Монголын салхиар баялаг бүтээнэ</h3>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Үнэт <em>зүйлс</em></h2>
    <div class="grid-4">
      <article class="card reveal"><span class="num">01</span><h3 class="h3">Аюулгүй ажиллагаа</h3><p>Бид үйл ажиллагаандаа аюулгүй байдлыг нэн тэргүүнд бүрэн хангаж, болзошгүй осол зөрчлөөс урьдчилан сэргийлж ажиллана.</p></article>
      <article class="card reveal"><span class="num">02</span><h3 class="h3">Мэдлэг чадавх</h3><p>Бид тасралтгүй суралцаж, шинэ техник, технологийг нэвтрүүлж идэвх санаачилгатай, мэргэжлийн өндөр түвшинд ажиллана.</p></article>
      <article class="card reveal"><span class="num">03</span><h3 class="h3">Хамтын зүтгэл</h3><p>Бид багаар ажиллаж, мэдлэг чадвар, арга туршлагаа хуваалцаж, амжилтын төлөө хамтдаа зүтгэнэ.</p></article>
      <article class="card reveal"><span class="num">04</span><h3 class="h3">Ёс зүй</h3><p>Бид Монгол Улсын хууль тогтоомж, салбарын болон компанийн дүрэм журмыг өдөр тутамдаа мөрдлөг болгон үнэнч шударга, өндөр ёс зүйтэй ажиллана.</p></article>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:56px">Түүхэн <em>замнал</em></h2>
    <ol class="vtl"><li class="reveal"><div class="vtl-year">2008<small>10-р сар</small></div><p>Салхины нөөцийн судалгааг эхлүүлэв.</p></li><li class="reveal"><div class="vtl-year">2012<small>11-р сар</small></div><p>“Клин Энержи Ази” ХХК-г үүсгэн байгуулав.</p></li><li class="reveal"><div class="vtl-year">2014</div><p>Эрчим хүчний барилга байгууламж барих тусгай зөвшөөрөл авав.</p></li><li class="reveal"><div class="vtl-year">2015</div><p>Техник эдийн засгийн үндэслэл болон байгаль орчны нарийвчилсан үнэлгээг боловсруулж батлуулав.</p></li><li class="reveal"><div class="vtl-year">2016<small>9-р сар</small></div><p>Барилга угсралтын ажил эхэлж, санхүүгийн хаалт хийв.</p></li><li class="reveal"><div class="vtl-year">2017</div><p>Эрчим хүчний нэгдсэн сүлжээнд холбогдож, арилжааны үйл ажиллагаа эхэлсэн. Цахилгаан үйлдвэрлэх тусгай зөвшөөрөл авав.</p></li><li class="reveal"><div class="vtl-year">2021</div><p>Төвийн бүсийн нэгдсэн сүлжээнд 500 сая кВт·цаг эрчим хүч нийлүүлэв.</p></li><li class="reveal"><div class="vtl-year">2022</div><p>Цахилгаан үйлдвэрлэх тусгай зөвшөөрлөө сунгав.</p></li><li class="reveal"><div class="vtl-year">2023<small>12-р сар</small></div><p>Төвийн бүсийн нэгдсэн сүлжээнд 1 тэрбум кВт·цаг эрчим хүч нийлүүлэв. 2023 оны 12-р сарын 31-ний байдлаар 508,404 хүн-цаг аюул осолгүй ажилласан.</p></li><li class="reveal"><div class="vtl-year">2024<small>1-р сар</small></div><p>Нэгдсэн менежментийн тогтолцоо (ISO 9001:2015, ISO 45001:2018, ISO 14001:2015)-г нэвтрүүлж, олон улсын итгэмжлэлтэй баталгаажилтын гэрчилгээ гардан авав.</p></li></ol>
  </div>
</section>

<section class="section section-white">
  <div class="container grid-2">
    <a class="link-card reveal" href="structure.html"><div class="media">{img("office.jpg","Найман Зовхис байр")}</div><div class="lc-body"><p class="eyebrow">Бидний тухай</p><h3 class="h3">Бүтэц, хаяг</h3><p>Байгууллагын бүтэц, алба хэлтсүүд, төв оффис болон станцын байршил.</p><span class="link-arrow">Дэлгэрэнгүй {ARROW}</span></div></a>
    <a class="link-card reveal" href="iso.html"><div class="media">{img("iso4.jpg","Нэгдсэн менежментийн тогтолцооны гэрчилгээ")}</div><div class="lc-body"><p class="eyebrow">Бидний тухай</p><h3 class="h3">ISO стандарт</h3><p>ISO 9001, ISO 14001, ISO 45001 болон нэгдсэн менежментийн тогтолцооны гэрчилгээнүүд.</p><span class="link-arrow">Дэлгэрэнгүй {ARROW}</span></div></a>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:48px">Бидний <em>амжилт</em></h2>
    <ul class="ach-list"><li class="reveal"><span class="ach-year">2017</span><div><h3>Эрчим хүчний салбарын 2017 оны шилдэг бүтээн байгуулалтын ажил</h3><ul><li>Оны шилдэг байгаль орчинд ээлтэй төсөл</li><li>Оны шилдэг бие даасан эрчим хүч үйлдвэрлэгч</li><li>Оны шинэ шилдэг технологийн шагнал</li></ul></div></li><li class="reveal"><span class="ach-year">2017</span><div><h3>“Байгальд ээлтэй ногоон технологи нэвтрүүлэгч”-ийн шагнал</h3></div></li><li class="reveal"><span class="ach-year">2017</span><div><h3>Ази, Номхон далайн бүсийн салхин эрчим хүчний шилдэг хэлцэл</h3></div></li><li class="reveal"><span class="ach-year">2017</span><div><h3>Өмнөговь аймгийн “9 алдар” шалгаруулалтын шилдэг бүтээн байгуулалтын шагнал</h3></div></li><li class="reveal"><span class="ach-year">2018</span><div><h3>Asian Power Awards 2018</h3></div></li><li class="reveal"><span class="ach-year">2019</span><div><h3>“Energy Globe National Award 2019”-ийн үндэсний ялагч</h3></div></li><li class="reveal"><span class="ach-year">2022</span><div><h3>Нийгмийн даатгалын шимтгэл төлөгч шилдэг ажил олгогч</h3></div></li><li class="reveal"><span class="ach-year">2024</span><div><h3>“Эрүүл, аюулгүй ажлын байрыг эрхэмлэгч байгууллага”-ын тэргүүн байр</h3><ul><li>Гэр бүл, Хөдөлмөр, Нийгмийн хамгааллын яам, Хөдөлмөрийн аюулгүй байдал, эрүүл мэндийн төвөөс жил бүр улсын хэмжээнд шалгаруулдаг шагнал, 2024 оны 12-р сар</li></ul></div></li></ul>
    <div class="awards">
      <figure class="award reveal">{img("award-apa2017.png","Asian Power Awards 2017")}<figcaption>Asian Power Awards 2017</figcaption></figure>
      <figure class="award reveal">{img("award-apa2018.png","Asian Power Awards 2018")}<figcaption>Asian Power Awards 2018</figcaption></figure>
      <figure class="award reveal">{img("award-ijglobal.png","IJGlobal Awards 2017")}<figcaption>IJGlobal Awards 2017</figcaption></figure>
      <figure class="award reveal">{img("award-energyglobe.png","Energy Globe National Award 2019")}<figcaption>Energy Globe National Award 2019 — Цэций салхин парк</figcaption></figure>
    </div>
    <div class="grid-2" style="margin-top:24px">
      <figure class="photo-cap reveal"><div class="media ratio-photo round">{img("news-safety-award.jpg","Эрүүл, аюулгүй ажлын байрыг эрхэмлэгч байгууллага-2023 шагнал")}</div><figcaption>“Эрүүл, аюулгүй ажлын байрыг эрхэмлэгч байгууллага” — тэргүүн байр, 2024.12</figcaption></figure>
      <figure class="photo-cap reveal"><div class="media ratio-photo round">{img("news-award-ceremony.jpg","Шагнал гардуулах ёслол")}</div><figcaption>Шагнал гардуулах ёслол</figcaption></figure>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Бидэнд <em>итгэдэг</em> түншүүд</h2>
    <div class="logos reveal">
      <div>{img("partner-energy.png", "Эрчим хүчний яам")}</div><div>{img("partner-mncci.png", "Монголын Үндэсний Худалдаа Аж Үйлдвэрийн Танхим")}</div><div>{img("partner-giz.png", "GIZ")}</div>
    </div>
  </div>
</section>

{cta_pair()}''')


PAGES["station.html"] = ("Цэций салхин цахилгаан станц – Клин Энержи Ази ХХК",
"50 МВт хүчин чадалтай, Vestas V110-2.0 МВт загварын 25 турбинтэй Цэций салхин цахилгаан станцын танилцуулга.",
f'''{page_hero("Станцын тухай", "Цэций салхин <span style=\"color:#C8F31D\">цахилгаан станц</span>", "Улаанбаатар хотоос өмнө зүгт 542 км, Өмнөговь аймгийн Цогтцэций сумын төвөөс өмнө зүгт 22 км-т байрладаг.")}

<section class="section">
  <div class="container">
    <div class="stats light reveal">
      <div class="stat"><strong>50 <small>МВт</small></strong><span>Нийт суурилагдсан хүчин чадал</span></div>
      <div class="stat"><strong>25</strong><span>Vestas V110-2.0 МВт салхин турбин</span></div>
      <div class="stat"><strong>80 <small>м</small></strong><span>Цамхгийн өндөр</span></div>
      <div class="stat"><strong>110 <small>кВ</small></strong><span>Хос хэлхээт дамжуулах шугам</span></div>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="feature reveal">
      <div class="media">{img("station-team.jpg", "Цэций салхин цахилгаан станцын турбинууд")}</div>
      <div class="feature-body">
        <p class="eyebrow">Товч танилцуулга</p>
        <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Төвийн эрчим хүчний системд холбогдсон</h2>
        <p>Станц нь Данийн Vestas компанийн үйлдвэрлэсэн, IEC IIIA ангиллын салхины нөхцөлд зориулсан 25 турбин генератор, 110/35 кВ-ын өндөр хүчдэлийн хуваарилах байгууламж, удирдлага хяналтын тоноглолтой.</p>
        <p>Үйлдвэрлэсэн цахилгаанаа 110 кВ-ын хоёр хэлхээ агаарын шугамаар Таван толгойн 220/110/35/10 кВ-ын дэд станцад нийлүүлж, Төвийн эрчим хүчний нэгдсэн сүлжээнд зэрэгцээ ажилладаг.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Турбин <em>доторх</em> бүтэц</h2>
      <p class="lead reveal">Далбаа, салхи чиглүүлэгч (yaw), далбааны өнцөг тохируулах (pitch) систем болон 110/35 кВ-ын хуваарилах байгууламжаас хэрэглэгч хүртэлх зам.</p>
    </div>
    <a class="media round reveal org" href="images/station-infographic.jpg" target="_blank" rel="noopener">{img("station-infographic.jpg","Цэций салхин цахилгаан станцын бүтэц, ажиллах зарчим")}</a>
  </div>
</section>

<section class="section">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#0E6B75">Хэмжээгээр нь</p>
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Цамхаг 80 м, далбаа <em>54 м</em></h2>
      <p class="lead">Турбины цамхаг 80 метр өндөр, нэг далбаа 54 метр урт. Харьцуулбал Парисын Эйфелийн цамхаг 330 метр өндөр.</p>
    </div>
    <div class="media ratio-photo round reveal">{img("eiffel.jpg","Эйфелийн цамхаг ба салхин турбины хэмжээний харьцуулалт")}</div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="feature reveal">
      <div class="media">{img("powerlines.jpg","110 кВ-ын дамжуулах шугам")}</div>
      <div class="feature-body">
        <p class="eyebrow">Дамжуулах шугам</p>
        <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">110 кВ-ын хос хэлхээ агаарын шугам</h2>
        <p>Станцын цахилгааныг Таван толгойн дэд станцаар дамжуулан Төвийн эрчим хүчний нэгдсэн сүлжээнд нийлүүлдэг.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Салхи хэрхэн <em>цахилгаан</em> болдог вэ?</h2>
      <p class="lead reveal">Нарны дулаан агаар мандалд даралтын зөрүү үүсгэж, агаар хөдөлснөөр салхи үүснэ. Турбин энэ хөдөлгөөнийг цахилгаан эрчим хүч болгон хувиргана.</p>
    </div>
    <ol class="steps">
      <li class="reveal">Салхины хурд 3 м/с хүрэхэд турбин цахилгаан үйлдвэрлэж эхэлнэ</li>
      <li class="reveal">Далбаа эргэж, 3 шатлалт хурдны хайрцаг эргэлтийг 112.8 дахин өсгөнө</li>
      <li class="reveal">Генераторын ротор эргэж, статорын ороомогт цахилгаан индукцлэнэ</li>
      <li class="reveal">Конвертер 50 Гц давтамжийг тогтвортой барина</li>
      <li class="reveal">2.0 МВА трансформатор хүчдэлийг 35 кВ болгон өсгөж дэд станцад нийлүүлнэ</li>
    </ol>
  </div>
</section>

<section class="section section-dark">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#C8F31D">Энгийн тайлбар</p>
      <h2 class="h2">Сэргээгдэх <em>эрчим хүч</em> гэж юу вэ?</h2>
      <p class="lead">Байгальд тасралтгүй нөхөн сэргээгддэг нар, салхи, ус, газрын гүний дулаан зэрэг эх үүсвэрээс гаргаж авдаг цэвэр эрчим хүч юм.</p>
      <ul class="check-list" style="margin-top:12px">
        <li>Байгаль орчинд ээлтэй</li>
        <li>Нөөц нь шавхагдахгүй</li>
        <li>Агаарын бохирдол, хүлэмжийн хий бага ялгаруулдаг</li>
      </ul>
    </div>
    <div class="media ratio-photo round reveal">{img("renewable.jpg", "Сэргээгдэх эрчим хүч")}</div>
  </div>
</section>

{cta_pair()}''')


PAGES["sustainability.html"] = ("Тогтвортой хөгжил – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн нэгдсэн удирдлагын бодлого, байгаль орчин, нийгмийн хариуцлага.",
f'''{page_hero("Тогтвортой хөгжил", "Цэвэр эрчим хүч, <span style=\"color:#C8F31D\">хариуцлагатай</span> үйл ажиллагаа", "Бид Монгол Улсын хууль тогтоомж, олон улсын стандартын дагуу байгаль орчинд сөрөг нөлөө багатай цахилгаан эрчим хүч үйлдвэрлэхийг эрхэмлэдэг.")}

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Нэгдсэн <em>удирдлагын</em> тогтолцоо</h2>
      <p class="lead reveal">2024 оны 1-р сарын 12-нд чанар, хөдөлмөрийн аюулгүй байдал ба эрүүл ахуй, байгаль орчны удирдлагын нэгдсэн тогтолцоог нэвтрүүлж, гэрчилгээгээ авсан.</p>
    </div>
    <div class="grid-3">
      <article class="card reveal"><p class="eyebrow" style="color:#0E6B75">Чанар</p><h3 class="h3" style="font-size:30px">ISO 9001:2015</h3></article>
      <article class="card reveal"><p class="eyebrow" style="color:#0E6B75">Байгаль орчин</p><h3 class="h3" style="font-size:30px">ISO 14001:2015</h3></article>
      <article class="card reveal"><p class="eyebrow" style="color:#0E6B75">ХАБЭА</p><h3 class="h3" style="font-size:30px">ISO 45001:2018</h3></article>
    </div>
    <div class="grid-4" style="margin-top:24px">
      {"".join(f'<a class="cert reveal" href="images/iso{i}.jpg" target="_blank" rel="noopener">{img(f"iso{i}.jpg", t)}<span>{t}</span></a>' for i, t in [(3,"ISO 9001:2015"),(1,"ISO 14001:2015"),(2,"ISO 45001:2018"),(4,"Нэгдсэн менежментийн тогтолцоо")])}
    </div>
    <a class="link-arrow reveal" href="iso.html" style="margin-top:24px;display:inline-flex">ISO гэрчилгээний дэлгэрэнгүй {ARROW}</a>
  </div>
</section>

<section class="section section-white" id="policy">
  <div class="container">
    <div class="head-row">
      <span class="label reveal">Бодлого</span>
      <h2 class="h2 reveal">Нэгдсэн менежментийн <em>тогтолцооны бодлого</em></h2>
    </div>
    <p class="policy-we reveal">Бид</p>
    <ol class="policy-list">
      <li class="reveal"><span class="pn">01</span><p>Холбогдох хууль тогтоомж, стандартын шаардлагуудыг <b>мөрдөж</b> цэвэр цахилгаан эрчим хүч үйлдвэрлэн, хэрэглэгчид <b>нийлүүлнэ</b>.</p></li>
      <li class="reveal"><span class="pn">02</span><p>Өөрийн болон бусдын амь нас эрүүл мэндийг хамгаалахад үүрэг хариуцлагаа ухамсарлан оролцдог соёлоо <b>бэхжүүлнэ</b>.</p></li>
      <li class="reveal"><span class="pn">03</span><p>ЦЭХ-ийг үйлдвэрлэж нийлүүлэх ажиллагаанаас үүдэлтэй байгаль орчинд үзүүлэх сөрөг нөлөөллийг бууруулахад төвлөрч, ажилтан бүр байгаль орчинд ээлтэй дадал зуршлаа <b>хэвшүүлнэ</b>.</p></li>
      <li class="reveal"><span class="pn">04</span><p>Нэгдсэн менежментийн тогтолцооны хэрэгжилт үр нөлөөг тасралтгүй <b>сайжруулан</b> дэлхийд өрсөлдөхүйц цахилгаан станц болно.</p></li>
    </ol>
    <div class="policy-keys reveal">
      <p class="label">Бодлогын түлхүүр үгс</p>
      <ul>
        <li>Мөрдөнө</li><li>Нийлүүлнэ</li><li>Бэхжүүлнэ</li><li>Хэвшүүлнэ</li><li>Сайжруулна</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Жилд үзүүлэх <em>эерэг нөлөө</em></h2>
      <p class="lead reveal">50 МВт-ын салхин паркийн жилийн тооцоолсон үр өгөөж.</p>
    </div>
    <div class="impact-imgs reveal">
      <figure>{img("impact-co2.jpg","")}<figcaption>Хүлэмжийн хий</figcaption></figure>
      <figure>{img("impact-coal.jpg","")}<figcaption>Нүүрс</figcaption></figure>
      <figure>{img("impact-water.jpg","")}<figcaption>Ус</figcaption></figure>
    </div>
    <div class="stats reveal">
      <div class="stat"><strong>172.6 <small>сая кВт·ц</small></strong><span>Цахилгаан эрчим хүч</span></div>
      <div class="stat"><strong>230,000 <small>тн</small></strong><span>Хүлэмжийн хийн ялгарлаас сэргийлсэн</span></div>
      <div class="stat"><strong>180,000 <small>тн</small></strong><span>Нүүрс хэмнэсэн</span></div>
      <div class="stat"><strong>1.2 <small>сая тн</small></strong><span>Ус хэмнэсэн</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid-2">
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Байгаль <em>орчин</em></h2>
      <ul class="check-list">
        <li>Биологийн олон янз байдлыг сэргээх, ургамал хамгаалах, бэлчээрийн хяналт</li>
        <li>2017 онд Өмнөговь аймгийн Цогтцэций сумтай орон нутгийн хөгжлийн гэрээ байгуулсан</li>
        <li>Байгаль орчны үнэлгээ, менежментийн төлөвлөгөөг 5 жил тутам шинэчилдэг</li>
        <li>Хог хаягдлыг дахин боловсруулах, органик, үлдэгдэл, аюултай гэж 4 ангилж ялгадаг</li>
      </ul>
    </div>
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Нийгмийн <em>хариуцлага</em></h2>
      <ul class="check-list">
        <li>Бага орлоготой болон малчин өрхийн 5 хүртэлх оюутны сургалтын төлбөрийг дэмждэг</li>
        <li>Барилгын үеэр орон нутгийн иргэдийг оролцуулан 300 гаруй ажлын байр бий болгосон</li>
        <li>Ахмад настан, эмзэг бүлгийн өрхөд жил бүр баярын дэмжлэг үзүүлдэг</li>
        <li>Орон нутгийн наадам, хүүхдийн арга хэмжээ, мод тарих өдрийг дэмждэг</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Хог хаягдлыг <em>4 ангилж</em> ялгадаг</h2>
      <p class="lead reveal">Станц болон оффист үүссэн хог хаягдлыг төрлөөр нь ялгаж, дахин боловсруулах боломжтойг нь салгадаг.</p>
    </div>
    <div class="grid-4">
      <figure class="waste reveal"><div class="media">{img("waste-recycle.jpg","")}</div><figcaption><b>01</b> Дахин боловсруулах</figcaption></figure>
      <figure class="waste reveal"><div class="media">{img("waste-organic.jpg","")}</div><figcaption><b>02</b> Органик</figcaption></figure>
      <figure class="waste reveal"><div class="media">{img("waste-residual.jpg","")}</div><figcaption><b>03</b> Үлдэгдэл</figcaption></figure>
      <figure class="waste reveal"><div class="media">{img("waste-hazard.jpg","")}</div><figcaption><b>04</b> Аюултай</figcaption></figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Орон нутагт <em>үзүүлсэн</em> дэмжлэг</h2>
    <div class="grid-3">
      <div class="media ratio-photo round reveal">{img("news-elders.jpg","Ахмад настанд баярын дэмжлэг")}</div>
      <div class="media ratio-photo round reveal">{img("news-scholarship.jpg","Тэтгэлэг авсан оюутнууд")}</div>
      <div class="media ratio-photo round reveal">{img("news-trees.jpg","Мод тарих өдөр")}</div>
      <div class="media ratio-photo round reveal">{img("g-cleanup.jpg","Хог цэвэрлэгээ")}</div>
      <div class="media ratio-photo round reveal">{img("news-donation.jpg","Хандив")}</div>
      <div class="media ratio-photo round reveal">{img("news-livestock.jpg","Малчдад тусламж")}</div>
    </div>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="feature reveal">
      <div class="media">{img("green.jpg", "Ногоон хөгжил")}</div>
      <div class="feature-body">
        <p class="eyebrow">Ногоон хөгжил</p>
        <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Уур амьсгалын өөрчлөлтийг сааруулахад бодит хувь нэмэр оруулна</h2>
        <a class="link-arrow" href="news.html" style="color:#fff">Холбогдох мэдээ {ARROW}</a>
      </div>
    </div>
  </div>
</section>

{cta_pair()}''')


filters = '<button class="filter" type="button" data-cat="all" aria-pressed="true">Бүгд</button>' + "".join(
    f'<button class="filter" type="button" data-cat="{k}" aria-pressed="false">{v}</button>' for k, v in CAT.items()
)
PAGES["news.html"] = ("Мэдээ, мэдээлэл – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК болон Цэций салхин цахилгаан станцын мэдээ, мэдээлэл.",
f'''{page_hero("Мэдээ", "Мэдээ, <span style=\"color:#C8F31D\">мэдээлэл</span>")}
<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Ангиллаар шүүх"><!--NEWS_MN_FILTERS--></div>
    <div class="articles">
      <!--NEWS_MN_ARTICLES-->
    </div>
  </div>
</section>
{cta_pair()}
<section class="section section-white">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Зургийн <em>цомог</em></h2>
    <div class="gallery">
      <a class="media reveal" href="images/g-signing.jpg" target="_blank" rel="noopener">{img("g-signing.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-expo.jpg" target="_blank" rel="noopener">{img("g-expo.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-sports.jpg" target="_blank" rel="noopener">{img("g-sports.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-meeting.jpg" target="_blank" rel="noopener">{img("g-meeting.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/news-forum.jpg" target="_blank" rel="noopener">{img("news-forum.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/news-usaid.jpg" target="_blank" rel="noopener">{img("news-usaid.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-battery.jpg" target="_blank" rel="noopener">{img("g-battery.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-workers.jpg" target="_blank" rel="noopener">{img("g-workers.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/news-height.jpg" target="_blank" rel="noopener">{img("news-height.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-children.jpg" target="_blank" rel="noopener">{img("g-children.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-podium.jpg" target="_blank" rel="noopener">{img("g-podium.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-lecture.jpg" target="_blank" rel="noopener">{img("g-lecture.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-certs.jpg" target="_blank" rel="noopener">{img("g-certs.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-hall.jpg" target="_blank" rel="noopener">{img("g-hall.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-videocall.jpg" target="_blank" rel="noopener">{img("g-videocall.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a><a class="media reveal" href="images/g-group.jpg" target="_blank" rel="noopener">{img("g-group.jpg", "Клин Энержи Ази ХХК-ийн арга хэмжээ")}</a>
    </div>
  </div>
</section>''')


JOBS = [
    ("Худалдан авалтын мэргэжилтэн", ["Улаанбаатар", "Бүтэн цаг"],
     "Нийлүүлэгчдийг үнэ, чанар, найдвартай байдал, нийлүүлэлтийн хугацаагаар үнэлж сонгох, төсвийн хүрээнд захиалга бэлтгэх, гэрээ хэлэлцэх, нийлүүлэгчийн гүйцэтгэлийг хянах, бүртгэл хөтлөх. Санхүүгийн багт дэмжлэг үзүүлнэ.",
     ["Бизнес удирдлага, нийлүүлэлтийн сүлжээ, санхүү эсвэл холбогдох чиглэлээр бакалавр", "Худалдан авалт, санхүү, нягтлан бодох чиглэлээр 2+ жилийн туршлага", "ERP систем, Excel ашиглах чадвар"]),
    ("Ээлжийн техникч", ["Цэций салхин парк", "Ээлжийн ажил"],
     "Станцын тоног төхөөрөмжийн хэвийн ажиллагааг хангах, үйл ажиллагааг хянах, гэмтэл илрүүлэх, засвар үйлчилгээ, урьдчилан сэргийлэх үзлэг хийх, ажлын бүртгэл, тайлан хөтлөх.",
     ["Цахилгаан, механик эсвэл эрчим хүчний инженер мэргэжилтэй", "Тоног төхөөрөмжийн засвар, ашиглалтын мэдлэгтэй", "Ээлжээр ажиллах боломжтой; туршлагатай бол давуу тал"]),
    ("Салхин турбин генераторын техникч", ["Цэций салхин парк", "Ээлжийн ажил"],
     "Салхин турбин генераторын үйлчилгээний гэрээний дагуу засвар үйлчилгээ гүйцэтгэгчийн ажлыг хянах, холбогдох баримт бичиг, журам, техникийн судалгаа бэлтгэх, ашиглалт, засварыг хянах.",
     ["Цахилгаан эсвэл механикийн инженер, бакалавраас дээш зэрэгтэй", "Эрчим хүчний салбарт 2+ жил ажилласан бол давуу тал", "Мэргэжлийн англи хэлтэй; хөдөөд ээлжээр ажиллах боломжтой"]),
    ("Туслах ажилтан", ["Өмнөговь, Цогтцэций сум", "14/14 ээлж"],
     "Кемпийн өдөр тутмын үйл ажиллагаа (гал тогоо, угаалга, индүүдэх)-нд туслах, ажлын байрны аюулгүй байдал, эрүүл ахуйн шаардлагыг мөрдөх.",
     ["Цэвэрлэгээний ажлын туршлагатай", "Багаар ажиллах чадвартай, ажилсаг", "Эрүүл мэндийн даатгал, урамшуулалтай"]),
]
jobs_html = "".join(f'''<details class="job reveal">
      <summary>
        <div><h3 class="h3">{t}</h3><div class="job-tags">{"".join(f'<span class="tag">{x}</span>' for x in tags)}</div></div>
        <span class="plus" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg></span>
      </summary>
      <div class="job-body">
        <div><h4>Гүйцэтгэх үүрэг</h4><p>{desc}</p></div>
        <div><h4>Тавигдах шаардлага</h4><ul>{"".join(f"<li>{r}</li>" for r in reqs)}</ul></div>
        <div style="grid-column:1/-1"><a class="btn btn-dark" href="#apply" data-apply="{t}">Анкет бөглөх {ARROW}</a></div>
      </div>
    </details>''' for t, tags, desc, reqs in JOBS)

PAGES["careers.html"] = ("Ажлын байр – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн нээлттэй ажлын байр.",
f'''{page_hero("Ажлын байр", "Нээлттэй <span style=\"color:#C8F31D\">ажлын байр</span>", "Монголын сэргээгдэх эрчим хүчний салбарыг хамтдаа хөгжүүлье.")}
<section class="section">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Яагаад <em>бидэнтэй</em> ажиллах вэ?</h2>
      <ul class="check-list">
        <li>Эрүүл, хүндэтгэлтэй байгууллагын соёл</li>
        <li>Мэргэжлийн, хүчирхэг баг</li>
        <li>Суралцах, мэргэших боломж</li>
        <li>Гүйцэтгэлд суурилсан цалин, карьерын өсөлт</li>
        <li>Олон чиглэлээр хөгжих боломж</li>
      </ul>
    </div>
    <div class="media ratio-photo round reveal">{img("g-team.jpg", "Клин Энержи Ази-ийн хамт олон")}</div>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container stack">
    <h2 class="h2 reveal" style="margin-bottom:24px">Нээлттэй <em>байр</em></h2>
    {jobs_html}
    <p class="form-note" style="margin-top:12px">Анкетаа <a href="mailto:info@cea.mn">info@cea.mn</a> хаягаар илгээнэ үү. Лавлах утас: (976) 7000-3183.</p>
  </div>
</section>
<section class="section section-white" id="apply">
  <div class="container grid-2" style="align-items:start">
    <div class="stack reveal">
      <p class="eyebrow" style="color:#0E6B75">Анкет</p>
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Ажилд орох <em>анкет</em> бөглөх</h2>
      <p class="lead">Сонирхсон ажлын байраа сонгож, мэдээллээ бөглөнө үү. Илгээх товч дарахад таны и-мэйл програм бөглөсөн мэдээлэлтэй нээгдэнэ.</p>
      <ul class="check-list">
        <li>CV болон дипломын хуулбараа нээгдсэн и-мэйлд хавсаргана уу</li>
        <li>Лавлах утас: <a href="tel:+97670003183">(976) 7000-3183</a></li>
      </ul>
    </div>
    <form id="apply-form" class="card form reveal" style="padding:40px" data-mailto="info@cea.mn" novalidate>
      <div class="field full"><label for="a-pos">Ажлын байр *</label>
        <select id="a-pos" name="subject" data-label="Ажлын байр" required>
          <option value="">— Сонгох —</option>
          {''.join(f'<option value="Ажлын анкет: {t}">{t}</option>' for t, _, _, _ in JOBS)}
          <option value="Ажлын анкет: Нээлттэй анкет">Бусад / нээлттэй анкет</option>
        </select></div>
      <div class="field"><label for="a-last">Овог *</label><input id="a-last" name="lastname" data-label="Овог" autocomplete="family-name" required></div>
      <div class="field"><label for="a-first">Нэр *</label><input id="a-first" name="firstname" data-label="Нэр" autocomplete="given-name" required></div>
      <div class="field"><label for="a-phone">Утас *</label><input id="a-phone" name="phone" type="tel" data-label="Утас" autocomplete="tel" required></div>
      <div class="field"><label for="a-email">И-мэйл *</label><input id="a-email" name="email" type="email" data-label="И-мэйл" autocomplete="email" required></div>
      <div class="field"><label for="a-edu">Боловсрол, мэргэжил *</label><input id="a-edu" name="education" data-label="Боловсрол, мэргэжил" placeholder="Жишээ: ШУТИС, цахилгааны инженер" required></div>
      <div class="field"><label for="a-exp">Ажлын туршлага</label>
        <select id="a-exp" name="experience" data-label="Ажлын туршлага">
          <option value="">— Сонгох —</option><option>Туршлагагүй</option><option>1 жил хүртэл</option><option>1–3 жил</option><option>3–5 жил</option><option>5-аас дээш жил</option>
        </select></div>
      <div class="field"><label for="a-shift">Ээлжээр/хөдөө ажиллах боломж</label>
        <select id="a-shift" name="shift" data-label="Ээлжээр/хөдөө ажиллах боломж">
          <option value="">— Сонгох —</option><option>Тийм</option><option>Үгүй</option>
        </select></div>
      <div class="field"><label for="a-eng">Англи хэлний түвшин</label>
        <select id="a-eng" name="english" data-label="Англи хэлний түвшин">
          <option value="">— Сонгох —</option><option>Анхан</option><option>Дунд</option><option>Ахисан</option><option>Чөлөөтэй</option>
        </select></div>
      <div class="field full"><label for="a-msg">Өөрийн тухай товч</label><textarea id="a-msg" name="message" data-label="Өөрийн тухай" placeholder="Сүүлийн ажлын газар, гол ур чадвар, яагаад энэ ажлыг сонирхож буй вэ"></textarea></div>
      <label class="consent full"><input type="checkbox" name="consent" value="Зөвшөөрсөн" data-label="Хувийн мэдээлэл боловсруулах" required> Миний мэдээллийг зөвхөн ажилд авах шалгаруулалтад ашиглахыг зөвшөөрч байна *</label>
      <div class="full"><button class="btn btn-dark" type="submit">Анкет илгээх {ARROW}</button></div>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>''')


PAGES["procurement.html"] = ("Худалдан авах ажиллагаа – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн худалдан авалтын зарчим, үе шат, нийлүүлэгчдэд зориулсан мэдээлэл.",
f'''{page_hero("Худалдан авах ажиллагаа", "Шударга, ил тод <span style=\"color:#C8F31D\">худалдан авалт</span>", "Бараа, ажил, үйлчилгээ худалдан авахдаа шударга өрсөлдөөн, ил тод байдал, үр ашиг, чанарыг баталгаажуулж, дотоодын үйлдвэрлэгчдийг чадавхжуулахыг зорьдог.")}
<section class="section">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:48px">Үндсэн <em>зарчим</em></h2>
    <div class="grid-3">
      <article class="card reveal"><h3 class="h3">Шударга өрсөлдөөн</h3><p>Нийлүүлэгч бүрт тэгш боломж олгоно.</p></article>
      <article class="card reveal"><h3 class="h3">Ил тод байдал</h3><p>Үйл явц, шалгуур, шийдвэр ойлгомжтой байна.</p></article>
      <article class="card reveal"><h3 class="h3">Үр ашиг, хэмнэлт</h3><p>Зөв бүтээгдэхүүнийг зөв үнээр, зөв цагт авна.</p></article>
      <article class="card reveal"><h3 class="h3">Чанарын баталгаа</h3><p>Техникийн шаардлага, стандартыг мөрдөнө.</p></article>
      <article class="card reveal"><h3 class="h3">Урт хугацааны түншлэл</h3><p>Итгэлцэлд суурилсан хамтын ажиллагааг эрхэмлэнэ.</p></article>
    </div>
  </div>
</section>
<section class="section section-white">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:48px">Худалдан авалтын <em>үе шат</em></h2>
    <ol class="steps">
      <li class="reveal">Хэрэгцээ тодорхойлох</li>
      <li class="reveal">Техникийн даалгавар, тендерийн баримт бичиг боловсруулах</li>
      <li class="reveal">Тендер эсвэл үнийн саналаар нийлүүлэгч сонгох</li>
      <li class="reveal">Гэрээ байгуулж, гүйцэтгэлийг хянах</li>
      <li class="reveal">Хүлээн авч, үнэлгээ хийх</li>
    </ol>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="cta cta-lime reveal" style="align-items:flex-start">
      <h2>Нийлүүлэгчээр бүртгүүлэх</h2>
      <p>Шударга, ёс зүйтэй, байгаль орчинд ээлтэй, нийгмийн хариуцлагатай нийлүүлэгчидтэй хамтран ажиллахыг эрхэмлэдэг. Одоогоор зарлагдсан тендер байхгүй байна.</p>
      <a class="btn btn-dark" href="contact.html?subject=supplier#contact-form">Бүртгүүлэх {ARROW}</a>
    </div>
  </div>
</section>''')


PAGES["partnership.html"] = ("Хамтран ажиллах – Клин Энержи Ази ХХК",
"Оюутан, дадлагажигч, сурагчидтай хамтран ажиллах боломж.",
f'''{page_hero("Хамтран ажиллах", "Ирээдүйг <span style=\"color:#C8F31D\">хамтдаа</span> бүтээе", "Бид залуу үеийн боловсрол, өсөлтийг дэмжиж, салбартаа чадварлаг мэргэжилтэн бэлтгэхэд хувь нэмрээ оруулахыг зорьдог.")}
<section class="section">
  <div class="container grid-3">
    <article class="card reveal"><span class="num">01</span><h3 class="h3">Оюутнуудад</h3>
      <ul class="check-list"><li>Дипломын ажил, судалгаанд бодит дата, ярилцлагаар дэмжих</li><li>Салбарын сэдэвчилсэн лекц, уулзалт</li><li>Мэргэжлийн чиг баримжаа, зөвлөгөө</li></ul></article>
    <article class="card reveal"><span class="num">02</span><h3 class="h3">Дадлагажигчдад</h3>
      <ul class="check-list"><li>Зун, улирлын дадлагын хөтөлбөр</li><li>Төсөлд суурилсан дадлага</li><li>Идэвхтэй дадлагажигчдыг ажилд урих боломж</li></ul></article>
    <article class="card reveal"><span class="num">03</span><h3 class="h3">Сурагчдад</h3>
      <ul class="check-list"><li>Ажлын байртай танилцах өдрүүд</li><li>Мэргэжлийн чиг баримжаа олгох сургалт</li><li>Сэргээгдэх эрчим хүч, байгаль орчны сэдэвт уралдаан, төсөл</li></ul></article>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container grid-3">
    <div class="media ratio-photo round reveal">{img("g-lecture.jpg","Сурагчдад зориулсан лекц")}</div>
    <div class="media ratio-photo round reveal">{img("news-birds.jpg","Сурагчдын зургийн уралдааны бүтээл")}</div>
    <div class="media ratio-photo round reveal">{img("news-training.jpg","Анхны тусламжийн сургалт")}</div>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container">
    <div class="cta cta-teal reveal">
      <h2>Хамтран ажиллах хүсэлт илгээх</h2>
      <p>Сургууль, байгууллага, оюутнууд бидэнтэй холбогдож болно.</p>
      <a class="btn btn-white" href="contact.html?subject=partnership#contact-form">Хүсэлт илгээх {ARROW}</a>
    </div>
  </div>
</section>''')


PAGES["contact.html"] = ("Холбоо барих – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн хаяг, утас, и-мэйл.",
f'''{page_hero("Холбоо барих", "Бидэнтэй <span style=\"color:#C8F31D\">холбогдох</span>", "Асуулт, санал хүсэлтээ илгээнэ үү. 24 цагийн дотор хариу өгнө.")}
<section class="section">
  <div class="container contact-grid">
    <div class="contact-card reveal">
      <div class="contact-row"><span class="icon-dot"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg></span>
        <div><strong>Хаяг</strong><p>Монгол Улс, Улаанбаатар 14251<br>Сүхбаатар дүүрэг, 1-р хороо, Сөүлийн гудамж 21<br>Найман зовхис барилга, 10-р давхар</p></div></div>
      <div class="contact-row"><span class="icon-dot"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></span>
        <div><strong>Утас</strong><p><a href="tel:+97670003183">(976) 7000-3183</a></p></div></div>
      <div class="contact-row"><span class="icon-dot"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><polyline points="3 7 12 13 21 7"/></svg></span>
        <div><strong>И-мэйл</strong><p><a href="mailto:info@cea.mn">info@cea.mn</a></p></div></div>
    </div>
    <div id="feedback" class="card reveal" style="padding:40px">
      <h2 class="h3" style="font-size:28px">Асуулт, санал хүсэлт</h2>
      <form id="contact-form" class="form" data-mailto="info@cea.mn" novalidate>
        <div class="field"><label for="f-name">Нэр</label><input id="f-name" name="name" data-label="Нэр" autocomplete="name"></div>
        <div class="field"><label for="f-email">И-мэйл *</label><input id="f-email" name="email" type="email" data-label="И-мэйл" autocomplete="email" required></div>
        <div class="field full"><label for="f-subject">Сэдэв *</label>
          <select id="f-subject" name="subject" data-label="Сэдэв" required>
            <option value="Ерөнхий асуулт">Ерөнхий асуулт</option>
            <option value="Санал хүсэлт">Санал хүсэлт</option>
            <option value="Нийлүүлэгчээр бүртгүүлэх">Нийлүүлэгчээр бүртгүүлэх</option>
            <option value="Хамтран ажиллах">Хамтран ажиллах</option>
            <option value="Ажлын байр">Ажлын байр</option>
          </select></div>
        <div class="field full"><label for="f-msg">Мессеж *</label><textarea id="f-msg" name="message" data-label="Мессеж" required></textarea></div>
        <div class="full"><button class="btn btn-dark" type="submit">Илгээх {ARROW}</button></div>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
<section class="section-tight" style="padding-top:0">
  <div class="container">
    <iframe class="map" title="Найман зовхис барилгын байршил" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d3318.2791788508625!2d106.9099572!3d47.9146739!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x5d96924fa21861d7%3A0xeca5f38cd589b1fb!2sNaiman%20Zovkhis%20Building%2C%20Seoul%20street-21%2C%201st%20Khoroo%2C%20SBD%20-%201%20khoroo%2C%20Ulaanbaatar%2014251!5e1!3m2!1sen!2smn!4v1756108138581!5m2!1sen!2smn"></iframe>
  </div>
</section>
<script>
  (function(){{var m=location.search.match(/subject=(\\w+)/);if(!m)return;var map={{supplier:'Нийлүүлэгчээр бүртгүүлэх',partnership:'Хамтран ажиллах'}};var s=document.getElementById('f-subject');if(map[m[1]])s.value=map[m[1]];}})();
</script>''')


PAGES["structure.html"] = ("Бүтэц, хаяг – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн байгууллагын бүтэц, алба хэлтсүүд, төв оффис болон Цэций салхин цахилгаан станцын байршил.",
f'''{page_hero("Бидний тухай", "Бүтэц, <span style=\"color:#C8F31D\">хаяг</span>", "Байгууллагын удирдлага, алба хэлтсүүдийн бүтэц болон бидэнтэй уулзах хаяг.")}

<section class="section">
  <div class="container">
    <div class="split-head">
      <h2 class="h2 reveal">Байгууллагын <em>бүтэц</em></h2>
      <p class="lead reveal">Хувьцаа эзэмшигчдийн хурал, Төлөөлөн удирдах зөвлөлийн удирдлага дор Гүйцэтгэх захирал үйл ажиллагааг удирдаж, ерөнхий инженер, захиргаа удирдлагын газар, санхүүгийн чиглэлээр зохион байгуулагддаг.</p>
    </div>
    <div class="orgchart reveal" role="img" aria-label="Клин Энержи Ази ХХК-ийн байгууллагын бүтцийн схем">
  <div class="oc-top">
    <div class="oc-box oc-gov">Хувьцаа эзэмшигчдийн хурал</div>
    <div class="oc-line"></div>
    <div class="oc-board"><div class="oc-box oc-gov">Төлөөлөн удирдах зөвлөл</div><div class="oc-box oc-side">ТУЗ-ийн нарийн бичгийн дарга</div></div>
    <div class="oc-line"></div>
    <div class="oc-box oc-ceo">Гүйцэтгэх захирал <span>(1)</span></div>
    <div class="oc-line"></div>
  </div>
  <div class="oc-branches">
    <div class="oc-branch">
      <div class="oc-box oc-head">Ерөнхий инженер <span>(1)</span></div>
      <div class="oc-units">
        <div class="oc-unit"><h4>Үйлдвэрлэлийн алба <b>19</b></h4><ul><li>Үйлдвэрлэлийн менежер (1)</li><li>Ээлжийн инженер (5)</li><li>Ээлжийн техникч (10)</li><li>Реле хамгаалалт, автоматжуулалтын инженер (2)</li><li>Техникийн тооцоо, судалгааны мэргэжилтэн (1)</li></ul></div>
        <div class="oc-unit"><h4>Засвар үйлчилгээний хэлтэс <b>7</b></h4><ul><li>Засвар, үйлчилгээний менежер (1)</li><li>Засварын ахлах инженер, төлөвлөгч (1)</li><li>СКАДА инженер (2)</li><li>Шуурхай ажиллагаа, засварын инженер (2)</li><li>СТГ-ын техникч (1)</li></ul></div>
        <div class="oc-unit"><h4>БОХАБЭА, техникийн хяналтын хэлтэс <b>3</b></h4><ul><li>БОХАБЭА-н менежер (1)</li><li>ХАБЭА-н мэргэжилтэн (2)</li></ul></div>
      </div>
    </div>
    <div class="oc-branch">
      <div class="oc-box oc-head">Захиргаа, удирдлагын газар — Захирал <span>(1)</span></div>
      <div class="oc-units">
        <div class="oc-unit"><h4>Захиргааны хэлтэс <b>2</b></h4><ul><li>Захиргааны мэргэжилтэн (1)</li><li>Хянан нийцүүлэлт, хүний нөөцийн мэргэжилтэн (1)</li></ul></div>
        <div class="oc-unit"><h4>Хангамж, үйлчилгээний хэлтэс <b>13</b></h4><ul><li>Хангамж, үйлчилгээний менежер (1)</li><li>Аж ахуйн мэргэжилтэн (2)</li><li>Жолооч (2)</li><li>Туслах ажилтан (2)</li><li>Тогооч (2)</li><li>Үйлчлэгч (4)</li></ul></div>
      </div>
    </div>
    <div class="oc-branch oc-narrow">
      <div class="oc-box oc-head">Санхүүгийн менежер <span>(1)</span></div>
      <div class="oc-units">
        <div class="oc-unit"><h4>Санхүүгийн хэлтэс <b>3</b></h4><ul><li>Нягтлан бодогч (1)</li><li>Худалдан авалтын мэргэжилтэн (1)</li></ul></div>
      </div>
    </div>
  </div>
</div>
    <p class="form-note" style="margin-top:16px">Хаалтанд орон тооны тоог заасан. <a href="images/org-chart.jpg" target="_blank" rel="noopener">Бүтцийн схемийг зургаар үзэх</a></p>
  </div>
</section>

<section class="section section-white">
  <div class="container">
    <h2 class="h2 reveal" style="margin-bottom:40px">Бидний <em>хаяг</em></h2>
    <div class="grid-2" style="align-items:stretch">
      <div class="addr-card reveal">
        <div class="media ratio-wide">{img("office.jpg","Найман Зовхис байр, Улаанбаатар")}</div>
        <div class="addr-body">
          <p class="eyebrow" style="color:#0E6B75">Төв оффис</p>
          <h3 class="h3">Улаанбаатар хот</h3>
          <p>Сүхбаатар дүүрэг, 1-р хороо, Сөүлийн гудамж 21<br>Найман зовхис барилга, 10-р давхар<br>Улаанбаатар 14251</p>
          <p>Утас: <a href="tel:+97670003183">(976) 7000-3183</a><br>И-мэйл: <a href="mailto:info@cea.mn">info@cea.mn</a></p>
          <a class="link-arrow" href="contact.html">Газрын зураг, холбоо барих {ARROW}</a>
        </div>
      </div>
      <div class="addr-card reveal">
        <div class="media ratio-wide">{img("turbines-desert.jpg","Цэций салхин цахилгаан станц")}</div>
        <div class="addr-body">
          <p class="eyebrow" style="color:#0E6B75">Цахилгаан станц</p>
          <h3 class="h3">Цэций салхин цахилгаан станц</h3>
          <p>Өмнөговь аймаг, Цогтцэций сум<br>Сумын төвөөс өмнө зүгт 22 км<br>Улаанбаатар хотоос өмнө зүгт 542 км</p>
          <a class="link-arrow" href="station.html">Станцын тухай {ARROW}</a>
        </div>
      </div>
    </div>
  </div>
</section>

{cta_pair()}''')


PAGES["iso.html"] = ("ISO стандарт – Клин Энержи Ази ХХК",
"Клин Энержи Ази ХХК-ийн ISO 9001:2015, ISO 14001:2015, ISO 45001:2018 болон нэгдсэн менежментийн тогтолцооны гэрчилгээ.",
f'''{page_hero("Бидний тухай", "ISO <span style=\"color:#C8F31D\">стандарт</span>", "Бид чанар, байгаль орчин, хөдөлмөрийн эрүүл мэнд ба аюулгүй байдлын олон улсын стандартын нэгдсэн менежментийн тогтолцоог нэвтрүүлж, гэрчилгээжсэн.")}

<section class="section">
  <div class="container">
    <div class="stats light reveal">
      <div class="stat"><strong>3</strong><span>Олон улсын стандарт</span></div>
      <div class="stat"><strong>2024</strong><span>Анх гэрчилгээжсэн он</span></div>
      <div class="stat"><strong>2027</strong><span>Дахин баталгаажуулалт</span></div>
    </div>
    <div class="iso-list">
      <article class="iso-card reveal">
        <a class="iso-img" href="images/iso4.jpg" target="_blank" rel="noopener">{img("iso4.jpg", "Нэгдсэн менежментийн тогтолцоо гэрчилгээ")}</a>
        <div class="iso-body">
          <h3 class="h3">Нэгдсэн менежментийн тогтолцоо</h3>
          <p class="iso-sub">Integrated Management System</p>
          <p>ISO 9001, ISO 14001, ISO 45001 стандартуудыг нэгтгэсэн</p>
          <dl>
            <dt>Гэрчилгээний дугаар</dt><dd>240109107601</dd>
            <dt>Анх олгосон</dt><dd>2024.01.09</dd>
            <dt>Хүчинтэй хугацаа</dt><dd>2027.01.08 хүртэл</dd>
            <dt>Хамрах хүрээ</dt><dd>Цахилгаан эрчим хүч үйлдвэрлэх, дамжуулах</dd>
          </dl>
        </div>
      </article>
      <article class="iso-card reveal">
        <a class="iso-img" href="images/iso3.jpg" target="_blank" rel="noopener">{img("iso3.jpg", "ISO 9001:2015 гэрчилгээ")}</a>
        <div class="iso-body">
          <h3 class="h3">ISO 9001:2015</h3>
          <p class="iso-sub">Чанарын менежментийн тогтолцоо</p>
          <p>Үйлчилгээ, үйл ажиллагааны чанарыг тогтвортой хангах</p>
          <dl>
            <dt>Гэрчилгээний дугаар</dt><dd>240109017601</dd>
            <dt>Анх олгосон</dt><dd>2024.01.09</dd>
            <dt>Хүчинтэй хугацаа</dt><dd>2027.01.08 хүртэл</dd>
            <dt>Хамрах хүрээ</dt><dd>Цахилгаан эрчим хүч үйлдвэрлэх, дамжуулах</dd>
          </dl>
        </div>
      </article>
      <article class="iso-card reveal">
        <a class="iso-img" href="images/iso1.jpg" target="_blank" rel="noopener">{img("iso1.jpg", "ISO 14001:2015 гэрчилгээ")}</a>
        <div class="iso-body">
          <h3 class="h3">ISO 14001:2015</h3>
          <p class="iso-sub">Байгаль орчны менежментийн тогтолцоо</p>
          <p>Байгаль орчинд үзүүлэх сөрөг нөлөөллийг бууруулах</p>
          <dl>
            <dt>Гэрчилгээний дугаар</dt><dd>240109027601</dd>
            <dt>Анх олгосон</dt><dd>2024.01.09</dd>
            <dt>Хүчинтэй хугацаа</dt><dd>2027.01.08 хүртэл</dd>
            <dt>Хамрах хүрээ</dt><dd>Цахилгаан эрчим хүч үйлдвэрлэх, дамжуулах</dd>
          </dl>
        </div>
      </article>
      <article class="iso-card reveal">
        <a class="iso-img" href="images/iso2.jpg" target="_blank" rel="noopener">{img("iso2.jpg", "ISO 45001:2018 гэрчилгээ")}</a>
        <div class="iso-body">
          <h3 class="h3">ISO 45001:2018</h3>
          <p class="iso-sub">Хөдөлмөрийн эрүүл мэнд, аюулгүй байдлын менежментийн тогтолцоо</p>
          <p>Ажилтан бүрийн амь нас, эрүүл мэндийг хамгаалах</p>
          <dl>
            <dt>Гэрчилгээний дугаар</dt><dd>240109037601</dd>
            <dt>Анх олгосон</dt><dd>2024.01.09</dd>
            <dt>Хүчинтэй хугацаа</dt><dd>2027.01.08 хүртэл</dd>
            <dt>Хамрах хүрээ</dt><dd>Цахилгаан эрчим хүч үйлдвэрлэх, дамжуулах</dd>
          </dl>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section-white">
  <div class="container grid-2" style="align-items:center">
    <div class="stack reveal">
      <h2 class="h2" style="font-size:clamp(28px,3vw,40px)">Гэрчилгээ <em>олгосон</em> байгууллага</h2>
      <p class="lead">Гэрчилгээг TNV Certification Pvt. Ltd олгосон бөгөөд тус байгууллага нь United Accreditation Foundation (UAF)-аар магадлан итгэмжлэгдсэн, IAF-ын олон талт хүлээн зөвшөөрөлтийн гишүүн.</p>
    </div>
    <div class="card reveal" style="padding:36px">
      <h3 class="h3">Хяналтын аудит</h3>
      <ul class="check-list">
        <li>1-р хяналтын аудит: 2024.12.09</li>
        <li>2-р хяналтын аудит: 2025.12.09</li>
        <li>Дахин гэрчилгээжүүлэлт: 2027.01.08</li>
      </ul>
      <p class="form-note" style="margin-top:16px">Гэрчилгээний хүчинтэй эсэхийг <a href="https://www.isoindia.org" target="_blank" rel="noopener">isoindia.org</a>, <a href="https://www.iafcertsearch.org" target="_blank" rel="noopener">iafcertsearch.org</a> сайтаас шалгах боломжтой.</p>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="cta cta-teal reveal">
      <h2>Нэгдсэн менежментийн тогтолцооны бодлого</h2>
      <p>Бодлогын 4 зорилт, түлхүүр үгсийг Тогтвортой хөгжил хуудаснаас үзнэ үү.</p>
      <a class="btn btn-white" href="sustainability.html#policy">Бодлого үзэх {ARROW}</a>
    </div>
  </div>
</section>''')


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SRC / "assets", DIST / "assets")
    (DIST / "images").mkdir(parents=True)
    if (SRC / "images").exists():
        for f in (SRC / "images").iterdir():
            shutil.copy(f, DIST / "images" / f.name)
    import re
    from pages_en import PAGES_EN

    def clean(html, prefix):
        # root-absolute, extension-less URLs: about.html -> /about, index.html -> /
        def page_url(m):
            attr, up, name, rest = m.group(1), m.group(2), m.group(3), m.group(4)
            base = "/" if up else prefix
            return f'{attr}="{base}{"" if name == "index" else name}{rest or ""}'
        html = re.sub(r'(href)="(\.\./)?([a-z0-9-]+)\.html([#?][^"]*)?"', lambda m: page_url(m) + '"', html)
        html = re.sub(r'(src|href|content)="(?:\.\./)?(images|assets)/', r'\1="/\2/', html)
        html = html.replace('https://cea.mn/index.html', 'https://cea.mn/').replace('https://cea.mn/en/index.html', 'https://cea.mn/en/')
        html = re.sub(r'(https://cea\.mn/(?:en/)?[a-z0-9-]+)\.html', r'\1', html)
        return html

    from news_mn import articles_mn, card_mn, CAT_MN
    mn_filters = '<button class="filter" type="button" data-cat="all" aria-pressed="true">Бүгд</button>' + "".join(
        f'<button class="filter" type="button" data-cat="{k}" aria-pressed="false">{v}</button>' for k, v in CAT_MN.items())
    for fn, (title, desc, body) in PAGES.items():
        body = (body.replace("<!--NEWS_MN_HOME-->", "".join(card_mn(i) for i in (6, 7, 22)))
                    .replace("<!--NEWS_MN_FILTERS-->", mn_filters)
                    .replace("<!--NEWS_MN_ARTICLES-->", articles_mn()))
        (DIST / fn).write_text(clean(page(fn, title, desc, body), "/"), encoding="utf-8")
    (DIST / "en").mkdir()
    for fn, (title, desc, body) in PAGES_EN.items():
        (DIST / "en" / fn).write_text(clean(page(fn, title, desc, body, "en"), "/en/"), encoding="utf-8")
    print("built", len(PAGES), "mn +", len(PAGES_EN), "en pages ->", DIST)


if __name__ == "__main__":
    build()
