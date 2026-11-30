# -*- coding: utf-8 -*-
import re, json

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "layout.py"), encoding="utf-8").read())
src = open(ROOT + "/index.html", encoding="utf-8").read()
head = src[:src.index("</head>")]
floats = re.search(r'(<a class="float-btn float-call".*?</a>\s*<a class="float-btn float-wa".*?</a>)', src, re.S).group(1)

STYLE_VER = True
head = re.sub(r'href="style\.css(\?v=\w+)?"', 'href="style.css?v=76c174e1"', head)

# head: yeni başlık/açıklama
head = head.replace('<link rel="icon" href="favicon.svg" type="image/svg+xml">','<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">') if 'apple-touch-icon' not in head else head
head = re.sub(r"<title>.*?</title>",
              "<title>Web Tasarım ve Web Sitesi Yaptırma | Turkuaz Web Bursa</title>", head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="Web tasarım ve web sitesi yaptırma: esnaf ve işletmeler için mobil uyumlu, Google\'a uygun siteler. Tek sayfa site 10.000 TL\'den, 2 günde teslim.">', head)
if 'og:image' not in head:
    head = head.replace('<meta name="theme-color"', '<meta property="og:image" content="https://turkuazwebbursa.com/og-image.png">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color"',1)
head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Web Tasarım ve Web Sitesi Yaptırma | Turkuaz Web Bursa">', head)

ORG = {"@context": "https://schema.org", "@graph": [
  {"@type": "ProfessionalService", "@id": "https://turkuazwebbursa.com/#org", "name": "Turkuaz Web Bursa",
   "url": "https://turkuazwebbursa.com/", "logo": "https://turkuazwebbursa.com/logo-512.png",
   "image": "https://turkuazwebbursa.com/og-image.png", "telephone": "+905423954447", "email": "bilgi@turkuazwebbursa.com",
   "address": {"@type": "PostalAddress", "streetAddress": "Hamitler Mahallesi, Bostancı Caddesi No:5F", "addressLocality": "Osmangazi", "addressRegion": "Bursa", "postalCode": "16160", "addressCountry": "TR"},
   "areaServed": {"@type": "Country", "name": "Türkiye"},
   "description": "Esnaf ve işletmeler için web tasarım ve SEO hizmeti"},
  {"@type": "WebSite", "@id": "https://turkuazwebbursa.com/#site", "url": "https://turkuazwebbursa.com/",
   "name": "Turkuaz Web Bursa", "inLanguage": "tr", "publisher": {"@id": "https://turkuazwebbursa.com/#org"}}]}
head = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"ProfessionalService".*?</script>\n?',
              lambda m: '<script type="application/ld+json">' + json.dumps(ORG, ensure_ascii=False) + '</script>\n', head, flags=re.S)

WA = ("https://wa.me/905423954447?text=Merhaba%20Turkuaz%20Web%20Bursa%2C%20i%C5%9Fletmem%20i%C3%A7in%20web%20sitesi%20"
      "yapt%C4%B1rmak%20istiyorum.%20Bilgi%20ve%20teklif%20alabilir%20miyim%3F")

ICON = {
 "monitor": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
 "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-5.2 7-11a7 7 0 1 0-14 0c0 5.8 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "wrench": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4 2.5-2.5Z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2Z"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h8l-1 8 10-12h-8l1-8Z"/></svg>',
 "mobile": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 5 5 9-10"/></svg>',
 "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
}

def mock(cls, name, tag, title):
    return f'''<figure class="mock {cls} reveal"><div class="mock-bar"><i></i><i></i><i></i><span>{name}</span></div>
<div class="mock-hero"><small>{tag}</small><b>{title}</b><div class="mock-btns"><em>Hemen Ara</em><em class="wa">WhatsApp</em></div></div>
<div class="mock-lines"><u></u><u></u><u class="s"></u></div><figcaption>Örnek tasarım • {name}</figcaption></figure>'''

