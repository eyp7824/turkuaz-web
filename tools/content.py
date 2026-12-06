# -*- coding: utf-8 -*-
PAGES = []

def add(*a, **k):
    PAGES.append(page(*a, **k))

REL_ALL = [
    ("web-tasarim/", "Web Tasarım Hizmeti", "Mobil uyumlu, hızlı ve Google'a uygun web siteleri."),
    ("web-sitesi-fiyatlari/", "Web Sitesi Fiyatları", "2026 fiyat rehberi: kaç TL'ye, neye göre değişir?"),
    ("seo-hizmeti/", "SEO Hizmeti", "Sitenizin Google'da görünür olması için çalışma."),
    ("esnaf-web-sitesi/", "Esnaf İçin Web Sitesi", "Uygun fiyatlı, hızlı teslim edilen esnaf siteleri."),
]

# ------------------------------------------------------------------ WEB TASARIM
add("web-tasarim/",
    "Web Tasarım Hizmeti | Mobil Uyumlu ve Google'a Uygun Web Sitesi | Turkuaz Web Bursa",
    "Profesyonel web tasarım hizmeti: mobil uyumlu, hızlı yüklenen ve arama motorlarına uygun web siteleri. Tek sayfa siteler 10.000 TL'den, en geç 2 günde teslim.",
    "Web Tasarım Hizmeti",
    "İşletmenizi internette doğru anlatan, telefondan kusursuz açılan ve Google'a uygun hazırlanmış web siteleri tasarlıyoruz. Tek sayfa siteler <strong>10.000 TL'den başlar</strong> ve <strong>en geç 2 günde</strong> teslim edilir.",
    """
<h2>Web tasarım nedir, işletmenize ne kazandırır?</h2>
<p>Web tasarım, işletmenizin internetteki vitrinini hazırlamaktır. İyi bir web sitesi güzel görünmekle kalmaz; ziyaretçiye <strong>ne yaptığınızı</strong>, <strong>nerede olduğunuzu</strong> ve <strong>size nasıl ulaşacağını</strong> birkaç saniyede gösterir. Müşteriler bugün bir ürün ya da hizmet için önce Google'da arıyor. Sitesi olmayan işletme, bu aramalarda hiç görünmez.</p>
<h2>Turkuaz Web Bursa'nın web tasarım hizmeti neleri kapsar?</h2>
<ul>
<li><strong>Mobil uyumlu tasarım:</strong> Ziyaretçilerin büyük bölümü siteye telefondan girer. Siteniz telefon, tablet ve bilgisayarda düzgün görünür.</li>
<li><strong>Hızlı yüklenen sayfalar:</strong> Geç açılan site ziyaretçiyi kaçırır. Gereksiz ağırlıklardan arındırılmış, hafif sayfalar hazırlarız.</li>
<li><strong>Google'a uygun yapı:</strong> Doğru başlıklar, açıklamalar, site haritası ve temiz kod ile arama motorlarının sitenizi anlamasını kolaylaştırırız.</li>
<li><strong>Tek dokunuşla iletişim:</strong> Telefon, WhatsApp, e-posta ve harita bağlantıları ziyaretçiyi müşteriye çevirmek için ön plandadır.</li>
<li><strong>Net teklif ve süre:</strong> Başlamadan önce fiyatı ve teslim süresini yazılı olarak paylaşırız.</li>
</ul>
<h2>Kurumsal e-posta kurulumu</h2>
<p>Alan adınıza bağlı bir e-posta adresi (örneğin bilgi@firmaniz.com) firmanıza güven verir. Siteyle birlikte kurumsal e-posta kurulumunda ve alan adı ile hosting konularında yardımcı oluyoruz.</p>
<h2>İnternet sitesi yaptırmak isteyenler için</h2>
<p>“İnternet sitesi yaptırma”, “web sitesi yapan firmalar” ya da “web tasarım firması” diye arayanlar genelde aynı şeyi istiyor: işletmesini internette düzgün gösteren, telefonda iyi açılan, net fiyatlı bir site. Turkuaz Web Bursa olarak Bursa'da, Osmangazi / Hamitler'deki ofisimizden bu işi sade bir süreçle yapıyoruz.</p>
<h2>Hangi tür web siteleri yapıyoruz?</h2>
<ul>
<li><a href="{UP}tek-sayfa-web-sitesi/">Tek sayfa web sitesi</a>: Küçük işletmeler için en hızlı ve ekonomik çözüm. 10.000 TL'den, en geç 2 günde.</li>
<li><a href="{UP}kurumsal-web-sitesi/">Kurumsal web sitesi</a>: Hizmetler, hakkımızda, galeri ve iletişim sayfalarıyla firmanızı kapsamlı tanıtan site.</li>
<li><a href="{UP}esnaf-web-sitesi/">Esnaf web sitesi</a>: Usta, kuaför, tamirci, restoran, atölye gibi yerel işletmeler için sade ve etkili site.</li>
</ul>
<h2>Çalışma sürecimiz nasıl ilerler?</h2>
<ol>
<li><strong>Görüşme:</strong> İşletmenizi ve hedefinizi dinleriz.</li>
<li><strong>Teklif:</strong> Kapsama göre net fiyat ve teslim süresi veririz.</li>
<li><strong>Hazırlık:</strong> Siteyi hazırlar, sizinle birlikte kontrol eder, düzeltmeleri yaparız.</li>
<li><strong>Yayın:</strong> Siteniz yayına girer; sonrasında güncelleme ve destek için yanınızdayız.</li>
</ol>
<h2>Türkiye'nin her yerine hizmet</h2>
<p>Bursa merkezliyiz, ancak telefon, WhatsApp ve online görüşme ile Türkiye'nin her şehrindeki işletmeye web tasarım hizmeti veriyoruz. Fiyat konusunda ayrıntılı bilgi için <a href="{UP}web-sitesi-fiyatlari/">web sitesi fiyatları rehberimize</a> göz atabilirsiniz.</p>
""",
    faq=[
        ("Web tasarım ne kadar sürede tamamlanır?", "Tek sayfa web siteleri en geç 2 gün içinde teslim edilir. Çok sayfalı kurumsal sitelerin süresi kapsama göre teklifte net olarak yazılır."),
        ("Web sitem telefonda düzgün görünür mü?", "Evet. Tüm siteler mobil uyumlu hazırlanır; telefon, tablet ve bilgisayarda sorunsuz açılır."),
        ("Sitem Google'da çıkar mı?", "Siteleri Google'a uygun yapıda hazırlarız. Ancak arama sıralamasını Google belirler; kesin sıralama sözü vermeyiz. Sıralamayı güçlendirmek için SEO hizmetimiz de mevcuttur."),
        ("Alan adı (domain) fiyata dahil mi?", "Alan adı (.com gibi) yıllık ayrı bir ücrettir. Bunu teklifte açıkça yazarız, sürpriz çıkmaz."),
    ],
    eyebrow="Web Tasarım • Mobil Uyumlu • Hızlı Teslim",
    related=[r for r in REL_ALL if r[0] != "web-tasarim/"] + [("tek-sayfa-web-sitesi/", "Tek Sayfa Web Sitesi", "10.000 TL'den, en geç 2 günde teslim.")])

