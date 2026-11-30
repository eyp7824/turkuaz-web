# -*- coding: utf-8 -*-
# Yerel SEO sayfalari: Osmangazi mahalleleri ve yakin ilceler. Her sayfa kendi mahalle/ilce adina ozeldir.

ATOLYE = "Hamitler Mahallesi, Bostancı Caddesi No:5F, 16160 Osmangazi / Bursa"

MAHALLELER = [
    # slug, ad, ek bilgi cumlesi (sadece dogrulanmis bilgi)
    ("hamitler", "Hamitler", "Atölyemiz doğrudan Hamitler Mahallesi'ndedir (Bostancı Caddesi No:5F). Hamitler'deki işletmeler bizimle yüz yüze görüşebilir."),
    ("gunestepe", "Güneştepe", "Güneştepe Hamitler'e yakın, Osmangazi'ye bağlı bir mahalledir. Güneştepe'deki işletmeler Hamitler'deki ofisimizde yüz yüze görüşebilir."),
    ("hurriyet", "Hürriyet", "Hürriyet Mahallesi Osmangazi'dedir. Hürriyet'teki işletmeler telefon, WhatsApp ya da Hamitler'deki ofisimizde görüşebilir."),
    ("emek", "Emek", "Emek, Osmangazi'de birkaç mahalleden oluşur (Emek Adnan Menderes, Emek Fatih Sultan Mehmet, Emek Zekai Gümüşdiş). Emek'teki işletmelere de hizmet veriyoruz."),
    ("derecavuskoy", "Dereçavuşköy", "Dereçavuşköy, Hamitler civarındaki Osmangazi mahallelerinden biridir. Bu bölgedeki işletmelere hizmet veriyoruz."),
    ("yigitali", "Yiğitali", "Yiğitali Osmangazi'ye bağlı bir mahalledir. Yiğitali'ndeki işletmelere hizmet veriyoruz."),
    ("murseller", "Mürseller", "Mürseller Osmangazi'ye bağlı bir mahalledir. Mürseller'deki işletmelere hizmet veriyoruz."),
    ("ismetiye", "İsmetiye", "İsmetiye Osmangazi'ye bağlı bir mahalledir. İsmetiye'deki işletmelere hizmet veriyoruz."),
    ("yunuseli", "Yunuseli", "Yunuseli Osmangazi'ye bağlı bir mahalledir. Yunuseli'ndeki işletmelere hizmet veriyoruz."),
]

