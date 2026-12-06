# -*- coding: utf-8 -*-
# Yeni sektor sayfalari (kuafor, guzellik, restoran-kafe, oto servis, tadilat)

def _sek(slug, ad, arama, ornek_arama, neden, icerik, ek_sss, tag):
    liste = "".join("<li>%s</li>\n" % i for i in icerik)
    body = f"""
<h2>{ad} için web sitesi neden önemli?</h2>
<p>{neden}</p>
<p>“{ornek_arama[0]}”, “{ornek_arama[1]}” gibi aramalar yapan kişiler sizi Google'da bulamazsa rakiplerinize gider. Net bir web sitesi; ne yaptığınızı, nerede olduğunuzu ve size nasıl ulaşılacağını birkaç saniyede gösterir.</p>
<h2>Sitede neler bulunur?</h2>
<ul>
{liste}</ul>
<h2>Bursa'da nasıl çalışıyoruz?</h2>
<ol>
<li>WhatsApp'tan işletmenizi bir cümleyle anlatın.</li>
<li>Size net fiyat ve teslim süresini yazılı iletelim.</li>
<li>Siteyi hazırlayalım, birlikte kontrol edip yayına alalım.</li>
</ol>
<p>Tek sayfa web siteleri <a href="{{UP}}tek-sayfa-web-sitesi/">10.000 TL'den</a> başlar ve en geç 2 günde teslim edilir. Google'da görünürlük için <a href="{{UP}}seo-hizmeti/">SEO hizmetimize</a> ve <a href="{{UP}}rehber/google-isletme-profili-nasil-acilir/">Google İşletme Profili rehberimize</a> bakabilirsiniz. Yerel arama için <a href="{{UP}}rehber/yerel-seo-nedir/">yerel SEO</a> yazımız da işinize yarar.</p>
<h2>Bölgeler</h2>
<p>Bursa merkezliyiz; <a href="{{UP}}osmangazi-web-tasarim/">Osmangazi</a>, <a href="{{UP}}nilufer-web-tasarim/">Nilüfer</a>, <a href="{{UP}}yildirim-web-tasarim/">Yıldırım</a> ve diğer ilçelerdeki işletmelere hizmet veriyoruz. Ofisimiz: {ATOLYE}. Daha fazla bilgi için <a href="{{UP}}bursa-web-tasarim/">Bursa web tasarım</a> sayfamıza bakın.</p>
"""
    faq = [("%s web sitesi ne kadar?" % ad, "Tek sayfa web siteleri 10.000 TL'den başlar. Çok sayfalı siteler kapsama göre teklifle yapılır."),
           ("Site Google'da çıkar mı?", "Siteyi Google'a uygun hazırlarız; ancak sıralamayı Google belirler, kesin söz vermeyiz.")] + ek_sss
    add(slug + "/",
        "%s Web Sitesi | Turkuaz Web Bursa" % ad,
        "%s için web tasarım: mobil uyumlu, Google'a uygun site. Tek sayfa siteler 10.000 TL'den, en geç 2 günde teslim." % ("Bursa " + ad),
        "Bursa %s Web Tasarım" % ad,
        "%s işletmenizi internette anlaşılır biçimde tanıtan, telefondan hızlı açılan web siteleri hazırlıyoruz. <strong>10.000 TL'den, en geç 2 günde.</strong>" % ad,
        body, faq=faq, eyebrow="Bursa • %s" % tag,
        related=[r for r in REL_ALL] + [("bursa-web-tasarim/", "Bursa Web Tasarım", "Bursa'daki işletmeler için web sitesi.")])

_sek("bursa-kuafor-web-tasarim", "Kuaför ve Berber", "kuaför",
     ("Bursa kuaför", "Osmangazi berber"),
     "Kuaför ve berber arayanların çoğu önce telefondan arama yapar. Konum, çalışma saati ve telefon bilgisi net olan bir site, müşterinin sizi aramasını ya da yol tarifi almasını kolaylaştırır.",
     ["Hizmetler ve (varsa) fiyat aralıkları", "Adres, harita ve çalışma saatleri", "Telefon ve WhatsApp ile randevu düğmesi", "Salon ya da dükkândan kendi çektiğiniz fotoğraflar (isterseniz sonradan eklenir)", "Sık sorulan sorular (randevu, ödeme, çalışma günleri)"],
     [("Randevu sistemi var mı?", "Telefon ve WhatsApp ile randevuya yönlendiren düğmeler eklenir. Ayrı bir randevu yazılımı gerekirse teklif sırasında konuşuruz.")], "Kuaför • Berber")

