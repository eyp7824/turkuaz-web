# -*- coding: utf-8 -*-
# Ana hizmet sayfalarina "Hizmet verdigimiz bolgeler" bolumu (duz yazi, yalnizca 2 ic link).
_SAYFALAR = ["web-tasarim", "tek-sayfa-web-sitesi", "seo-hizmeti", "kurumsal-web-sitesi", "esnaf-web-sitesi", "bursa-ozel-yazilim"]
for _slug in _SAYFALAR:
    _p = os.path.join(ROOT, _slug, "index.html")
    if not os.path.exists(_p):
        continue
    _s = open(_p, encoding="utf-8").read()
    if "Hizmet verdiğimiz bölgeler" in _s:
        continue
    _sec = ('<h2>Hizmet verdiğimiz bölgeler</h2>\n'
            '<p>Bursa merkezliyiz. Osmangazi (Hamitler, Güneştepe, Hürriyet, Emek, Dereçavuşköy, Yiğitali, Mürseller, İsmetiye, Yunuseli), Nilüfer, Yıldırım, Mudanya, Gemlik ve İnegöl başta olmak üzere tüm Bursa\'daki işletmelere hizmet veriyoruz. Bursa\'ya yakın Yalova, Balıkesir, Kocaeli, Sakarya, İstanbul, Bilecik, Eskişehir ve Çanakkale\'deki işletmelere, ayrıca Türkiye\'nin her yerine telefon, WhatsApp ve online görüşmeyle hizmet veriyoruz. Ofisimiz Osmangazi, Hamitler\'dedir. '
            'Bölgelere göre ayrıntı için <a href="../osmangazi-web-tasarim/">Osmangazi web tasarım</a> ve <a href="../bursa-web-tasarim/">Bursa web tasarım</a> sayfalarına bakabilirsiniz.</p>\n')
    _s = _s.replace("</div></article>", _sec + "</div></article>", 1)
    open(_p, "w", encoding="utf-8").write(_s)
