"""Grafiğin verisini (src/graf.json) ve README görsellerini üretir. python tools/graf.py"""
import base64, colorsys, io, json, math, os, random, re
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageFilter

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')


def font(w, o):
    f = TTFont('C:/Windows/Fonts/SegUIVar.ttf')
    for t in ('GPOS', 'GSUB', 'GDEF'):
        if t in f: del f[t]
    return instantiateVariableFont(f, {'wght': w, 'opsz': o})


F = {'ad': font(640, 20), 'alt': font(420, 14), 'buyuk': font(660, 36)}


def yazi(f, s, boy, ara=0.0):
    f = F[f]; k, gs, cm, x, d = boy / f['head'].unitsPerEm, f.getGlyphSet(), f.getBestCmap(), 0, []
    for ch in s:
        g = cm[ord(ch)]; p = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, 0))); d.append(p.getCommands()); x += gs[g].width * k + ara
    return ''.join(d), round(x - ara, 1)


def marka(ad): return {'d': re.search(r' d="([^"]+)"', open(f'{KOK}/tools/simge/{ad}.svg', encoding='utf-8').read()).group(1), 'dolu': 1}
def yuvarlak(x, y, r): return f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z'


S = {
 'dunya': yuvarlak(12, 12, 9) + 'M3 12h18M12 3c3.800 3.200 3.800 14.800 0 18M12 3c-3.800 3.200-3.800 14.800 0 18',
 'kol': 'M7 7.500h10a5 5 0 0 1 5 5.200a4 4 0 0 1-7.200 2.600H9.200a4 4 0 0 1-7.200-2.600a5 5 0 0 1 5-5.200zM7.500 10v4M5.500 12h4M16 11h.01M18 13h.01',
 'yol': 'M4.500 20.500L9 3.500M19.500 20.500L15 3.500M12 4v2.500M12 10.500v3M12 17.500v3',
 'cip': 'M3 16v-5.500L6 5h8.500l3 5.500H21V16h-1.500M3 10.500h14.500M10.500 5v5.500M9 16h5.500' + yuvarlak(6.5, 16.5, 2.4) + yuvarlak(17, 16.5, 2.4),
 'motor': yuvarlak(5.5, 15.5, 3.5) + yuvarlak(18.5, 15.5, 3.5) + 'M5.500 15.500L9 10.500h6l-3 5H5.500M13 6.500h3l2.500 9M6.500 9.500h3',
 'jet': 'M12 2.500l1.500 6.500 7.500 5v2l-7.500-2-.500 5 2.500 2h-7l2.500-2-.500-5L3 16v-2l7.500-5z',
 'gemi': 'M3 14.500h18L18.500 20h-13zM6.500 14.500V10H14l2.500 4.500M10 10V5.500h4.500',
 'agirlik': 'M4 9.500v5M7 6.500v11M17 6.500v11M20 9.500v5M7 12h10',
 'basket': yuvarlak(12, 12, 9) + 'M12 3v18M3 12h18M5.600 5.600c3.600 3.600 3.600 9.200 0 12.800M18.400 5.600c-3.600 3.600-3.600 9.200 0 12.800',
 'labut': 'M12 2.500c-2.100 0-2.700 2-2.200 4c.500 1.900-.200 2.900-1 4.500c-1.500 3.500-1 7 .500 10.500h5.400c1.500-3.500 2-7 .500-10.500c-.800-1.600-1.500-2.600-1-4.500c.500-2-.100-4-2.200-4zM9.900 8.500h4.200',
 'raket': 'M9 14.500c-3-3-2.500-7 .500-9.500s7.500-2.500 10 0s2.500 6.500 0 9.500c-2 2.300-5 2.500-7.500 1.200zM9 14.500l3 1.200-5.500 5.600a1.900 1.900 0 0 1-2.800-2.800z',
 'bardak': 'M4.500 4h15L12 12.500zM12 12.500V20M8 20h8M7 7h10',
 'maske': 'M4 5.500c5 1.500 11 1.500 16 0c.500 7-2 13.500-8 15c-6-1.500-8.500-8-8-15zM7.500 10.500c1-.800 2.200-.800 3.200 0M13.300 10.500c1-.800 2.200-.800 3.200 0M9 15.500c2 1.300 4 1.300 6 0',
 'sekiz': yuvarlak(12, 12, 9) + yuvarlak(12, 9.8, 4) + 'M12 8v3.500',
 'hedef': yuvarlak(12, 12, 9) + yuvarlak(12, 12, 5) + yuvarlak(12, 12, 1.2),
 'zar': 'M6.500 4h11A2.500 2.500 0 0 1 20 6.500v11a2.500 2.500 0 0 1-2.500 2.500h-11A2.500 2.500 0 0 1 4 17.500v-11A2.500 2.500 0 0 1 6.500 4zM8.500 8.500h.01M15.500 8.500h.01M12 12h.01M8.500 15.500h.01M15.500 15.500h.01',
 'jenga': 'M5 16h14v4H5zM5 12h14v4H5zM5 8h14v4H5zM9.700 12v4M14.300 12v4M9 4h5.500v4H9z',
 'kalem': 'M4 20l1.200-4.500L16.500 4.200a1.700 1.700 0 0 1 2.400 0l.900.900a1.700 1.700 0 0 1 0 2.400L8.500 18.800zM14.500 6.200l3.300 3.300',
 'dama': 'M4 4h16v16H4zM12 4v16M4 12h16' + yuvarlak(8, 8, 1.7) + yuvarlak(16, 16, 1.7),
 'kar': 'M12 3v18M4.200 7.500l15.600 9M19.800 7.500l-15.600 9M9.500 4.500L12 7l2.500-2.500M9.500 19.500L12 17l2.500 2.500',
 'kayak': yuvarlak(15.5, 4.8, 1.8) + 'M3.500 15.500l16 5.800M8 9l5-1 1.500 3.500-3 2.500 1.500 4.500M14 9.500l3.500 2',
 'hokey': 'M5 3.500l7 12.500c.700 1.300 1.700 2 3.200 2H20v3h-5.500c-2.300 0-4-1-5-2.900L2.800 4.800zM17 14.500h4',
 'agac': 'M12 21v-6.500M12 14.500c-5 0-7.500-3-5.800-6C5.300 5 8.500 3 12 3s6.700 2 5.800 5.500c1.700 3-.800 6-5.800 6zM12 17.500l2.500-2',
 'jetski': 'M3 13.500h12.500l5.500-1.500-2 4.500H6zM8 13.500l2-4.500h4.500M13.500 9l3 4.500M3 20.300c1.500 0 1.500-1 3-1s1.500 1 3 1 1.500-1 3-1 1.500 1 3 1 1.500-1 3-1 1.500 1 3 1',
 'nal': 'M7.500 3v8.500a4.500 4.500 0 0 0 9 0V3H20v8.500a8 8 0 0 1-16 0V3zM5.800 7h.01M5.800 11h.01M18.200 7h.01M18.200 11h.01M12 17.800h.01',
 'yay': 'M6 3.500C14.500 4 20 9.500 20.500 18M6 3.500L20.500 18M3.500 20.500L15 9M15 9l.300 3M15 9l-3-.300M3.500 20.500v-3.300M3.500 20.500h3.300',
 'goz': 'M2.500 12C6.500 5.500 17.500 5.500 21.500 12C17.500 18.500 6.500 18.500 2.500 12z' + yuvarlak(12, 12, 3),
 'ev': 'M4 11l8-7 8 7M6 9.500V20h12V9.500M10 20v-5.500h4V20',
 'kart': 'M8.500 3.500h10a1.500 1.500 0 0 1 1.500 1.500v13a1.500 1.500 0 0 1-1.500 1.500h-10A1.500 1.500 0 0 1 7 18V5a1.500 1.500 0 0 1 1.500-1.500zM13.500 8l2.500 3.500-2.500 3.500-2.500-3.500zM4 6.500v13a2 2 0 0 0 2 2h9.500',
 'klaket': 'M3.500 9.500h17V20h-17zM3.500 9.500l-.800-3.300L18.500 2.800l.800 3.300zM8 5l2.500 3M13 4l2.500 3',
 'atari': yuvarlak(12, 5.2, 2.4) + 'M12 7.600V15M5 15h14v5.500H5zM16 17.800h.01',
}