_sek("bursa-guzellik-merkezi-web-tasarim", "Güzellik Merkezi", "güzellik",
     ("Bursa güzellik merkezi", "Nilüfer cilt bakımı"),
     "Güzellik ve bakım hizmeti arayan kişiler genellikle önce hizmet listesine ve konuma bakar. Sade, güven veren ve telefonda hızlı açılan bir site bu kararı kolaylaştırır.",
     ["Sunduğunuz hizmetlerin açık listesi", "Adres, harita ve çalışma saatleri", "WhatsApp ile bilgi ve randevu düğmesi", "Hijyen ve çalışma düzenine dair kısa bilgilendirme", "Sık sorulan sorular"],
     [("Öncesi/sonrası fotoğrafı koymak zorunlu mu?", "Hayır. Müşteri rızası ve mevzuat gerektiren içerikleri siz karar verirsiniz. Başlangıçta yalnızca hizmet ve iletişim bilgisiyle de yayına girebilirsiniz.")], "Güzellik Merkezi")

_sek("bursa-restoran-kafe-web-tasarim", "Restoran ve Kafe", "restoran",
     ("Bursa restoran", "Nilüfer kafe"),
     "Yemek ve kahve için mekân arayanlar adresi, çalışma saatini ve menüyü hızlıca görmek ister. Telefonda kolay açılan bir site, müşterinin sizi seçmesinde fark yaratır.",
     ["Menü (yazı olarak ya da düzenli liste)", "Adres, harita ve çalışma saatleri", "Telefon ve WhatsApp ile rezervasyon ya da sipariş düğmesi", "Mekâna dair kısa tanıtım", "Sık sorulan sorular (otopark, rezervasyon, paket servis)"],
     [("Menüyü kendim güncelleyebilir miyim?", "Siteye göre değişir. Küçük değişikliklerde bize yazmanız yeterlidir; sık menü değişikliği için ayrı bir çözüm konuşabiliriz.")], "Restoran • Kafe")

_sek("bursa-oto-servis-web-tasarim", "Oto Servis ve Tamirci", "oto servis",
     ("Bursa oto servis", "Osmangazi araç bakım"),
     "Aracı arızalanan kişi acele eder ve “yakınımdaki oto servis” diye arar. Adresi, telefonu ve yaptığınız işleri net gösteren bir site, bu aramalarda güven verir.",
     ["Yaptığınız işlerin ve hizmetlerin listesi", "Adres, harita ve çalışma saatleri", "Tek dokunuşla arama ve WhatsApp düğmesi", "Hangi marka ve araçlara baktığınız", "Sık sorulan sorular (randevu, teslim süresi, garanti)"],
     [("Fiyat listesi koymak zorunda mıyım?", "Hayır. İsterseniz fiyatı “telefonla öğrenin” biçiminde bırakabilir ya da sadece aralık verebilirsiniz.")], "Oto Servis")

_sek("bursa-tadilat-usta-web-tasarim", "Tadilat ve Usta", "tadilat",
     ("Bursa tadilat", "Osmangazi boya badana"),
     "Tadilat, boya, tesisat ya da elektrik ustası arayanlar önce Google'da bakar ve güvenilir görünen, kolay ulaşılan ustayı arar. Net bir site ne iş yaptığınızı ve nereye hizmet verdiğinizi gösterir.",
     ["Yaptığınız işlerin listesi", "Hizmet verdiğiniz ilçe ve mahalleler", "Telefon ve WhatsApp ile tek dokunuşla ulaşım", "Çalışma düzeniniz (keşif, teklif, teslim) hakkında kısa bilgi", "Sık sorulan sorular"],
     [("Yaptığım işlerin fotoğrafı yoksa ne olur?", "Sorun değil. Önce hizmet ve iletişim bilgisiyle yayına girer, fotoğrafları sonradan ekleriz.")], "Tadilat • Usta")
