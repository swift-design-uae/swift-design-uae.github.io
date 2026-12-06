#!/usr/bin/env python3
"""Static site generator for Swift International Design Services (lead site).
Usage: python3 build.py [base_url]  -> writes ./site
"""
import os, sys, json, shutil, datetime
from html import escape
from urllib.parse import quote

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://swift-design-uae.github.io").rstrip("/")
OUT = "site"
BIZ = "Swift International Design Services"
PHONE = "+971 54 547 4681"
WA = "971545474681"
STORE = "https://payhip.com/SwiftDesignStore"
BLOG = "https://smarthomeinteriorsguide.blogspot.com/"
GSC_FILE = os.environ.get("GSC_FILE", "")
TODAY = datetime.date.today().isoformat()
ARTICLES = json.load(open("articles.json")) if os.path.exists("articles.json") else []
ARTICLES.sort(key=lambda a: a["date"], reverse=True)

PHOTOS = [  # (file, alt, caption)
    ("vanity-marble.jpg", "Double vanity with marble-look stone and backlit mirror in a renovated bathroom", "Bathroom renovation: double vanity and stone cladding"),
    ("bathroom-fitout.jpg", "Bathroom fit-out in progress with marble wall tiles and twin basins", "Bathroom fit-out in progress"),
    ("shower-niche.jpg", "Walk-in shower with large-format tiles and an LED-lit niche", "Walk-in shower with lit niche"),
    ("marble-floor.jpg", "Polished marble floor with inlaid border pattern in a villa hall", "Marble flooring with inlay border"),
    ("glass-staircase.jpg", "Marble staircase with frameless glass balustrade and timber handrail", "Staircase with glass balustrade"),
    ("retail-counter.jpg", "Retail shop fit-out with fluted timber counter and feature wallpaper", "Shop fit-out: counter and feature wall"),
    ("pool-refurb.jpg", "Outdoor swimming pool refurbished with blue mosaic tiles", "Pool refurbishment with mosaic tiles"),
    ("shower-glass.jpg", "Shower enclosure with grid-style black-framed glass screen", "Framed glass shower screen"),
]