# kimlik, ad, alt satır, detay, simge, geniş yer, [rozet], [adres]
OYUN = 'https://github.com/Memati8383'
KUME = [
 ('nmapi', 'nmapi', 'Ağ ve port tarayıcı', 'Rust ile yazılmış ağ ve port tarayıcı: TCP/UDP/SYN taraması, servis tespiti ve Nmap benzeri raporlar.', 'hedef', '#ff2d2d', (905, 410), [
   ('TCP tarama', 'El sıkışma', 'Tam TCP el sıkışmasıyla açık portları bulur; bağlantı kurar ve yanıtı ölçer.', 'yol', (1000, 268)),
   ('UDP tarama', 'Yanıtsız tarama', 'UDP portlarına paket yollar, yanıt gelmeyen portları da değerlendirir.', 'gemi', (782, 300)),
   ('SYN tarama', 'Yarı açık tarama', 'Tam bağlantı kurmadan SYN gönderir, portun açık olup olmadığını okur.', 'jet', (1148, 352)),
   ('Servis tespiti', 'Banner ve sürüm', 'Açık portun arkasındaki servisi ve sürümünü parmak izinden çıkarır.', 'goz', (1160, 442)),
   ('Rapor', 'Nmap benzeri çıktı', 'Sonuçları okunaklı bir tabloya döker; Nmap benzeri rapor üretir.', 'kart', (1118, 530))]),
 ('argus', 'argus', 'OSINT & recon konsolu', 'Domain, IP, e-posta, telefon ve kullanıcı adı için 107 sitede arama yapan OSINT konsolu.', 'goz', '#ff6b35', (930, 640), [
   ('Domain', 'DNS ve kayıtlar', 'Alan adının kayıtlarını ve alt alan adlarını toplar.', 'dunya', (1172, 618)),
   ('IP', 'Konum ve servis', 'IP adresinin konumunu, sahibini ve açık portlarını gösterir.', 'hedef', (1180, 704)),
   ('Kullanıcı', '107 site taraması', 'Aynı kullanıcı adını 107 sitede arar, hesapları listeler.', 'kalem', (984, 754))]),
 ('kadraj', 'kadraj', 'Yerel video atölyesi', 'Tauri 2 kabuğu, Remotion 4 render ve Türkçe TTS ile yerel video atölyesi.', 'klaket', '#ff4d6d', (858, 862), [
   ('Tauri 2', 'Masaüstü kabuk', 'Uygulamanın çerçevesi; küçük, hızlı ve yerel.', 'ev', (1100, 838)),
   ('Remotion 4', 'Kodla render', 'Sahneler React ile yazılır, Remotion ile kare kare render alınır.', 'klaket', (1124, 934)),
   ('Türkçe TTS', 'Yerel seslendirme', 'Metin Türkçe sese çevrilir; seslendirme yerelde kalır.', 'kalem', (990, 1012)),
   ('Yerel', 'İnternetsiz', 'Render ve seslendirme kendi makinende, dışarıya veri gitmeden yürür.', 'atari', (800, 1036))]),
 ('mcu', 'turkish-mcu-assistant', 'Türkçe niyet sınıflandırıcı', 'ESP32/ESP8266 için çevrimdışı, 51 KB int8 Türkçe niyet sınıflandırıcı.', 'cip', '#e63946', (600, 786), [
   ('ESP32', 'Wi-Fi li çip', 'ESP32 üzerinde çevrimdışı çalışır; niyeti cihazda anlar.', 'cip', (504, 946)),
   ('51 KB int8', 'Küçük model', 'Model 51 KB; 8 bit e sıkıştırılıp çipin belleğine sığar.', 'agirlik', (618, 1034))]),
 ('hackkeys', 'HackKeys', 'Android klavyesi', 'Geliştirici odaklı, tamamen çevrimdışı Android klavyesi — terminal, SSH, kod.', 'atari', '#c9184a', (342, 868), [
   ('Terminal', 'Kabuk tuşları', 'Ctrl, Tab, Esc ve okları doğrudan klavyede sunar.', 'atari', (128, 846)),
   ('SSH', 'Uzak oturum', 'SSH için gerekli tuşları ve kısayolları hazır tutar.', 'dunya', (140, 942)),
   ('Kod', 'Geliştiriciye', 'Parantez, noktalı virgül ve girinti tuşlarına hızlı erişim.', 'kalem', (318, 1020))]),
 ('nirengi', 'nirengi', 'Türkiye açık veri haritası', 'Deprem, uçak, uydu, hava ve trafik verisini tek haritada toplayan açık veri uygulaması.', 'dunya', '#d90429', (350, 640), [
   ('Deprem', 'Sismik veri', 'Son depremler haritada; büyüklük ve derinlik birlikte.', 'agirlik', (128, 560)),
   ('Uçak', 'Canlı uçuşlar', 'ADS-B uçuşları haritada canlı izlenir.', 'jet', (106, 654)),
   ('Uydu & Hava', 'Yörünge ve gökyüzü', 'Uydu geçişleri, hava ve trafik katmanları.', 'kar', (150, 748))]),
 ('yigin', 'Yığın', 'Diller ve araçlar', 'Günlük işin içindeki diller, masaüstü ve altyapı.', 'zar', '#ff5a5a', (374, 412), [
   ('Diller', 'Python · C++ · Rust', 'Python, C++, C#, Kotlin, Rust ve TypeScript.', 'kalem', (420, 286)),
   ('Win32 & .NET', 'DirectX · ImGui · Slint', 'Win32, DirectX 11, Dear ImGui, .NET 8, Tauri 2, Slint.', 'ev', (184, 322)),
   ('Altyapı', 'Linux · Docker', 'Linux, Docker, Git ve Bash.', 'cip', (126, 424))]),
]
W, HG, V, DU = 1280, 982, (640, 128), (634, 560)
SIK = .89        # geniş yerleşimin dikey sıkılığı: profil sayfasında tek ekrana sığar
DARW = 520
R0, RD, RS, H = 62, 74, 17, 54       # Memati, Proje Ağı, simge halkası, kart yüksekliği


