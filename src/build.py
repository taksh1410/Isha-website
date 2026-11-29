"""Static site generator for Nirgudkar Healthcare. Run: python3 src/build.py  -> writes docs/"""
import json
import os
from datetime import date
from html import escape

from content import SITE, SERVICES, FAQ, BLOG

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")

NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
       ("faq.html", "FAQ"), ("blog/index.html", "Blog"), ("contact.html", "Contact")]


def fmt_date(iso):
    return date.fromisoformat(iso).strftime("%d %B %Y").lstrip("0")


def page(path, title, body, description, active="", schema=None):
    depth = path.count("/")
    pre = "../" * depth
    nav = "".join(
        f'<a href="{pre}{href}"{" class=\"active\" aria-current=\"page\"" if href == active else ""}>{label}</a>'
        for href, label in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    hours = "".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in SITE["hours"])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/style.css">
{ld}
</head>
<body>
<div class="topbar"><div class="wrap">
  <span>📍 {escape(SITE["city"])}</span>
  <a href="tel:{SITE["phone_href"]}">📞 {escape(SITE["phone"])}</a>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="{pre}index.html">
    <img src="{pre}assets/favicon.svg" alt="" width="36" height="36">
    <span><strong>Nirgudkar</strong> Healthcare<small>{escape(SITE["doctor"])} · Eye Care</small></span>
  </a>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false">☰</button>
  <nav class="nav">{nav}<a class="btn btn-sm" href="{pre}contact.html#book">Book appointment</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap footer-grid">
  <div>
    <p class="brand-foot"><strong>Nirgudkar</strong> Healthcare</p>
    <p>{escape(SITE["tagline"])}. Led by {escape(SITE["doctor"])}.</p>
  </div>
  <div>
    <h4>Visit</h4>
    <p>{escape(SITE["address"])}</p>
    <p><a href="tel:{SITE["phone_href"]}">{escape(SITE["phone"])}</a><br><a href="mailto:{SITE["email"]}">{escape(SITE["email"])}</a></p>
  </div>
  <div>
    <h4>Hours</h4>
    <ul class="hours">{hours}</ul>
  </div>
</div>
<div class="wrap disclaimer">
  <p>Information on this website is for general education and is not a substitute for a medical examination. In an eye emergency, seek care immediately.</p>
  <p>© {date.today().year} Nirgudkar Healthcare, Thane.</p>