# ------------------------------------------------------------------ FİYATLAR
add("web-sitesi-fiyatlari/",
    "Web Sitesi Fiyatları 2026 | Kaç TL'ye Yapılır? Detaylı Fiyat Rehberi | Turkuaz Web Bursa",
    "Web sitesi fiyatları 2026: tek sayfa, kurumsal ve e-ticaret sitesi ne kadar? Fiyatı neyin belirlediğini, nelere dikkat edeceğinizi anlattık. Tek sayfa siteler 10.000 TL'den.",
    "Web Sitesi Fiyatları 2026",
    "Web sitesi yaptırmak ne kadar tutar? Fiyatlar neden bu kadar farklı? Bu rehberde fiyatı belirleyen unsurları ve nelere dikkat etmeniz gerektiğini sade bir dille anlattık.",
    """
<h2>Web sitesi fiyatları neden bu kadar farklı?</h2>
<p>Türkiye'de web sitesi fiyatları birkaç bin liradan yüz binlerce liraya kadar değişiyor. Bunun nedeni “web sitesi” kelimesinin çok farklı işleri kapsamasıdır. Tek sayfalık bir tanıtım sitesi ile binlerce ürünlü bir e-ticaret sitesi aynı iş değildir. Fiyatı belirleyen başlıca unsurlar şunlardır:</p>
<ul>
<li><strong>Sayfa sayısı:</strong> Tek sayfa mı, 5 sayfa mı, 20 sayfa mı?</li>
<li><strong>Tasarımın türü:</strong> Hazır şablonla mı, size özel sıfırdan mı hazırlanıyor?</li>
<li><strong>Özellikler:</strong> İletişim formu, galeri, blog, çok dilli yapı, ödeme sistemi gibi eklentiler.</li>
<li><strong>SEO çalışması:</strong> Sadece temel hazırlık mı, yoksa içerik ve düzenli çalışma mı var?</li>
<li><strong>Yıllık giderler:</strong> Alan adı, barındırma (hosting) ve bakım fiyata dahil mi, ayrı mı?</li>
<li><strong>Destek:</strong> Yayından sonra güncelleme ve teknik destek var mı?</li>
</ul>
<h2>Web sitesi türüne göre genel fiyat aralığı</h2>
<p>Aşağıdaki aralıklar piyasada görülen genel durumu özetler; kesin fiyat her zaman kapsama göre değişir. Birçok rakip sayfa farklı rakamlar yazar ve çoğu kendi satış sayfasıdır, bu yüzden bir teklifi tek başına değil, ne içerdiğine bakarak değerlendirmenizi öneririz.</p>
<ul>
<li><strong>Tek sayfa web sitesi:</strong> Piyasada birkaç bin TL'den başlayıp on binlere kadar çıkabiliyor. Bizde <strong>10.000 TL'den</strong> başlar ve en geç 2 günde teslim edilir.</li>
<li><strong>Kurumsal (çok sayfalı) web sitesi:</strong> Hazır temalı basit siteler on binli rakamlarda, özel tasarımlı siteler çok daha yukarıda başlar. Kapsama göre teklif veririz.</li>
<li><strong>E-ticaret sitesi:</strong> Ürün, sepet, ödeme ve kargo entegrasyonu nedeniyle en yüksek maliyetli türdür. Hazır e-ticaret altyapıları (Ticimax, İdeaSoft, İkas gibi) ise aylık abonelikle çalışır. Turkuaz Web Bursa olarak şu an e-ticaret değil, tanıtım odaklı siteler yapıyoruz.</li>
</ul>
<h2>Çok düşük fiyatlara dikkat: neye bakmalısınız?</h2>
<p>Çok ucuz teklifler cazip görünebilir, ancak şu soruların cevabını mutlaka alın:</p>
<ul>
<li>Alan adı ve barındırma ilk yıl sonrası ne kadar tutuyor?</li>
<li>Sitenin sahibi kim, alan adı sizin adınıza mı kaydedilecek?</li>
<li>Mobil uyumlu mu, hızlı açılıyor mu?</li>
<li>Google'a uygun temel hazırlık yapılıyor mu?</li>
<li>Yayından sonra değişiklik isterseniz ek ücret var mı?</li>
</ul>
<h2>Turkuaz Web Bursa fiyatları</h2>
<ul>
<li><strong>Tek Sayfa Site: 10.000 TL'den</strong> — En geç 2 günde teslim, telefon ve WhatsApp butonları, harita, mobil uyumlu tasarım, Google'a uygun hazırlık.</li>
<li><strong>Kurumsal Site: teklif ile</strong> — Birden fazla sayfa, hizmetler, hakkımızda, galeri, iletişim formu ve yayın sonrası destek.</li>
</ul>
<p>Fiyatlar başlangıç fiyatıdır. İhtiyacınızı öğrendikten sonra yazılı ve net bir teklif veririz. Daha fazla bilgi için <a href="{UP}tek-sayfa-web-sitesi/">tek sayfa web sitesi</a> ve <a href="{UP}kurumsal-web-sitesi/">kurumsal web sitesi</a> sayfalarımıza bakabilirsiniz.</p>
<h2>Alan adı ve hosting maliyeti</h2>
<p>Web sitesinin adresi olan alan adı (örneğin firmaadi.com) yıllık ücretle alınır; güncel fiyatı satın aldığınız firmaya göre değişir. Barındırma, sitenin internette yayınlandığı alandır. Bunların yıllık maliyetini teklifte ayrıca belirtiriz.</p>
""",
    faq=[
        ("Web sitesi yaptırmak ne kadar tutar?", "Fiyat sayfa sayısına, tasarım türüne ve özelliklere göre değişir. Turkuaz Web Bursa'da tek sayfa web siteleri 10.000 TL'den başlar, kurumsal siteler kapsama göre teklifle yapılır."),
        ("En ucuz web sitesi ne kadara yapılır?", "Piyasada çok düşük fiyatlı seçenekler var; ancak alan adı, barındırma, destek ve yıllık yenileme ücretlerinin dahil olup olmadığına bakmak gerekir. Fiyat tek başına yeterli ölçü değildir."),
        ("Web sitesi fiyatına alan adı ve hosting dahil mi?", "Alan adı yıllık ayrı bir ücrettir. Bunu teklifte açıkça yazarız, gizli ücret çıkarmayız."),
        ("Teklif almak ücretli mi?", "Hayır, teklif ücretsizdir. WhatsApp'tan işletmenizi anlatmanız yeterli."),
    ],
    eyebrow="Fiyat Rehberi • 2026",
    related=[r for r in REL_ALL if r[0] != "web-sitesi-fiyatlari/"])

