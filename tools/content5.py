# -*- coding: utf-8 -*-
# Ana hizmet sayfalarina "Hizmet verdigimiz bolgeler" bolumu (yerel sayfalara ic link).
_HIZMETLER = {
    "web-tasarim": None, "tek-sayfa-web-sitesi": None,
    "seo-hizmeti": "seo-hizmeti", "kurumsal-web-sitesi": "kurumsal-web-sitesi",
    "esnaf-web-sitesi": "esnaf-web-sitesi", "bursa-ozel-yazilim": "ozel-yazilim",
}
_ILC = [("nilufer", "Nilüfer"), ("yildirim", "Yıldırım"), ("mudanya", "Mudanya"), ("gemlik", "Gemlik"), ("inegol", "İnegöl")]
_MAH = [("hamitler", "Hamitler"), ("gunestepe", "Güneştepe"), ("hurriyet", "Hürriyet"), ("emek", "Emek"),
        ("derecavuskoy", "Dereçavuşköy"), ("yigitali", "Yiğitali"), ("murseller", "Mürseller"), ("ismetiye", "İsmetiye"), ("yunuseli", "Yunuseli")]
for _slug, _kat in _HIZMETLER.items():
    _p = os.path.join(ROOT, _slug, "index.html")
    if not os.path.exists(_p):
        continue
    _s = open(_p, encoding="utf-8").read()
    if "Hizmet verdiğimiz bölgeler" in _s:
        continue
    _mah = ", ".join('<a href="../osmangazi-%s-web-tasarim/">%s</a>' % (a, b) for a, b in _MAH)
    if _kat:
        _ilc = ", ".join('<a href="../%s-%s/">%s</a>' % (a, _kat, b) for a, b in [("osmangazi", "Osmangazi")] + _ILC)
        _pre = "Bu hizmeti şu bölgelerdeki işletmeler için yapıyoruz: "
    else:
        _ilc = ", ".join('<a href="../%s-web-tasarim/">%s</a>' % (a, b) for a, b in _ILC) + ', <a href="../osmangazi-web-tasarim/">Osmangazi</a>'
        _pre = "Bursa'da şu bölgelerdeki işletmeler için çalışıyoruz: "
    _sec = ('<h2>Hizmet verdiğimiz bölgeler</h2>\n<p>%s%s.</p>\n'
            '<p>Osmangazi mahalleleri: %s. Ofisimiz Hamitler\'dedir. Tüm bölgeler için <a href="../osmangazi-web-tasarim/">Osmangazi web tasarım</a> ve <a href="../bursa-web-tasarim/">Bursa web tasarım</a> sayfalarına bakabilirsiniz.</p>\n') % (_pre, _ilc, _mah)
    _s = _s.replace("</div></article>", _sec + "</div></article>", 1)
    open(_p, "w", encoding="utf-8").write(_s)
