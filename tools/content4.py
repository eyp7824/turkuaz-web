# -*- coding: utf-8 -*-
# Kategori x bolge sayfalari: Osmangazi ve yakin ilceler icin her hizmet kategorisi.

BOLGELER = [("osmangazi", "Osmangazi"), ("nilufer", "Nilüfer"), ("yildirim", "Yıldırım"),
            ("mudanya", "Mudanya"), ("gemlik", "Gemlik"), ("inegol", "İnegöl")]

def _yer(slug, ad):
    return ("Osmangazi (Hamitler, Güneştepe, Hürriyet, Emek ve çevre mahalleler)" if slug == "osmangazi" else ad)

KATEGORILER = {
 "ozel-yazilim": dict(
    ad="Özel Yazılım", kisa="özel yazılım",
    title="%s Özel Yazılım | Mobil, Web, Cihaz | Turkuaz Web Bursa",
    desc="%s için özel yazılım: mobil uygulama, web yazılımı, kayıp cihaz bulma yazılımı. İhtiyacınızı anlatın, birlikte değerlendirelim.",
    lead="%s'deki işletmeler için işinize özel yazılım: <strong>mobil uygulama, web sitesi ve web yazılımı, kayıp cihaz bulma yazılımı.</strong>",
    govde="""
<h2>{yer} için özel yazılım</h2>
<p>Hazır program ya da site işinizin ihtiyacını karşılamıyorsa özel yazılım düşünülebilir. {ad} bölgesindeki firmalar için önce ihtiyacı birlikte netleştirir, kapsamı yazılı olarak paylaşırız.</p>
<h2>Hangi yazılımları yapıyoruz?</h2>
<ul>
<li><strong>Mobil uygulama:</strong> Telefon için işinize özel uygulamalar.</li>
<li><strong>Web sitesi ve web yazılımı:</strong> Tanıtım siteleri, yönetim paneli ve işe özel web uygulamaları.</li>
<li><strong>Kayıp cihaz bulma yazılımı:</strong> Kaybolan cihazların bulunmasına yardımcı yazılımlar. Cihazın bulunacağına dair garanti verilmez.</li>
</ul>
<p>Ayrıntılar için <a href="{{UP}}bursa-ozel-yazilim/">Bursa özel yazılım</a> sayfamıza bakın.</p>
""",
    faq=[("{ad}'de hangi yazılımları yapıyorsunuz?", "Mobil uygulama, web sitesi ve web yazılımı, kayıp cihaz bulma yazılımı gibi işinize özel yazılımlar geliştiriyoruz."),
         ("{ad}'deki firmalara uzaktan çalışabilir misiniz?", "Evet. Telefon, WhatsApp ve online görüşmeyle çalışıyoruz."),
         ("Kayıp cihaz yazılımı cihazı kesin bulur mu?", "Kesin sonuç garantisi verilmez; sonuç cihazın durumuna ve bağlantısına bağlıdır.")],
    fiyatsiz=True),
 "seo-hizmeti": dict(
    ad="SEO Hizmeti", kisa="SEO",
    title="%s SEO Hizmeti | Yerel SEO ve Google | Turkuaz Web Bursa",
    desc="%s SEO hizmeti: yerel SEO, anahtar kelime çalışması, teknik düzenleme ve Google İşletme Profili. Kesin sıralama sözü verilmez.",
    lead="%s'deki işletmelerin Google'da ve haritada daha görünür olması için SEO ve yerel SEO çalışması yapıyoruz.",
    govde="""
<h2>{yer} için SEO ve yerel SEO</h2>
<p>Müşteriler “{ad} web tasarım”, “{ad} tamirci” gibi aramalar yapıyor. SEO, sitenizin bu aramalarda anlaşılır ve görünür olması için yapılan düzenlemelerdir. Reklamdan farkı, her tıklama için ayrıca ücret ödememenizdir.</p>
<h2>Çalışmamız neleri içerir?</h2>
<ul>
<li><strong>Teknik düzenleme:</strong> Sayfa başlıkları, açıklamalar, site haritası, hız ve mobil uyum.</li>
<li><strong>Anahtar kelime çalışması:</strong> Müşterilerinizin gerçekten ne aradığını belirleriz.</li>
<li><strong>Yerel SEO:</strong> Google İşletme Profili kurulumu ve düzenlenmesi, {ad} aramalarında görünürlük.</li>
<li><strong>Raporlama:</strong> Yaptığımız işi ve gelişmeleri açıkça gösteririz.</li>
</ul>
<p>SEO haftalar ya da aylar içinde sonuç verir. Kesin sıralama sözü vermeyiz, çünkü sıralamayı Google belirler. Genel bilgi için <a href="{{UP}}seo-hizmeti/">SEO hizmeti</a> sayfamıza bakın.</p>
""",
    faq=[("{ad}'de SEO ne kadar sürede sonuç verir?", "SEO genellikle haftalar ya da aylar içinde sonuç verir. Süre rekabete ve sitenizin durumuna bağlıdır; kesin söz verilmez."),
         ("{ad} için yerel SEO nedir?", "Şehrinizdeki aramalarda ve haritada görünmeniz için Google İşletme Profili ve site düzenlemeleridir."),
         ("İlk sayfada çıkarır mısınız?", "Sıralamayı Google belirler; bu yüzden ilk sayfa sözü vermiyoruz. Yapılacak işi net yazar, ilerlemeyi birlikte takip ederiz.")],
    fiyatsiz=False),
 "kurumsal-web-sitesi": dict(
    ad="Kurumsal Web Sitesi", kisa="kurumsal web sitesi",
    title="%s Kurumsal Web Sitesi | Firma Sitesi | Turkuaz Web Bursa",
    desc="%s kurumsal web sitesi: hizmetler, hakkımızda, galeri ve iletişim sayfalarıyla firmanızı tanıtan, mobil uyumlu site. Kapsama göre teklif.",
    lead="%s'deki firmalar için hizmetlerinizi ve iletişim bilgilerinizi çok sayfalı, mobil uyumlu bir sitede anlatan kurumsal web siteleri.",
    govde="""
<h2>{yer} için kurumsal web sitesi</h2>
<p>Kurumsal web sitesi firmanızın kimliğini, hizmetlerini ve iletişim bilgilerini birden fazla sayfada anlatır. {ad} bölgesindeki müşteri ve iş ortakları firmanızı incelerken ilk bu siteye bakar.</p>
<h2>Hangi sayfalar olur?</h2>
<ul>
<li><strong>Ana sayfa</strong> ve öne çıkan hizmetler</li>
<li><strong>Hizmetler:</strong> Her hizmet için ayrı sayfa; Google'da farklı aramalarda çıkmanıza yardımcı olur</li>
<li><strong>Hakkımızda</strong>, <strong>galeri / referanslar</strong>, <strong>sık sorulan sorular</strong></li>
<li><strong>İletişim:</strong> Telefon, WhatsApp, e-posta, adres ve harita</li>
</ul>
<p>Fiyat ve süre kapsama göre teklifle belirlenir ve başlamadan yazılı paylaşılır. Genel bilgi için <a href="{{UP}}kurumsal-web-sitesi/">kurumsal web sitesi</a> sayfamıza bakın.</p>
""",
    faq=[("{ad}'de kurumsal web sitesi ne kadar?", "Kurumsal siteler sayfa sayısı ve özelliklere göre teklifle yapılır; fiyat ve süre başlamadan yazılı paylaşılır."),
         ("Tek sayfa site mi, kurumsal site mi?", "Birkaç hizmetiniz varsa tek sayfa yeterlidir. Çok sayıda hizmet ve referansınız varsa kurumsal site daha doğrudur."),
         ("{ad}'deki firmalara uzaktan çalışabilir misiniz?", "Evet. Telefon, WhatsApp ve online görüşmeyle çalışıyoruz.")],
    fiyatsiz=False),
 "esnaf-web-sitesi": dict(
    ad="Esnaf Web Sitesi", kisa="esnaf web sitesi",
    title="%s Esnaf Web Sitesi | 10.000 TL'den | Turkuaz Web Bursa",
    desc="%s esnaf web sitesi: kuaför, tamirci, restoran, atölye ve yerel işletmeler için sade, hızlı site. Tek sayfa siteler 10.000 TL'den, en geç 2 günde.",
    lead="%s'deki esnaf ve yerel işletmeler için sade, hızlı ve mobil uyumlu web siteleri. <strong>10.000 TL'den, en geç 2 günde.</strong>",
    govde="""
<h2>{yer} esnafı için web sitesi</h2>
<p>Müşteri bugün neredeyse her işi önce telefonundan arıyor: “yakınımda tamirci”, “kuaför”, “halı yıkama”. {ad} bölgesinde aramada çıkan işletme, çıkmayan işletmenin önüne geçer. Web siteniz dükkân kapalıyken bile çalışan bir vitrindir.</p>
<h2>Sitede neler olur?</h2>
<ul>
<li>Ne iş yaptığınız ve nerede olduğunuz ilk bakışta</li>
<li>Tek dokunuşla arama ve WhatsApp</li>
<li>Adres, harita ve çalışma saatleri</li>
<li>Hizmet listesi, fotoğraflar, müşteri yorumları ve sık sorulan sorular</li>
</ul>
<p><a href="{{UP}}tek-sayfa-web-sitesi/">Tek sayfa web sitesi</a> 10.000 TL'den başlar ve en geç 2 günde teslim edilir. Alan adı yıllık ayrı ücrettir. Genel bilgi için <a href="{{UP}}esnaf-web-sitesi/">esnaf web sitesi</a> sayfamıza bakın.</p>
""",
    faq=[("{ad}'de esnaf web sitesi ne kadar?", "Tek sayfa web siteleri 10.000 TL'den başlar ve en geç 2 günde teslim edilir. Alan adı yıllık ayrı bir ücrettir."),
         ("Hangi esnaflar için uygun?", "Usta ve tamirciler, kuaför ve güzellik salonları, restoran ve kafeler, oto yıkama ve servisler, temizlik ve nakliyat firmaları, atölyeler, klinikler ve kurslar için uygundur."),
         ("{ad}'deki işletmem Google'da çıkar mı?", "Siteyi Google'a uygun hazırlarız; sıralamayı Google belirler, kesin söz vermeyiz.")],
    fiyatsiz=False),
}