SERVICES = [
    dict(slug="renovation-fit-out", name="Renovation & Fit-Out", short="Villa, apartment and shop renovations, from one bathroom to a full fit-out.",
         title="Home Renovation & Fit-Out in Dubai and Abu Dhabi",
         desc="Villa, apartment and shop renovation and fit-out in Dubai and Abu Dhabi: bathrooms, kitchens, flooring, ceilings, joinery and full refurbishments. WhatsApp for a quote.",
         intro="Whether it is one tired bathroom or a whole villa, we plan the work properly, coordinate the trades and keep you updated until handover. With more than 20 years in design and site supervision, we know where renovations go wrong and how to prevent it.",
         items=[("Bathrooms", "Full bathroom renovations: waterproofing, tiling, vanities, showers, glass screens and lighting."),
                ("Kitchens", "Cabinet replacement or refacing, worktops, splashbacks, sinks, appliances and lighting."),
                ("Flooring", "Porcelain and marble tiling, marble polishing, vinyl, laminate and engineered wood."),
                ("Ceilings & lighting", "Gypsum false ceilings, cove lighting, spotlights and feature details."),
                ("Joinery", "Wardrobes, TV units, wall panelling and doors made to measure."),
                ("Shops & offices", "Retail counters, feature walls, partitions and small commercial fit-outs.")],
         steps=["Send photos and a short description on WhatsApp", "Site visit and measurements", "Clear written quotation with scope and timeline", "Work carried out with regular progress updates", "Snag check and handover"],
         photos=[0, 1, 3, 4, 5]),
    dict(slug="building-maintenance", name="Building Maintenance", short="Repairs and ongoing maintenance for villas, apartments and commercial buildings.",
         title="Building Maintenance Services in Dubai and Abu Dhabi",
         desc="Building and villa maintenance in Dubai and Abu Dhabi: leaks, tiling, painting, gypsum, doors, fixtures and planned maintenance for residential and commercial buildings.",
         intro="Small problems become expensive when they are left. We handle repairs quickly and can look after your property on a planned basis, so landlords, owners and facility managers have one reliable contact.",
         items=[("Leaks & waterproofing", "Finding the source of leaks and repairing bathrooms, roofs, balconies and water tanks."),
                ("Tiling & grout", "Replacing cracked or hollow tiles, regrouting and resealing wet areas."),
                ("Painting & walls", "Interior and exterior painting, crack repair, gypsum and drywall work."),
                ("Doors & fixtures", "Door, lock, hinge and cabinet repairs; taps, mixers and accessories replaced."),
                ("Move-in / move-out", "Making a property ready for new tenants or returning it in good condition."),
                ("Planned maintenance", "Regular inspections and upkeep for villas, apartment buildings and offices.")],
         steps=["Tell us the problem on WhatsApp, with photos", "We confirm the likely cause and a visit time", "Quotation before any work starts", "Repair completed and area left clean", "Follow-up check where needed"],
         photos=[2, 7, 6]),
    dict(slug="inspection-snagging", name="Inspection & Snagging", short="Independent handover inspections so defects are fixed before you accept the keys.",
         title="Property Snagging & Handover Inspection in Dubai and Abu Dhabi",
         desc="Independent snagging and handover inspection for new and renovated homes in Dubai and Abu Dhabi. Room-by-room defect report with photos, ready to send to your developer or contractor.",
         intro="Developers and contractors fix defects far more readily before handover than after. We inspect your new or renovated property room by room and give you a clear, photo-referenced snag list to hand over.",
         items=[("Walls & ceilings", "Uneven plaster, cracks, paint defects, gypsum joints and stains."),
                ("Floors & tiles", "Hollow or cracked tiles, lippage, grout gaps, skirting and thresholds."),
                ("Doors & windows", "Alignment, locks, seals, glass and sliding mechanisms."),
                ("Kitchen & bathrooms", "Water pressure, drainage, silicone, leaks, cabinets and fittings."),
                ("Electrical & AC", "Sockets, switches, lights, AC operation and visible installation."),
                ("Balconies & services", "Drainage falls, railings, waterproofing signs and building services.")],
         steps=["Book a date on WhatsApp", "On-site inspection of every room", "Photo-referenced snag report", "Re-inspection after the defects are fixed (if needed)"],
         photos=[1, 2, 7]),
]

AREAS = [
    dict(slug="dubai", name="Dubai", places="Dubai Marina, JVC, Dubai Hills, Arabian Ranches, Business Bay, Downtown, Al Barsha, Mirdif and across Dubai"),
    dict(slug="abu-dhabi", name="Abu Dhabi", places="Khalifa City, Al Reem Island, Saadiyat, Yas Island, Al Raha, Mohammed Bin Zayed City and across Abu Dhabi"),
]

FAQ = [
    ("Which areas do you cover?", "We work across Dubai and Abu Dhabi, on villas, apartments, shops and offices."),
    ("How do I get a quote?", "Send photos and a short description on WhatsApp, or use the quote form. For most jobs we then arrange a site visit to measure and give you a written quotation."),
    ("Can you help with just a small repair?", "Yes. As well as full renovations, we handle individual repairs such as leaks, cracked tiles, doors and painting."),
    ("Do you do snagging for new homes?", "Yes. We inspect new and renovated properties before handover and give you a room-by-room, photo-referenced defect list."),
    ("Who will I deal with?", "Nasir Mahmood, an interior designer and inspector with more than 20 years of experience on homes, hotels and commercial projects."),
]

def wa_link(text="Hello, I would like a quote."):
    return f"https://wa.me/{WA}?text={quote(text)}"

