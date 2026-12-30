"""Profil için ek SVG'ler: simdi, zaman çizelgesi, mimari şemalar. python tools/ekstra.py"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import graf as G

K = G.KOK
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')


DEFS = ('<linearGradient id="k" x2="0" y2="1"><stop stop-color="#2a1a1c"/><stop offset="1" stop-color="#1a1113"/></linearGradient>'
        '<pattern id="a" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M32 29.500v5M29.500 32h5" stroke="#e0c9c9" stroke-opacity=".34"/></pattern>')


def svg_ac(w, h, aria, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">'
            f'<defs>{DEFS}<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="#1a1113"/>'
            f'<image width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/jpeg;base64,{G.duman(w // 4, h // 4)}"/>'
            f'<rect width="{w}" height="{h}" fill="url(#a)"/>{title}')


def kart(x, y, w, h, renk, op=.1):
    return (f'<rect x="{n1(x)}" y="{n1(y)}" width="{n1(w)}" height="{n1(h)}" rx="14" fill="url(#k)"/>'
            f'<rect x="{n1(x+.5)}" y="{n1(y+.5)}" width="{n1(w-1)}" height="{n1(h-1)}" rx="13.5" fill="{renk}" fill-opacity="{op}" stroke="{renk}" stroke-opacity=".46"/>')


def yaz(t, x, y, boy, renk, f='ad'):
    return f'<path transform="translate({n1(x)} {n1(y)})" d="{G.yazi(f, t, boy)[0]}" fill="{renk}"/>'


def orta(t, cx, y, boy, renk, f='ad'):
    return yaz(t, cx - G.yazi(f, t, boy)[1] / 2, y, boy, renk, f)


def simdi():
    w, h = 1280, 250
    s = [svg_ac(w, h, 'Şu an: odak nmapi, öğreniyorum ESP32 int8, sırada nirengi', '')]
    s.append(yaz('ŞU AN', 22, 40, 15.5, '#ff2d2d') + '<path d="M22 52h40" stroke="#ff2d2d" stroke-width="2"/>')
    kols = [('ODAK', 'nmapi', 'Ağ ve port tarayıcı · Rust', '#ff2d2d'),
            ('ÖĞRENİYORUM', 'ESP32 · int8', '51 KB model, çevrimdışı', '#ff6b35'),
            ('SIRADA', 'nirengi', 'Türkiye açık veri haritası', '#ff4d6d')]
    for i, (et, ad, alt, renk) in enumerate(kols):
        x = 22 + i * 414; y = 70; kw = 390; kh = 130
        s.append(kart(x, y, kw, kh, renk))
        s.append(yaz(et, x + 20, y + 30, 12.5, renk, 'alt'))
        s.append(yaz(ad, x + 20, y + 68, 27, '#fff', 'buyuk'))
        s.append(yaz(alt, x + 20, y + 96, 13.4, '#d7b8ba', 'alt'))
        s.append(f'<circle cx="{n1(x + kw - 30)}" cy="{n1(y + 30)}" r="6" fill="{renk}"/>')
    s.append('</g></svg>')
    open(f'{K}/assets/simdi.svg', 'w', encoding='utf-8', newline='\n').write(''.join(s))


def zaman():
    w, h = 1280, 320
    olaylar = [
        ('07 Ara 2026', 'HackKeys', 'Android klavyesi', '#ff5a5a'),
        ('10 Ara 2026', 'argus', 'OSINT konsolu', '#ff6b35'),
        ('11 Ara 2026', 'nirengi', 'Açık veri haritası', '#d90429'),
        ('15 Ara 2026', 'kadraj', 'Video atölyesi', '#ff4d6d'),
        ('26 Ara 2026', 'mcu assistant', 'Türkçe niyet modeli', '#e63946'),
        ('30 Ara 2026', 'nmapi', 'Ağ tarayıcı', '#ff2d2d'),
    ]
    s = [svg_ac(w, h, 'Zaman çizelgesi: Aralık 2026 projeleri', '')]
    s.append(yaz('ZAMAN ÇİZELGESİ', 22, 38, 15.5, '#ff2d2d') + '<path d="M22 50h40" stroke="#ff2d2d" stroke-width="2"/>')
    cy = 168
    s.append(f'<path d="M90 {cy}H1190" stroke="#fff" stroke-opacity=".14" stroke-width="2"/>')
    x0, adim = 110, 212
    for i, (tarih, ad, alt, renk) in enumerate(olaylar):
        cx = x0 + i * adim
        s.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{renk}" fill-opacity=".16"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="8" fill="#1a1113" stroke="{renk}" stroke-width="3"/>')
        s.append(orta(tarih, cx, cy - 34, 12.5, '#d7b8ba', 'alt'))
        buy = 20
        while G.yazi('ad', ad, buy)[1] > 190 and buy > 12:
            buy -= 1
        s.append(orta(ad, cx, cy + 44, buy, '#fff', 'ad'))
        s.append(orta(alt, cx, cy + 68, 12.2, '#d7b8ba', 'alt'))
        s.append(f'<path d="M{cx} {cy + 16}v14" stroke="{renk}" stroke-opacity=".5" stroke-width="1.5"/>')
    s.append('</g></svg>')
    open(f'{K}/assets/zaman-cizelgesi.svg', 'w', encoding='utf-8', newline='\n').write(''.join(s))


def mimari(ad, aria, baslik, kutular, renkler):
    w, h = 1000, 230
    s = [svg_ac(w, h, aria, '')]
    s.append(yaz(baslik, 22, 38, 15.5, renkler[0]) + f'<path d="M22 50h40" stroke="{renkler[0]}" stroke-width="2"/>')
    n = len(kutular); gen = 900 / n; y = 82; kh = 96
    for i, (ad2, alt1, alt2) in enumerate(kutular):
        x = 50 + i * gen; kw = gen - 34
        renk = renkler[i % len(renkler)]
        s.append(kart(x, y, kw, kh, renk))
        s.append(yaz(ad2, x + 18, y + 36, 19, '#fff', 'ad'))
        s.append(yaz(alt1, x + 18, y + 62, 13, '#d7b8ba', 'alt'))
        s.append(yaz(alt2, x + 18, y + 80, 12, '#d7b8ba', 'alt'))
        if i < n - 1:
            ax = x + kw + 4; ay = y + kh / 2
            s.append(f'<path d="M{n1(ax)} {n1(ay)}h18M{n1(ax + 12)} {n1(ay - 5)}l6 5-6 5" fill="none" stroke="{renk}" stroke-opacity=".8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    s.append('</g></svg>')
    open(f'{K}/assets/{ad}.svg', 'w', encoding='utf-8', newline='\n').write(''.join(s))


if __name__ == '__main__':
    simdi()
    zaman()
    mimari('mimari-nmapi', 'nmapi mimarisi: hedef, tarama, servis tespiti, rapor', 'NMAPI · TARAMA HATTI', [
        ('Hedef', 'host veya CIDR', 'tek adres · aralık'),
        ('Tarama', 'TCP · UDP · SYN', 'el sıkışma / yarı açık'),
        ('Servis tespiti', 'banner ve sürüm', 'parmak izi eşleşmesi'),
        ('Rapor', 'tablo ve özet', 'Nmap benzeri çıktı'),
    ], ['#ff2d2d', '#ff6b35', '#ff4d6d', '#e63946'])
    mimari('mimari-argus', 'argus mimarisi: sorgu, 107 site, süzgeç, konsol', 'ARGUS · OSINT HATTI', [
        ('Sorgu', 'domain · IP · kullanıcı', 'telefon · e-posta'),
        ('107 site', 'paralel istek', 'bağlantı ve yanıt ölçümü'),
        ('Süzgeç', 'eşleşme ve puanlama', 'yanlış pozitif ayıklama'),
        ('Konsol', 'sonuç listesi', 'kopyalanabilir çıktı'),
    ], ['#ff6b35', '#ff4d6d', '#e63946', '#ff2d2d'])
    print('ekstra tamam')
