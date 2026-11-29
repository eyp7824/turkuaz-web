# -*- coding: utf-8 -*-
# Ortak üst bilgi (header), menü ve alt bilgi (footer)
LNAV = [
    ("bursa-web-tasarim/", "Bursa Web Tasarım"),
    ("web-sitesi-fiyatlari/", "Fiyatlar"),
    ("seo-hizmeti/", "SEO"),
    ("esnaf-web-sitesi/", "Esnaf"),
    ("rehber/", "Rehber"),
    ("iletisim/", "İletişim"),
]

def header_html(up, wa):
    nav = "".join('<a href="%s%s">%s</a>' % (up, u, t) for u, t in LNAV)
    home = up or "./"
    return ('<header class="header"><div class="container header-inner">'
            '<a class="brand" href="%s"><img src="%sfavicon.svg" alt="" width="34" height="34"><span>TURKUAZ <strong>WEB</strong></span></a>'
            '<nav class="nav" id="main-nav" aria-label="Ana menü">%s<a class="nav-cta" href="%s" target="_blank" rel="noopener noreferrer">WhatsApp\'tan Teklif Al</a></nav>'
            '<div class="header-actions"><a class="btn btn-primary btn-sm head-cta" href="%s" target="_blank" rel="noopener noreferrer">Teklif Al</a>'
            '<button class="menu-btn" type="button" aria-label="Menüyü aç" aria-expanded="false" aria-controls="main-nav"><span></span></button></div>'
            '</div></header>') % (home, up, nav, wa, wa)

def footer_html(up):
    def a(u, t):
        return '<a href="%s%s">%s</a>' % (up, u, t)
    return ('<footer class="footer"><div class="container">'
            '<div class="footer-grid">'
            '<div class="f-brand"><a class="brand" href="%s"><img src="%sfavicon.svg" alt="" width="40" height="40"><span>TURKUAZ <strong>WEB</strong></span></a>'
            '<p>Esnaf ve işletmeler için web tasarım ve SEO. Bursa merkezli, Türkiye geneli hizmet.</p>'
            '<p class="f-contact"><a href="tel:+905423954447">☎ 0542 395 44 47</a><br><a href="mailto:bilgi@turkuazwebbursa.com">✉ bilgi@turkuazwebbursa.com</a></p></div>'
            '<div><h3>Hizmetler</h3>%s%s%s%s%s</div>'
            '<div><h3>Rehber</h3>%s%s%s%s%s</div>'
            '<div><h3>Kurumsal</h3>%s%s%s<a href="https://turkuaz3d.com" rel="noopener" target="_blank">Turkuaz 3D ↗</a></div>'
            '</div>'
            '<div class="footer-bottom"><span>© 2026 Turkuaz Web Bursa. Tüm hakları saklıdır.</span><span>Bursa merkezli • Türkiye geneli hizmet</span></div>'
            '</div></footer>') % (
        up or "./", up,
        a("web-tasarim/", "Web Tasarım"), a("bursa-web-tasarim/", "Bursa Web Tasarım"), a("tek-sayfa-web-sitesi/", "Tek Sayfa Web Sitesi"),
        a("kurumsal-web-sitesi/", "Kurumsal Web Sitesi"), a("seo-hizmeti/", "SEO Hizmeti"),
        a("web-sitesi-fiyatlari/", "Web Sitesi Fiyatları"), a("rehber/web-sitesi-nasil-yapilir/", "Web Sitesi Nasıl Yapılır?"),
        a("rehber/google-isletme-profili-nasil-acilir/", "Google İşletme Profili"), a("rehber/alan-adi-nasil-alinir/", "Alan Adı Nasıl Alınır?"),
        a("rehber/", "Tüm Rehberler"),
        a("hakkimizda/", "Hakkımızda"), a("iletisim/", "İletişim"), a("gizlilik/", "Gizlilik ve KVKK"))

MENU_JS = ("<script>(function(){var b=document.querySelector('.menu-btn'),n=document.getElementById('main-nav');if(!b||!n)return;"
           "b.addEventListener('click',function(){var o=n.classList.toggle('open');b.classList.toggle('on',o);b.setAttribute('aria-expanded',o?'true':'false')});"
           "n.addEventListener('click',function(e){if(e.target.tagName==='A'){n.classList.remove('open');b.classList.remove('on');b.setAttribute('aria-expanded','false')}})})();</script>")