CSS = """
:root{--ink:#14232a;--mut:#5b6b72;--line:#e3e8ea;--acc:#0f766e;--acc2:#0b5c56;--gold:#f5c542;--bg:#f6f8f8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--ink);line-height:1.6;background:#fff}
a{color:var(--acc)}img{max-width:100%;display:block}
.wrap{max-width:1100px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:10}
.nav{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px}
.logo{font-weight:800;color:var(--ink);text-decoration:none;font-size:18px;line-height:1.2}.logo small{display:block;font-weight:500;color:var(--mut);font-size:12px}
.nav nav{display:flex;gap:18px;align-items:center;flex-wrap:wrap}.nav nav a{color:var(--ink);text-decoration:none;font-size:15px}
.btn{display:inline-block;background:var(--acc);color:#fff!important;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:700;border:0;cursor:pointer;font-size:16px}
.btn:hover{background:var(--acc2)}.btn.ghost{background:#fff;color:var(--acc)!important;border:2px solid var(--acc)}
.btn.wa{background:#1fa855}.btn.wa:hover{background:#178a45}
.hero{background:linear-gradient(135deg,#0b3f3b,#0f766e);color:#fff;padding:64px 0}
.hero h1{font-size:clamp(28px,4.5vw,44px);line-height:1.15;margin:0 0 14px}.hero p{font-size:18px;max-width:640px;color:#d7f2ee;margin:0 0 24px}
.hero .ctas{display:flex;gap:12px;flex-wrap:wrap}.hero .ghost,.cta-band .ghost{border-color:#fff;color:#fff!important;background:transparent}
.badges{display:flex;gap:22px;flex-wrap:wrap;margin-top:28px;font-size:15px;color:#d7f2ee}.badges b{color:var(--gold)}
section{padding:56px 0}section.alt{background:var(--bg)}h2{font-size:30px;margin:0 0 10px;line-height:1.2}.lead{color:var(--mut);margin:0 0 28px;max-width:700px}
.grid{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px}.card h3{margin:0 0 8px;font-size:19px}.card p{margin:0 0 12px;color:var(--mut)}
.gallery{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.gallery figure{margin:0;background:#fff;border-radius:10px;overflow:hidden;border:1px solid var(--line)}.gallery img{width:100%;height:220px;object-fit:cover}
.gallery figcaption{padding:10px 12px;font-size:14px;color:var(--mut)}
ol.steps{counter-reset:s;list-style:none;padding:0;display:grid;gap:12px}ol.steps li{counter-increment:s;padding:14px 16px 14px 56px;position:relative;background:#fff;border:1px solid var(--line);border-radius:10px}
ol.steps li:before{content:counter(s);position:absolute;left:14px;top:12px;width:30px;height:30px;border-radius:50%;background:var(--acc);color:#fff;font-weight:700;display:grid;place-items:center}
details{border:1px solid var(--line);border-radius:10px;padding:14px 18px;background:#fff;margin-bottom:10px}summary{font-weight:700;cursor:pointer}
form.quote{display:grid;gap:14px;max-width:640px}form.quote label{font-weight:600;font-size:15px}form.quote input,form.quote select,form.quote textarea{width:100%;padding:12px;border:1px solid #c9d3d6;border-radius:8px;font:inherit;margin-top:4px}
.cta-band{background:#0b3f3b;color:#fff;padding:44px 0;text-align:center}.cta-band h2{color:#fff}.cta-band p{color:#d7f2ee}
.promo{border:2px solid var(--acc);border-radius:12px;padding:22px;background:#f0fdfa}
footer{background:#0e1b20;color:#b7c4c8;padding:40px 0 90px;font-size:14px}footer a{color:#e5eef0}footer .cols{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.float-wa{position:fixed;right:18px;bottom:18px;background:#1fa855;color:#fff;border-radius:50px;padding:13px 18px;font-weight:700;text-decoration:none;box-shadow:0 6px 18px rgba(0,0,0,.25);z-index:20}
.article h2{font-size:24px;margin:28px 0 8px}.article h3{font-size:19px;margin:22px 0 6px}.article table{border-collapse:collapse;width:100%;margin:12px 0}.article td,.article th{border:1px solid var(--line);padding:8px;text-align:left}.article th{background:var(--bg)}
.crumbs{font-size:14px;color:var(--mut);padding:14px 20px 0}.crumbs a{color:var(--mut)}
@media(max-width:720px){.nav nav a:not(.btn){display:none}.hero{padding:44px 0}section{padding:40px 0}}
"""

