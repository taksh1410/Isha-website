"""Static site generator for Nirgudkar Healthcare. Run: python3 src/build.py  -> writes docs/"""
import json
import os
from datetime import date
from html import escape

from content import SITE, SERVICES, FAQ, BLOG, DOCTOR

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
    "employee": {"@type": "Physician", "name": SITE["doctor"], "medicalSpecialty": "Ophthalmology", "image": "assets/dr-isha-nirgudkar.jpg", "description": DOCTOR["credentials"]},
}


def build():
    posts = sorted(BLOG, key=lambda p: p["date"], reverse=True)
    stats_html = "".join(f'<div><strong>{n}</strong><span>{escape(l)}</span></div>' for n, l in DOCTOR["stats"])

    # Home
    page("index.html", f"{SITE['name']} | Eye Specialist in Thane – {SITE['doctor']}", f"""
<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow">Cataract & eye specialist in Thane</p>
    <h1>Clear vision, <em>in experienced hands.</em></h1>
    <p class="lead">{escape(SITE['doctor'])} is a FAICO-certified cataract and phaco surgeon with more than 5,000 eye surgeries behind her, now caring for families across Thane.</p>
    <div class="cta"><a class="btn" href="contact.html#book">Book an appointment</a><a class="btn btn-ghost" href="services.html">Our services</a></div>
    <ul class="trust"><li>5,000+ surgeries</li><li>FAICO (Cataract)</li><li>English · हिंदी · मराठी</li></ul>
  </div>
  <figure class="hero-photo">
    <img src="assets/dr-isha-nirgudkar.jpg" alt="{escape(SITE['doctor'])}, ophthalmologist" width="800" height="1000">
    <figcaption><strong>{escape(SITE['doctor'])}</strong><span>{escape(DOCTOR['credentials'])}</span></figcaption>
    <div class="badge"><strong>5,000+</strong><span>surgeries</span></div>
  </figure>
</div></section>

<section class="stats"><div class="wrap stats-grid">{stats_html}</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">What we do</p><h2>Complete eye care under one roof</h2></div>
  <div class="grid cards">{service_cards(SERVICES[:6])}</div>
  <p class="center"><a class="btn btn-ghost" href="services.html">See all services</a></p>
</div></section>

<section class="section tint"><div class="wrap split">
  <img class="portrait" src="assets/dr-isha-nirgudkar-sm.jpg" alt="{escape(SITE['doctor'])}" width="400" height="500" loading="lazy">
  <div>
    <p class="eyebrow">Meet your doctor</p>
    <h2>{escape(SITE['doctor'])}</h2>
    <p class="creds">{escape(DOCTOR['credentials'])}</p>
    <p>{escape(DOCTOR['bio'][0])}</p>
    <ul class="ticks"><li>FAICO in Cataract & Phacoemulsification, earned early in her career</li><li>18-month cataract & IOL fellowship, Sankara Eye Hospital</li><li>Presented at APAO, AIOC and Bombay Ophthalmic Association meetings</li></ul>
    <a class="btn" href="about.html">Read her full profile</a>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Why patients choose us</p><h2>Care that feels personal</h2></div>
  <div class="grid features">
    <div><h3>01 · Surgical experience</h3><p>Thousands of cataract surgeries, including complicated and hard cataracts.</p></div>
    <div><h3>02 · Clear explanations</h3><p>We explain findings in plain language, in English, Hindi or Marathi.</p></div>
    <div><h3>03 · Evidence first</h3><p>Advice follows current guidance from leading eye-health organisations.</p></div>
    <div><h3>04 · Close to home</h3><p>A Thane doctor, convenient for patients across Thane and nearby areas, with time to listen.</p></div>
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
""", f"{SITE['name']}: eye clinic of {SITE['doctor']} in Thane. FAICO cataract and phaco surgeon with 5,000+ surgeries. Eye exams, cataract surgery, glaucoma and children's eye care.",
         "index.html", CLINIC_SCHEMA)

    # About
    bio = "".join(f"<p>{escape(x)}</p>" for x in DOCTOR["bio"])
    expertise = "".join(f"<li>{escape(x)}</li>" for x in DOCTOR["expertise"])
    edu = "".join(f'<li><strong>{escape(t)}</strong><span>{escape(w)}</span></li>' for t, w in DOCTOR["education"])
    exp = "".join(f'<li><strong>{escape(r)}</strong><span>{escape(w)} · {escape(d)}</span></li>' for r, w, d in DOCTOR["experience"])
    talks = "".join(f'<li><strong>{escape(t)}</strong><span>{escape(d)}</span></li>' for t, d in DOCTOR["talks"])
    research = "".join(f"<li>{escape(x)}</li>" for x in DOCTOR["research"])
    page("about.html", f"About {SITE['doctor']} – Cataract & Phaco Surgeon, Thane | {SITE['name']}", f"""
<section class="page-hero"><div class="wrap split about-hero">
  <img class="portrait" src="assets/dr-isha-nirgudkar.jpg" alt="{escape(SITE['doctor'])}" width="800" height="1000">
  <div>
    <p class="eyebrow">About the doctor</p><h1>{escape(SITE['doctor'])}</h1>
    <p class="creds">{escape(DOCTOR['credentials'])}</p>
    <p class="lead">Consultant ophthalmologist and cataract surgeon, Thane</p>
    <div class="mini-stats">{stats_html}</div>
    <a class="btn" href="contact.html#book">Book with Dr Nirgudkar</a>
  </div>
</div></section>
<section class="section"><div class="wrap two-col">
  <div class="prose">
    <h2>Her story</h2>{bio}
    <p>She sees patients in {escape(DOCTOR['languages'])}.</p>
    <h2>Surgical expertise</h2><ul class="ticks">{expertise}</ul>
    <h2>Research</h2><ul>{research}</ul>
  </div>
  <aside>
    <div class="panel"><h3>Qualifications</h3><ul class="timeline">{edu}</ul></div>
    <div class="panel"><h3>Experience</h3><ul class="timeline">{exp}</ul></div>
  </aside>
</div></section>
<section class="section tint"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Academics</p><h2>Conferences & presentations</h2></div>
  <ul class="talks">{talks}</ul>
</div></section>
<section class="section"><div class="wrap narrow center-text">
  <p class="eyebrow">Beyond the clinic</p><h2>Eye care that reaches everyone</h2>
  <p>From operating on the Lifeline Express in Odisha to rural eye camps in Maharashtra and school screening for underprivileged children, Dr Nirgudkar believes good eye care should be accessible to all. Outside work she has trained in Kathak for eight years and captained her table tennis and squash teams.</p>
</div></section>
<section class="cta-band"><div class="wrap"><h2>Considering cataract surgery?</h2><p>Get an honest assessment from an experienced cataract surgeon.</p><a class="btn btn-light" href="contact.html#book">Book a consultation</a></div></section>
""", f"{SITE['doctor']}: MBBS, DNB, FAICO cataract and phaco surgeon in Thane with 5,000+ eye surgeries.", "about.html", CLINIC_SCHEMA)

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
