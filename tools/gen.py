# -*- coding: utf-8 -*-
import os, re, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = "https://turkuazwebbursa.com/"
WA = ("https://wa.me/905423954447?text=Merhaba%20Turkuaz%20Web%2C%20web%20sitesi%20"
      "yapt%C4%B1rmak%20istiyorum.%20Bilgi%20ve%20teklif%20alabilir%20miyim%3F")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "layout.py"), encoding="utf-8").read())
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
floats = re.search(r'(<a class="float-btn float-call".*?</a>\s*<a class="float-btn float-wa".*?</a>)', idx, re.S).group(1)

NAV = [
    ("web-tasarim/", "Web Tasarım"),
    ("web-sitesi-fiyatlari/", "Fiyatlar"),
    ("seo-hizmeti/", "SEO"),
    ("esnaf-web-sitesi/", "Esnaf"),
    ("rehber/", "Rehber"),
]

def esc(s):
    return html.escape(s, quote=True)

def page(slug, title, desc, h1, lead, body, faq=None, eyebrow="", related=None):
    if slug in TD:
        title, desc = TD[slug]
    if slug in EXTRA:
        body = body + EXTRA[slug]
    depth = slug.count("/") if slug else 0
    up = "../" * depth
    lead = lead.replace("{UP}", up)
    body = body.replace("{UP}", up)
    nav = "".join('<a href="%s%s">%s</a>' % (up, u, t) for u, t in NAV)
    canon = BASE + slug
    ld = [{
        "@context": "https://schema.org", "@type": "WebPage", "name": title,
        "description": desc, "url": canon, "inLanguage": "tr",
        "isPartOf": {"@type": "WebSite", "name": "Turkuaz Web Bursa", "url": BASE},
        "publisher": {"@type": "ProfessionalService", "name": "Turkuaz Web Bursa",
                      "telephone": "+905423954447", "email": "bilgi@turkuazwebbursa.com",
                      "areaServed": "Türkiye"},
    }]
    if slug in ("tek-sayfa-web-sitesi/", "web-sitesi-fiyatlari/", "esnaf-web-sitesi/", "bursa-web-tasarim/"):
        ld.append({"@context": "https://schema.org", "@type": "Service", "name": "Tek sayfa web sitesi tasarımı",
                   "serviceType": "Web tasarım", "provider": {"@type": "ProfessionalService", "name": "Turkuaz Web Bursa", "url": BASE},
                   "areaServed": {"@type": "Country", "name": "Türkiye"},
                   "offers": {"@type": "Offer", "priceCurrency": "TRY", "price": "10000", "description": "Başlangıç fiyatı, en geç 2 günde teslim"}})
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": BASE}]
    if slug:
        crumbs.append({"@type": "ListItem", "position": 2, "name": h1, "item": canon})
    ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs})
    faqhtml = ""
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
        faqhtml = ('<section class="mist"><div class="container narrow"><span class="eyebrow">Sık Sorulanlar</span>'
                   '<h2>Merak edilenler</h2><div class="faq">' +
                   "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in faq) +
                   "</div></div></section>")
    relhtml = ""
    if related:
        relhtml = ('<section><div class="container narrow"><span class="eyebrow">İlgili Sayfalar</span><h2>Bunlar da işinize yarar</h2>'
                   '<div class="grid">' +
                   "".join('<a class="card linkcard" href="%s%s"><h3>%s</h3><p>%s</p></a>' % (up, u, esc(t), esc(d)) for u, t, d in related) +
                   "</div></div></section>")
    out = f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{up}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:site_name" content="Turkuaz Web Bursa">
<meta property="og:locale" content="tr_TR">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}og-uludag.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#071d2b">
<link rel="stylesheet" href="{up}style.css?v=d3a41f62">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#icerik">İçeriğe geç</a>
{header_html(up, WA)}
<main id="icerik">
<section class="hero page-hero"><div class="container narrow">
<nav class="crumbs" aria-label="Sayfa yolu"><a href="{up or './'}">Ana Sayfa</a> › <span>{esc(h1)}</span></nav>
<span class="eyebrow">{esc(eyebrow)}</span>
<h1>{h1}</h1>
<p>{lead}</p>
<div class="hero-actions"><a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp'tan Ücretsiz Teklif Al</a><a class="btn btn-outline" href="tel:+905423954447">☎ 0542 395 44 47</a></div>
</div></section>
<article class="content"><div class="container narrow prose">
{body}
</div></article>
{faqhtml}
{relhtml}
<section id="iletisim" class="cta"><div class="container">
<span class="eyebrow">İletişim</span><h2>Web siteniz için ücretsiz teklif alın</h2>
<p>İşletmenizi bir cümleyle anlatın, size uygun paketi ve net fiyatı hemen iletelim. Tek sayfa siteler 10.000 TL'den başlar ve en geç 2 günde teslim edilir.</p>
<div class="cta-actions"><a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp ile İletişim</a><a class="btn btn-outline" href="tel:+905423954447">☎ 0542 395 44 47</a><a class="btn btn-outline" href="mailto:bilgi@turkuazwebbursa.com">✉ bilgi@turkuazwebbursa.com</a></div>
</div></section>
</main>
{footer_html(up)}
{floats}
{MENU_JS}
<script src="/site-ayar.js" defer></script>
<script src="/analitik.js" defer></script>
</body>
</html>
'''
    d = os.path.join(ROOT, slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
    return slug

exec(open(os.path.join(HERE, "overrides.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "content.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "content2.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "content3.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "content6.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "content7.py"), encoding="utf-8").read())
exec(open(os.path.join(HERE, "content5.py"), encoding="utf-8").read())

# sitemap
urls = [""] + [p for p in PAGES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append("<url><loc>%s%s</loc><lastmod>2026-12-06</lastmod></url>" % (BASE, u))
sm.append("</urlset>")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /yonetim/\n\nSitemap: %ssitemap.xml\n" % BASE)
print("pages:", len(PAGES))