def head(title, desc, path, extra_ld=None):
    url = BASE + "/" + ("" if path == "index.html" else path.replace("index.html", ""))
    ld = [{
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": BIZ,
        "url": BASE + "/", "telephone": PHONE, "image": BASE + "/assets/og-image.jpg",
        "areaServed": [{"@type": "City", "name": "Dubai"}, {"@type": "City", "name": "Abu Dhabi"}],
        "address": {"@type": "PostalAddress", "addressCountry": "AE"},
        "founder": {"@type": "Person", "name": "Nasir Mahmood"},
    }]
    if extra_ld: ld.append(extra_ld)
    ldjson = json.dumps(ld if len(ld) > 1 else ld[0])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/og-image.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{BASE}/assets/favicon.png">
<link rel="stylesheet" href="{BASE}/assets/style.css">
<script type="application/ld+json">{ldjson}</script>
</head><body>
<header><div class="wrap nav"><a class="logo" href="{BASE}/">Swift International<small>Design Services · Dubai &amp; Abu Dhabi</small></a>
<nav><a href="{BASE}/services/renovation-fit-out.html">Renovation</a><a href="{BASE}/services/building-maintenance.html">Maintenance</a><a href="{BASE}/services/inspection-snagging.html">Snagging</a><a href="{BASE}/projects.html">Projects</a><a href="{BASE}/guides/">Guides</a><a class="btn" href="{BASE}/quote.html">Get a quote</a></nav></div></header>
"""

def foot():
    svc = "<br>".join(f'<a href="{BASE}/services/{s["slug"]}.html">{s["name"]}</a>' for s in SERVICES)
    areas = "<br>".join(f'<a href="{BASE}/{a["slug"]}.html">{a["name"]}</a>' for a in AREAS)
    return f"""<section class="cta-band"><div class="wrap"><h2>Tell us about your project</h2><p>Send a few photos on WhatsApp and we'll get back to you.</p>
<a class="btn wa" href="{wa_link()}" rel="noopener">WhatsApp {PHONE}</a> &nbsp; <a class="btn ghost" href="{BASE}/quote.html">Request a quote</a></div></section>
<footer><div class="wrap cols">
<div><b style="color:#fff">{BIZ}</b><br>Renovation, fit-out, building maintenance and snagging inspections in Dubai and Abu Dhabi.</div>
<div><b style="color:#fff">Services</b><br>{svc}</div>
<div><b style="color:#fff">Areas</b><br>{areas}<br><a href="{BLOG}">Renovation tips blog</a><br><a href="{STORE}">Renovation templates</a></div>
<div><b style="color:#fff">Contact</b><br>Phone / WhatsApp:<br><a href="tel:+{WA}">{PHONE}</a></div>
</div><div class="wrap" style="margin-top:24px">© {datetime.date.today().year} {BIZ}</div></footer>
<a class="float-wa" href="{wa_link()}" rel="noopener" aria-label="Chat on WhatsApp">WhatsApp us</a>
</body></html>"""

def gallery(idx):
    return '<div class="gallery">' + "".join(
        f'<figure><img src="{BASE}/assets/img/{PHOTOS[i][0]}" alt="{escape(PHOTOS[i][1])}" loading="lazy" width="800" height="600"><figcaption>{escape(PHOTOS[i][2])}</figcaption></figure>'
        for i in idx) + "</div>"

def faq_ld(qs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}

def faq_html(qs):
    return "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in qs)

def card(s):
    return f'<div class="card"><h3>{escape(s["name"])}</h3><p>{s["short"]}</p><a href="{BASE}/services/{s["slug"]}.html">Learn more →</a></div>'

def service_cards(skip=None):
    return '<div class="grid">' + "".join(card(s) for s in SERVICES if s is not skip) + "</div>"

def hero(h1, p, ctas):
    return f'<div class="hero"><div class="wrap"><h1>{h1}</h1><p>{p}</p><div class="ctas">{ctas}</div></div></div>'

def crumbs(name):
    return f'<div class="wrap crumbs"><a href="{BASE}/">Home</a> › {name}</div>'

def latest_guides():
    if not ARTICLES: return ""
    cards = "".join(f'<div class="card"><h3><a href="{BASE}/guides/{a["slug"]}.html" style="color:inherit;text-decoration:none">{escape(a["title"])}</a></h3><p>{escape(a["desc"])}</p><a href="{BASE}/guides/{a["slug"]}.html">Read the guide →</a></div>' for a in ARTICLES[:3])
    return f'<section><div class="wrap"><h2>Renovation guides</h2><p class="lead">Practical advice for homeowners and landlords in Dubai and Abu Dhabi.</p><div class="grid">{cards}</div><p style="margin-top:18px"><a href="{BASE}/guides/">All guides →</a></p></div></section>'

pages = {}

pages["index.html"] = head("Renovation, Maintenance & Snagging in Dubai and Abu Dhabi | Swift International",
    "Renovation and fit-out, building maintenance and snagging inspections for villas, apartments, shops and offices in Dubai and Abu Dhabi. WhatsApp +971 54 547 4681 for a quote.",
    "index.html", faq_ld(FAQ)) + f"""
