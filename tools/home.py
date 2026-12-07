# -*- coding: utf-8 -*-
import re, json

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "layout.py"), encoding="utf-8").read())
src = open(ROOT + "/index.html", encoding="utf-8").read()
head = src[:src.index("</head>")]
floats = re.search(r'(<a class="float-btn float-call".*?</a>\s*<a class="float-btn float-wa".*?</a>)', src, re.S).group(1)

STYLE_VER = True
head = re.sub(r'href="style\.css(\?v=\w+)?"', 'href="style.css?v=d3a41f62"', head)

# head: yeni başlık/açıklama
head = head.replace('<link rel="icon" href="favicon.svg" type="image/svg+xml">','<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">') if 'apple-touch-icon' not in head else head
head = re.sub(r"<title>.*?</title>",
              "<title>Web Tasarım ve Web Sitesi Yaptırma | Turkuaz Web Bursa</title>", head, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="Web tasarım ve web sitesi yaptırma: esnaf ve işletmeler için mobil uyumlu, Google\'a uygun siteler. Tek sayfa site 10.000 TL\'den, 2 günde teslim.">', head)
if 'og:site_name' not in head:
    head = head.replace('<meta property="og:type"','<meta property="og:site_name" content="Turkuaz Web Bursa">\n<meta property="og:locale" content="tr_TR">\n<meta property="og:type"',1)
if 'og:image' not in head:
    head = head.replace('<meta name="theme-color"', '<meta property="og:image" content="https://turkuazwebbursa.com/og-uludag.png">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color"',1)
head = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Web Tasarım ve Web Sitesi Yaptırma | Turkuaz Web Bursa">', head)
head = head.replace('og-image.png','og-uludag.png')
if 'twitter:image' not in head:
    head = head.replace('<meta name="theme-color"','<meta name="twitter:image" content="https://turkuazwebbursa.com/og-uludag.png">\n<meta name="theme-color"',1)

ORG = {"@context": "https://schema.org", "@graph": [
  {"@type": "ProfessionalService", "@id": "https://turkuazwebbursa.com/#org", "name": "Turkuaz Web Bursa",
   "url": "https://turkuazwebbursa.com/", "logo": "https://turkuazwebbursa.com/logo-512.png",
   "image": "https://turkuazwebbursa.com/og-uludag.png", "telephone": "+905423954447", "email": "bilgi@turkuazwebbursa.com",
   "address": {"@type": "PostalAddress", "streetAddress": "Hamitler Mahallesi, Bostancı Caddesi No:5F", "addressLocality": "Osmangazi", "addressRegion": "Bursa", "postalCode": "16160", "addressCountry": "TR"},
   "areaServed": [{"@type": "City", "name": "Bursa"}, {"@type": "Country", "name": "Türkiye"}],
   "contactPoint": {"@type": "ContactPoint", "telephone": "+905423954447", "contactType": "customer service", "availableLanguage": "Turkish"},
   "description": "Esnaf ve işletmeler için web tasarım ve SEO hizmeti"},
  {"@type": "WebSite", "@id": "https://turkuazwebbursa.com/#site", "url": "https://turkuazwebbursa.com/",
   "name": "Turkuaz Web Bursa", "inLanguage": "tr", "publisher": {"@id": "https://turkuazwebbursa.com/#org"}}]}
head = re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*?ProfessionalService(?:(?!</script>).)*</script>\n?',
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

def mock2(name, tag, title, a, b, emo):
    return f'''<figure class="mock reveal" style="--a:{a};--b:{b}"><div class="mock-bar"><i></i><i></i><i></i><span>{name}</span></div>
<div class="mock-hero"><span class="mk-e" aria-hidden="true">{emo}</span><small>{tag}</small><b>{title}</b><div class="mock-btns"><em>Hemen Ara</em><em class="wa">WhatsApp</em></div></div>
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
<body class="home">
<a class="skip" href="#icerik">İçeriğe geç</a>
{header_html("", WA)}
<main id="icerik">

<section class="hero home-hero"><div class="x-sky" aria-hidden="true"><div class="x-stars"><i style="left:32.4%;top:9%;animation-delay:-2.0s"></i><i style="left:7.2%;top:31%;animation-delay:-1.1s"></i><i style="left:5.8%;top:29%;animation-delay:-0.1s"></i><i style="left:43.4%;top:4%;animation-delay:-0.3s"></i><i style="left:42.5%;top:48%;animation-delay:-0.4s"></i><i style="left:22.3%;top:36%;animation-delay:-2.8s"></i><i style="left:57.7%;top:23%;animation-delay:-2.9s"></i><i style="left:4.7%;top:50%;animation-delay:-0.9s"></i><i style="left:14.4%;top:7%;animation-delay:-0.9s"></i><i style="left:81.6%;top:10%;animation-delay:-1.7s"></i><i style="left:63.9%;top:22%;animation-delay:-1.6s"></i><i style="left:6.3%;top:3%;animation-delay:-0.6s"></i><i style="left:68.0%;top:25%;animation-delay:-0.9s"></i><i style="left:58.6%;top:26%;animation-delay:-0.9s"></i><i style="left:79.4%;top:41%;animation-delay:-0.7s"></i><i style="left:57.4%;top:30%;animation-delay:-2.6s"></i><i style="left:72.9%;top:17%;animation-delay:-2.9s"></i><i style="left:11.8%;top:24%;animation-delay:-2.3s"></i><i style="left:15.2%;top:28%;animation-delay:-0.1s"></i><i style="left:66.8%;top:44%;animation-delay:-1.7s"></i><i style="left:87.5%;top:18%;animation-delay:-2.1s"></i><i style="left:59.4%;top:34%;animation-delay:-1.4s"></i><i style="left:84.0%;top:55%;animation-delay:-1.4s"></i><i style="left:66.4%;top:4%;animation-delay:-2.1s"></i><i style="left:64.7%;top:58%;animation-delay:-2.5s"></i><i style="left:28.5%;top:22%;animation-delay:-2.0s"></i><i style="left:2.3%;top:27%;animation-delay:-0.5s"></i><i style="left:11.7%;top:3%;animation-delay:-2.3s"></i><i style="left:12.9%;top:14%;animation-delay:-1.2s"></i><i style="left:87.1%;top:5%;animation-delay:-1.3s"></i><i style="left:54.9%;top:51%;animation-delay:-2.5s"></i><i style="left:86.4%;top:16%;animation-delay:-1.2s"></i><i style="left:35.9%;top:51%;animation-delay:-2.9s"></i><i style="left:15.1%;top:10%;animation-delay:-0.7s"></i><i style="left:23.3%;top:28%;animation-delay:-1.8s"></i><i style="left:26.3%;top:0%;animation-delay:-1.3s"></i><i style="left:36.9%;top:33%;animation-delay:-2.9s"></i><i style="left:69.0%;top:30%;animation-delay:-1.9s"></i><i style="left:67.6%;top:3%;animation-delay:-2.7s"></i><i style="left:78.0%;top:51%;animation-delay:-2.4s"></i><i style="left:39.2%;top:23%;animation-delay:-0.3s"></i><i style="left:63.4%;top:4%;animation-delay:-0.2s"></i><i style="left:20.9%;top:9%;animation-delay:-1.0s"></i><i style="left:5.3%;top:0%;animation-delay:-0.5s"></i><i style="left:10.1%;top:21%;animation-delay:-0.1s"></i><i style="left:87.4%;top:36%;animation-delay:-0.4s"></i></div><i class="x-sun"></i><i class="x-cloud c1"></i><i class="x-cloud c2"></i></div>
<div class="container hero-grid">
<div class="hero-text">
<span class="pill">● Web Tasarım • SEO • Türkiye Geneli</span>
<h1>İşletmeniz için <span>web sitesi</span>, müşteriler sizi Google'da bulsun</h1>
<p>Esnaf ve işletmeler için mobil uyumlu, hızlı ve Google'a uygun web siteleri. <strong>Tek sayfa site 10.000 TL'den, en geç 2 günde teslim.</strong> Bursa merkezli, Türkiye'nin her yerine hizmet.</p>
<div class="hero-actions"><a class="btn btn-primary btn-lg" href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp'tan Ücretsiz Teklif Al</a><a class="btn btn-outline btn-lg" href="tel:+905423954447">☎ 0542 395 44 47</a></div>
<ul class="checks"><li>{ICON["check"]} Ücretsiz teklif</li><li>{ICON["check"]} Mobil uyumlu</li><li>{ICON["check"]} Yazılı net fiyat</li></ul>
</div>
<div class="hero-visual x-gsv" aria-hidden="true">
<div class="x-gs"><span class="x-fc f1">Örnek gösterim</span><span class="x-fc f2">WhatsApp'tan yaz</span>
<div class="x-bar"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#6b7c85" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg><span class="x-q" id="xq">osmangazi oto yıkama</span></div>
<div class="x-tabs"><b>Tümü</b><span>Harita</span><span>Görseller</span></div>
<div class="x-res"><div class="x-r me"><small>sizinisletmeniz.com</small><b>Sizin İşletmeniz <i class="x-badge">1. SIRA</i></b><p><span class="x-stars">★★★★★</span> 4,9 · Mobil uyumlu, hızlı site · Hemen ara / WhatsApp</p></div>
<div class="x-r"><small>rakip-firma.com</small><b>Rakip Firma | Ana Sayfa</b><p>Eski, telefonda zor açılan site…</p></div>
<div class="x-r"><small>rehber-sitesi.com</small><b>İşletme Rehberi</b><p>Listede adı geçen firmalar…</p></div></div>
<div class="x-ex">Örnek gösterimdir, sıralama sözü değildir.</div></div>
<div class="fbadge b1">{ICON["bolt"]}<span><b>2 gün</b>en geç teslim</span></div>
<div class="fbadge b2">{ICON["mobile"]}<span><b>%100</b>mobil uyumlu</span></div>
</div></div><svg class="x-mtn" viewBox="0 0 1200 260" preserveAspectRatio="none" aria-hidden="true"><path d="M0 170 L120 118 L210 150 L330 60 L420 130 L520 20 L610 110 L700 60 L820 140 L930 80 L1050 135 L1200 90 L1200 260 L0 260Z" fill="#0f6b73" opacity=".92"/><path d="M520 20 L560 58 L536 54 L520 70 L504 52 L478 58Z" fill="#e9fbfb"/><path d="M330 60 L362 90 L342 86 L330 100 L316 86 L298 90Z" fill="#e9fbfb" opacity=".85"/><path d="M0 205 L140 160 L260 195 L400 135 L520 185 L660 125 L780 180 L930 135 L1060 185 L1200 150 L1200 260 L0 260Z" fill="#0a4a54"/><g fill="#0a2f36"><path d="M0 232 H1200 V260 H0Z"/><rect x="40" y="214" width="26" height="22"/><rect x="72" y="204" width="18" height="32"/><rect x="170" y="210" width="30" height="26"/><rect x="360" y="206" width="22" height="30"/><rect x="388" y="216" width="26" height="20"/><path d="M560 236 V214 Q560 192 586 192 Q612 192 612 214 V236Z"/><rect x="548" y="184" width="6" height="52"/><rect x="618" y="184" width="6" height="52"/><path d="M548 184 L551 174 L554 184Z M618 184 L621 174 L624 184Z"/><rect x="700" y="212" width="28" height="24"/><rect x="734" y="204" width="18" height="32"/><rect x="900" y="210" width="26" height="26"/><rect x="1020" y="216" width="34" height="20"/><rect x="1140" y="206" width="22" height="30"/></g></svg></section>

<div class="x-mq" aria-hidden="true"><div><span>Kuaför</span><span>Tamirci</span><span>Oto yıkama</span><span>Restoran</span><span>Kafe</span><span>Pastane / Fırın</span><span>Avukat</span><span>Klinik</span><span>Emlak</span><span>Elektrikçi</span><span>Su tesisatçısı</span><span>İnşaat</span><span>Oto galeri</span><span>Tekstil</span><span>Terzi</span><span>Kargo / Kurye</span><span>Telefon tamircisi</span><span>Atölye</span><span>Nakliyat</span><span>Kurs merkezi</span><span>Kuaför</span><span>Tamirci</span><span>Oto yıkama</span><span>Restoran</span><span>Kafe</span><span>Pastane / Fırın</span><span>Avukat</span><span>Klinik</span><span>Emlak</span><span>Elektrikçi</span><span>Su tesisatçısı</span><span>İnşaat</span><span>Oto galeri</span><span>Tekstil</span><span>Terzi</span><span>Kargo / Kurye</span><span>Telefon tamircisi</span><span>Atölye</span><span>Nakliyat</span><span>Kurs merkezi</span></div></div>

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
<div class="head center reveal"><span class="eyebrow">Turkuaz Web Hizmetleri</span><h2>Turkuaz Web ile web siteniz ve Google'da görünürlüğünüz tek yerde</h2></div>
<div class="grid4">
<a class="svc reveal" href="web-tasarim/"><div class="ic">{ICON["monitor"]}</div><h3>Web Tasarım Hizmeti</h3><p>Turkuaz Web ile mobil uyumlu, hızlı ve işletmenize özel web siteleri.</p><span>Detaylar →</span></a>
<a class="svc reveal" href="seo-hizmeti/"><div class="ic">{ICON["search"]}</div><h3>SEO Hizmeti</h3><p>Turkuaz Web SEO hizmetiyle sitenizin Google'da daha görünür olması için çalışma.</p><span>Detaylar →</span></a>
<a class="svc reveal" href="rehber/google-isletme-profili-nasil-acilir/"><div class="ic">{ICON["pin"]}</div><h3>Google İşletme Profili</h3><p>Turkuaz Web ile haritada ve yerel aramalarda görünmeniz için kurulum.</p><span>Detaylar →</span></a>
<a class="svc reveal" href="esnaf-web-sitesi/"><div class="ic">{ICON["wrench"]}</div><h3>Esnaf Web Sitesi</h3><p>Turkuaz Web esnaf sitesi: usta, kuaför, tamirci, restoran için sade ve etkili site.</p><span>Detaylar →</span></a>
</div></div></section>

<section id="ornekler"><div class="container">
<div class="head center reveal"><span class="eyebrow">Örnek Tasarımlar</span><h2>İşletmenize böyle bir site hazırlayabiliriz</h2>
<p class="lead">Aşağıdakiler, tasarım tarzımızı göstermek için hazırlanmış <strong>örneklerdir</strong>; gerçek müşteri siteleri değildir.</p></div>
<div class="mocks">
{mock2('Usta Kuaför','Nilüfer • Bursa','Randevu için hemen arayın','#7b2ff7','#f107a3','💈')}
{mock2('Parlak Oto Yıkama','Osmangazi • Bursa','Aracınız emin ellerde','#0b5ed7','#06b6d4','🚗')}
{mock2('Lezzet Durağı','Yıldırım • Bursa','Rezervasyon için yazın','#d9480f','#f59f00','🍽️')}
{mock2('Yıldız Elektrik','Mudanya • Bursa','Arıza ve tesisat, aynı gün servis','#f59f00','#e8590c','💡')}
{mock2('Akım Su Tesisatı','Osmangazi • Bursa','Kaçak tespiti ve tesisat onarımı','#0891b2','#1d4ed8','🔧')}
{mock2('Yapı Usta İnşaat','Nilüfer • Bursa','Projeden teslime güvenle','#495057','#868e96','🏗️')}
{mock2('Güven Emlak','Osmangazi • Bursa','Satılık ve kiralık ilanlar','#0f766e','#14b8a6','🏠')}
{mock2('Anadolu Oto Galeri','Yıldırım • Bursa','Güncel araç stoğumuzu görün','#1e3a8a','#7c3aed','🚘')}
{mock2('Moda Tekstil','İnegöl • Bursa','Toptan ve perakende tekstil','#be185d','#f472b6','🧵')}
{mock2('Ustam Terzi','Nilüfer • Bursa','Dikim, tadilat, ölçüye özel','#7c2d12','#c2410c','✂️')}
{mock2('Hızlı Kargo & Kurye','Osmangazi • Bursa','Aynı gün teslimat için arayın','#15803d','#65a30d','📦')}
{mock2('Tatlı Pastane & Fırın','Gemlik • Bursa','Taze unlu mamuller, özel sipariş','#c2410c','#f59e0b','🥐')}
{mock2('Köşe Kafe','Nilüfer • Bursa','Kahve, tatlı ve sıcak ortam','#6d4c41','#a1887f','☕')}
{mock2('Cep Servis','Yıldırım • Bursa','Telefon tamiri, ekran ve batarya','#1d4ed8','#0ea5e9','📱')}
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
<div><span class="eyebrow">Referans</span><h2>Gerçek işletme siteleri</h2>
<p class="lead">Turkuaz 3D ve Bursa Su Tesisatçısı ES sitelerini biz hazırladık ve yayınlıyoruz. Nasıl çalıştığımızı görmek için inceleyin.</p>
<a class="btn btn-primary" href="https://turkuaz3d.com" target="_blank" rel="noopener noreferrer">turkuaz3d.com'u İncele ↗</a>
<a class="btn btn-outline" href="https://sutesisatcisies.com" target="_blank" rel="noopener noreferrer">sutesisatcisies.com'u İncele ↗</a></div>
<div class="ref-badges"><a class="ref-badge" href="https://turkuaz3d.com" target="_blank" rel="noopener noreferrer"><img src="assets/ref-turkuaz3d.png" width="84" height="84" alt="Turkuaz 3D logosu" loading="lazy"><span>turkuaz3d.com</span></a>
<a class="ref-badge" href="https://sutesisatcisies.com" target="_blank" rel="noopener noreferrer"><img src="assets/ref-su-tesisatcisi-es.png" width="84" height="84" alt="Bursa Su Tesisatçısı ES logosu" loading="lazy"><span>sutesisatcisies.com</span></a></div>
</div></section>

<section id="son-yazilar"><div class="container">
<div class="head center reveal"><span class="eyebrow">Son rehber yazıları</span><h2>İşletmeniz için kısa ve sade rehberler</h2>
<p class="lead">Web sitesi, alan adı ve Google'da görünürlük hakkında bilmeniz gerekenler.</p></div>
<div class="grid4 links x-yz">
<a class="svc reveal" href="rehber/web-sitesi-ne-kadar-surede-yapilir/"><span class="x-new">Rehber</span><h3>Web Sitesi Ne Kadar Sürede Yapılır?</h3><p>Gerçekçi süreler ve süreyi uzatan nedenler.</p><span>Oku →</span></a>
<a class="svc reveal" href="rehber/alan-adi-nasil-alinir/"><span class="x-new">Rehber</span><h3>Alan Adı Nasıl Alınır?</h3><p>Nelere dikkat etmeli?</p><span>Oku →</span></a>
<a class="svc reveal" href="rehber/web-sitesi-seo-kontrol-listesi/"><span class="x-new">Rehber</span><h3>Web Sitesi SEO Kontrol Listesi</h3><p>10 maddede Google'a uygunluk.</p><span>Oku →</span></a>
<a class="svc reveal" href="rehber/sitem-neden-google-da-cikmiyor/"><span class="x-new">Rehber</span><h3>Sitem Neden Google'da Çıkmıyor?</h3><p>8 olası neden ve çözüm.</p><span>Oku →</span></a>
<a class="svc reveal" href="rehber/instagram-mi-web-sitesi-mi/"><span class="x-new">Rehber</span><h3>Instagram mı, Web Sitesi mi?</h3><p>Esnaf için karşılaştırma.</p><span>Oku →</span></a>
<a class="svc reveal" href="rehber/tek-sayfa-mi-cok-sayfali-mi/"><span class="x-new">Rehber</span><h3>Tek Sayfa mı, Çok Sayfalı mı?</h3><p>Hangisi size uygun?</p><span>Oku →</span></a>
</div><p class="center" style="margin-top:22px"><a class="btn btn-outline" href="rehber/">Tüm rehberler →</a></p></div></section>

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

<section id="hizli-teklif"><div class="container"><div class="x-wz reveal">
<div><span class="eyebrow">Hızlı teklif</span><h2>İşletme türünü seç, mesajın hazır</h2><p class="lead">Tek dokunuşla WhatsApp'tan yazabilirsin.</p>
<div class="x-chips" id="xchips"><button type="button" class="x-chip" aria-pressed="true">Kuaför</button><button type="button" class="x-chip" aria-pressed="false">Tamirci</button><button type="button" class="x-chip" aria-pressed="false">Oto yıkama</button><button type="button" class="x-chip" aria-pressed="false">Restoran</button><button type="button" class="x-chip" aria-pressed="false">Kafe</button><button type="button" class="x-chip" aria-pressed="false">Pastane / Fırın</button><button type="button" class="x-chip" aria-pressed="false">Avukat</button><button type="button" class="x-chip" aria-pressed="false">Klinik</button><button type="button" class="x-chip" aria-pressed="false">Emlak</button><button type="button" class="x-chip" aria-pressed="false">Elektrikçi</button><button type="button" class="x-chip" aria-pressed="false">Su tesisatçısı</button><button type="button" class="x-chip" aria-pressed="false">İnşaat</button><button type="button" class="x-chip" aria-pressed="false">Oto galeri</button><button type="button" class="x-chip" aria-pressed="false">Tekstil</button><button type="button" class="x-chip" aria-pressed="false">Terzi</button><button type="button" class="x-chip" aria-pressed="false">Kargo / Kurye</button><button type="button" class="x-chip" aria-pressed="false">Telefon tamircisi</button><button type="button" class="x-chip" aria-pressed="false">Atölye</button><button type="button" class="x-chip" aria-pressed="false">Nakliyat</button><button type="button" class="x-chip" aria-pressed="false">Kurs merkezi</button></div></div>
<div class="x-msg"><div class="x-bub" id="xbub">Merhaba, ben kuaför işletmesi sahibiyim. Web sitesi yaptırmak istiyorum, ücretsiz teklif alabilir miyim?</div><a class="btn btn-primary" id="xwa" href="https://wa.me/905423954447?text=Merhaba%2C%20ben%20kuaf%C3%B6r%20i%C5%9Fletmesi%20sahibiyim.%20Web%20sitesi%20yapt%C4%B1rmak%20istiyorum%2C%20%C3%BCcretsiz%20teklif%20alabilir%20miyim%3F" target="_blank" rel="noopener noreferrer">WhatsApp'ta Aç</a></div>
</div></div></section>

<section id="teklif-formu" class="mist"><div class="container narrow"><div class="x-form reveal">
<div class="head center" style="margin-bottom:20px"><span class="eyebrow">Teklif formu</span><h2>Bilgilerini yaz, teklifi hazırlayalım</h2>
<p class="lead">Gönder'e basınca bilgilerin WhatsApp ya da e-posta mesajı olarak hazır gelir.</p></div>
<form id="xform" novalidate>
<div class="x-grid"><label>Adın soyadın<input id="xf-ad" type="text" autocomplete="name" placeholder="Örn. Ahmet Yılmaz"></label>
<label>Telefonun<input id="xf-tel" type="tel" autocomplete="tel" placeholder="05xx xxx xx xx"></label></div>
<div class="x-grid"><label>İşletme türü<select id="xf-tur"><option>Kuaför</option><option>Tamirci</option><option>Oto yıkama</option><option>Restoran</option><option>Kafe</option><option>Pastane / Fırın</option><option>Avukat</option><option>Klinik</option><option>Emlak</option><option>Elektrikçi</option><option>Su tesisatçısı</option><option>İnşaat</option><option>Oto galeri</option><option>Tekstil</option><option>Terzi</option><option>Kargo / Kurye</option><option>Telefon tamircisi</option><option>Atölye</option><option>Nakliyat</option><option>Kurs merkezi</option><option>Diğer</option></select></label>
<label>Hangi şehir / ilçe<input id="xf-yer" type="text" placeholder="Örn. Osmangazi, Bursa"></label></div>
<label>Eklemek istediğin not<textarea id="xf-not" rows="3" placeholder="Siteden ne bekliyorsun?"></textarea></label>
<div class="x-fa"><a class="btn btn-primary" id="xf-wa" href="#" target="_blank" rel="noopener noreferrer">WhatsApp ile Gönder</a><a class="btn btn-outline" id="xf-ml" href="#">E-posta ile Gönder</a></div>
<p class="x-fn">Bilgilerin sadece teklif hazırlamak için kullanılır.</p></form></div></div></section>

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
<script>
(function(){{var q=document.getElementById('xq');if(q&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches){{var qs=['bursa kuaför','osmangazi oto yıkama','nilüfer avukat','hamitler restoran'],qi=0;(function loop(){{var t=qs[qi%qs.length],n=0;(function type(){{if(n<=t.length){{q.textContent=t.slice(0,n++);setTimeout(type,70)}}else setTimeout(function(){{var d=t.length;(function del(){{if(d>0){{q.textContent=t.slice(0,--d);setTimeout(del,35)}}else{{qi++;setTimeout(loop,300)}}}})()}},2200)}})()}})()}}
var bub=document.getElementById('xbub'),wa=document.getElementById('xwa'),chips=document.querySelectorAll('#xchips .x-chip');
chips.forEach(function(c){{c.addEventListener('click',function(){{chips.forEach(function(x){{x.setAttribute('aria-pressed','false')}});c.setAttribute('aria-pressed','true');var t='Merhaba, ben '+c.textContent.toLowerCase()+' işletmesi sahibiyim. Web sitesi yaptırmak istiyorum, ücretsiz teklif alabilir miyim?';bub.textContent=t;wa.href='https://wa.me/905423954447?text='+encodeURIComponent(t)}})}})}})();
</script>
<script>
(function(){{var ad=document.getElementById('xf-ad'),tel=document.getElementById('xf-tel'),tur=document.getElementById('xf-tur'),yer=document.getElementById('xf-yer'),nt=document.getElementById('xf-not'),wa=document.getElementById('xf-wa'),ml=document.getElementById('xf-ml');if(!ad)return;
function msg(){{var t='Merhaba, ben '+(ad.value.trim()||'[adım]')+'. '+tur.value+' işletmesi için web sitesi yaptırmak istiyorum.';if(yer.value.trim())t+=' Yerim: '+yer.value.trim()+'.';if(nt.value.trim())t+=' Notum: '+nt.value.trim()+'.';if(tel.value.trim())t+=' Telefonum: '+tel.value.trim()+'.';return t+' Ücretsiz teklif alabilir miyim?'}}
function upd(){{var t=msg();wa.href='https://wa.me/905423954447?text='+encodeURIComponent(t);ml.href='mailto:bilgi@turkuazwebbursa.com?subject='+encodeURIComponent('Web sitesi teklif talebi')+'&body='+encodeURIComponent(t)}}
['input','change'].forEach(function(e){{document.getElementById('xform').addEventListener(e,upd)}});upd();
document.getElementById('xform').addEventListener('submit',function(e){{e.preventDefault()}})}})();
</script>
<script src="/site-ayar.js" defer></script>
<script src="/analitik.js" defer></script>
</body>
</html>
'''
open(ROOT + "/index.html", "w", encoding="utf-8").write(head + body)
print("ok", len(head + body))