REL_K = [("bursa-web-tasarim/", "Bursa Web Tasarım", "Bursa'daki işletmeler için web sitesi."),
         ("osmangazi-web-tasarim/", "Osmangazi Web Tasarım", "Osmangazi mahalleleri."),
         ("web-sitesi-fiyatlari/", "Web Sitesi Fiyatları", "Kaç TL'ye, neye göre değişir?"),
         ("seo-hizmeti/", "SEO Hizmeti", "Google'da görünürlük çalışması.")]

import os as _os
for kslug, k in KATEGORILER.items():
    for bslug, bad in BOLGELER:
        slug = "%s-%s/" % (bslug, kslug)
        yer = _yer(bslug, bad)
        diger = "".join('<li><a href="{UP}%s-%s/">%s %s</a></li>\n' % (b2, kslug, a2, k["kisa"]) for b2, a2 in BOLGELER if b2 != bslug)
        diger_kat = "".join('<li><a href="{UP}%s-%s/">%s %s</a></li>\n' % (bslug, k2, bad, v2["kisa"]) for k2, v2 in KATEGORILER.items() if k2 != kslug)
        body = k["govde"].format(yer=yer, ad=bad)
        body += '\n<h2>%s için diğer hizmetlerimiz</h2>\n<ul>\n%s</ul>\n<h2>Diğer bölgeler</h2>\n<ul>\n%s</ul>\n<p>Ofisimiz: Hamitler Mahallesi, Bostancı Caddesi No:5F, 16160 Osmangazi / Bursa.</p>\n' % (bad, diger_kat, diger)
        add(slug, k["title"] % bad, k["desc"] % bad, "%s %s" % (bad, k["ad"]), k["lead"] % bad, body,
            faq=[(q.format(ad=bad), a) for q, a in k["faq"]],
            eyebrow="%s • %s" % (bad, k["ad"]), related=REL_K)
        if k["fiyatsiz"]:
            _p = _os.path.join(ROOT, slug.strip("/"), "index.html")
            _s = open(_p, encoding="utf-8").read()
            _s = _s.replace("Web siteniz için ücretsiz teklif alın", "Yazılım ihtiyacınız için bizimle görüşün")
            _s = _s.replace("İşletmenizi bir cümleyle anlatın, size uygun paketi ve net fiyatı hemen iletelim. Tek sayfa siteler 10.000 TL'den başlar ve en geç 2 günde teslim edilir.", "İhtiyacınızı bir cümleyle anlatın, birlikte değerlendirelim.")
            open(_p, "w", encoding="utf-8").write(_s)