# ------------------------------------------------------------------ SEO
add("seo-hizmeti/",
    "SEO Hizmeti | Web Sitenizi Google'da Görünür Yapın | Turkuaz Web Bursa",
    "SEO hizmeti: web sitenizin Google'da daha üst sıralarda çıkması için teknik düzenleme, içerik ve yerel SEO çalışması. Kesin sıralama sözü vermeden, şeffaf çalışırız.",
    "SEO Hizmeti",
    "SEO (arama motoru optimizasyonu), web sitenizin Google'da aranan kelimelerde daha görünür olması için yapılan çalışmadır. Müşterileriniz sizi <strong>aradıkları anda</strong> bulsun diye çalışırız.",
    """
<h2>SEO nedir?</h2>
<p>SEO, sitenizin Google gibi arama motorlarında daha üst sıralarda çıkması için yapılan düzenlemelerin tümüdür. Müşteri “Bursa web tasarım” ya da “yakınımdaki tamirci” gibi bir arama yaptığında sizin sitenizin görünmesini hedefler. Reklamdan farkı, her tıklama için ayrıca ücret ödemenizin gerekmemesidir.</p>
<h2>SEO çalışmamız neleri içerir?</h2>
<ul>
<li><strong>Teknik düzenleme:</strong> Sayfa başlıkları, açıklamalar, site haritası, hız ve mobil uyum gibi Google'ın dikkate aldığı teknik konular.</li>
<li><strong>Anahtar kelime çalışması:</strong> Müşterilerinizin gerçekten ne aradığını belirler, içeriği buna göre planlarız.</li>
<li><strong>İçerik:</strong> Müşterinin sorularını cevaplayan, işletmenize özel sayfa ve yazılar.</li>
<li><strong>Yerel SEO:</strong> Şehrinizdeki aramalarda ve haritada görünmeniz için <a href="{UP}rehber/google-isletme-profili-nasil-acilir/">Google İşletme Profili</a> kurulumu ve düzenlenmesi.</li>
<li><strong>Raporlama:</strong> Yaptığımız işi ve gelişmeleri size açıkça gösteririz.</li>
</ul>
<h2>SEO ne kadar sürede sonuç verir?</h2>
<p>SEO bir gecede sonuç veren bir iş değildir. Sonuçlar genellikle haftalar ya da aylar içinde görülür; sürede sektörünüzdeki rekabet, sitenizin yaşı ve içerik kalitesi etkilidir. <strong>Kesin sıralama veya “ilk sayfada çıkarırız” sözü vermeyiz</strong>, çünkü sıralamayı Google belirler. Bunun yerine yapılacak işi net yazar ve ilerlemeyi birlikte takip ederiz.</p>
<h2>SEO için önce site, sonra çalışma</h2>
<p>SEO'nun temeli sağlam bir web sitesidir. Siteniz yoksa ya da mobil uyumlu değilse önce <a href="{UP}web-tasarim/">web tasarım</a> ile başlamak gerekir. Sitenizi Google'a uygun yapıda hazırladığımız için SEO çalışmasına hazır bir temelden başlarsınız.</p>
<h2>Yerel işletmeler için SEO</h2>
<p>Esnaf ve yerel işletmelerde en çok işe yarayan adım, sitenin yanında Google İşletme Profili'nin eksiksiz doldurulmasıdır. Adres, telefon, çalışma saatleri, fotoğraflar ve müşteri yorumları yerel aramalarda görünürlüğü doğrudan etkiler. <a href="{UP}esnaf-web-sitesi/">Esnaf web sitesi</a> sayfamızda yerel işletmeler için yaptığımız çalışmaya bakabilirsiniz.</p>
""",
    faq=[
        ("SEO hizmeti nedir?", "SEO, web sitenizin Google'da aranan kelimelerde daha görünür olması için yapılan teknik düzenleme, içerik ve yerel görünürlük çalışmasıdır."),
        ("SEO ile Google'da ilk sırada çıkar mıyım?", "Kesin sıralama sözü vermiyoruz, çünkü sıralamayı Google belirler. Sitenizi arama motorlarına en uygun şekilde hazırlar, ilerlemeyi şeffaf biçimde raporlarız."),
        ("SEO sonuçları ne zaman görülür?", "Genellikle haftalar ya da aylar içinde. Rekabet, site yaşı ve içerik kalitesi süreyi etkiler."),
        ("Sadece SEO hizmeti alabilir miyim?", "Evet, mevcut siteniz için de SEO çalışması yapabiliriz. İhtiyacınızı WhatsApp'tan yazın, size uygun teklifi iletelim."),
    ],
    eyebrow="SEO • Yerel SEO • Google'da Görünürlük",
    related=[r for r in REL_ALL if r[0] != "seo-hizmeti/"] + [("rehber/google-isletme-profili-nasil-acilir/", "Google İşletme Profili Rehberi", "Haritada ve yerel aramalarda görünmenin ilk adımı.")])