<div class="hero"><div class="wrap"><h1>Renovation, maintenance and snagging in Dubai &amp; Abu Dhabi</h1>
<p>One experienced team for villas, apartments, shops and offices: from a single repair to a full fit-out, and an independent check before you accept the keys.</p>
<div class="ctas"><a class="btn wa" href="{wa_link()}" rel="noopener">WhatsApp for a quote</a><a class="btn ghost" href="{BASE}/quote.html">Request a quote online</a></div>
<div class="badges"><span><b>★ 5.0</b> on Google</span><span><b>20+ years</b> design &amp; site experience</span><span><b>Dubai &amp; Abu Dhabi</b></span></div></div></div>
<section><div class="wrap"><h2>What we do</h2><p class="lead">Practical, well-finished work with clear quotations and regular updates.</p>{service_cards()}</div></section>
<section class="alt"><div class="wrap"><h2>Recent work</h2><p class="lead">A selection of bathrooms, floors, staircases, shop fit-outs and pool work we have delivered.</p>{gallery([0,3,4,5,2,6])}
<p style="margin-top:18px"><a href="{BASE}/projects.html">See all projects →</a></p></div></section>
<section><div class="wrap"><h2>Why clients choose us</h2><div class="grid">
<div class="card"><h3>Designer-led</h3><p>Led by Nasir Mahmood, an interior designer and inspector who has worked on homes, hotels and commercial projects in the UAE, Malaysia and Pakistan.</p></div>
<div class="card"><h3>Clear quotations</h3><p>You get the scope, materials and timeline in writing before work starts, so there are no surprises.</p></div>
<div class="card"><h3>Finished properly</h3><p>Every job ends with our own snag check, so small defects are fixed before we hand back your space.</p></div>
</div></div></section>
{latest_guides()}<section class="alt"><div class="wrap"><h2>Frequently asked questions</h2>{faq_html(FAQ)}</div></section>
""" + foot()

PROMO = {
    "inspection-snagging": ("Doing the inspection yourself?", "Our printable <b>Home Handover Snagging Checklist</b> has 122 room-by-room checks, a snag log and an Excel version that summarises defects by room and severity.", "https://payhip.com/b/dgu9L", "Get the checklist ($9)"),
    "renovation-fit-out": ("Planning the budget yourself?", "Our <b>Home Renovation Planner &amp; Budget Tracker</b> keeps your budget, contractor quotes, payments and timeline in one Excel / Google Sheets file.", "https://payhip.com/b/HIs52", "Get the planner ($12)"),
}

for s in SERVICES:
    path = f"services/{s['slug']}.html"
    extra = ""
    if s["slug"] in PROMO:
        t, b, u, l = PROMO[s["slug"]]
        extra = f'<section><div class="wrap"><div class="promo"><h3 style="margin-top:0">{t}</h3><p>{b}</p><a class="btn" href="{u}" rel="noopener">{l}</a></div></div></section>'
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "provider": {"@type": "HomeAndConstructionBusiness", "name": BIZ, "telephone": PHONE},
              "areaServed": ["Dubai", "Abu Dhabi"], "description": s["desc"]}
    ctas = f'<a class="btn wa" href="{wa_link("Hello, I would like a quote for " + s["name"].lower() + ".")}" rel="noopener">WhatsApp for a quote</a><a class="btn ghost" href="{BASE}/quote.html">Request a quote online</a>'
    items = "".join(f'<div class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></div>' for a, b in s["items"])
    steps = "".join(f"<li>{escape(x)}</li>" for x in s["steps"])
    pages[path] = head(s["title"] + " | Swift International", s["desc"], path, svc_ld) + crumbs(escape(s["name"])) + \
        hero(s["title"], s["intro"], ctas) + f"""
