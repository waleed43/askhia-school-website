#!/usr/bin/env python3
"""Generates the static pages with a shared header and footer. Run: python3 tools/build.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://waleed43.github.io/askhia-school-website/"
WA = "923202223302"

CAMPUSES = [
  dict(id="north-karachi", name="North Karachi Campus", phones=["021-33375406"],
       address="R-337,338, Sector 11-C/1, North Karachi, Karachi", city="Karachi",
       img="campus-north-karachi.webp", w=396, h=285, alt="Building of the ASKHIA North Karachi Campus"),
  dict(id="satellite-town", name="Satellite Town Campus", phones=["0334-2813087"],
       address="Main road near Allah Wala Chowk, Satellite Town, Mirpurkhas", city="Mirpurkhas",
       img="campus-satellite-town.webp", w=396, h=231, alt="Building of the ASKHIA Satellite Town Campus, Mirpurkhas"),
  dict(id="adam-town", name="Adam Town Campus", phones=["0302-2358067"],
       address="Banglow No. 29, Block B, Adam Town, Mirpurkhas", city="Mirpurkhas",
       img="campus-adam-town.webp", w=396, h=249, alt="Building of the ASKHIA Adam Town Campus, Mirpurkhas"),
  dict(id="jamnadas", name="Jamnadas Colony Campus (Boys Section)", phones=["0233-822625", "0302-3314057"],
       address="Main road near Faizan-e-Madina, Shahbaz Town, Mirpurkhas", city="Mirpurkhas",
       img="campus-jamnadas.webp", w=396, h=255, alt="Building of the ASKHIA Jamnadas Colony Campus (Boys Section), Mirpurkhas"),
  dict(id="ece-girls", name="ECE &amp; Girls Section", phones=["0304-3315133"],
       address="Main road near Faizan-e-Madina, Shahbaz Town, Mirpurkhas", city="Mirpurkhas",
       img="campus-ece-girls.webp", w=396, h=249, alt="Building of the ASKHIA ECE &amp; Girls Section, Mirpurkhas"),
]

NAV = [("index.html","Home"),("about.html","About Us"),("academics.html","Academics"),
       ("why-choose.html","Why Choose ASKHIA"),("campuses.html","Our Campuses"),("gallery.html","Gallery"),
       ("admissions.html","Admissions"),("notices.html","Notices &amp; News"),("parent-portal.html","Parent Portal"),
       ("contact.html","Contact Us")]

def tel(p): return "tel:" + p.replace("-", "")

def icon(name):
    paths = {
      "phone": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',
      "wa": '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.25-.12-1.46-.72-1.69-.8-.23-.08-.39-.12-.56.12-.16.25-.64.8-.78.97-.14.16-.29.18-.53.06a6.7 6.7 0 0 1-3.35-2.93c-.25-.43.25-.4.72-1.33a.46.46 0 0 0-.02-.44c-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48a.92.92 0 0 0-.66.31 2.8 2.8 0 0 0-.87 2.08 4.86 4.86 0 0 0 1.02 2.58 11.1 11.1 0 0 0 4.26 3.77c1.58.68 2.2.74 3 .62a2.55 2.55 0 0 0 1.68-1.19 2.07 2.07 0 0 0 .14-1.19c-.06-.1-.22-.16-.47-.28z"/>',
      "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/>',
      "mail": '<path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/>',
    }
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{paths[name]}</svg>'

def header(page):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == page else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="ASKHIA Progressive Public School, home">
      <span class="brand-text" aria-hidden="true"><span class="brand-name">ASKHIA</span><span class="brand-sub"><span>Progressive</span><span>Public School</span></span></span>
      <span class="brand-badge" aria-hidden="true"><span>Since 1999</span><strong>25</strong><span>Years and counting</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span class="nav-toggle-bars" aria-hidden="true"></span><span class="nav-toggle-text">Menu</span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul>
        {"".join(items)}
      </ul>
      <a class="btn btn-accent nav-cta" href="admissions.html">Admission Enquiry</a>
    </nav>
  </div>
</header>'''

def footer():
    links = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)
    camps = "".join(
        f'<li><strong>{c["name"]}</strong><br>' + " | ".join(f'<a href="{tel(p)}">{p}</a>' for p in c["phones"]) + "</li>"
        for c in CAMPUSES)
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">ASKHIA Progressive Public School</p>
      <p>Toddler to Matriculation. Campuses in Karachi and Mirpurkhas. Since 1999.</p>
      <ul class="social">
        <li><a href="https://www.facebook.com/askhiamps" rel="noopener">Facebook</a></li>
        <li><a href="https://www.youtube.com/@AskhiaPPHS" rel="noopener">YouTube</a></li>
        <li><a href="https://www.askhia.blogspot.com" rel="noopener">Blog</a></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-h">Pages</h2>
      <ul class="footer-links">{links}</ul>
    </div>
    <div>
      <h2 class="footer-h">Campuses</h2>
      <ul class="footer-camps">{camps}</ul>
    </div>
    <div>
      <h2 class="footer-h">Contact</h2>
      <ul class="footer-links">
        <li>WhatsApp: <a href="https://wa.me/{WA}" rel="noopener">0320-2223302</a></li>
        <li>Email: <a href="mailto:askhiamps@yahoo.com">askhiamps@yahoo.com</a></li>
        <li><a href="admissions.html">Online admission enquiry</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>&copy; <span data-year>2027</span> ASKHIA Progressive Public School. All rights reserved.</p>
  </div>
</footer>
<div class="float-actions" aria-label="Quick contact">
  <a class="float-btn float-wa" href="https://wa.me/{WA}" rel="noopener" aria-label="Chat with ASKHIA on WhatsApp, 0320-2223302">{icon("wa")}<span>WhatsApp</span></a>
  <a class="float-btn float-call" href="tel:03202223302" aria-label="Call ASKHIA, 0320-2223302">{icon("phone")}<span>Call</span></a>
</div>'''

def org_jsonld():
    deps = []
    for c in CAMPUSES:
        street = c["address"].rsplit(", ", 1)[0]
        deps.append({
          "@type": "EducationalOrganization",
          "name": "ASKHIA Progressive Public School - " + c["name"].replace("&amp;", "&"),
          "telephone": ["+92" + p.replace("-", "")[1:] for p in c["phones"]],
          "address": {"@type": "PostalAddress", "streetAddress": street, "addressLocality": c["city"], "addressCountry": "PK"}
        })
    data = {
      "@context": "https://schema.org",
      "@type": "EducationalOrganization",
      "name": "ASKHIA Progressive Public School",
      "alternateName": "APPS",
      "url": BASE,
      "logo": BASE + "assets/img/logo.svg",
      "foundingDate": "1999",
      "email": "askhiamps@yahoo.com",
      "telephone": "+923202223302",
      "sameAs": ["https://www.facebook.com/askhiamps", "https://www.youtube.com/@AskhiaPPHS", "https://www.askhia.blogspot.com"],
      "department": deps
    }
    return json.dumps(data, indent=1, ensure_ascii=False)

def breadcrumb(page, label):
    if page == "index.html": return ""
    data = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Home","item":BASE},
      {"@type":"ListItem","position":2,"name":label.replace("&amp;","&"),"item":BASE+page}]}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=1) + '\n</script>'

def page_hero(title, lead, crumb):
    return f'''<section class="page-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">{crumb}</span></nav>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''

def render(p):
    extra_ld = p.get("jsonld", "")
    scripts = "".join(f'<script src="{s}" defer></script>' for s in ["assets/js/main.js"] + p.get("scripts", []))
    canon = BASE + ("" if p["file"] == "index.html" else p["file"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ASKHIA Progressive Public School">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}assets/img/og-image.jpg">
<meta property="og:locale" content="en_PK">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2E1C5A">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">
{org_jsonld()}
</script>
{breadcrumb(p["file"], p["nav"])}
{extra_ld}
</head>
<body>
{header(p["file"])}
<main id="main">
{p["body"]}
</main>
{footer()}
{scripts}
</body>
</html>
'''

DRAFT = '<p class="draft-note"><strong>Draft:</strong> this text is a draft prepared for the website and needs to be confirmed or replaced by the school.</p>'

def campus_card(c, heading="h2"):
    phones = "".join(f'<li><a class="tel" href="{tel(p)}">{icon("phone")}<span>{p}</span></a></li>' for p in c["phones"])
    q = (c["name"].replace("&amp;", "and") + ", " + c["address"]).replace(" ", "+").replace("&", "and")
    first = c["phones"][0]
    return f'''<article class="card campus-card" id="{c["id"]}">
  <img class="campus-img" src="assets/img/{c["img"]}" width="{c["w"]}" height="{c["h"]}" loading="lazy" alt="{c["alt"]}">
  <div class="card-body">
    <{heading}>{c["name"]}</{heading}>
    <p class="campus-address">{icon("pin")}<span>{c["address"]}</span></p>
    <ul class="campus-phones">{phones}</ul>
    <div class="card-actions">
      <a class="btn btn-primary" href="{tel(first)}">Call now</a>
      <a class="btn btn-outline" href="https://www.google.com/maps/search/?api=1&amp;query={q}" rel="noopener" target="_blank">View on Google Maps<span class="sr-only"> (opens in a new tab)</span></a>
    </div>
  </div>
</article>'''

ACTIVITIES = [
  ("annual-function", "Annual Function", "Events"),
  ("meelad", "Meelad Program", "Events"),
  ("pakistan-day", "Pakistan Day", "Events"),
  ("culture-day", "Culture Day", "Events"),
  ("science-exhibition", "Science Exhibition", "Exhibitions"),
  ("presentation-day", "Presentation Day", "Activities"),
  ("one-dish", "One Dish Party", "Activities"),
  ("painting", "Painting Competition", "Activities"),
  ("sports-day", "Sports Day", "Sports"),
  ("kashmir-day", "Kashmir Day", "Events"),
  ("birthday", "Birthday Celebration", "Activities"),
  ("study-tours", "Study Tours", "Activities"),
]

def gallery_items():
    out = []
    for slug, name, cat in ACTIVITIES:
        src = f"assets/img/activity-{slug}.webp"
        out.append(f'''<li class="gallery-item" data-cat="{cat}">
      <button class="gallery-btn" type="button" data-full="{src}" data-caption="{name}">
        <img src="{src}" width="274" height="274" loading="lazy" alt="Students at the {name} at ASKHIA Progressive Public School">
        <span class="gallery-caption">{name}<small>{cat}</small></span>
      </button>
    </li>''')
    return "\n    ".join(out)

CLASS_OPTIONS = ["Toddler", "Prep", "Class I", "Class II", "Class III", "Class IV", "Class V", "Class VI", "Class VII", "Class VIII", "Class IX", "Class X"]

def enquiry_form(fid, heading):
    classes = "".join(f'<option value="{c}">{c}</option>' for c in CLASS_OPTIONS)
    camps = "".join(f'<option value="{c["name"].replace("&amp;", "&")}">{c["name"]}</option>' for c in CAMPUSES)
    return f'''<form class="form" id="{fid}" data-enquiry novalidate aria-labelledby="{fid}-title">
      <h2 id="{fid}-title">{heading}</h2>
      <p class="form-hint">Fields marked <span aria-hidden="true">*</span><span class="sr-only">with an asterisk</span> are required. When you send the form, WhatsApp opens with your details filled in, ready to send to 0320-2223302.</p>
      <div class="form-grid">
        <div class="field">
          <label for="{fid}-parent">Parent name <span aria-hidden="true">*</span></label>
          <input id="{fid}-parent" name="parent" type="text" autocomplete="name" required maxlength="80">
          <p class="error" id="{fid}-parent-err" hidden></p>
        </div>
        <div class="field">
          <label for="{fid}-phone">Phone number <span aria-hidden="true">*</span></label>
          <input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20" placeholder="03XX-XXXXXXX">
          <p class="error" id="{fid}-phone-err" hidden></p>
        </div>
        <div class="field">
          <label for="{fid}-child">Child name <span aria-hidden="true">*</span></label>
          <input id="{fid}-child" name="child" type="text" required maxlength="80">
          <p class="error" id="{fid}-child-err" hidden></p>
        </div>
        <div class="field">
          <label for="{fid}-class">Class <span aria-hidden="true">*</span></label>
          <select id="{fid}-class" name="class" required>
            <option value="">Select a class</option>
            {classes}
          </select>
          <p class="error" id="{fid}-class-err" hidden></p>
        </div>
        <div class="field field-full">
          <label for="{fid}-campus">Campus <span aria-hidden="true">*</span></label>
          <select id="{fid}-campus" name="campus" required>
            <option value="">Select a campus</option>
            {camps}
          </select>
          <p class="error" id="{fid}-campus-err" hidden></p>
        </div>
        <div class="field field-full">
          <label for="{fid}-message">Message</label>
          <textarea id="{fid}-message" name="message" rows="4" maxlength="600"></textarea>
        </div>
      </div>
      <div class="form-actions">
        <button class="btn btn-wa" type="submit">{icon("wa")}Send on WhatsApp</button>
        <button class="btn btn-outline" type="button" data-email>Send by email instead</button>
      </div>
      <p class="form-status" role="status" aria-live="polite"></p>
      <p class="form-alt">Prefer email? Use “Send by email instead”, or write to <a href="mailto:askhiamps@yahoo.com">askhiamps@yahoo.com</a>.</p>
    </form>'''

HOME = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-text">
      <p class="eyebrow">Since 1999 · 25 years and counting</p>
      <h1>ASKHIA Progressive Public School</h1>
      <p class="hero-lead">Quality education and character building from Toddler to Matriculation, with campuses in Karachi and Mirpurkhas.</p>
      <div class="hero-actions">
        <a class="btn btn-accent" href="admissions.html">Admission Enquiry</a>
        <a class="btn btn-light" href="campuses.html">Find a Campus</a>
      </div>
    </div>
    <div class="hero-media">
      <img class="hero-circle hero-circle-main" src="assets/img/girls-reading.webp" width="627" height="627" alt="ASKHIA students in school uniform reading and holding books">
      <img class="hero-circle hero-circle-sub" src="assets/img/exhibition-models.webp" width="627" height="627" alt="Students presenting models at a school exhibition">
    </div>
  </div>
  <div class="hero-strip">
    <picture>
      <source srcset="assets/img/hero-field.webp" type="image/webp">
      <img src="assets/img/hero-field.jpg" width="936" height="246" alt="ASKHIA students lined up on the school ground for assembly">
    </picture>
  </div>
</section>

<aside class="announce" aria-label="Admission announcement">
  <div class="wrap announce-inner">
    <p><strong>Admissions:</strong> For admission enquiries from Toddler to Class X, contact your nearest campus or send an online enquiry.</p>
    <a class="btn btn-primary btn-sm" href="admissions.html">Enquire now</a>
  </div>
</aside>

<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Welcome</p>
      <h2>About our school</h2>
      <p>ASKHIA Progressive Public School, founded in 1999, teaches children from Toddler to Matriculation. The school follows the Cambridge &amp; Oxford published syllabus and runs five campuses: one in North Karachi and four in Mirpurkhas.</p>
      <p>Alongside classroom learning, students take part in computer education, Taekwondo and a full calendar of annual activities, including the Annual Function, Science Exhibition, Sports Day and Study Tours.</p>
      <a class="text-link" href="about.html">Read more about us →</a>
    </div>
    <figure class="split-media">
      <img src="assets/img/boys-writing.webp" width="547" height="547" loading="lazy" alt="ASKHIA students writing in their notebooks in class">
    </figure>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap">
    <p class="eyebrow">Highlights</p>
    <h2>Why families choose ASKHIA</h2>
    <ul class="grid cards-4 highlights">
      <li class="card"><img src="assets/img/feature-ece.webp" width="251" height="251" loading="lazy" alt=""><h3>ECE-qualified staff</h3><p>ECE qualified staff for kindergarten.</p></li>
      <li class="card"><img src="assets/img/feature-computer.webp" width="242" height="242" loading="lazy" alt=""><h3>Computer Lab</h3><p>Computer education in the school computer lab.</p></li>
      <li class="card"><img src="assets/img/feature-cctv.webp" width="251" height="251" loading="lazy" alt=""><h3>CCTV security</h3><p>CCTV security system on campus.</p></li>
      <li class="card"><img src="assets/img/feature-syllabus.webp" width="242" height="242" loading="lazy" alt=""><h3>Cambridge &amp; Oxford</h3><p>Cambridge &amp; Oxford published syllabus.</p></li>
    </ul>
    <p class="center"><a class="btn btn-outline" href="why-choose.html">See all reasons to choose ASKHIA</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow">Explore</p>
    <h2>Find what you need</h2>
    <ul class="grid cards-3 link-cards">
      <li><a class="card link-card" href="academics.html"><h3>Academics</h3><p>Early Childhood, Primary and Secondary to Matric, plus the school uniform.</p></a></li>
      <li><a class="card link-card" href="campuses.html"><h3>Our Campuses</h3><p>Addresses and phone numbers for all five campuses.</p></a></li>
      <li><a class="card link-card" href="gallery.html"><h3>Gallery</h3><p>Events, activities, sports and exhibitions through the school year.</p></a></li>
      <li><a class="card link-card" href="admissions.html"><h3>Admissions</h3><p>Admission process, required documents and the online enquiry form.</p></a></li>
      <li><a class="card link-card" href="notices.html"><h3>Notices &amp; News</h3><p>School announcements and updates.</p></a></li>
      <li><a class="card link-card" href="parent-portal.html"><h3>Parent Portal</h3><p>Eduportal access and fee information.</p></a></li>
    </ul>
  </div>
</section>

<section class="section section-navy">
  <div class="wrap split">
    <div>
      <p class="eyebrow eyebrow-light">Annual activities</p>
      <h2>A year full of learning beyond the classroom</h2>
      <p>Annual Function, Meelad Program, Pakistan Day, Culture Day, Science Exhibition, Presentation Day, One Dish Party, Painting Competition, Sports Day, Kashmir Day, Birthday Celebration and Study Tours.</p>
      <a class="btn btn-accent" href="gallery.html">View the gallery</a>
    </div>
    <div class="activity-preview" aria-hidden="true">
      <img src="assets/img/activity-sports-day.webp" width="274" height="274" loading="lazy" alt="">
      <img src="assets/img/activity-science-exhibition.webp" width="274" height="274" loading="lazy" alt="">
      <img src="assets/img/activity-painting.webp" width="274" height="274" loading="lazy" alt="">
      <img src="assets/img/activity-annual-function.webp" width="269" height="269" loading="lazy" alt="">
    </div>
  </div>
</section>
'''

ABOUT = page_hero("About Us", "Our vision, mission and educational philosophy.", "About Us") + f'''
<section class="section">
  <div class="wrap grid cards-2">
    <article class="card text-card">
      <h2>Our Vision</h2>
      {DRAFT}
      <p>To be a school where every child, from Toddler to Matriculation, grows in knowledge, character and confidence, supported by dedicated teachers and involved parents.</p>
    </article>
    <article class="card text-card">
      <h2>Our Mission</h2>
      {DRAFT}
      <ul>
        <li>To develop and enhance our school performance.</li>
        <li>To focus on quality education and character building.</li>
        <li>To strive for the highest academic standards and discipline.</li>
      </ul>
    </article>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap split">
    <div>
      <h2>Educational Philosophy</h2>
      {DRAFT}
      <p>We see education as an un-ending and ongoing process. Our aim is quality education together with character building, high academic standards and discipline, so that students are prepared not only for examinations but for life.</p>
      <p>We believe this works best with a supportive and involved parent community and dedicated, highly skilful staff.</p>
    </div>
    <figure class="split-media">
      <img src="assets/img/girls-reading.webp" width="627" height="627" loading="lazy" alt="ASKHIA students in school uniform reading and holding books">
    </figure>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    <h2>Director’s Message</h2>
    <blockquote class="quote">
      <p>Education is an un-ending and ongoing process. On assuming the office as Director of the prestigious Askhia Progressive Public School, I convey my immense pleasure in getting an opportunity to work and fruitfully interact with all members of staff, students and their parents.</p>
      <p>My commitment is to lead the school with enthusiasm and passion to reach our goals.</p>
      <ul>
        <li>To develop and enhance our school performance.</li>
        <li>Focus on quality education and character building.</li>
        <li>Strive for the highest academic standards and discipline.</li>
      </ul>
      <p>Askhia progressive Public School is special gift of Allah for the area with a supportive and involved parent community, dedicated and highly skilful staff, excellent resources and buildings and the most fantastic students to work with.</p>
      <footer>— Director, Askhia Progressive Public School</footer>
    </blockquote>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap">
    <h2>At a glance</h2>
    <ul class="grid cards-3 facts">
      <li class="card"><p class="fact">1999</p><p>Founded</p></li>
      <li class="card"><p class="fact">Toddler – X</p><p>Early Childhood to Matriculation</p></li>
      <li class="card"><p class="fact">5 campuses</p><p>Karachi and Mirpurkhas</p></li>
    </ul>
  </div>
</section>
'''

ACADEMICS = page_hero("Academics", "From Toddler to Matriculation, following the Cambridge &amp; Oxford published syllabus.", "Academics") + f'''
<section class="section">
  <div class="wrap">
    <h2>Stages of learning</h2>
    <ol class="grid cards-3 stages">
      <li class="card stage">
        <p class="stage-tag">Early Childhood</p>
        <h3>Toddler &amp; Prep</h3>
        <p>The early years, taught by ECE qualified staff for kindergarten, where children begin their school journey in a caring and disciplined environment.</p>
      </li>
      <li class="card stage">
        <p class="stage-tag">Primary</p>
        <h3>Class I – V</h3>
        <p>Primary classes build strong foundations in core subjects, with computer education and regular activities.</p>
      </li>
      <li class="card stage">
        <p class="stage-tag">Secondary to Matric</p>
        <h3>Class VI – X</h3>
        <p>Secondary classes lead students to Matriculation, with well-equipped laboratories and a focus on academic standards and discipline.</p>
      </li>
    </ol>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap split">
    <div>
      <h2>Cambridge &amp; Oxford Published Syllabus</h2>
      <p>ASKHIA Progressive Public School follows the Cambridge &amp; Oxford published syllabus.</p>
      <ul class="ticks">
        <li>ECE qualified staff for kindergarten</li>
        <li>Computer Lab</li>
        <li>Well Equipped Laboratories</li>
        <li>English speaking environment</li>
        <li>Islamic Verses &amp; Hadith</li>
      </ul>
      <a class="text-link" href="why-choose.html">More about what ASKHIA offers →</a>
    </div>
    <figure class="split-media wide">
      <img src="assets/img/computer-lab-room.webp" width="1060" height="264" loading="lazy" alt="Students working at computers in the school computer lab">
    </figure>
  </div>
</section>

<section class="section" id="uniform">
  <div class="wrap">
    <h2>School Uniform</h2>
    <div class="grid cards-2">
      <article class="card text-card">
        <h3>Class Toddler to Class 2nd</h3>
        <dl class="uniform">
          <dt>Boys</dt>
          <dd>Yellow half sleeves shirt, Navy blue pants, Black shoes, white socks, Belt and school logo tie.</dd>
          <dt>Girls</dt>
          <dd>Yellow Half sleeves shirt with denim blue check skirt, Black shoes, white socks / tights.</dd>
        </dl>
      </article>
      <article class="card text-card">
        <h3>Class 3rd to Matric</h3>
        <dl class="uniform">
          <dt>Boys</dt>
          <dd>White shirt with Malaysian black pants, Black shoes, white socks, Belt and blue tie with Maroon, Dark blue and Sky blue lines.</dd>
          <dt>Girls</dt>
          <dd>White coat collar shirt with Malaysian black pocket ribbon &amp; white shalwar, Black shoes, white socks, Malaysian black sash [III to V] and white dopatta with Malaysian black ribbons. [VI to X]</dd>
        </dl>
      </article>
    </div>
  </div>
</section>
'''

FEATURES = [
  ("feature-ece", "Qualified teachers", "Dedicated and highly skilful staff."),
  ("feature-ece", "ECE-qualified staff", "ECE qualified staff for kindergarten."),
  ("feature-computer", "Computer education &amp; Computer Lab", "Computer education for students in the school computer lab."),
  (None, "Taekwondo", "Taekwondo training for students."),
  ("feature-cctv", "CCTV security system", "CCTV security system on campus."),
  (None, "Solar-powered facilities", "Solar-powered facilities."),
  ("feature-generator", "Standby generators", "Stand by Generators."),
  ("feature-labs", "Well-equipped laboratories", "Well Equipped Laboratories."),
  ("feature-english", "English-speaking environment", "English speaking environment."),
  ("feature-discipline", "Discipline", "Fully disciplined and attractive environment."),
  ("feature-islamic", "Islamic Verses &amp; Hadith", "Islamic Verses &amp; Hadith."),
]
def feature_media(img, title):
    if img:
        return f'<img src="assets/img/{img}.webp" width="251" height="251" loading="lazy" alt="">'
    if "Taekwondo" in title:
        return '<span class="feature-icon" aria-hidden="true"><svg viewBox="0 0 64 64"><circle cx="32" cy="12" r="6" fill="currentColor"/><path d="M30 20c-4 1-7 4-8 8l-3 9 5 2 3-7 2 6-9 8 3 4 10-8 5 3 2 11h5l-1-14-6-5 2-9 6 4 6-2-2-4-7-3-3-3z" fill="currentColor"/></svg></span>'
    return '<span class="feature-icon" aria-hidden="true"><svg viewBox="0 0 64 64"><circle cx="32" cy="26" r="11" fill="currentColor"/><g stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M32 6v6M32 40v3M12 26h6M46 26h6M18 12l4 4M46 12l-4 4M18 40l4-4M46 40l-4-4"/></g><rect x="14" y="44" width="36" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="3"/><path d="M26 44v14M38 44v14M14 51h36" stroke="currentColor" stroke-width="2"/></svg></span>'

WHY = page_hero("Why Choose ASKHIA", "Qualified teachers, computer education, Taekwondo, CCTV security and solar-powered facilities.", "Why Choose ASKHIA") + f'''
<section class="section">
  <div class="wrap">
    <ul class="grid cards-3 features">
      {"".join(f'<li class="card feature">{feature_media(img, t)}<h2>{t}</h2><p>{d}</p></li>' for img, t, d in FEATURES)}
    </ul>
  </div>
</section>
<section class="section section-tint">
  <div class="wrap split">
    <figure class="split-media wide">
      <img src="assets/img/taekwondo.webp" width="1060" height="278" loading="lazy" alt="Students practising Taekwondo in the school hall">
    </figure>
    <div>
      <h2>Learning that builds character</h2>
      <p>Along with the Cambridge &amp; Oxford published syllabus, students learn in a fully disciplined and attractive environment, with an English speaking environment and Islamic Verses &amp; Hadith.</p>
      <a class="btn btn-primary" href="admissions.html">Admission Enquiry</a>
    </div>
  </div>
</section>
'''

CAMPUSES_PAGE = page_hero("Our Campuses", "Five campuses in Karachi and Mirpurkhas. Tap a number to call the campus.", "Our Campuses") + f'''
<section class="section">
  <div class="wrap grid cards-3 campus-grid">
    {"".join(campus_card(c) for c in CAMPUSES)}
  </div>
</section>
<section class="section section-tint">
  <div class="wrap center">
    <h2>General enquiries</h2>
    <p>WhatsApp: <a href="https://wa.me/{WA}" rel="noopener">0320-2223302</a> · Email: <a href="mailto:askhiamps@yahoo.com">askhiamps@yahoo.com</a></p>
    <a class="btn btn-accent" href="contact.html">Contact us</a>
  </div>
</section>
'''

GALLERY = page_hero("Gallery", "School events, activities, sports and exhibitions.", "Gallery") + f'''
<section class="section">
  <div class="wrap">
    <div class="filters" role="group" aria-label="Filter gallery by category">
      <button type="button" class="filter is-active" data-filter="All" aria-pressed="true">All</button>
      <button type="button" class="filter" data-filter="Events" aria-pressed="false">Events</button>
      <button type="button" class="filter" data-filter="Activities" aria-pressed="false">Activities</button>
      <button type="button" class="filter" data-filter="Sports" aria-pressed="false">Sports</button>
      <button type="button" class="filter" data-filter="Exhibitions" aria-pressed="false">Exhibitions</button>
    </div>
    <p class="sr-only" role="status" aria-live="polite" id="gallery-status"></p>
    <ul class="gallery-grid" id="gallery-grid">
    {gallery_items()}
    </ul>
    <p class="note">Photos are taken from the school brochure. The school can add more photos of events, sports and exhibitions here.</p>
  </div>
</section>
<dialog class="lightbox" id="lightbox" aria-labelledby="lightbox-caption">
  <button class="lightbox-close" type="button" aria-label="Close image">&times;</button>
  <img id="lightbox-img" src="assets/img/activity-annual-function.webp" alt="">
  <p id="lightbox-caption"></p>
</dialog>
'''

ADMISSIONS = page_hero("Admissions", "Admission process, required documents and online admission enquiry.", "Admissions") + f'''
<section class="section">
  <div class="wrap grid cards-2">
    <article class="card text-card">
      <p class="stage-tag">Toddler – Prep</p>
      <h2>Early Childhood admission</h2>
      <p>An informal individual assessment test is taken combined with an interview with both the parents. A child will have to complete 3+ years by start of the academic year he / she is being admitted.</p>
    </article>
    <article class="card text-card">
      <p class="stage-tag">Class I and onward</p>
      <h2>Class I to Class X admission</h2>
      <p>Class – I and Onward, student will be tested in three subjects – Mathematics, Urdu and English. The pass percentage is 50%.</p>
    </article>
  </div>
</section>

<section class="section section-tint">
  <div class="wrap narrow">
    <h2>Documents to attach with the Admission Form</h2>
    <ul class="ticks docs">
      <li>Original Pass Certificate and Character Certificate from last institution attended.</li>
      <li>2 recent passport size photographs.</li>
      <li>Attested photocopy of Birth Certificate by NADRA / Form-B.</li>
      <li>Report card from last school.</li>
      <li>NIC of father.</li>
    </ul>
    <p>For questions about admission, call your <a href="campuses.html">nearest campus</a> or WhatsApp <a href="https://wa.me/{WA}" rel="noopener">0320-2223302</a>.</p>
  </div>
</section>

<section class="section" id="enquiry">
  <div class="wrap narrow">
    {enquiry_form("admission-form", "Online Admission Enquiry")}
  </div>
</section>
'''

NOTICES = page_hero("Notices &amp; News", "School announcements and updates.", "Notices &amp; News") + '''
<section class="section">
  <div class="wrap narrow">
    <p class="note">Notices on this page are loaded from <code>notices.json</code>. The school can edit that file to add, change or remove notices.</p>
    <div id="notices" class="notices" aria-live="polite">
      <p>Loading notices…</p>
      <noscript><p>Please enable JavaScript to see the latest notices, or contact the school on WhatsApp 0320-2223302.</p></noscript>
    </div>
  </div>
</section>
'''

PORTAL = page_hero("Parent Portal", "Eduportal access and fee information for parents.", "Parent Portal") + f'''
<section class="section">
  <div class="wrap grid cards-2">
    <article class="card text-card">
      <h2>Eduportal</h2>
      <p>Parents can use the Eduportal to follow their child’s school information.</p>
      <p><a class="btn btn-primary" href="#eduportal" data-placeholder-link aria-describedby="eduportal-note">Open Eduportal</a></p>
      <p class="draft-note" id="eduportal-note"><strong>Placeholder:</strong> the Eduportal link will be added here once the school provides the Eduportal web address.</p>
    </article>
    <article class="card text-card">
      <h2>Need help?</h2>
      <p>For help with Eduportal access or fee information, please contact your campus office.</p>
      <a class="text-link" href="campuses.html">Campus contact details →</a>
    </article>
  </div>
</section>

<section class="section section-tint" id="fees">
  <div class="wrap">
    <h2>Fee Information</h2>
    <p>For fee details, please contact your campus office.</p>
    <div class="table-wrap">
      <table class="fees">
        <caption>Fee structure <span class="draft-inline">Placeholder: to be filled in by the school</span></caption>
        <thead><tr><th scope="col">Class</th><th scope="col">Fee details</th></tr></thead>
        <tbody>
          <tr><th scope="row">Toddler – Prep</th><td>Contact your campus office</td></tr>
          <tr><th scope="row">Class I – V</th><td>Contact your campus office</td></tr>
          <tr><th scope="row">Class VI – X</th><td>Contact your campus office</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
'''

def contact_form():
    fid = "contact-form"
    return f'''<form class="form" id="{fid}" data-contact novalidate aria-labelledby="{fid}-title">
      <h2 id="{fid}-title">Send us a message</h2>
      <p class="form-hint">Fields marked <span aria-hidden="true">*</span><span class="sr-only">with an asterisk</span> are required. When you send the form, WhatsApp opens with your message filled in, ready to send to 0320-2223302.</p>
      <div class="form-grid">
        <div class="field">
          <label for="{fid}-name">Your name <span aria-hidden="true">*</span></label>
          <input id="{fid}-name" name="name" type="text" autocomplete="name" required maxlength="80">
          <p class="error" id="{fid}-name-err" hidden></p>
        </div>
        <div class="field">
          <label for="{fid}-phone">Phone number <span aria-hidden="true">*</span></label>
          <input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20" placeholder="03XX-XXXXXXX">
          <p class="error" id="{fid}-phone-err" hidden></p>
        </div>
        <div class="field field-full">
          <label for="{fid}-campus">Campus</label>
          <select id="{fid}-campus" name="campus">
            <option value="">Any campus</option>
            {"".join(f'<option value="{c["name"].replace("&amp;", "&")}">{c["name"]}</option>' for c in CAMPUSES)}
          </select>
        </div>
        <div class="field field-full">
          <label for="{fid}-message">Message <span aria-hidden="true">*</span></label>
          <textarea id="{fid}-message" name="message" rows="4" maxlength="600" required></textarea>
          <p class="error" id="{fid}-message-err" hidden></p>
        </div>
      </div>
      <div class="form-actions">
        <button class="btn btn-wa" type="submit">{icon("wa")}Send on WhatsApp</button>
        <button class="btn btn-outline" type="button" data-email>Send by email instead</button>
      </div>
      <p class="form-status" role="status" aria-live="polite"></p>
      <p class="form-alt">Prefer email? Use “Send by email instead”, or write to <a href="mailto:askhiamps@yahoo.com">askhiamps@yahoo.com</a>.</p>
    </form>'''

CONTACT = page_hero("Contact Us", "Reach ASKHIA Progressive Public School by phone, WhatsApp or email.", "Contact Us") + f'''
<section class="section">
  <div class="wrap contact-grid">
    <div>
      {contact_form()}
    </div>
    <aside class="contact-info" aria-label="School contact information">
      <h2>School information</h2>
      <ul class="info-list">
        <li>{icon("wa")}<span>WhatsApp: <a href="https://wa.me/{WA}" rel="noopener">0320-2223302</a></span></li>
        <li>{icon("mail")}<span>Email: <a href="mailto:askhiamps@yahoo.com">askhiamps@yahoo.com</a></span></li>
        <li><span class="ico-text" aria-hidden="true">B</span><span>Blog: <a href="https://www.askhia.blogspot.com" rel="noopener">www.askhia.blogspot.com</a></span></li>
        <li><span class="ico-text" aria-hidden="true">f</span><span>Facebook: <a href="https://www.facebook.com/askhiamps" rel="noopener">askhiamps</a></span></li>
        <li><span class="ico-text" aria-hidden="true">▶</span><span>YouTube: <a href="https://www.youtube.com/@AskhiaPPHS" rel="noopener">AskhiaPPHS</a></span></li>
      </ul>
      <h2>Campus numbers</h2>
      <ul class="info-camps">
        {"".join(f'<li><a href="campuses.html#{c["id"]}"><strong>{c["name"]}</strong></a><br>' + " | ".join(f'<a href="{tel(p)}">{p}</a>' for p in c["phones"]) + "</li>" for c in CAMPUSES)}
      </ul>
    </aside>
  </div>
</section>
'''

PAGES = [
 dict(file="index.html", nav="Home", title="ASKHIA Progressive Public School | Toddler to Matric, Karachi &amp; Mirpurkhas",
      desc="ASKHIA Progressive Public School, since 1999: Toddler to Matriculation, Cambridge &amp; Oxford published syllabus, five campuses in Karachi and Mirpurkhas.", body=HOME),
 dict(file="about.html", nav="About Us", title="About Us | ASKHIA Progressive Public School",
      desc="About ASKHIA Progressive Public School, founded in 1999: our vision, mission, educational philosophy and the Director’s message.", body=ABOUT),
 dict(file="academics.html", nav="Academics", title="Academics: Toddler to Matric | ASKHIA Progressive Public School",
      desc="Academics at ASKHIA: Early Childhood (Toddler, Prep), Primary (Class I–V) and Secondary to Matric (VI–X), Cambridge &amp; Oxford published syllabus and school uniform.", body=ACADEMICS),
 dict(file="why-choose.html", nav="Why Choose ASKHIA", title="Why Choose ASKHIA | ASKHIA Progressive Public School",
      desc="Why choose ASKHIA: qualified teachers, ECE-qualified staff, computer lab, Taekwondo, CCTV, solar power, standby generators, well-equipped labs and discipline.", body=WHY),
 dict(file="campuses.html", nav="Our Campuses", title="Our Campuses in Karachi &amp; Mirpurkhas | ASKHIA Progressive Public School",
      desc="ASKHIA campuses: North Karachi, Satellite Town, Adam Town, Jamnadas Colony (Boys Section) and ECE &amp; Girls Section, with addresses and phone numbers.", body=CAMPUSES_PAGE),
 dict(file="gallery.html", nav="Gallery", title="Gallery: Events, Activities, Sports &amp; Exhibitions | ASKHIA Progressive Public School",
      desc="Gallery of ASKHIA Progressive Public School events, activities, sports and exhibitions, including Annual Function, Science Exhibition, Sports Day and Study Tours.", body=GALLERY,
      scripts=["assets/js/gallery.js"]),
 dict(file="admissions.html", nav="Admissions", title="Admissions &amp; Online Enquiry | ASKHIA Progressive Public School",
      desc="Admission process at ASKHIA for Toddler to Prep and Class I onward, required documents, and an online admission enquiry form.", body=ADMISSIONS,
      scripts=["assets/js/forms.js"]),
 dict(file="notices.html", nav="Notices &amp; News", title="Notices &amp; News | ASKHIA Progressive Public School",
      desc="Notices and news from ASKHIA Progressive Public School: school announcements and updates.", body=NOTICES,
      scripts=["assets/js/notices.js"]),
 dict(file="parent-portal.html", nav="Parent Portal", title="Parent Portal: Eduportal &amp; Fee Information | ASKHIA Progressive Public School",
      desc="Parent Portal for ASKHIA Progressive Public School: Eduportal access and fee information. For fee details, contact your campus office.", body=PORTAL,
      scripts=["assets/js/portal.js"]),
 dict(file="contact.html", nav="Contact Us", title="Contact Us | ASKHIA Progressive Public School",
      desc="Contact ASKHIA Progressive Public School: campus phone numbers, WhatsApp 0320-2223302, email askhiamps@yahoo.com, Facebook, YouTube and blog.", body=CONTACT,
      scripts=["assets/js/forms.js"]),
]

if __name__ == "__main__":
    for p in PAGES:
        with open(os.path.join(ROOT, p["file"]), "w", encoding="utf-8") as f:
            f.write(render(p))
    urls = "".join(f"  <url><loc>{BASE}{'' if p['file']=='index.html' else p['file']}</loc></url>\n" for p in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n")
    print("built", len(PAGES), "pages")