# ------------------------------------------------------------------ ESNAF
add("esnaf-web-sitesi/",
    "Esnaf İçin Web Sitesi | Uygun Fiyatlı, 2 Günde Teslim | Turkuaz Web Bursa",
    "Esnaf web sitesi: usta, kuaför, tamirci, restoran ve yerel işletmeler için uygun fiyatlı, mobil uyumlu web sitesi. 10.000 TL'den başlar, en geç 2 günde teslim.",
    "Esnaf İçin Web Sitesi",
    "Dükkânınız, atölyeniz ya da işletmeniz için sade, anlaşılır ve müşteri getiren bir web sitesi. Telefon, WhatsApp, adres ve harita tek sayfada. <strong>10.000 TL'den başlar, en geç 2 günde teslim.</strong>",
    """
<h2>Esnafın web sitesine ihtiyacı var mı?</h2>
<p>Evet. Bugün müşteri neredeyse her işi önce telefonundan arıyor: “yakınımda tamirci”, “kuaför”, “halı yıkama”, “oto yıkama”. Aramada karşısına çıkan işletme ile çıkmayan işletme arasında büyük fark oluşur. Web siteniz, <strong>dükkân kapalıyken bile çalışan bir vitrin</strong>dir.</p>
<h2>Esnaf web sitesinde neler olmalı?</h2>
<ul>
<li><strong>Net bir başlık:</strong> Ne iş yaptığınız ve hangi şehirde olduğunuz ilk bakışta anlaşılmalı.</li>
<li><strong>Tek dokunuşla arama ve WhatsApp:</strong> Müşteri telefonu tek dokunuşla arasın, WhatsApp'tan yazsın.</li>
<li><strong>Adres ve harita:</strong> Yol tarifi alabilsin.</li>
<li><strong>Hizmet listesi ve fotoğraflar:</strong> Yaptığınız işi görsün.</li>
<li><strong>Çalışma saatleri:</strong> Ne zaman açık olduğunuzu bilsin.</li>
<li><strong>Müşteri yorumları ve sık sorulan sorular:</strong> Güven versin.</li>
</ul>
<h2>Hangi esnaf ve işletmeler için uygun?</h2>
<p>Usta ve tamirciler, kuaför ve güzellik salonları, restoran ve kafeler, oto yıkama ve servisler, temizlik ve nakliyat firmaları, atölyeler, klinikler, eğitim ve kurs merkezleri ve daha fazlası. Tek sayfa bir site çoğu yerel işletme için yeterlidir.</p>
<h2>Esnaf için fiyat ve teslim süresi</h2>
<p><a href="{UP}tek-sayfa-web-sitesi/">Tek sayfa web sitemiz</a> <strong>10.000 TL'den</strong> başlar ve <strong>en geç 2 günde</strong> teslim edilir. Fiyat farklarını anlamak için <a href="{UP}web-sitesi-fiyatlari/">web sitesi fiyatları rehberimize</a> bakabilirsiniz. Alan adı yıllık ayrı bir ücrettir ve teklifte açıkça yazılır.</p>
<h2>Siteyle birlikte Google İşletme Profili</h2>
<p>Yerel aramalarda ve haritada görünmek için siteye ek olarak <a href="{UP}rehber/google-isletme-profili-nasil-acilir/">Google İşletme Profili</a> da önemlidir. İkisi birlikte çalıştığında müşteri sizi hem aramada hem haritada bulur.</p>
<h2>Bursa merkezli, Türkiye geneli hizmet</h2>
<p>Bursa'da yüz yüze, diğer şehirlerde telefon ve online görüşmeyle çalışıyoruz. Nerede olursanız olun işletmeniz için web sitesi hazırlayabiliriz.</p>
""",
    faq=[
        ("Esnaf için web sitesi ne kadar?", "Turkuaz Web Bursa'da tek sayfa esnaf web siteleri 10.000 TL'den başlar ve en geç 2 günde teslim edilir."),
        ("Küçük işletmenin web sitesi olmalı mı?", "Evet. Müşteriler işletmeleri önce internette arıyor. Web sitesi sizi aramalarda görünür ve güvenilir kılar."),
        ("Web sitesi yaptırırsam telefonum çok çalar mı?", "Kimseye kesin müşteri sayısı sözü veremeyiz, ancak telefon, WhatsApp ve harita butonlarıyla müşterinin size ulaşmasını çok kolaylaştırırız."),
        ("Başka şehirde olsam da çalışır mısınız?", "Evet. Türkiye'nin her yerindeki işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
    ],
    eyebrow="Esnaf • Yerel İşletme • Uygun Fiyat",
    related=[r for r in REL_ALL if r[0] != "esnaf-web-sitesi/"] + [("tek-sayfa-web-sitesi/", "Tek Sayfa Web Sitesi", "10.000 TL'den, en geç 2 günde teslim.")])

# ------------------------------------------------------------------ TEK SAYFA
add("tek-sayfa-web-sitesi/",
    "Tek Sayfa Web Sitesi Yaptırma | 10.000 TL'den, 2 Günde Teslim | Turkuaz Web Bursa",
    "Tek sayfa web sitesi (one page) yaptırma: küçük işletmeler için hızlı ve ekonomik çözüm. 10.000 TL'den başlar, en geç 2 günde teslim. Mobil uyumlu ve Google'a uygun.",
    "Tek Sayfa Web Sitesi",
    "Bütün bilgilerin tek sayfada toplandığı, hızlı ve sade web sitesi. Küçük işletmeler için en ekonomik ve en hızlı yol. <strong>10.000 TL'den başlar, en geç 2 günde teslim edilir.</strong>",
    """
<h2>Tek sayfa web sitesi nedir?</h2>
<p>Tek sayfa (one page) web sitesi, işletmenizin tüm önemli bilgilerinin aşağı doğru kaydırılan tek bir sayfada sunulduğu sitedir. Başlık, hizmetler, hakkımızda, sık sorulan sorular, iletişim ve harita aynı sayfada yer alır. Ziyaretçi hiçbir yere tıklamadan ihtiyacı olan bilgiye ulaşır.</p>
<h2>Kimler için uygun?</h2>
<ul>
<li>Küçük işletmeler ve esnaf</li>
<li>Freelance çalışanlar ve uzmanlar</li>
<li>Yeni kurulan ve hızlıca internette olmak isteyen firmalar</li>
<li>Bir kampanya ya da etkinlik için tanıtım sayfası isteyenler</li>
</ul>
<h2>Avantajları nelerdir?</h2>
<ul>
<li><strong>Hızlı teslim:</strong> En geç 2 günde yayında.</li>
<li><strong>Uygun maliyet:</strong> Çok sayfalı siteden daha ekonomiktir.</li>
<li><strong>Hızlı açılır:</strong> Tek sayfa olduğu için hafif ve hızlıdır.</li>
<li><strong>Telefonda rahat:</strong> Kaydırmaya uygun yapısı mobil kullanıma çok uygundur.</li>
<li><strong>Kolay yönetim:</strong> Güncelleme gerektiğinde tek yerden yapılır.</li>
</ul>
<h2>Sınırları nelerdir?</h2>
<p>Çok fazla ürün, hizmet ya da blog yazısı varsa tek sayfa yetersiz kalabilir. Böyle durumlarda <a href="{UP}kurumsal-web-sitesi/">kurumsal web sitesi</a> daha doğru çözümdür. Hangisinin size uygun olduğunu ücretsiz olarak birlikte belirleyebiliriz.</p>
<h2>Tek sayfa sitemizde neler var?</h2>
<ul>
<li>Mobil uyumlu, hızlı tasarım</li>
<li>Telefon ve WhatsApp butonları</li>
<li>Adres ve harita</li>
<li>Hizmetler ve sık sorulan sorular</li>
<li>Google'a uygun hazırlık (başlık, açıklama, site haritası)</li>
</ul>
<p>Fiyat: <strong>10.000 TL'den başlar.</strong> Alan adı yıllık ayrı ücrettir. Fiyatların nasıl belirlendiğini <a href="{UP}web-sitesi-fiyatlari/">web sitesi fiyatları</a> sayfasında anlattık.</p>
""",
    faq=[
        ("Tek sayfa web sitesi ne kadar?", "Turkuaz Web Bursa'da tek sayfa web siteleri 10.000 TL'den başlar."),
        ("Tek sayfa site ne kadar sürede hazır olur?", "En geç 2 gün içinde teslim edilir."),
        ("Tek sayfa site Google'da çıkar mı?", "Google'a uygun hazırlanır; ancak sıralamayı Google belirler. Daha güçlü görünürlük için SEO hizmeti ekleyebiliriz."),
        ("Sonradan sayfa ekleyebilir miyim?", "Evet. İşiniz büyürse tek sayfa siteyi çok sayfalı kurumsal siteye dönüştürebiliriz."),
    ],
    eyebrow="Tek Sayfa • One Page • Hızlı Teslim",
    related=[r for r in REL_ALL if r[0] != "tek-sayfa-web-sitesi/"] + [("kurumsal-web-sitesi/", "Kurumsal Web Sitesi", "Çok sayfalı, kapsamlı firma sitesi.")])

# ------------------------------------------------------------------ KURUMSAL
add("kurumsal-web-sitesi/",
    "Kurumsal Web Sitesi Yaptırma | Firmanız İçin Profesyonel Site | Turkuaz Web Bursa",
    "Kurumsal web sitesi yaptırma: hizmetler, hakkımızda, galeri ve iletişim sayfalarıyla firmanızı kapsamlı tanıtan, mobil uyumlu ve Google'a uygun web sitesi. Teklifle.",
    "Kurumsal Web Sitesi",
    "Firmanızı kapsamlı tanıtan, güven veren ve Google'a uygun çok sayfalı web sitesi. Kapsama göre net teklif ve teslim süresi veririz.",
    """
<h2>Kurumsal web sitesi nedir?</h2>
<p>Kurumsal web sitesi, bir firmanın kimliğini, hizmetlerini ve iletişim bilgilerini birden fazla sayfada anlatan sitedir. Müşteri, ortak ya da iş yaptığınız kurumlar firmanızı incelerken ilk olarak bu siteye bakar. İyi hazırlanmış bir kurumsal site <strong>güven</strong> verir.</p>
<h2>Kurumsal sitede hangi sayfalar olur?</h2>
<ul>
<li><strong>Ana sayfa:</strong> Firmanın kısa tanıtımı ve öne çıkan hizmetler.</li>
<li><strong>Hizmetler:</strong> Her hizmet için ayrı ve ayrıntılı sayfa. Bu sayfalar Google'da farklı aramalarda çıkmanızı sağlar.</li>
<li><strong>Hakkımızda:</strong> Firmanın hikâyesi, ekibi ve çalışma biçimi.</li>
<li><strong>Galeri / Referanslar:</strong> Yapılan işlerin fotoğrafları ve örnekler.</li>
<li><strong>Sık sorulan sorular:</strong> Müşterinin kararını kolaylaştırır.</li>
<li><strong>İletişim:</strong> Telefon, WhatsApp, e-posta, adres, harita ve form.</li>
</ul>
<h2>Tek sayfa mı, kurumsal site mi?</h2>
<p>Birkaç hizmetiniz varsa ve hızlı çıkmak istiyorsanız <a href="{UP}tek-sayfa-web-sitesi/">tek sayfa site</a> yeterlidir. Çok sayıda hizmetiniz, referansınız ya da büyümek gibi bir hedefiniz varsa kurumsal site daha doğrudur. Çünkü her hizmet için ayrı sayfa, Google'da daha fazla aramada çıkma şansı verir.</p>
<h2>Fiyat ve teslim süresi</h2>
<p>Kurumsal siteler kapsama göre teklifle yapılır. Sayfa sayısı, özellikler ve içerik hazırlığına göre fiyat ve süreyi başlamadan net olarak yazarız. Fiyatı etkileyen unsurlar için <a href="{UP}web-sitesi-fiyatlari/">web sitesi fiyatları</a> rehberimize bakabilirsiniz.</p>
<h2>SEO ile birlikte</h2>
<p>Kurumsal site, <a href="{UP}seo-hizmeti/">SEO çalışması</a> ile birleştiğinde en büyük faydayı verir. Sayfaları baştan arama motorlarına uygun kurar, istediğinizde SEO desteği ekleriz.</p>
""",
    faq=[
        ("Kurumsal web sitesi ne kadar?", "Kapsama göre değişir. Sayfa sayısı ve özellikleri öğrendikten sonra yazılı ve net bir teklif veririz."),
        ("Kurumsal site ne kadar sürede teslim edilir?", "Süre sayfa sayısına ve içerik hazırlığına göre değişir; teklifte net olarak yazılır."),
        ("Mevcut sitemi yenileyebilir misiniz?", "Evet. Eski ya da mobil uyumsuz sitenizi yeniden tasarlayabiliriz."),
        ("Sitede güncelleme yapabilir misiniz?", "Evet. Yayından sonra içerik ve tasarım güncellemelerini birlikte planlarız."),
    ],
    eyebrow="Kurumsal Site • Firma Tanıtımı",
    related=[r for r in REL_ALL if r[0] != "kurumsal-web-sitesi/"])

# ------------------------------------------------------------------ REHBER INDEX
add("rehber/",
    "Web Sitesi Rehberi | Web Tasarım ve SEO Bilgi Yazıları | Turkuaz Web Bursa",
    "Web sitesi nasıl yapılır, Google İşletme Profili nasıl açılır, işletmenin web sitesi olmalı mı? Küçük işletmeler için sade rehberler.",
    "Web Sitesi Rehberi",
    "Web sitesi, SEO ve Google'da görünürlük hakkında küçük işletmeler için sade ve uygulanabilir rehberler.",
    """
<h2>Rehber yazıları</h2>
<ul>
<li><a href="{UP}rehber/web-sitesi-nasil-yapilir/"><strong>Web Sitesi Nasıl Yapılır?</strong></a> İşletmeler için adım adım rehber.</li>
<li><a href="{UP}rehber/google-isletme-profili-nasil-acilir/"><strong>Google İşletme Profili Nasıl Açılır?</strong></a> Haritada ve yerel aramalarda görünmek için.</li>
<li><a href="{UP}rehber/isletme-icin-web-sitesi-neden-gerekli/"><strong>İşletme İçin Web Sitesi Neden Gerekli?</strong></a> Sitesi olmayan işletme neleri kaçırır?</li>
<li><a href="{UP}rehber/yerel-seo-nedir/"><strong>Yerel SEO Nedir?</strong></a> Şehrinizdeki aramalarda görünmenin yolları.</li>
<li><a href="{UP}rehber/mobil-uyumlu-web-sitesi-nedir/"><strong>Mobil Uyumlu Web Sitesi Nedir?</strong></a> Telefonda rahat kullanım neden önemli?</li>
<li><a href="{UP}rehber/web-sitesi-hizi-nasil-artirilir/"><strong>Web Sitesi Hızı Nasıl Artırılır?</strong></a> Yavaş site neden zarar verir?</li>
<li><a href="{UP}rehber/web-sitesi-icin-icerik-nasil-hazirlanir/"><strong>Web Sitesi İçin İçerik Nasıl Hazırlanır?</strong></a> Metin ve fotoğraf listesi.</li>
<li><a href="{UP}rehber/ssl-https-nedir-neden-onemli/"><strong>SSL ve HTTPS Nedir?</strong></a> "Güvenli değil" uyarısı neden çıkar?</li>
<li><a href="{UP}rehber/web-sitesi-bakim-ve-guncelleme/"><strong>Web Sitesi Bakımı ve Güncelleme</strong></a> Yayına aldıktan sonra ne yapılır?</li>
<li><a href="{UP}rehber/google-yorumlari-nasil-artirilir/"><strong>Google Yorumları Nasıl Artırılır?</strong></a> Dürüst ve kurallara uygun yöntemler.</li>
<li><a href="{UP}rehber/wordpress-mi-ozel-kod-mu/"><strong>WordPress mi, Özel Kodlanmış Site mi?</strong></a> Küçük işletme için seçim rehberi.</li>
</ul>
<h2>Hizmet sayfaları</h2>
<ul>
<li><a href="{UP}web-tasarim/">Web tasarım hizmeti</a></li>
<li><a href="{UP}web-sitesi-fiyatlari/">Web sitesi fiyatları</a></li>
<li><a href="{UP}seo-hizmeti/">SEO hizmeti</a></li>
<li><a href="{UP}esnaf-web-sitesi/">Esnaf web sitesi</a></li>
</ul>
""",
    eyebrow="Rehber",
    related=REL_ALL)

# ------------------------------------------------------------------ REHBER 1
add("rehber/web-sitesi-nasil-yapilir/",
    "Web Sitesi Nasıl Yapılır? İşletmeler İçin 7 Adımda Rehber | Turkuaz Web Bursa",
    "Web sitesi nasıl yapılır? Alan adı almaktan yayına almaya, işletmeler için 7 adımda sade rehber. Kendiniz yapabilir ya da uzmana yaptırabilirsiniz.",
    "Web Sitesi Nasıl Yapılır?",
    "İşletmeniz için web sitesi yapmak göründüğünden kolaydır. Bu rehberde 7 adımda, hiç bilmeyen biri bile anlayacak şekilde süreci anlattık.",
    """
<h2>1. Amacınızı belirleyin</h2>
<p>Önce siteden ne istediğinizi düşünün: telefon aramaları mı, WhatsApp mesajı mı, mağazaya ziyaret mi? Amaç belli olunca sitede neyin öne çıkacağı da belli olur.</p>
<h2>2. Alan adı seçin</h2>
<p>Alan adı, sitenizin adresidir (örneğin firmaadi.com). Kısa, kolay yazılan ve işletme adınıza yakın olmalı. Türkçe karakter kullanmamak adresin yazımını kolaylaştırır. Alan adı yıllık ücretle alınır.</p>
<h2>3. Hosting ve yayın yeri seçin</h2>
<p>Site dosyalarının internette yayınlandığı yerdir. Basit siteler için ücretsiz ya da düşük maliyetli çözümler vardır. Karmaşık sitelerde güçlü bir hosting gerekir.</p>
<h2>4. Sayfa yapısını planlayın</h2>
<p>Küçük işletmeler için <a href="{UP}tek-sayfa-web-sitesi/">tek sayfa site</a> çoğu zaman yeterlidir. Çok hizmetiniz varsa <a href="{UP}kurumsal-web-sitesi/">kurumsal site</a> gerekir. İçerikte mutlaka şunlar olsun: ne iş yaptığınız, hizmetler, iletişim ve adres.</p>
<h2>5. Tasarım ve içerik hazırlayın</h2>
<p>Sade, okunur ve mobil uyumlu bir tasarım seçin. Kaliteli fotoğraflar ve kısa, net metinler güven verir. Telefon ve WhatsApp butonlarını görünür yere koyun.</p>
<h2>6. Google'a uygun hale getirin</h2>
<p>Her sayfaya anlaşılır başlık ve açıklama yazın, sitenin hızlı açılmasına dikkat edin. Detaylar için <a href="{UP}seo-hizmeti/">SEO hizmeti</a> sayfamıza bakın. Ayrıca <a href="{UP}rehber/google-isletme-profili-nasil-acilir/">Google İşletme Profili</a> açmayı unutmayın.</p>
<h2>7. Yayına alın ve takip edin</h2>
<p>Siteyi yayına aldıktan sonra telefondan ve bilgisayardan deneyin. Müşterilerinizden geri bildirim alın, bilgileri güncel tutun.</p>
<h2>Kendiniz mi yapmalı, uzmana mı yaptırmalı?</h2>
<p>Zamanınız ve teknik bilginiz varsa hazır site oluşturuculardan yararlanabilirsiniz. Ancak mobil uyum, hız ve Google'a uygunluk gibi ayrıntılar zaman alır. Hızlı ve sorunsuz çıkmak istiyorsanız <a href="{UP}web-tasarim/">web tasarım</a> hizmeti alabilirsiniz. Tek sayfa siteler <strong>10.000 TL'den</strong> başlar ve en geç 2 günde teslim edilir. Fiyat için <a href="{UP}web-sitesi-fiyatlari/">fiyat rehberine</a> bakın.</p>
""",
    faq=[
        ("Web sitesi nasıl yapılır?", "Amacı belirleyin, alan adı alın, yayın yeri seçin, sayfa yapısını planlayın, tasarım ve içeriği hazırlayın, Google'a uygun hale getirin ve yayına alın."),
        ("Web sitesi yapmak için yazılım bilmem gerekir mi?", "Hayır. Hazır oluşturucularla ya da bir uzmana yaptırarak yazılım bilmeden site sahibi olabilirsiniz."),
        ("Web sitesi ne kadar sürede yapılır?", "Basit bir tek sayfa site birkaç günde, çok sayfalı site daha uzun sürede hazırlanır. Turkuaz Web Bursa'da tek sayfa siteler en geç 2 günde teslim edilir."),
    ],
    eyebrow="Rehber • Web Sitesi",
    related=REL_ALL)

# ------------------------------------------------------------------ REHBER 2
add("rehber/google-isletme-profili-nasil-acilir/",
    "Google İşletme Profili Nasıl Açılır? Adım Adım Rehber | Turkuaz Web Bursa",
    "Google İşletme Profili (Google Haritalar kaydı) nasıl açılır, nasıl doldurulur? Yerel aramalarda ve haritada görünmek için ücretsiz adım adım rehber.",
    "Google İşletme Profili Nasıl Açılır?",
    "Google İşletme Profili, işletmenizi Google Haritalar'da ve yerel aramalarda ücretsiz gösteren profildir. Esnaf için en önemli görünürlük adımlarından biridir.",
    """
<h2>Google İşletme Profili nedir?</h2>
<p>Google'da bir işletmeyi aradığınızda sağ tarafta ya da haritada çıkan adres, telefon, fotoğraf, çalışma saati ve yorum kartı Google İşletme Profili'dir (eski adıyla Google My Business). Ücretsizdir ve yerel müşterilere ulaşmanın en etkili yollarından biridir.</p>
<h2>Nasıl açılır?</h2>
<ol>
<li>Google hesabınızla giriş yapın.</li>
<li>Google'da “Google İşletme Profili” araması yapıp profil oluşturma sayfasına girin.</li>
<li>İşletme adınızı, kategorinizi ve adresinizi girin.</li>
<li>Telefon numaranızı ve web sitenizi ekleyin.</li>
<li>Google'ın istediği doğrulama adımını (posta, telefon ya da video gibi) tamamlayın.</li>
</ol>
<p>Doğrulama yöntemleri zamanla değişebilir; Google'ın ekranında çıkan seçenekleri takip edin. İşletmeniz daha önce eklenmişse yeni profil oluşturmak yerine mevcut profili sahiplenmeniz gerekir.</p>
<h2>Profili nasıl güçlü hale getirirsiniz?</h2>
<ul>
<li><strong>Bilgileri eksiksiz doldurun:</strong> Adres, telefon, çalışma saatleri, hizmetler.</li>
<li><strong>Doğru kategori seçin:</strong> Asıl işinizi en iyi anlatan kategoriyi seçin.</li>
<li><strong>Fotoğraf ekleyin:</strong> Dükkân, ürün ve çalışma fotoğrafları güven verir.</li>
<li><strong>Yorumlara önem verin:</strong> Memnun müşterilerden yorum isteyin, her yoruma cevap verin.</li>
<li><strong>Web sitenizi bağlayın:</strong> Profil ile site birlikte çalışınca güven artar.</li>
<li><strong>Güncel kalın:</strong> Tatil ve saat değişikliklerini işleyin, ara sıra gönderi paylaşın.</li>
</ul>
<h2>Web sitesi neden gerekli?</h2>
<p>Profil tek başına iyi bir başlangıçtır; ancak web siteniz hizmetlerinizi, fotoğraflarınızı ve sorulara cevapları ayrıntılı gösterir. İkisi birlikte çalıştığında müşteri sizi daha kolay bulur ve daha çok güvenir. Bkz. <a href="{UP}esnaf-web-sitesi/">esnaf web sitesi</a> ve <a href="{UP}seo-hizmeti/">SEO hizmeti</a>.</p>
""",
    faq=[
        ("Google İşletme Profili ücretli mi?", "Hayır, Google İşletme Profili ücretsizdir."),
        ("Profilimi açmak için web sitesi şart mı?", "Şart değildir; ancak web siteniz varsa profile eklemeniz müşteriye daha fazla bilgi sunar ve güveni artırır."),
        ("Profilde yorumlar önemli mi?", "Evet. Müşteri yorumları yerel görünürlüğü ve güveni etkileyen önemli unsurlardandır."),
    ],
    eyebrow="Rehber • Yerel SEO",
    related=REL_ALL)

# ------------------------------------------------------------------ REHBER 3
add("rehber/isletme-icin-web-sitesi-neden-gerekli/",
    "İşletme İçin Web Sitesi Neden Gerekli? 7 Önemli Neden | Turkuaz Web Bursa",
    "İşletmenin web sitesi olmalı mı? Sitesi olmayan işletme neleri kaçırır? Esnaf ve küçük işletmeler için web sitesinin 7 faydası.",
    "İşletme İçin Web Sitesi Neden Gerekli?",
    "“Benim müşterim zaten tanıyor” diyebilirsiniz. Ama yeni müşteri sizi önce internette arıyor. İşte web sitesinin işletmenize 7 faydası.",
    """
<h2>1. Müşteri sizi Google'da arıyor</h2>
<p>Bir işletmeye gitmeden ya da aramadan önce çoğu kişi internette arar. Sitesi olmayan işletme bu aramalarda yer almaz ve müşteriyi rakibine bırakır.</p>
<h2>2. Güven verir</h2>
<p>Web sitesi olan işletme daha kurumsal ve güvenilir görünür. Adres, telefon ve işlerinizi gören müşteri karar vermekte zorlanmaz.</p>
<h2>3. 7/24 açık vitrin</h2>
<p>Dükkânınız kapalıyken bile siteniz çalışır. Müşteri gece saatinde bakar, sabah sizi arar.</p>
<h2>4. Tek dokunuşla ulaşım</h2>
<p>Telefon, WhatsApp ve harita butonlarıyla müşteri size saniyeler içinde ulaşır.</p>
<h2>5. Sosyal medyadan daha kalıcı ve sizin</h2>
<p>Sosyal medya hesapları faydalıdır, ancak platformun kurallarına bağlıdır. Web siteniz size aittir, istediğiniz gibi düzenlersiniz.</p>
<h2>6. Reklamın temeli</h2>
<p>İleride Google reklamı ya da başka reklam verirseniz, müşterinin gideceği bir siteye ihtiyacınız olur.</p>
<h2>7. Rakiplerinizle yarışırsınız</h2>
<p>Bölgenizdeki rakipler sitesiyle çıkıyorsa, siz de çıkmalısınız. Başlamak sandığınızdan kolay ve ekonomiktir: tek sayfa siteler <strong>10.000 TL'den</strong> başlar, <strong>en geç 2 günde</strong> teslim edilir.</p>
<p>Nereden başlayacağınızı bilmiyorsanız <a href="{UP}esnaf-web-sitesi/">esnaf web sitesi</a>, <a href="{UP}web-tasarim/">web tasarım</a> ve <a href="{UP}web-sitesi-fiyatlari/">fiyat rehberi</a> sayfalarına bakabilirsiniz.</p>
""",
    faq=[
        ("Küçük işletmenin web sitesi olmalı mı?", "Evet. Müşteriler işletmeleri önce internette arıyor; web sitesi sizi aramalarda görünür ve güvenilir yapar."),
        ("Sosyal medya hesabı web sitesinin yerini tutar mı?", "Tamamlar ama yerini tutmaz. Web sitesi size aittir ve Google aramalarında daha kalıcı görünürlük sağlar."),
    ],
    eyebrow="Rehber • Neden Web Sitesi",
    related=REL_ALL)

# ------------------------------------------------------------------ BURSA
add("bursa-web-tasarim/",
    "Bursa Web Tasarım | Bursa'da Web Sitesi Yaptırma, Fiyatlar | Turkuaz Web Bursa",
    "Bursa web tasarım: Osmangazi, Nilüfer, Yıldırım ve tüm Bursa ilçelerinde esnaf ve işletmeler için web sitesi. Tek sayfa siteler 10.000 TL'den, en geç 2 günde teslim. Ücretsiz teklif.",
    "Bursa Web Tasarım",
    "Bursa'daki esnaf ve işletmeler için uygun fiyatlı, mobil uyumlu ve Google'a uygun web siteleri. Bursa merkezliyiz; Osmangazi'den Nilüfer'e, İnegöl'den Mudanya'ya tüm ilçelerde çalışıyoruz. <strong>Tek sayfa siteler 10.000 TL'den, en geç 2 günde.</strong>",
    """
<h2>Bursa'da web sitesi yaptırmak isteyen işletmeler için</h2>
<p>Bursa'da bir işletme sahibiyseniz müşterileriniz sizi büyük olasılıkla önce Google'da arıyor: “Nilüfer kuaför”, “Osmangazi oto yıkama”, “Bursa halı yıkama” gibi. Web siteniz ve Google İşletme Profiliniz bu aramalarda sizi görünür yapar. Turkuaz Web Bursa olarak yerel işletmelere sade, hızlı ve anlaşılır siteler hazırlıyoruz.</p>
<h2>Bursa web tasarım firması mı, ajansı mı?</h2>
<p>Turkuaz Web Bursa, Bursa merkezli bir web tasarım firmasıdır. Büyük ajans kadrolarına ve uzun toplantı süreçlerine girmeden, sizinle doğrudan konuşan tek bir ekiple çalışırsınız. Kurumsal web tasarım ve esnaf siteleri için yazılı teklif, net teslim süresi ve sade bir süreç sunarız.</p>
<h2>Bölgelere göre sayfalar</h2>
<p><a href="{UP}osmangazi-web-tasarim/">Osmangazi web tasarım</a> (Hamitler, Güneştepe, Hürriyet, Emek ve çevre mahalleler), <a href="{UP}nilufer-web-tasarim/">Nilüfer</a>, <a href="{UP}yildirim-web-tasarim/">Yıldırım</a>, <a href="{UP}mudanya-web-tasarim/">Mudanya</a>, <a href="{UP}gemlik-web-tasarim/">Gemlik</a> ve <a href="{UP}inegol-web-tasarim/">İnegöl</a> için ayrı sayfalarımız var.</p>
<h2>Özel yazılım</h2>
<p>Web sitesinin yanında işinize özel yazılım ihtiyaçlarınız için de çalışıyoruz. Ayrıntılar için <a href="{UP}bursa-ozel-yazilim/">Bursa özel yazılım</a> sayfamıza bakabilirsiniz.</p>
<h2>Sektörünüze göre sayfalar</h2>
<ul>
<li><a href="{UP}bursa-avukat-web-tasarim/">Bursa avukat web tasarım</a></li>
<li><a href="{UP}bursa-doktor-klinik-web-tasarim/">Bursa doktor ve klinik web tasarım</a></li>
<li><a href="{UP}bursa-emlak-web-tasarim/">Bursa emlak web tasarım</a></li>
<li><a href="{UP}bursa-sanayi-uretim-firmasi-web-sitesi/">Bursa sanayi ve üretim firmaları için web sitesi</a></li>
<li><a href="{UP}bursa-kuafor-web-tasarim/">Bursa kuaför ve berber web tasarım</a></li>
<li><a href="{UP}bursa-guzellik-merkezi-web-tasarim/">Bursa güzellik merkezi web tasarım</a></li>
<li><a href="{UP}bursa-restoran-kafe-web-tasarim/">Bursa restoran ve kafe web tasarım</a></li>
<li><a href="{UP}bursa-oto-servis-web-tasarim/">Bursa oto servis web tasarım</a></li>
<li><a href="{UP}bursa-tadilat-usta-web-tasarim/">Bursa tadilat ve usta web tasarım</a></li>
</ul>
<h2>Hizmet verdiğimiz bölgeler</h2>
<p>Bursa merkezli çalışıyoruz ve şu ilçelerdeki işletmelere hizmet veriyoruz: Osmangazi, Nilüfer, Yıldırım, Mudanya, Gemlik, İnegöl, Mustafakemalpaşa, Orhangazi, Karacabey, Gürsu, Kestel, İznik ve Yenişehir. İsterseniz yüz yüze görüşebiliriz; Bursa dışındaki işletmelere de telefon ve WhatsApp üzerinden hizmet veriyoruz: Bursa'ya yakın Yalova, Balıkesir, Kocaeli, Sakarya, İstanbul, Bilecik, Eskişehir ve Çanakkale başta olmak üzere Türkiye'nin her yerinde çalışıyoruz.</p>
<h2>Bursa'da hangi işletmelere site yapıyoruz?</h2>
<ul>
<li>Kuaför, berber ve güzellik salonları</li>
<li>Oto yıkama, oto servis ve tamirciler</li>
<li>Halı yıkama, temizlik ve nakliyat firmaları</li>
<li>Restoran, kafe ve pastaneler</li>
<li>Diş kliniği ve sağlık hizmetleri</li>
<li>Kurs, eğitim merkezi ve atölyeler</li>
<li>Usta, tadilat ve inşaat hizmetleri</li>
</ul>
<h2>Bursa'da internet sitesi yapan yerler: doğru firmayı nasıl seçersiniz?</h2>
<p>Bursa'da internet sitesi yapan çok sayıda firma, ajans ve freelance çalışan var. “Bursa internet sitesi yapan yerler” ya da “Bursa web sitesi yapan firmalar” diye aradığınızda karşınıza onlarca seçenek çıkar. Karar vermeden önce şunlara bakmanızı öneririz:</p>
<ul>
<li><strong>Net fiyat:</strong> Başlamadan önce yazılı fiyat alın. Alan adı, hosting ve yıllık ücretlerin ayrı olup olmadığını sorun.</li>
<li><strong>Teslim süresi:</strong> Süre yazılı belirtilmeli. Bizde tek sayfa siteler en geç 2 günde teslim edilir.</li>
<li><strong>Mobil uyum:</strong> Ziyaretçilerin büyük bölümü telefondan girer. Site telefonda düzgün açılmalı.</li>
<li><strong>Google'a uygunluk:</strong> Başlıklar, açıklamalar ve site haritası baştan doğru kurulmalı.</li>
<li><strong>İletişim ve destek:</strong> Site yayına girdikten sonra ulaşabileceğiniz biri olmalı.</li>
<li><strong>Yapılmış işler:</strong> Referans ya da örnek site isteyin. Biz de örnek olarak <a href="https://turkuaz3d.com" rel="noopener">turkuaz3d.com</a> sitesini tasarladık.</li>
</ul>
<p>Turkuaz Web Bursa, Osmangazi / Hamitler'de ofisi olan bir internet sitesi yapım firmasıdır. İsterseniz yüz yüze görüşebilir, isterseniz telefon ve WhatsApp'tan ilerleyebiliriz. Esnaf ve küçük işletmeler için <a href="{UP}esnaf-web-sitesi/">esnaf web sitesi</a>, firmalar için <a href="{UP}kurumsal-web-sitesi/">kurumsal web sitesi</a> hazırlıyoruz.</p>
<h2>Bursa web tasarım fiyatları</h2>
<p><a href="{UP}tek-sayfa-web-sitesi/">Tek sayfa web sitesi</a> <strong>10.000 TL'den</strong> başlar ve <strong>en geç 2 günde</strong> teslim edilir. Çok sayfalı <a href="{UP}kurumsal-web-sitesi/">kurumsal siteler</a> kapsama göre teklifle yapılır. Alan adı yıllık ayrı ücrettir ve teklifte açıkça yazılır. Fiyatları neyin belirlediğini <a href="{UP}web-sitesi-fiyatlari/">fiyat rehberimizde</a> anlattık.</p>
<h2>Siteyle birlikte Google'da görünürlük</h2>
<p>Siteniz yayına girdikten sonra Google'da bulunmanız için <a href="{UP}seo-hizmeti/">SEO hizmeti</a> ve <a href="{UP}rehber/google-isletme-profili-nasil-acilir/">Google İşletme Profili</a> kurulumu da yapıyoruz. Kesin sıralama sözü vermeyiz; sıralamayı Google belirler. Yaptığımız işi ve ilerlemeyi açıkça gösteririz.</p>
<h2>Nasıl başlarız?</h2>
<ol>
<li>WhatsApp'tan işletmenizi bir cümleyle anlatın.</li>
<li>Size net fiyat ve teslim süresini yazılı olarak iletelim.</li>
<li>Siteyi hazırlayalım, birlikte kontrol edelim ve yayına alalım.</li>
</ol>
""",
    faq=[
        ("Bursa'da web sitesi yaptırmak ne kadar?", "Turkuaz Web Bursa'da tek sayfa web siteleri 10.000 TL'den başlar. Çok sayfalı kurumsal siteler kapsama göre teklifle yapılır."),
        ("Hangi Bursa ilçelerine hizmet veriyorsunuz?", "Osmangazi, Nilüfer, Yıldırım, Mudanya, Gemlik, İnegöl, Mustafakemalpaşa, Orhangazi, Karacabey, Gürsu, Kestel, İznik ve Yenişehir dahil tüm Bursa'ya hizmet veriyoruz."),
        ("Bursa dışındaki işletmelere de yapıyor musunuz?", "Evet. Türkiye'nin her yerindeki işletmelere telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz."),
        ("Bursa'da internet sitesi yapan yerler arasında nasıl seçim yapmalıyım?", "Net yazılı fiyat, teslim süresi, mobil uyum, Google'a uygun yapı, yayından sonra destek ve yapılmış işlere bakın. Turkuaz Web Bursa bu maddelerin hepsini başlamadan yazılı olarak paylaşır."),
        ("Bursa'da internet sitesi yaptırmak ne kadar sürer?", "Turkuaz Web Bursa'da tek sayfa siteler en geç 2 günde teslim edilir. Çok sayfalı sitelerin süresi kapsama göre yazılı bildirilir."),
        ("Web sitem Bursa aramalarında çıkar mı?", "Siteyi Google'a uygun hazırlarız; ancak sıralamayı Google belirler, kesin söz vermeyiz. Yerel görünürlük için Google İşletme Profili ve SEO çalışması önerilir."),
    ],
    eyebrow="Bursa • Web Tasarım • Yerel İşletmeler",
    related=[r for r in REL_ALL])