<section><div class="wrap"><h2>What's included</h2><div class="grid">{items}</div></div></section>
<section class="alt"><div class="wrap"><h2>How it works</h2><ol class="steps">{steps}</ol></div></section>
<section><div class="wrap"><h2>Examples of our work</h2>{gallery(s['photos'])}</div></section>
{extra}
<section class="alt"><div class="wrap"><h2>Other services</h2>{service_cards(skip=s)}</div></section>
""" + foot()

for a in AREAS:
    path = f"{a['slug']}.html"
    ctas = f'<a class="btn wa" href="{wa_link("Hello, I am in " + a["name"] + " and would like a quote.")}" rel="noopener">WhatsApp for a quote</a>'
    pages[path] = head(f"Renovation, Maintenance & Snagging in {a['name']} | Swift International",
        f"Renovation and fit-out, building maintenance and snagging inspections for villas, apartments, shops and offices in {a['name']}. WhatsApp {PHONE}.", path) + \
        crumbs(a["name"]) + hero(f"Renovation, maintenance and snagging in {a['name']}", f"We work on villas, apartments, shops and offices in {a['places']}.", ctas) + f"""
<section><div class="wrap"><h2>Our services in {a['name']}</h2>{service_cards()}</div></section>
<section class="alt"><div class="wrap"><h2>Recent work</h2>{gallery([0,3,4,6])}</div></section>
""" + foot()

pages["projects.html"] = head("Our Projects | Renovation & Fit-Out Work in the UAE | Swift International",
    "Photos of bathroom renovations, marble flooring, staircases, shop fit-outs and pool refurbishment by Swift International Design Services in Dubai and Abu Dhabi.", "projects.html") + \
    crumbs("Projects") + f"""
<section><div class="wrap"><h1>Our projects</h1><p class="lead">A selection of recent renovation and fit-out work.</p>{gallery(range(len(PHOTOS)))}</div></section>
""" + foot()

svc_opts = "".join(f"<option>{escape(s['name'])}</option>" for s in SERVICES)
pages["quote.html"] = head("Request a Quote | Swift International Design Services",
    "Request a quote for renovation, fit-out, building maintenance or a snagging inspection in Dubai or Abu Dhabi. Your request opens in WhatsApp.", "quote.html") + \
    crumbs("Request a quote") + f"""
<section><div class="wrap"><h1>Request a quote</h1><p class="lead">Fill in the details and press the button. Your request opens in WhatsApp, ready to send, and you can attach photos there.</p>
<form class="quote" id="q">
<label>Your name<input name="name" required autocomplete="name"></label>
<label>Service<select name="service">{svc_opts}<option>Other</option></select></label>
<label>Area<select name="area"><option>Dubai</option><option>Abu Dhabi</option></select></label>
<label>Property type<select name="ptype"><option>Apartment</option><option>Villa</option><option>Shop / office</option><option>Building</option></select></label>
<label>Community / location<input name="loc" placeholder="e.g. JVC, Khalifa City"></label>
<label>What do you need?<textarea name="msg" rows="5" required placeholder="Briefly describe the work"></textarea></label>
<button class="btn wa" type="submit">Send on WhatsApp</button>
<p style="font-size:14px;color:var(--mut)">Prefer to call? <a href="tel:+{WA}">{PHONE}</a></p>
</form></div></section>
<script>
document.getElementById('q').addEventListener('submit',function(e){{e.preventDefault();var f=new FormData(this);
var lines=['Hello, I would like a quote.','Name: '+f.get('name'),'Service: '+f.get('service'),'Area: '+f.get('area'),'Property: '+f.get('ptype'),'Location: '+f.get('loc'),'Details: '+f.get('msg')];
window.location.href='https://wa.me/{WA}?text='+encodeURIComponent(lines.join('\\n'));}});
</script>
""" + foot()

SVC = {x["slug"]: x for x in SERVICES}
for a in ARTICLES:
    path = f"guides/{a['slug']}.html"
    svc = SVC.get(a.get("service", ""), SERVICES[0])
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
              "datePublished": a["date"], "dateModified": a["date"], "author": {"@type": "Person", "name": "Nasir Mahmood"},
              "publisher": {"@type": "Organization", "name": BIZ}, "mainEntityOfPage": f"{BASE}/{path}", "image": f"{BASE}/assets/og-image.jpg"}
    faq = a.get("faq") or []
    ld = [art_ld] + ([faq_ld(faq)] if faq else [])
    pages[path] = head(a["title"] + " | Swift International", a["desc"], path, ld[0] if len(ld) == 1 else {"@context": "https://schema.org", "@graph": ld}) + crumbs(f'<a href="{BASE}/guides/">Guides</a> › {escape(a["title"])}') + f"""