def ton(h, k, l=1.0):
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5)); hh, ll, s = colorsys.rgb_to_hls(r, g, b); r, g, b = colorsys.hls_to_rgb((hh + k) % 1, min(1, ll * l), s)
    return '#%02x%02x%02x' % tuple(round(v * 255) for v in (r, g, b))


def dugumler():
    D = [dict(id='v', tur='daire', r=R0, ad='Memati 8383', detay='Siber güvenlik, otomasyon ve sistem programlama. Masaüstü, Android ve web tarafında açık kaynak araçlar yazıyorum.', ust=None, renk=['#ff2d2d', '#ff6b35'], yazi=yazi('buyuk', 'Memati', 31), genis=V, adres='https://github.com/Memati8383')]
    def kart(id, ad, alt, det, sim, renk, yer, ust, kume, rozet=None, adres=None):
        a, b = yazi('ad', ad, 17.5), yazi('alt', alt, 13.6); ro = yazi('alt', rozet, 13) if rozet else None; w = 11 + RS * 2 + 11 + max(a[1], b[1]) + 16 + (ro[1] + 30 if ro else 0)
        D.append(dict(id=id, tur='kart', ad=ad, altyazi=alt, detay=det, ust=ust, kume=kume, renk=renk, yazi=a, alt=b, rozet=ro, w=round(w), simge=sim if isinstance(sim, dict) else {'d': S[sim], 'dolu': 0}, genis=yer, adres=adres))
    kart('cx', 'Masaüstü', 'Win32 · DirectX · Tauri', 'Win32, DirectX 11, Dear ImGui, .NET 8, Tauri 2 ve Slint ile masaüstü araçları yazıyorum.', 'kol', ['#ff6b35', '#ff2d2d'], (270, 132), 'v', 'cx')
    kart('tm', 'Mobil & Gömülü', 'Android · ESP32 · Kotlin', 'Android klavye, ESP32/ESP8266 sınıflandırıcı ve gömülü araçlar yazıyorum.', 'cip', ['#ff4d6d', '#c9184a'], (1012, 118), 'v', 'tm')
    say = sum(len(k[7]) for k in KUME)
    D.append(dict(id='d', tur='daire', r=RD, ad='Proje Ağı', detay=f'Açık kaynak projeler. İçinde {say} özellik ve {len(KUME)} proje var.', ust='v', kume='d', renk=['#ff2d2d', '#ff6b35'], yazi=yazi('buyuk', 'Proje', 27), alt=yazi('buyuk', 'Ağı', 27), genis=DU, adres=OYUN))
    for kid, ad, alt, det, sim, renk, yer, uye in KUME:
        kart(kid, ad, alt, det, sim, [ton(renk, 0, 1.06), ton(renk, .055)], yer, 'd', kid, f'{len(uye)} özellik')
        for i, (a, b, de, si, y) in enumerate(uye): kart(f'{kid}{i}', a, b, de, si, [ton(renk, (i - 1.5) * .018, 1.06), ton(renk, .06 + i * .012)], y, kid, kid)
    # dar yerleşim: ortada bir omurga, iki yanda projeler
    kim = {n['id']: n for n in D}; kim['v']['dar'] = (260, 92); kim['cx']['dar'] = (134, 218); kim['tm']['dar'] = (376, 250); kim['d']['dar'] = (260, 388); y = 516; on = 'd'
    for kid, *_r in KUME:
        kim[kid]['dar'] = (260, y); kim[kid]['onceki'] = on; on = kid; U = [n for n in D if n.get('kume') == kid and n['id'] != kid]
        for i, n in enumerate(U): n['dar'] = (12 + n['w'] / 2 + (i // 2 % 2) * 8, y + 70 + (i // 2) * 65) if i % 2 == 0 else (DARW - 12 - n['w'] / 2 - (i // 2 % 2) * 8, y + 84 + (i // 2) * 65)
        y = max(n['dar'][1] for n in U) + 76
    for n in D: n['genis'] = (n['genis'][0], n['genis'][1] * SIK)
    for n in D:
        for k in ('genis', 'dar'): n[k] = [round(v, 1) for v in n[k]]
    return D, {'genis': (W, HG), 'dar': (DARW, round(y - 34))}


def yarim(n): return (n['r'] + 12, n['r'] + 12) if n['tur'] == 'daire' else (n['w'] / 2, H / 2)


def denetle(D, BOY):
    for y, (w, h) in BOY.items():
        for i, n in enumerate(D):
            a, b = yarim(n); x, v = n[y]
            if x - a < 8 or x + a > w - 8 or v - b < 8 or v + b > h - 8: print('DIŞARIDA', y, n['ad'], x - a, x + a)
            for m in D[i + 1:]:
                c, d = yarim(m)
                if abs(x - m[y][0]) < a + c + 9 and abs(v - m[y][1]) < b + d + 9: print('ÇAKIŞMA', y, n['ad'], '/', m['ad'])


def yon(n, u, y):
    """Bağın çıkış yönü: x yandan, y alttan ya da üstten, k omurgadan dönerek."""
    dx, dy = abs(n[y][0] - u[y][0]), abs(n[y][1] - u[y][1])
    if y == 'dar': return 'y' if u['tur'] == 'daire' or 'onceki' in n else 'k'
    return 'x' if dx - (yarim(n)[0] + yarim(u)[0]) * .75 > dy * .55 else 'y'


def kubik(p, q, t):
    if t == 'x': m = (p[0] + q[0]) / 2; return (m, p[1]), (m, q[1])
    if t == 'y': m = (p[1] + q[1]) / 2; return (p[0], m), (q[0], m)
    return (p[0], q[1]), (p[0], q[1])


def nokta(p, a, b, q, t): return tuple((1-t)**3*p[i] + 3*(1-t)**2*t*a[i] + 3*(1-t)*t*t*b[i] + t**3*q[i] for i in (0, 1))


def baglar(D, BOY):
    kim = {n['id']: n for n in D}; B = []
    for n in D:
        if n['ust']: B.append(dict(a={'genis': n['ust'], 'dar': n.get('onceki', n['ust'])}, b=n['id'], yon={y: yon(n, kim[n.get('onceki', n['ust']) if y == 'dar' else n['ust']], y) for y in BOY}))
    for a, b, t in (('nmapi0', 'nmapi2', 'x'), ('argus0', 'argus1', 'y'), ('kadraj0', 'kadraj1', 'y'), ('mcu0', 'mcu1', 'y'), ('hackkeys0', 'hackkeys1', 'y'), ('nirengi0', 'nirengi1', 'y'), ('yigin0', 'yigin1', 'y')): B.append(dict(a={'genis': a}, b=b, yon={'genis': t}, kesik=1))
    for b in B:   # geniş yerleşimde bağ yabancı bir kartın altından geçiyorsa haber ver
        if 'genis' not in b['a']: continue
        p, q = kim[b['a']['genis']]['genis'], kim[b['b']]['genis']; c = kubik(p, q, b['yon']['genis'])
        def say(c): return [m['ad'] for m in D if m['id'] not in (b['a']['genis'], b['b']) and any(abs(x - m['genis'][0]) < yarim(m)[0] and abs(v - m['genis'][1]) < yarim(m)[1] for x, v in (nokta(p, *c, q, k / 50) for k in range(51)))]
        if say(c):
            t = 'y' if b['yon']['genis'] == 'x' else 'x'
            if not say(kubik(p, q, t)): b['yon']['genis'] = t
            else: print('bağ altından geçiyor', kim[b['a']['genis']]['ad'], '->', kim[b['b']]['ad'], say(c))
    return B


def duman(w, h, tohum=5):
    """Katmanlı gürültüden füme duman; tek renk, küçük JPEG."""
    r = np.random.default_rng(tohum); a = np.zeros((h, w))
    for k, g in ((4, 1.0), (9, .62), (19, .34), (40, .17), (80, .08)): a += g * np.asarray(Image.fromarray((r.random((max(2, round(k * h / w)) + 2, k + 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), float) / 255
    a = (a - a.min()) / (a.max() - a.min()); a = np.clip((a - .22) / .7, 0, 1) ** 1.35; im = Image.fromarray(np.stack([20 + a * 44, 11 + a * 18, 13 + a * 20], -1).astype('uint8')).filter(ImageFilter.GaussianBlur(3))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=62, optimize=True); return base64.b64encode(b.getvalue()).decode()


def svg(D, B, BOY, y, sabit):
    w, h = BOY[y]; kim = {n['id']: n for n in D}; n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'); defs, css, alt, ust = [], [], [], []
    vx, vy = kim['v'][y]; dx, dy = kim['d'][y]
    defs.append('<linearGradient id="k" x2="0" y2="1"><stop stop-color="#2a1a1c"/><stop offset="1" stop-color="#1a1113"/></linearGradient><radialGradient id="n"><stop stop-color="#fff"/><stop offset=".22" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
                '<pattern id="a" width="64" height="64" patternUnits="userSpaceOnUse"><path d="M32 29.500v5M29.500 32h5" stroke="#e0c9c9" stroke-opacity=".34"/></pattern>'
                f'<linearGradient id="gv" x2="1" y2="1"><stop stop-color="#ff2d2d"/><stop offset=".5" stop-color="#ff6b35"/><stop offset="1" stop-color="#ff8e53"/></linearGradient><clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath>')
    if not sabit:
        css += ['@keyframes be{from{opacity:0;transform:scale(.9)}to{opacity:1;transform:none}}.n{transform-box:fill-box;transform-origin:center;animation:be .7s cubic-bezier(.2,1.2,.4,1) both}', '@keyframes ci{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.b{stroke-dasharray:100;animation:ci 1s cubic-bezier(.4,0,.2,1) both}',
                '@keyframes so{from{opacity:0}to{opacity:1}}.p{animation:so 1s both}', '@keyframes yu{50%{transform:translateY(-3px)}}.y{animation:yu 8s ease-in-out infinite}', '@keyframes don{to{transform:rotate(360deg)}}.d{transform-box:fill-box;transform-origin:center;animation:don 26s linear infinite}',
                f'@keyframes du{{50%{{transform:translate({-w*.05:.0f}px,{-h*.035:.0f}px)}}}}.du{{animation:du 44s ease-in-out infinite}}', f'@keyframes ka{{from{{opacity:0;transform:scale(1.22)}}40%{{opacity:1}}}}.ka{{transform-origin:{vx if y == "genis" else w/2}px {dy}px;animation:ka 2.6s cubic-bezier(.16,.8,.2,1) both}}']
    sira = {k[0]: i for i, k in enumerate(KUME)}; bas = {}
    for n in D: k = sira.get(n.get('kume')); bas[n['id']] = 0.1 if n['id'] == 'v' else .7 if n['id'] in ('cx', 'tm') else .95 if n['id'] == 'd' else 1.5 + k * .13 if n['id'] in sira else 2.1 + k * .13 + int(n['id'][-1]) * .09
    for i, b in enumerate(B):
        if y not in b['a']: continue
        A, C = kim[b['a'][y]], kim[b['b']]; p, q = A[y], C[y]; c1, c2 = kubik(p, q, b['yon'][y]); d = f'M{n1(p[0])} {n1(p[1])}C{n1(c1[0])} {n1(c1[1])} {n1(c2[0])} {n1(c2[1])} {n1(q[0])} {n1(q[1])}'; st = '' if sabit else f' style="animation-delay:{bas[C["id"]] - .25:.2f}s"'
        if b.get('kesik'):
            st = '' if sabit else f' style="animation-delay:{3.4 + i % 5 * .1:.1f}s"'; alt.append(f'<path class="p" d="{d}" fill="none" stroke="{C["renk"][0]}" stroke-opacity=".34" stroke-width="1.2" stroke-dasharray="5 7"{st}/>'); continue
        alt.append(f'<path class="b" pathLength="100" d="{d}" fill="none" stroke="{C["renk"][0]}" stroke-opacity=".62" stroke-width="1.6"{st}/>')
        if not sabit and (C['id'] in sira or C['id'] in ('d', 'cx', 'tm') or i % 3 == 0):
            s = 5 + i * 7 % 9 * .6; g = f'begin="{3.6 + i * 1.3 % 6:.1f}s" dur="{s:.1f}s" repeatCount="indefinite"'
            alt.append(f'<g opacity="0"><circle r="13" fill="{C["renk"][0]}" opacity=".3"/><circle r="8" fill="url(#n)"/><animateMotion {g} path="{d}" keyPoints="0;1;1" keyTimes="0;.62;1" calcMode="spline" keySplines=".45 .05 .55 .95;0 0 1 1"/><animate attributeName="opacity" {g} values="0;0;1;1;0;0" keyTimes="0;.06;.14;.5;.6;1"/></g>')
    for u, t in (('d', 'proje'), ('cx', 'masaüstü'), ('tm', 'mobil')):   # bağın üstündeki küçük etiket
        p, q = kim['v'][y], kim[u][y]; t0 = [b for b in B if b['b'] == u and not b.get('kesik')][0]['yon'][y]; m = nokta(p, *kubik(p, q, t0), q, .5 if u == 'd' else .46); z = yazi('alt', t, 13.5); a = z[1] / 2 + 11
        if y == 'dar': continue
        if u == 'd': m = (m[0], (p[1] + R0 + q[1] - RD) / 2)
        st = '' if sabit else ' style="animation-delay:1.5s"'
        alt.append(f'<g class="p"{st}><rect x="{n1(m[0]-a)}" y="{n1(m[1]-13)}" width="{n1(a*2)}" height="26" rx="9" fill="#1a1113" stroke="#fff" stroke-opacity=".08"/><path transform="translate({n1(m[0]-z[1]/2)} {n1(m[1]+4.6)})" d="{z[0]}" fill="#e8d6d6"/></g>')
    for i, n in enumerate(D):
        x, v = n[y]; st = '' if sabit else f' style="animation-delay:{bas[n["id"]]:.2f}s"'; yu = '' if sabit else f' class="y" style="animation-delay:-{i * 1.7 % 8:.1f}s"'; a, b = n['renk']
        if n['tur'] == 'daire':
            r = n['r']; g = 'gv'
            if n['id'] == 'd':   # dünyanın halkası her oyun kümesinin renginden bir yay taşır
                N = len(KUME); hal = ''
                for k, ku in enumerate(KUME):
                    a0, a1 = (k / N) * math.tau + .045 - 1.35, ((k + 1) / N) * math.tau - .045 - 1.35; hal += f'<path d="M{n1(x+r*math.cos(a0))} {n1(v+r*math.sin(a0))}A{r} {r} 0 0 1 {n1(x+r*math.cos(a1))} {n1(v+r*math.sin(a1))}" stroke="{ku[5]}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                hal = f'<g class="d"><circle cx="{x}" cy="{v}" r="{r+2}" fill="none"/>{hal}</g>'
                met = f'<path transform="translate({n1(x-n["yazi"][1]/2)} {n1(v-3)})" d="{n["yazi"][0]}" fill="#fff"/><path transform="translate({n1(x-n["alt"][1]/2)} {n1(v+27)})" d="{n["alt"][0]}" fill="#fff"/>'
            else: hal = f'<circle cx="{x}" cy="{v}" r="{r}" fill="none" stroke="url(#gv)" stroke-width="4"/>'; met = f'<path transform="translate({n1(x-n["yazi"][1]/2)} {n1(v+10.500)})" d="{n["yazi"][0]}" fill="#fff"/>'
            isi = ''.join(f'<circle cx="{x}" cy="{v}" r="{r+k}" fill="none" stroke="{a}" stroke-opacity="{o}" stroke-width="{s}"/>' for k, o, s in ((1, .13, 13), (3, .05, 30)))
            ust.append(f'<g class="n"{st}>{isi}<circle cx="{x}" cy="{v}" r="{r+13}" fill="none" stroke="#fff" stroke-opacity=".09"/><circle cx="{x}" cy="{v}" r="{r}" fill="url(#k)"/>{hal}{met}</g>'); continue
        w2 = n['w'] / 2; X, Y = x - w2, v - H / 2; sx = X + 11 + RS; s = n['simge']; kume = n['id'] in sira or n['id'] in ('cx', 'tm')
        si = f'fill="#fff"' if s['dolu'] else 'fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"'; tx = X + 11 + RS * 2 + 11; ro = ''
        if n['rozet']: rw = n['rozet'][1] + 18; ro = f'<rect x="{n1(X+n["w"]-rw-11)}" y="{n1(v-12.5)}" width="{n1(rw)}" height="25" rx="7.5" fill="{a}" fill-opacity=".17" stroke="{a}" stroke-opacity=".34"/><path transform="translate({n1(X+n["w"]-rw-2)} {n1(v+4.5)})" d="{n["rozet"][0]}" fill="{ton(a, 0, 1.12)}"/>'
        ust.append(f'<g{yu}><g class="n"{st}><rect x="{n1(X)}" y="{n1(Y+3)}" width="{n["w"]}" height="{H}" rx="15" fill="#000" opacity=".34"/><rect x="{n1(X)}" y="{n1(Y)}" width="{n["w"]}" height="{H}" rx="15" fill="url(#k)"/>'
                   f'<rect x="{n1(X+.5)}" y="{n1(Y+.5)}" width="{n["w"]-1}" height="{H-1}" rx="14.5" fill="{a}" fill-opacity="{.13 if kume else .065}" stroke="{a}" stroke-opacity="{.5 if kume else .24}"/>'
                   f'<circle cx="{n1(sx)}" cy="{v}" r="{RS+2}" fill="none" stroke="{a}" stroke-opacity=".16" stroke-width="7"/><circle cx="{n1(sx)}" cy="{v}" r="{RS}" fill="{a}" fill-opacity=".2" stroke="{a}" stroke-width="2.2"/>'
                   f'<path transform="translate({n1(sx-9)} {n1(v-9)}) scale(.75)" d="{s["d"]}" {si}/><path transform="translate({n1(tx)} {n1(v-2.6)})" d="{n["yazi"][0]}" fill="#fff"/><path transform="translate({n1(tx)} {n1(v+15.4)})" d="{n["alt"][0]}" fill="#c7a9ab"/>{ro}</g></g>')
    et = 'Memati 8383: ' + ', '.join(f'{k[1]}' for k in KUME)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{et}"><defs>{"".join(defs)}</defs>' + (f'<style>{"".join(css)}</style>' if css else '') +
            f'<g clip-path="url(#c)"><image class="du" width="{w*1.08:.0f}" height="{h*1.06:.0f}" preserveAspectRatio="none" href="data:image/jpeg;base64,{duman(w // 3, h // 3)}"/><rect width="{w}" height="{h}" fill="url(#a)"/><g class="ka">{"".join(alt)}{"".join(ust)}</g><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="13.500" fill="none" stroke="#fff" stroke-opacity=".07"/></g></svg>')


KISI = [
 ('github', 'GitHub', 'Memati8383', '#ff2d2d', '#ff6b35', 'https://github.com/Memati8383'),
 ('instagram', 'Instagram', 'ferit22901', '#ff4d6d', '#c9184a', 'https://instagram.com/ferit22901'),
 ('terminal', 'Terminal Portfolyo', 'memati8383.github.io', '#ff6b35', '#ff2d2d', 'https://memati8383.github.io/terminal-portfolio/'),
]
n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
ZEMIN = '<linearGradient id="k" x2="0" y2="1"><stop stop-color="#2a1a1c"/><stop offset="1" stop-color="#1a1113"/></linearGradient>'


def ciz(f, t, x, y, boy, renk, ara=0.0): return f'<path transform="translate({n1(x)} {n1(y)})" d="{yazi(f, t, boy, ara)[0]}" fill="{renk}"/>'


HARF = {}


def dizgi(t, x, y, boy, renk):
    f = F['alt']; gs, cm, em, u, o = f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm, 0, []
    for ch in t:
        g = cm[ord(ch)]
        if ch != ' ':
            if g not in HARF: p = SVGPathPen(gs, ntos=lambda v: str(round(v))); gs[g].draw(p); HARF[g] = (len(HARF), p.getCommands())
            o.append(f'<use href="#h{HARF[g][0]}" x="{round(u)}"/>')
        u += gs[g].width
    return f'<g transform="translate({n1(x)} {n1(y)}) scale({boy/em:.5f} {-boy/em:.5f})" fill="{renk}">{"".join(o)}</g>'


def halka(x, y, r, renk, ic): return (f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{r+2}" fill="none" stroke="{renk}" stroke-opacity=".16" stroke-width="7"/><circle cx="{n1(x)}" cy="{n1(y)}" r="{r}" fill="{renk}" fill-opacity=".2" stroke="{renk}" stroke-width="2.2"/>{ic}')


def simgele(s, x, y, boy): return f'<path transform="translate({n1(x-boy/2)} {n1(y-boy/2)}) scale({boy/24:.4f})" d="{s["d"]}" ' + ('fill="#fff"/>' if s['dolu'] else 'fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>')


def satirla(t, boy, gen):
    L, s = [], ''
    for k in t.split(' '):
        d = f'{s} {k}'.strip()
        if s and yazi('alt', d, boy)[1] > gen: L.append(s); s = k
        else: s = d
    return L + [s]


def kisiler():
    for kid, ad, alt, a, b, _u in KISI:
        w, h = 276, 70; ic = simgele(marka(kid), 38, 35, 20)
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{ad}: {alt}"><defs>{ZEMIN}<linearGradient id="g" x2="1"><stop stop-color="{a}" stop-opacity=".22"/><stop offset="1" stop-color="{b}" stop-opacity=".07"/></linearGradient></defs>'
             f'<rect width="{w}" height="{h}" rx="16" fill="url(#k)"/><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="15.5" fill="url(#g)" stroke="{a}" stroke-opacity=".46"/>{halka(38, 35, 19, a, ic)}'
             f'{ciz("ad", alt, 71, 33, 18.5, "#fff")}{ciz("alt", ad, 71, 51.5, 13.8, "#c7a9ab")}<path d="M{w-31} 40L{w-21} 30M{w-29} 30h8v8" fill="none" stroke="{a}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        open(f'{KOK}/assets/{kid}.svg', 'w', encoding='utf-8', newline='\n').write(s)


def projeler(dar):
    """Her oyunun ne olduğunu anlatan kartlar; kümeler sütunlara boy sırasına göre dağılır."""
    W, kol, ara = (520, 1, 14) if dar else (1000, 2, 16); g = (W - ara * (kol - 1)) / kol; b1, b2, sb = (22, 18.5, 26) if dar else (17.5, 15, 21); PX = 20; TX = PX + 50; bas = 64 if dar else 58
    B = []
    for kid, ad, alt, _d, sim, renk, _y, uye in KUME:
        satir = [(u, satirla(u[2], b2, g - TX - 20)) for u in uye]; h = bas + sum(b1 + 24 + len(L) * sb for _u, L in satir) + 8; B.append((ad, len(uye), sim, renk, satir, h, kid))
    if dar: K = [B]
    else:   # iki sütunun boyu en yakın olan dağılım
        K = min((([b for i, b in enumerate(B) if m >> i & 1], [b for i, b in enumerate(B) if not m >> i & 1]) for m in range(1, 2 ** (len(B) - 1))), key=lambda K: abs(sum(b[5] + ara for b in K[0]) - sum(b[5] + ara for b in K[1])))
        K = sorted(K, key=lambda L: B[0] not in L)
    T = max(sum(b[5] + ara for b in L) for L in K); yer = []; Y = [T]
    for k, L in enumerate(K):
        y, pay = 0, (T - sum(b[5] + ara for b in L)) / max(1, len(L) - 1)
        for b in L: yer.append((k * (g + ara), y, b)); y += b[5] + ara + pay
    H, o = round(max(Y) - ara), []
    for x, y, (ad, say, sim, renk, satir, h, kid) in yer:
        r1 = ton(renk, 0, 1.06); o.append(f'<rect x="{n1(x)}" y="{n1(y)}" width="{n1(g)}" height="{n1(h)}" rx="18" fill="url(#k)"/><rect x="{n1(x+.5)}" y="{n1(y+.5)}" width="{n1(g-1)}" height="{n1(h-1)}" rx="17.5" fill="{r1}" fill-opacity=".055" stroke="{r1}" stroke-opacity=".34"/>')
        t = f'{say} özellik'; bt = 16 if dar else 13.2; rw = yazi('alt', t, bt)[1] + 20; m = y + bas / 2 + 2
        o.append(simgele({'d': S[sim], 'dolu': 0}, x + PX + 17, m, 22 if dar else 20).replace('stroke="#fff"', f'stroke="{r1}"') + ciz('ad', ad, x + TX, m + (8 if dar else 6.5), 23 if dar else 19.5, r1))
        o.append(f'<rect x="{n1(x+g-rw-18)}" y="{n1(m-bt)}" width="{n1(rw)}" height="{n1(bt*2)}" rx="8" fill="{r1}" fill-opacity=".16" stroke="{r1}" stroke-opacity=".32"/>' + ciz('alt', t, x + g - rw - 8, m + bt * .36, bt, ton(renk, 0, 1.18)))
        y += bas
        for i, (u, L) in enumerate(satir):
            c = ton(renk, (i - 1.5) * .018, 1.06); o.append(f'<path d="M{n1(x+PX)} {n1(y)}H{n1(x+g-PX)}" stroke="#fff" stroke-opacity=".07"/>'); y += 10
            o.append(halka(x + PX + 17, y + 21, 17, c, simgele({'d': S[u[3]], 'dolu': 0}, x + PX + 17, y + 21, 18)) + ciz('ad', u[0], x + TX, y + b1 - 1, b1, '#fff')); y += b1 + 4
            for l in L: y += sb; o.append(dizgi(l, x + TX, y - sb * .22, b2, '#c9b3b5'))
            y += 10
    et = '. '.join(f'{u[0]}: {u[2]}' for k in KUME for u in k[7]).replace('&', '&amp;'); harf = ''.join(f'<path id="h{i}" d="{d}"/>' for i, d in HARF.values())
    open(f'{KOK}/assets/projeler{"-dar" if dar else ""}.svg', 'w', encoding='utf-8', newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{et}"><defs>{ZEMIN}{harf}</defs>{"".join(o)}</svg>'); return W, H


def benioku():
    y = f'{KOK}/README.md'; m = open(y, encoding='utf-8').read()
    m = m[:m.index('</picture>') + 10]
    m = m + ('\n</a>' if m.startswith('<a') else '\n</p>')
    k = ' '.join(f'<a href="{u}"><img src="assets/{kid}.svg" width="276" alt="{ad}: {alt}"></a>' for kid, ad, alt, _a, _b, u in KISI)
    et = '. '.join(f'{u[0]}: {u[2]}' for q in KUME for u in q[7])
    body = f'{m}\n\n### Bana ulaş\n\n{k}\n\n### Projelerde neler var\n\n<a href="{OYUN}">\n<picture>\n  <source media="(max-width: 640px)" srcset="assets/projeler-dar.svg">\n  <img src="assets/projeler.svg" width="100%" alt="{et}">\n</picture>\n</a>\n'
    open(y, 'w', encoding='utf-8', newline='\n').write(body)


if __name__ == '__main__':
    kisiler(); print('projeler', projeler(0), projeler(1)); benioku()
    D, BOY = dugumler(); denetle(D, BOY); B = baglar(D, BOY)
    json.dump({'boy': BOY, 'rs': RS, 'h': H, 'dugum': D, 'bag': B, 'kume': [k[0] for k in KUME]}, open(f'{KOK}/src/graf.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    for y, ek in (('genis', ''), ('dar', '-dar')):
        for sabit in (0, 1):
            ad = f'graf{ek}{"-sabit" if sabit else ""}.svg'; s = svg(D, B, BOY, y, sabit); open(f'{KOK}/assets/{ad}', 'w', encoding='utf-8', newline='\n').write(s); print(ad, len(s) // 1024, 'KB', BOY[y])