ILCELER = [
    ("nilufer", "Nilüfer", "Nilüfer; Görükle, Gölyazı, Yolçatı ve Dağyenice gibi mahalleleriyle geniş bir ilçedir. Nilüfer'deki işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
    ("yildirim", "Yıldırım", "Yıldırım'daki esnaf ve işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
    ("mudanya", "Mudanya", "Mudanya; Bademli ve Göynüklü gibi mahalleleriyle sahil kesimini de kapsar. Mudanya'daki işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
    ("gemlik", "Gemlik", "Gemlik'teki (Şükriye gibi mahalleler dahil) işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
    ("inegol", "İnegöl", "İnegöl'deki işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
]

def _liste(prefix, items, self_slug=None, suffix="-web-tasarim/"):
    return "".join('<li><a href="{UP}%s%s%s">%s web tasarım</a></li>\n' % (prefix, s, suffix, a) for s, a, *_ in items if s != self_slug)

def _body(ad, ek, kind, kardes, extra_h2, bslug="osmangazi"):
    kat = "".join('<li><a href="{UP}%s-%s/">%s %s</a></li>\n' % (bslug, k, ad if kind == "ilce" else "Osmangazi", n) for k, n in (('ozel-yazilim','özel yazılım'),('seo-hizmeti','SEO hizmeti'),('kurumsal-web-sitesi','kurumsal web sitesi'),('esnaf-web-sitesi','esnaf web sitesi')))
    yer = "%s Mahallesi, Osmangazi" % ad if kind == "mah" else "%s" % ad
    return f"""
<h2>{ad} web tasarım: işletmenizi Google'da görünür yapın</h2>
<p>{ek}</p>
<p>“{ad} web tasarım”, “{ad} web sitesi yaptırma” gibi aramalar yapan müşteriler sizi Google'da bulamıyorsa rakipleriniz öne geçer. Turkuaz Web Bursa olarak {yer} bölgesindeki esnaf ve işletmeler için mobil uyumlu, hızlı ve Google'a uygun web siteleri hazırlıyoruz.</p>
<h2>{ad} bölgesindeki işletmeler için neler yapıyoruz?</h2>
<ul>
<li><strong>Web sitesi:</strong> <a href="{{UP}}tek-sayfa-web-sitesi/">Tek sayfa web sitesi</a> 10.000 TL'den başlar ve en geç 2 günde teslim edilir. Çok sayfalı siteler için <a href="{{UP}}kurumsal-web-sitesi/">kurumsal web sitesi</a>.</li>
<li><strong>Yerel SEO:</strong> Sitenizin “{ad}” ve “Bursa” aramalarında anlaşılır olması için başlık, açıklama ve adres bilgilerini düzenleriz. <a href="{{UP}}seo-hizmeti/">SEO hizmeti</a> hakkında bilgi alın.</li>
<li><strong>Google İşletme Profili:</strong> Harita aramalarında görünmeniz için <a href="{{UP}}rehber/google-isletme-profili-nasil-acilir/">Google İşletme Profili rehberimize</a> bakın.</li>
<li><strong>Kurumsal e-posta:</strong> Alan adınıza bağlı e-posta adresi kurulumunda yardımcı oluyoruz.</li>
</ul>
{extra_h2}
<h2>{ad} için hizmetlerimiz</h2>
<ul>
{kat}</ul>
<h2>Yakın bölgeler</h2>
<ul>
{kardes}</ul>
<p>Tüm bölgeler için <a href="{{UP}}osmangazi-web-tasarim/">Osmangazi web tasarım</a> ve <a href="{{UP}}bursa-web-tasarim/">Bursa web tasarım</a> sayfalarına bakabilirsiniz.</p>
<h2>Nasıl başlarız?</h2>
<ol>
<li>WhatsApp'tan işletmenizi bir cümleyle anlatın.</li>
<li>Size net fiyat ve teslim süresini yazılı iletelim.</li>
<li>Siteyi hazırlayalım, birlikte kontrol edip yayına alalım.</li>
</ol>
<p>Ofisimiz: {ATOLYE}.</p>
"""

REL_YEREL = [("bursa-web-tasarim/", "Bursa Web Tasarım", "Bursa'daki işletmeler için web sitesi."),
             ("osmangazi-web-tasarim/", "Osmangazi Web Tasarım", "Osmangazi mahalleleri için web sitesi."),
             ("web-sitesi-fiyatlari/", "Web Sitesi Fiyatları", "Kaç TL'ye, neye göre değişir?"),
             ("seo-hizmeti/", "SEO Hizmeti", "Google'da görünürlük çalışması.")]

for s, ad, ek in MAHALLELER:
    extra = ""
    if s == "hamitler":
        extra = f'<h2>Ofisimiz Hamitler\'de</h2>\n<p>Turkuaz Web Bursa, {ATOLYE} adresindedir. Yol tarifi ve harita için <a href="{{UP}}iletisim/">iletişim sayfamıza</a> bakın.</p>'
    else:
        extra = f'<h2>{ad} için yüz yüze görüşme</h2>\n<p>Dilerseniz Hamitler\'deki ofisimizde ({ATOLYE}) yüz yüze görüşebiliriz; telefon ve WhatsApp ile de aynı hızda ilerleriz.</p>'
    kardes = _liste("osmangazi-", MAHALLELER, s)
    kardes = kardes.replace('href="{UP}osmangazi-%s-web-tasarim/"' % s, '')
    add("osmangazi-%s-web-tasarim/" % s,
        "%s Web Tasarım | Osmangazi Bursa Web Sitesi | Turkuaz Web Bursa" % ad,
        "%s Mahallesi, Osmangazi için web tasarım: mobil uyumlu, Google'a uygun web sitesi. Tek sayfa siteler 10.000 TL'den, en geç 2 günde teslim." % ad,
        "%s Web Tasarım" % ad,
        "%s bölgesindeki esnaf ve işletmeler için mobil uyumlu, hızlı ve Google'a uygun web siteleri. <strong>Tek sayfa siteler 10.000 TL'den, en geç 2 günde.</strong>" % ad,
        _body(ad, ek, "mah", kardes, extra),
        faq=[("%s'de web sitesi yaptırmak ne kadar?" % ad, "Tek sayfa web siteleri 10.000 TL'den başlar. Çok sayfalı kurumsal siteler kapsama göre teklifle yapılır."),
             ("%s'deki işletmem Google'da çıkar mı?" % ad, "Siteyi Google'a uygun hazırlarız; ancak sıralamayı Google belirler, kesin söz vermeyiz. Yerel görünürlük için SEO ve Google İşletme Profili önerilir."),
             ("%s bölgesinde yüz yüze görüşebilir miyiz?" % ad, "Evet. Ofisimiz Osmangazi, Hamitler'dedir; telefon ve WhatsApp ile de görüşebiliriz.")],
        eyebrow="Osmangazi • %s • Web Tasarım" % ad,
        related=REL_YEREL)

for s, ad, ek in ILCELER:
    kardes = _liste("", ILCELER, s)
    add("%s-web-tasarim/" % s,
        "%s Web Tasarım | Bursa Web Sitesi | Turkuaz Web Bursa" % ad,
        "%s, Bursa için web tasarım: esnaf ve işletmelere mobil uyumlu, Google'a uygun site. Tek sayfa siteler 10.000 TL'den, en geç 2 günde teslim." % ad,
        "%s Web Tasarım" % ad,
        "%s'deki esnaf ve işletmeler için mobil uyumlu, hızlı ve Google'a uygun web siteleri. <strong>Tek sayfa siteler 10.000 TL'den, en geç 2 günde.</strong>" % ad,
        _body(ad, ek, "ilce", kardes, bslug=s, extra_h2=f'<h2>{ad} için görüşme</h2>\n<p>Telefon, WhatsApp ve online görüşmeyle işinizi başlatabiliriz. Yüz yüze görüşmek isterseniz ofisimiz Osmangazi, Hamitler\'dedir ({ATOLYE}).</p>'),
        faq=[("%s'de web sitesi yaptırmak ne kadar?" % ad, "Tek sayfa web siteleri 10.000 TL'den başlar. Çok sayfalı kurumsal siteler kapsama göre teklifle yapılır."),
             ("%s'deki işletmem Google'da çıkar mı?" % ad, "Siteyi Google'a uygun hazırlarız; ancak sıralamayı Google belirler, kesin söz vermeyiz."),
             ("%s'den uzaktan çalışabilir miyiz?" % ad, "Evet. Telefon, WhatsApp ve online görüşmeyle sorunsuz ilerliyoruz.")],
        eyebrow="Bursa • %s • Web Tasarım" % ad,
        related=REL_YEREL)

# Osmangazi merkez sayfasi
liste_m = "".join('<li><a href="{UP}osmangazi-%s-web-tasarim/">%s web tasarım</a></li>\n' % (s, a) for s, a, _ in MAHALLELER)
liste_i = "".join('<li><a href="{UP}%s-web-tasarim/">%s web tasarım</a></li>\n' % (s, a) for s, a, _ in ILCELER)
add("osmangazi-web-tasarim/",
    "Osmangazi Web Tasarım | Mahalleler | Turkuaz Web Bursa",
    "Osmangazi web tasarım: Hamitler, Güneştepe, Hürriyet, Emek ve çevre mahalleler için mobil uyumlu web sitesi. Tek sayfa siteler 10.000 TL'den, en geç 2 günde.",
    "Osmangazi Web Tasarım",
    "Osmangazi'deki esnaf ve işletmeler için mobil uyumlu, hızlı ve Google'a uygun web siteleri. Ofisimiz Hamitler'de. <strong>Tek sayfa siteler 10.000 TL'den, en geç 2 günde.</strong>",
    f"""
<h2>Osmangazi'de web tasarım</h2>
<p>Turkuaz Web Bursa, Osmangazi'de Hamitler Mahallesi'nde ({ATOLYE}) hizmet veren bir web tasarım firmasıdır. Osmangazi'deki esnaf, atölye ve işletmeler için sade, hızlı ve anlaşılır web siteleri hazırlıyoruz.</p>
<h2>Mahalleler</h2>
<p>Aşağıdaki mahallelerdeki işletmeler için ayrı sayfalarımız var:</p>
<ul>
{liste_m}</ul>
<h2>Bursa'nın diğer ilçeleri</h2>
<ul>
{liste_i}<li><a href="{{UP}}bursa-web-tasarim/">Tüm Bursa için web tasarım</a></li>
</ul>
<h2>Neler yapıyoruz?</h2>
<ul>
<li><a href="{{UP}}tek-sayfa-web-sitesi/">Tek sayfa web sitesi</a>: 10.000 TL'den, en geç 2 günde.</li>
<li><a href="{{UP}}kurumsal-web-sitesi/">Kurumsal web sitesi</a>: Kapsama göre teklifle.</li>
<li><a href="{{UP}}seo-hizmeti/">SEO ve yerel SEO</a>: Google'da görünürlük çalışması.</li>
<li><a href="{{UP}}osmangazi-esnaf-web-sitesi/">Osmangazi esnaf web sitesi</a>, <a href="{{UP}}osmangazi-kurumsal-web-sitesi/">kurumsal web sitesi</a>, <a href="{{UP}}osmangazi-seo-hizmeti/">SEO hizmeti</a>, <a href="{{UP}}osmangazi-ozel-yazilim/">özel yazılım</a></li>
<li><a href="{{UP}}bursa-ozel-yazilim/">Özel yazılım</a>: Mobil, web ve cihaz yazılımı.</li>
</ul>
<h2>Ofisimiz</h2>
<p>{ATOLYE}. Harita ve yol tarifi için <a href="{{UP}}iletisim/">iletişim sayfamıza</a> bakın.</p>
""",
    faq=[("Osmangazi'de web sitesi yaptırmak ne kadar?", "Tek sayfa web siteleri 10.000 TL'den başlar. Çok sayfalı kurumsal siteler kapsama göre teklifle yapılır."),
         ("Hangi Osmangazi mahallelerine hizmet veriyorsunuz?", "Hamitler, Güneştepe, Hürriyet, Emek, Dereçavuşköy, Yiğitali, Mürseller, İsmetiye, Yunuseli dahil tüm Osmangazi'ye hizmet veriyoruz."),
         ("Ofisiniz nerede?", "Hamitler Mahallesi, Bostancı Caddesi No:5F, Osmangazi / Bursa.")],
    eyebrow="Osmangazi • Mahalleler • Web Tasarım",
    related=REL_YEREL)