<section><div class="wrap" style="max-width:780px"><h1 style="line-height:1.2">{escape(a['title'])}</h1>
<p style="color:var(--mut);font-size:14px">By Nasir Mahmood · {a['date']}</p>
<div class="article">{a['body_html']}</div>
{('<h2>Frequently asked questions</h2>' + faq_html(faq)) if faq else ''}
<div class="promo" style="margin-top:32px"><h3 style="margin-top:0">Need help with {escape(svc['name'].lower())}?</h3><p>{svc['short']} We work across Dubai and Abu Dhabi.</p>
<a class="btn wa" href="{wa_link('Hello, I read your guide \"' + a['title'] + '\" and would like a quote.')}" rel="noopener">WhatsApp for a quote</a> <a class="btn ghost" href="{BASE}/services/{svc['slug']}.html">About this service</a></div>
</div></section>
""" + foot()
if ARTICLES:
    lst = "".join(f'<div class="card"><h3><a href="{BASE}/guides/{a["slug"]}.html" style="color:inherit;text-decoration:none">{escape(a["title"])}</a></h3><p>{escape(a["desc"])}</p><p style="font-size:13px">{a["date"]}</p><a href="{BASE}/guides/{a["slug"]}.html">Read →</a></div>' for a in ARTICLES)
    pages["guides/index.html"] = head("Renovation & Maintenance Guides for Dubai and Abu Dhabi | Swift International",
        "Practical guides on renovation costs, maintenance, snagging and fit-out for homeowners and landlords in Dubai and Abu Dhabi.", "guides/index.html") + crumbs("Guides") + f"""
<section><div class="wrap"><h1>Renovation &amp; maintenance guides</h1><p class="lead">Practical advice from Nasir Mahmood, interior designer and inspector.</p><div class="grid">{lst}</div></div></section>
""" + foot()

pages["404.html"] = head("Page not found | Swift International", "Page not found.", "404.html") + \
    f'<section><div class="wrap"><h1>Page not found</h1><p><a href="{BASE}/">Go to the home page</a> or <a href="{wa_link()}">message us on WhatsApp</a>.</p></div></section>' + foot()

if os.path.exists(OUT): shutil.rmtree(OUT)
for p, html in pages.items():
    fp = os.path.join(OUT, p); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(html)
os.makedirs(f"{OUT}/assets/img", exist_ok=True)
open(f"{OUT}/assets/style.css", "w").write(CSS)
for f in ("og-image.jpg", "favicon.png"):
    if os.path.exists(f"assets/{f}"): shutil.copy(f"assets/{f}", f"{OUT}/assets/{f}")
if os.path.isdir("assets/img"):
    for f in os.listdir("assets/img"): shutil.copy(f"assets/img/{f}", f"{OUT}/assets/img/{f}")
urls = [p for p in pages if p != "404.html"]
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
    "".join(f"<url><loc>{BASE}/{'' if p=='index.html' else p.replace('index.html','')}</loc><lastmod>{TODAY}</lastmod></url>" for p in urls) + "</urlset>\n")
open(f"{OUT}/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(f"{OUT}/.nojekyll", "w").write("")
if GSC_FILE:
    open(f"{OUT}/{GSC_FILE}", "w").write(f"google-site-verification: {GSC_FILE}")
print(f"built {len(pages)} pages -> {OUT}")