</div></footer>
<a class="wa" href="https://wa.me/{SITE["whatsapp"]}" aria-label="Chat on WhatsApp">💬</a>
<script src="{pre}assets/main.js"></script>
</body>
</html>"""
    dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(html)


def sources_html(srcs, heading="Sources"):
    items = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{escape(l)}</a></li>' for l, u in srcs)
    return f'<div class="sources"><h3>{heading}</h3><ul>{items}</ul></div>'


def service_cards(items):
    return "".join(f'<article class="card"><div class="icon">{i}</div><h3>{escape(t)}</h3><p>{escape(d)}</p></article>'
                   for i, t, d in items)


def blog_cards(posts, pre=""):
    return "".join(
        f'<article class="card post-card"><time datetime="{p["date"]}">{fmt_date(p["date"])}</time>'
        f'<h3><a href="{pre}{p["slug"]}.html">{escape(p["title"])}</a></h3><p>{escape(p["summary"])}</p>'
        f'<a class="more" href="{pre}{p["slug"]}.html">Read article →</a></article>' for p in posts)


CLINIC_SCHEMA = {
    "@context": "https://schema.org", "@type": "MedicalClinic", "name": SITE["name"],
    "medicalSpecialty": "Ophthalmology", "telephone": SITE["phone"], "email": SITE["email"],
    "address": {"@type": "PostalAddress", "streetAddress": SITE["address"], "addressLocality": "Thane",
                "addressRegion": "Maharashtra", "addressCountry": "IN"},
    "employee": {"@type": "Physician", "name": SITE["doctor"], "medicalSpecialty": "Ophthalmology"},
}


def build():
    posts = sorted(BLOG, key=lambda p: p["date"], reverse=True)

    # Home
    page("index.html", f"{SITE['name']} | Eye Specialist in Thane – {SITE['doctor']}", f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow">Eye clinic in Thane</p>
    <h1>Clear vision, <em>clearly explained.</em></h1>
    <p class="lead">{escape(SITE['doctor'])} offers careful, unhurried eye care for every age, from children's first eye tests to cataract, glaucoma and diabetic eye care.</p>
    <div class="cta"><a class="btn" href="contact.html#book">Book an appointment</a><a class="btn btn-ghost" href="services.html">Our services</a></div>
    <ul class="trust"><li>Comprehensive exams</li><li>Family friendly</li><li>Evidence-based care</li></ul>
  </div>
  <div class="hero-art" aria-hidden="true">
    <svg viewBox="0 0 400 320"><defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#1b7f86"/><stop offset="1" stop-color="#0d4b51"/></radialGradient></defs>
    <path d="M20 160 Q200 10 380 160 Q200 310 20 160Z" fill="#fff" stroke="#0d4b51" stroke-width="6"/>
    <circle cx="200" cy="160" r="78" fill="url(#g)"/><circle cx="200" cy="160" r="34" fill="#0a2e32"/><circle cx="222" cy="138" r="13" fill="#fff" opacity=".85"/></svg>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">What we do</p><h2>Complete eye care under one roof</h2></div>
  <div class="grid cards">{service_cards(SERVICES[:6])}</div>
  <p class="center"><a class="btn btn-ghost" href="services.html">See all services</a></p>
</div></section>

<section class="section tint"><div class="wrap split">
  <div class="portrait" aria-hidden="true"><span>IN</span></div>
  <div>
    <p class="eyebrow">Meet your doctor</p>
    <h2>{escape(SITE['doctor'])}</h2>
    <p>Ophthalmologist practising in Thane, focused on thorough examinations and honest, easy-to-understand advice. Every visit includes time to ask questions and leave knowing exactly what is happening with your eyes.</p>
    <a class="more" href="about.html">More about the doctor →</a>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Why patients choose us</p><h2>Care that feels personal</h2></div>
  <div class="grid features">
    <div><h3>01 · Time to listen</h3><p>Appointments are scheduled so you are not rushed.</p></div>
    <div><h3>02 · Clear explanations</h3><p>We explain findings in plain language, in English, Marathi or Hindi.</p></div>
    <div><h3>03 · Evidence first</h3><p>Advice follows current guidance from leading eye-health organisations.</p></div>
    <div><h3>04 · Close to home</h3><p>Convenient for patients across Thane and nearby areas.</p></div>
  </div>
</div></section>

<section class="section tint"><div class="wrap">
  <div class="section-head"><p class="eyebrow">From the blog</p><h2>Eye health, explained</h2></div>
  <div class="grid cards">{blog_cards(posts[:3], "blog/")}</div>
</div></section>

<section class="cta-band"><div class="wrap">
  <h2>Due for an eye check?</h2><p>Book a comprehensive examination with {escape(SITE['doctor'])}.</p>
  <a class="btn btn-light" href="contact.html#book">Book appointment</a>
</div></section>
""", f"{SITE['name']}: eye clinic of {SITE['doctor']} in Thane. Eye exams, cataract, glaucoma, diabetic eye and children's eye care.",
         "index.html", CLINIC_SCHEMA)

    # About
    page("about.html", f"About {SITE['doctor']} | {SITE['name']}", f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">About</p><h1>{escape(SITE['doctor'])}</h1><p class="lead">Ophthalmologist · {escape(SITE['city'])}</p></div></section>
<section class="section"><div class="wrap split">
  <div class="portrait" aria-hidden="true"><span>IN</span></div>
  <div class="prose">
    <p>{escape(SITE['doctor'])} founded Nirgudkar Healthcare to give families in Thane eye care that is thorough, modern and easy to understand.</p>
    <!-- TODO: add verified qualifications, registration number, training and experience -->
    <h2>Qualifications</h2>
    <p class="placeholder">Qualifications, medical council registration and training details to be added.</p>
    <h2>Approach to care</h2>
    <ul><li>A complete examination at every new visit</li><li>Treatment options explained with their benefits and risks</li><li>Shared decisions, never pressure</li><li>Clear follow-up plans</li></ul>
  </div>
</div></section>
""", f"About {SITE['doctor']}, ophthalmologist at {SITE['name']}, Thane.", "about.html")

    # Services
    page("services.html", f"Eye Care Services in Thane | {SITE['name']}", f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Services</p><h1>Eye care for every stage of life</h1><p class="lead">From routine checks to long-term management of eye conditions.</p></div></section>
<section class="section"><div class="wrap"><div class="grid cards">{service_cards(SERVICES)}</div></div></section>
<section class="cta-band"><div class="wrap"><h2>Not sure which service you need?</h2><p>Start with a comprehensive eye examination.</p><a class="btn btn-light" href="contact.html#book">Book appointment</a></div></section>
""", f"Eye care services at {SITE['name']}, Thane: eye exams, cataract, glaucoma, diabetic retina, dry eye, paediatric eye care.", "services.html")

    # FAQ
    faq_items = "".join(
        f'<details class="faq"><summary>{escape(q)}</summary><div><p>{escape(a)}</p>{sources_html(s)}</div></details>'
        for q, a, s in FAQ)
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in FAQ]}
    page("faq.html", f"Eye Care FAQ | {SITE['name']}", f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">FAQ</p><h1>Frequently asked questions</h1><p class="lead">Answers drawn from the American Academy of Ophthalmology, the US National Eye Institute, the NHS and the World Health Organization.</p></div></section>
<section class="section"><div class="wrap narrow">{faq_items}
<p class="note">These answers are general information. Your own care may differ, so please ask at your appointment.</p></div></section>
""", "Answers to common questions about eye exams, cataract, glaucoma, diabetic eye disease, children's eyes and screen use.",
         "faq.html", faq_schema)

    # Blog
    page("blog/index.html", f"Eye Health Blog | {SITE['name']}", f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Blog</p><h1>Eye health, explained</h1><p class="lead">Short, referenced articles to help you understand your eyes.</p></div></section>
<section class="section"><div class="wrap"><div class="grid cards">{blog_cards(posts)}</div></div></section>
""", "Referenced eye-health articles from Nirgudkar Healthcare, Thane.", "blog/index.html")

    for p in posts:
        schema = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
                  "datePublished": p["date"], "author": {"@type": "Person", "name": SITE["doctor"]},
                  "publisher": {"@type": "Organization", "name": SITE["name"]}}
        page(f"blog/{p['slug']}.html", f"{p['title']} | {SITE['name']}", f"""
<article>
<section class="page-hero"><div class="wrap narrow"><p class="eyebrow"><a href="index.html">← Blog</a></p><h1>{escape(p['title'])}</h1>
<p class="meta">By {escape(SITE['doctor'])} · <time datetime="{p['date']}">{fmt_date(p['date'])}</time></p></div></section>
<section class="section"><div class="wrap narrow prose">{p['body']}{sources_html(p['sources'], "Sources and further reading")}
<p class="note">This article is for general education and does not replace a personal eye examination.</p></div></section>
</article>
""", p["summary"], "blog/index.html", schema)

    # Contact
    hours = "".join(f"<li><span>{d}</span><span>{h}</span></li>" for d, h in SITE["hours"])
    page("contact.html", f"Contact & Appointments | {SITE['name']}", f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Contact</p><h1>Book an appointment</h1><p class="lead">Call, WhatsApp, or send a request and we will confirm a time.</p></div></section>
<section class="section"><div class="wrap split contact">
  <div>
    <h2>Clinic details</h2>
    <p>{escape(SITE['address'])}</p>
    <p><a href="tel:{SITE['phone_href']}">{escape(SITE['phone'])}</a><br><a href="mailto:{SITE['email']}">{escape(SITE['email'])}</a></p>
    <h3>Hours</h3><ul class="hours">{hours}</ul>
    <iframe title="Map" loading="lazy" src="https://www.google.com/maps?q={SITE['map_query'].replace(' ', '+')}&output=embed"></iframe>
  </div>
  <form id="book" class="form" data-whatsapp="{SITE['whatsapp']}">
    <h2>Appointment request</h2>
    <label>Name<input name="name" required autocomplete="name"></label>
    <label>Phone<input name="phone" type="tel" required autocomplete="tel"></label>
    <label>Preferred date<input name="date" type="date"></label>
    <label>Reason for visit<select name="reason"><option>Routine eye check</option><option>Cataract</option><option>Glaucoma</option><option>Diabetic eye check</option><option>Child's eye check</option><option>Red / painful eye</option><option>Other</option></select></label>
    <label>Message<textarea name="message" rows="3"></textarea></label>
    <button class="btn" type="submit">Send via WhatsApp</button>
    <p class="note">For sudden vision loss or eye injury, call the clinic or go to emergency care immediately.</p>
  </form>
</div></section>
""", f"Contact {SITE['name']} in Thane to book an eye appointment with {SITE['doctor']}.", "contact.html", CLINIC_SCHEMA)

    print("Built", sum(len(f) for _, _, f in os.walk(OUT)), "files into docs/")


if __name__ == "__main__":
    build()