faq = [
 ("Web sitesi yaptırmak ne kadar?", "Turkuaz Web Bursa'da tek sayfa web siteleri 10.000 TL'den başlar ve en geç 2 günde teslim edilir. Çok sayfalı kurumsal siteler kapsama göre teklifle yapılır."),
 ("Web sitesi ne kadar sürede hazır olur?", "Tek sayfa siteleri en geç 2 gün içinde teslim ederiz. Kurumsal sitelerin süresini kapsama göre teklifte net olarak yazarız."),
 ("Alan adı ve hosting dahil mi?", "Alan adı (.com gibi) yıllık ayrı bir ücrettir. Bunu teklifte açıkça yazarız, sürpriz çıkmaz."),
 ("Sitem Google'da çıkar mı?", "Siteleri Google'a uygun yapıda hazırlarız. Ancak arama sıralamasını Google belirler; kesin sıralama sözü vermeyiz. Daha güçlü görünürlük için SEO hizmeti ve Google İşletme Profili desteği veriyoruz."),
 ("Bursa dışındaki işletmelere de hizmet veriyor musunuz?", "Evet. Bursa merkezliyiz ama Türkiye'nin her yerindeki işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
]
ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
head = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>\n?',
              '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n', head, flags=re.S)

body = f'''</head>
<body>
<a class="skip" href="#icerik">İçeriğe geç</a>
{header_html("", WA)}
<main id="icerik">

<section class="hero home-hero"><div class="orb o1"></div><div class="orb o2"></div>
<div class="container hero-grid">
<div class="hero-text">
<span class="pill">● Web Tasarım • SEO • Türkiye Geneli</span>
<h1>İşletmeniz için <span>web sitesi</span>, müşteriler sizi Google'da bulsun</h1>
<p>Esnaf ve işletmeler için mobil uyumlu, hızlı ve Google'a uygun web siteleri. <strong>Tek sayfa site 10.000 TL'den, en geç 2 günde teslim.</strong> Bursa merkezli, Türkiye'nin her yerine hizmet.</p>
<div class="hero-actions"><a class="btn btn-primary btn-lg" href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp'tan Ücretsiz Teklif Al</a><a class="btn btn-outline btn-lg" href="tel:+905423954447">☎ 0542 395 44 47</a></div>
<ul class="checks"><li>{ICON["check"]} Ücretsiz teklif</li><li>{ICON["check"]} Mobil uyumlu</li><li>{ICON["check"]} Yazılı net fiyat</li></ul>
</div>
<div class="hero-visual" aria-hidden="true">
<div class="phone"><div class="screen">
<div class="m-top"><span>Usta Kuaför</span><i></i></div>
<div class="m-hero"><small>Nilüfer • Bursa</small><b>Randevu için hemen arayın</b>
<div class="m-btns"><em>📞 Ara</em><em class="g">WhatsApp</em></div></div>
<div class="m-cards"><u></u><u></u><u></u></div>
<div class="m-map">📍 Harita ve adres</div></div></div>
<div class="fbadge b1">{ICON["bolt"]}<span><b>2 gün</b>en geç teslim</span></div>
<div class="fbadge b2">{ICON["mobile"]}<span><b>%100</b>mobil uyumlu</span></div>
</div></div></section>

<section class="stats"><div class="container stats-grid">
<div class="stat reveal"><b>10.000 TL'den</b><span>tek sayfa web sitesi</span></div>
<div class="stat reveal"><b>En geç 2 gün</b><span>teslim süresi</span></div>
<div class="stat reveal"><b>81 il</b><span>Türkiye geneli hizmet</span></div>
<div class="stat reveal"><b>0 TL</b><span>ücretsiz teklif</span></div>
</div></section>

<section id="neden"><div class="container">
<div class="head center reveal"><span class="eyebrow">Neden web sitesi?</span><h2>Sitesi olmayan işletme, müşteriye görünmez</h2>
<p class="lead">Müşteriler artık bir işletmeye gitmeden ya da aramadan önce Google'da arıyor.</p></div>
<div class="vs">
<article class="vs-card bad reveal"><h3>{ICON["x"]} Web sitesi yoksa</h3><ul><li>Google aramalarında görünmezsiniz</li><li>Müşteri sizi bulamaz, rakibe gider</li><li>Güven vermek zorlaşır</li><li>Bilgiler telefonla tek tek anlatılır</li></ul></article>
<article class="vs-card good reveal"><h3>{ICON["check"]} Web siteniz varsa</h3><ul><li>Müşteri aradığında sizi bulur</li><li>Telefon, WhatsApp ve harita tek dokunuşta</li><li>Profesyonel görünürsünüz, güven artar</li><li>Dükkân kapalıyken bile vitrininiz açık</li></ul></article>
</div></div></section>

<section id="hizmetler" class="mist"><div class="container">
<div class="head center reveal"><span class="eyebrow">Hizmetlerimiz</span><h2>Web siteniz ve Google'da görünürlüğünüz tek yerde</h2></div>
<div class="grid4">
<a class="svc reveal" href="web-tasarim/"><div class="ic">{ICON["monitor"]}</div><h3>Web Tasarım</h3><p>Mobil uyumlu, hızlı ve işletmenize özel web siteleri.</p><span>Detaylar →</span></a>
<a class="svc reveal" href="seo-hizmeti/"><div class="ic">{ICON["search"]}</div><h3>SEO Hizmeti</h3><p>Sitenizin Google'da daha görünür olması için çalışma.</p><span>Detaylar →</span></a>
<a class="svc reveal" href="rehber/google-isletme-profili-nasil-acilir/"><div class="ic">{ICON["pin"]}</div><h3>Google İşletme Profili</h3><p>Haritada ve yerel aramalarda görünmeniz için kurulum.</p><span>Detaylar →</span></a>
<a class="svc reveal" href="esnaf-web-sitesi/"><div class="ic">{ICON["wrench"]}</div><h3>Esnaf Web Sitesi</h3><p>Usta, kuaför, tamirci, restoran için sade ve etkili site.</p><span>Detaylar →</span></a>
</div></div></section>

<section id="ornekler"><div class="container">
<div class="head center reveal"><span class="eyebrow">Örnek Tasarımlar</span><h2>İşletmenize böyle bir site hazırlayabiliriz</h2>
<p class="lead">Aşağıdakiler, tasarım tarzımızı göstermek için hazırlanmış <strong>örneklerdir</strong>; gerçek müşteri siteleri değildir.</p></div>
<div class="mocks">
{mock("m1","Usta Kuaför","Nilüfer • Bursa","Randevu için hemen arayın")}
{mock("m2","Parlak Oto Yıkama","Osmangazi • Bursa","Aracınız emin ellerde")}
{mock("m3","Lezzet Durağı","Yıldırım • Bursa","Rezervasyon için yazın")}
</div></div></section>

<section id="paketler" class="mist"><div class="container">
<div class="head center reveal"><span class="eyebrow">Paketler</span><h2>İşletmenize uygun iki paket</h2>
<p class="lead">Fiyatlar başlangıç fiyatıdır. İhtiyacınızı öğrendikten sonra yazılı ve net teklif veririz.</p></div>
<div class="plans2">
<article class="plan2 reveal"><h3>Tek Sayfa Site</h3><p class="amt">10.000 TL<small>'den</small></p>
<ul><li>{ICON["check"]}<b>En geç 2 günde teslim</b></li><li>{ICON["check"]}Telefon ve WhatsApp butonları</li><li>{ICON["check"]}Hizmetler, harita ve adres</li><li>{ICON["check"]}Mobil uyumlu, hızlı tasarım</li><li>{ICON["check"]}Google'a uygun hazırlık</li></ul>
<a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer">Teklif Al</a></article>
<article class="plan2 hot reveal"><span class="tag">Daha kapsamlı</span><h3>Kurumsal Site</h3><p class="amt">Teklif ile</p>
<ul><li>{ICON["check"]}Birden fazla sayfa</li><li>{ICON["check"]}Hizmetler, hakkımızda, galeri</li><li>{ICON["check"]}İletişim formu</li><li>{ICON["check"]}Detaylı Google hazırlığı</li><li>{ICON["check"]}Yayın sonrası destek</li></ul>
<a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener noreferrer">Teklif Al</a></article>
</div>
<p class="note center">Alan adı yıllık ayrı ücrettir ve teklifte açıkça yazılır. Fiyatları neyin belirlediği için <a href="web-sitesi-fiyatlari/">web sitesi fiyatları rehberine</a> bakın.</p>
</div></section>

<section id="surec"><div class="container">
<div class="head center reveal"><span class="eyebrow">Nasıl çalışıyoruz</span><h2>4 adımda, en geç 2 günde siteniz hazır</h2></div>
<ol class="timeline">
<li class="reveal"><b>1</b><div><h3>Görüşürüz</h3><p>WhatsApp'tan işletmenizi bir cümleyle anlatın.</p></div></li>
<li class="reveal"><b>2</b><div><h3>Teklif veririz</h3><p>Net fiyat ve teslim süresini yazılı paylaşırız.</p></div></li>
<li class="reveal"><b>3</b><div><h3>Siteyi hazırlarız</h3><p>Hızlıca hazırlar, sizinle birlikte kontrol ederiz.</p></div></li>
<li class="reveal"><b>4</b><div><h3>Yayına alırız</h3><p>Siteniz yayında, ihtiyaç olunca yanınızdayız.</p></div></li>
</ol></div></section>

<section id="referans" class="mist"><div class="container ref reveal">
<div><span class="eyebrow">Referans</span><h2>Gerçek bir işletme sitesi: Turkuaz 3D</h2>
<p class="lead">Bursa'daki 3D baskı işletmemizin sitesini biz tasarladık ve yayınlıyoruz. Nasıl çalıştığımızı görmek için inceleyin.</p>
<a class="btn btn-primary" href="https://turkuaz3d.com" target="_blank" rel="noopener noreferrer">turkuaz3d.com'u İncele ↗</a></div>
<div class="ref-badge">{ICON["globe"]}<span>turkuaz3d.com</span></div>
</div></section>

<section id="sayfalar"><div class="container">
<div class="head center reveal"><span class="eyebrow">Rehberler</span><h2>Daha fazla bilgi</h2></div>
<div class="grid4 links">
<a class="svc reveal" href="bursa-web-tasarim/"><h3>Bursa Web Tasarım</h3><p>Bursa ve tüm ilçelerdeki işletmeler için.</p></a>
<a class="svc reveal" href="web-sitesi-fiyatlari/"><h3>Web Sitesi Fiyatları</h3><p>2026 fiyat rehberi.</p></a>
<a class="svc reveal" href="tek-sayfa-web-sitesi/"><h3>Tek Sayfa Web Sitesi</h3><p>Hızlı ve ekonomik çözüm.</p></a>
<a class="svc reveal" href="kurumsal-web-sitesi/"><h3>Kurumsal Web Sitesi</h3><p>Çok sayfalı firma sitesi.</p></a>
<a class="svc reveal" href="rehber/web-sitesi-nasil-yapilir/"><h3>Web Sitesi Nasıl Yapılır?</h3><p>7 adımda rehber.</p></a>
<a class="svc reveal" href="rehber/google-isletme-profili-nasil-acilir/"><h3>Google İşletme Profili</h3><p>Haritada görünmek için.</p></a>
</div></div></section>

<section id="sss" class="mist"><div class="container narrow">
<div class="head center reveal"><span class="eyebrow">Sık sorulanlar</span><h2>Aklınıza takılanlar</h2></div>
<div class="faq">
{''.join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)}
</div></div></section>

<section id="iletisim" class="cta"><div class="container">
<span class="eyebrow">İletişim</span><h2>Ücretsiz teklif alın, 2 günde sitenizi yayına alalım</h2>
<p>İşletmenizi bir cümleyle anlatın, size uygun paketi ve net fiyatı hemen iletelim.</p>
<div class="cta-actions"><a class="btn btn-primary btn-lg" href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp ile İletişim</a><a class="btn btn-outline btn-lg" href="tel:+905423954447">☎ 0542 395 44 47</a><a class="btn btn-outline btn-lg" href="mailto:bilgi@turkuazwebbursa.com">✉ bilgi@turkuazwebbursa.com</a></div>
<div class="loc"><div class="loc-text"><h3>📍 Adresimiz</h3><address>Hamitler Mahallesi, Bostancı Caddesi No:5F<br>16160 Osmangazi / Bursa</address><a class="btn btn-primary" href="https://www.google.com/maps/dir/?api=1&amp;destination=Turkuaz%203D%2C%20Hamitler%20Mahallesi%2C%20Bostanc%C4%B1%20Caddesi%20No%3A5F%2C%20Osmangazi%2FBursa&amp;destination_place_id=ChIJVaBnoe2MlicReTWnbVpiZPc&amp;travelmode=driving" target="_blank" rel="noopener noreferrer">📍 Yol Tarifi Al</a></div><div class="loc-map"><iframe title="Turkuaz Web Bursa konum haritası, Osmangazi Bursa" src="https://www.google.com/maps?q=Turkuaz%203D%2C%20Bostanc%C4%B1%20Caddesi%20No%3A5F%2C%20Hamitler%2C%20Osmangazi%2C%20Bursa&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></div>
</div></section>
</main>
{footer_html("")}
{floats}
{MENU_JS}
<script>
(function(){{var els=document.querySelectorAll('.reveal');if(!('IntersectionObserver' in window)){{els.forEach(function(e){{e.classList.add('in')}});return}}
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target)}}}})}},{{threshold:.12}});
els.forEach(function(e){{io.observe(e)}})}})();
</script>
</body>
</html>
'''
open(ROOT + "/index.html", "w", encoding="utf-8").write(head + body)
print("ok", len(head + body))
