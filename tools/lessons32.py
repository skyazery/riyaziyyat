"""3-2 kitabının qısa video dərsləri (mövzu 117–142). Run: python3 tools/lessons32.py"""
from lessons import *

B = '3-2'
E = em


def lines_pic(kind, cx, cy, s=140, color=BLUE):
    im, d = canvas()
    c = color + (255,)
    if kind == 'kes':
        d.line([(cx - s, cy - s * 0.6), (cx + s, cy + s * 0.6)], fill=c, width=7)
        d.line([(cx - s, cy + s * 0.6), (cx + s, cy - s * 0.6)], fill=c, width=7)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=RED + (255,))
    elif kind == 'par':
        d.line([(cx - s, cy - 45), (cx + s, cy - 45)], fill=c, width=7)
        d.line([(cx - s, cy + 45), (cx + s, cy + 45)], fill=c, width=7)
    else:
        d.line([(cx - s, cy), (cx + s, cy)], fill=c, width=7)
        d.line([(cx, cy - s * 0.8), (cx, cy + s * 0.8)], fill=c, width=7)
        d.rectangle([cx, cy - 30, cx + 30, cy], outline=RED + (255,), width=5)
    return (im, W / 2, H / 2)


# 117 Kəsişən və paralel düz xətlər
L = Lesson(B, 117)
L.scene('Kəsişən düz xətlər bir nöqtədə kəsişir.', [(L.layer([lines_pic('kes', 140, 230, 110)]), 0.05, 'fade'), (L.layer([(T('kəsişən', 34, BLUE), 140, 400)]), 'kəsişir', 'pop')])
L.scene('Paralel düz xətlər kəsişmir.', [(L.layer([lines_pic('par', 400, 230, 110, GREEN)]), 0.05, 'fade'), (L.layer([(T('paralel', 34, GREEN), 400, 400)]), 'kəsişmir', 'pop')], keep=True)
L.scene('Perpendikulyar düz xətlər düz bucaq əmələ gətirir.', [(L.layer([lines_pic('perp', 660, 230, 110, PURPLE)]), 0.05, 'fade'), (L.layer([(T('perpendikulyar', 30, PURPLE), 660, 400)]), 'düz bucaq', 'pop')], keep=True)
fin(L); L.save()

# 118 Üçbucaqlar


def tri(pts, color, marks=None, right=None):
    im = Image.new('RGBA', (240, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon(pts, fill=tuple(int(v * 0.3 + 255 * 0.7) for v in color) + (255,), outline=color + (255,), width=6)
    if marks:
        for (a, b), n in zip([(pts[0], pts[1]), (pts[1], pts[2]), (pts[2], pts[0])], marks):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
            for k in range(n):
                o = (k - (n - 1) / 2) * 9
                ox, oy = mx + o * math.cos(ang - math.pi / 2), my + o * math.sin(ang - math.pi / 2)
                d.line([(ox - 12 * math.cos(ang), oy - 12 * math.sin(ang)), (ox + 12 * math.cos(ang), oy + 12 * math.sin(ang))], fill=INK + (255,), width=4)
    if right:
        x, y = right
        d.rectangle([x, y - 26, x + 26, y], outline=RED + (255,), width=4)
    return im


L = Lesson(B, 118)
eqt = tri([(120, 20), (220, 193), (20, 193)], BLUE, (1, 1, 1))
iso = tri([(120, 10), (180, 200), (60, 200)], GREEN, (1, 0, 1))
sca = tri([(40, 30), (225, 200), (15, 200)], ORANGE, (1, 2, 3))
L.scene('Tərəflərinə görə üçbucaqlar: bərabərtərəfli, bərabəryanlı və müxtəliftərəfli.', [(L.layer([(eqt, 140, 170), (T('bərabərtərəfli', 26, BLUE), 140, 300)]), 'bərabərtərəfli', 'pop'), (L.layer([(iso, 400, 170), (T('bərabəryanlı', 26, GREEN), 400, 300)]), 'bərabəryanlı', 'pop'), (L.layer([(sca, 660, 170), (T('müxtəliftərəfli', 26, ORANGE), 660, 300)]), 'müxtəliftərəfli', 'pop')])
rt = tri([(30, 30), (220, 200), (30, 200)], RED, right=(30, 200))
ac = tri([(110, 20), (210, 200), (20, 200)], BLUE)
ob = tri([(70, 140), (230, 200), (10, 200)], PURPLE)
L.scene('Bucaqlarına görə: düzbucaqlı, itibucaqlı və korbucaqlı.', [(L.layer([(rt, 140, 410), (T('düzbucaqlı', 26, RED), 140, 535)]), 'düzbucaqlı', 'pop'), (L.layer([(ac, 400, 410), (T('itibucaqlı', 26, BLUE), 400, 535)]), 'itibucaqlı', 'pop'), (L.layer([(ob, 660, 410), (T('korbucaqlı', 26, PURPLE), 660, 535)]), 'korbucaqlı', 'pop')], keep=True)
fin(L); L.save()

# 119 Simmetriya


def heart(half=None, axis=True):
    im, d = canvas()
    pts = []
    for t in range(0, 361, 4):
        a = math.radians(t)
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((400 + x * 11, 280 - y * 11))
    if half == 'L':
        pts = [p for p in pts if p[0] <= 400.5] + [(400, pts[0][1])]
    d.polygon(pts, fill=(250, 170, 180, 255), outline=RED + (255,), width=6)
    if axis:
        for y in range(90, 470, 28):
            d.line([(400, y), (400, y + 16)], fill=BLUE + (255,), width=5)
    return im


L = Lesson(B, 119)
L.scene('Bu fiquru ortadan qatlayaq.', [(L.layer([(heart(axis=False), 400, 300)]), 0.05, 'pop')])
L.scene('Hissələri üst-üstə düşür. Deməli, fiqur simmetrikdir.', [(L.layer([(heart('L', axis=True), 400, 300)]), 'üst-üstə', 'fade'), (L.layer([(heart(axis=True), 400, 300)]), 'Deməli', 'fade')])
L.scene('Bu qırıq xətt simmetriya oxudur.', [(L.layer([(heart(axis=True), 400, 300)]), 0.0, 'fade'), (L.layer([(label('simmetriya oxu', 34, BLUE), 400, 520)]), 'simmetriya', 'pop')])
fin(L); L.save()

# 120 Piramida


def pyramid(hl=()):
    im, d = canvas()
    A, Bp, Cp, D = (250, 420), (500, 420), (580, 340), (330, 340)
    T_ = (410, 110)
    base = [A, Bp, Cp, D]
    if 'uz' in hl:
        d.polygon([A, Bp, T_], fill=(250, 220, 160, 255))
        d.polygon([Bp, Cp, T_], fill=(240, 200, 140, 255))
    col = (BLUE if 'til' in hl else INK) + (255,)
    for p, q in [(A, Bp), (Bp, Cp), (A, T_), (Bp, T_), (Cp, T_)]:
        d.line([p, q], fill=col, width=6)
    for p, q in [(Cp, D), (D, A), (D, T_)]:
        for k in range(0, 20, 2):
            x0 = p[0] + (q[0] - p[0]) * k / 20; y0 = p[1] + (q[1] - p[1]) * k / 20
            x1 = p[0] + (q[0] - p[0]) * (k + 1) / 20; y1 = p[1] + (q[1] - p[1]) * (k + 1) / 20
            d.line([(x0, y0), (x1, y1)], fill=col, width=4)
    if 'tepe' in hl:
        for x, y in base + [T_]:
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=RED + (255,))
    return im


L = Lesson(B, 120)
L.scene('Bu, dördbucaqlı piramidadır. Oturacağı dördbucaqlı, yan üzləri üçbucaqdır.', [(L.layer([(pyramid(), 400, 300)]), 0.05, 'fade'), (L.layer([(pyramid({'uz'}), 400, 300)]), 'yan üzləri', 'fade')])
L.scene('Onun 5 üzü, 5 təpəsi var.', [(L.layer([(pyramid({'uz', 'tepe'}), 400, 300)]), '5 təpəsi', 'fade'), (L.layer([(label('5 üz', 40, ORANGE), 130, 160)]), '5 üzü', 'pop'), (L.layer([(label('5 təpə', 40, RED), 130, 240)]), '5 təpəsi', 'pop')])
L.scene('Və 8 tili var.', [(L.layer([(pyramid({'uz', 'tepe', 'til'}), 400, 300), (label('5 üz', 40, ORANGE), 130, 160), (label('5 təpə', 40, RED), 130, 240)]), 0.0, 'fade'), (L.layer([(label('8 til', 40, BLUE), 130, 320)]), '8 tili', 'pop')])
fin(L); L.save()

# 121 Müstəvi və fəza fiqurları


def cyl(cx, cy, w=120, h=150):
    im, d = canvas()
    c = INK + (255,)
    d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(200, 225, 250, 255))
    d.ellipse([cx - w / 2, cy + h / 2 - 22, cx + w / 2, cy + h / 2 + 22], fill=(200, 225, 250, 255), outline=c, width=5)
    d.rectangle([cx - w / 2 + 3, cy - h / 2, cx + w / 2 - 3, cy + h / 2], fill=(200, 225, 250, 255))
    d.line([(cx - w / 2, cy - h / 2), (cx - w / 2, cy + h / 2)], fill=c, width=5)
    d.line([(cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2)], fill=c, width=5)
    d.ellipse([cx - w / 2, cy - h / 2 - 22, cx + w / 2, cy - h / 2 + 22], fill=(170, 205, 245, 255), outline=c, width=5)
    return (im, W / 2, H / 2)


def cube_s(cx, cy, s=110):
    im, d = canvas()
    o = 40
    F = [(cx - s / 2, cy - s / 2 + o / 2), (cx + s / 2, cy - s / 2 + o / 2), (cx + s / 2, cy + s / 2 + o / 2), (cx - s / 2, cy + s / 2 + o / 2)]
    Bk = [(x + o, y - o) for x, y in F]
    d.polygon([F[0], F[1], Bk[1], Bk[0]], fill=(220, 240, 220, 255), outline=INK + (255,), width=5)
    d.polygon([F[1], F[2], Bk[2], Bk[1]], fill=(200, 230, 200, 255), outline=INK + (255,), width=5)
    d.polygon(F, fill=(180, 225, 180, 255), outline=INK + (255,), width=5)
    return (im, W / 2, H / 2)


def pyr_s(cx, cy):
    im, d = canvas()
    A, Bp, Cp, T_ = (cx - 80, cy + 70), (cx + 50, cy + 70), (cx + 90, cy + 30), (cx, cy - 90)
    d.polygon([A, Bp, T_], fill=(250, 220, 160, 255), outline=INK + (255,), width=5)
    d.polygon([Bp, Cp, T_], fill=(240, 200, 140, 255), outline=INK + (255,), width=5)
    return (im, W / 2, H / 2)


L = Lesson(B, 121)
L.scene('Fəza fiqurlarının üzləri müstəvi fiqurlardır.', [(L.layer([cyl(150, 190), cube_s(390, 190), pyr_s(650, 190)]), 0.05, 'pop')])
L.scene('Silindrin oturacaqları dairədir.', [(L.layer([(shape('circle', 110, BLUE), 150, 430)]), 'dairədir', 'pop')], keep=True)
L.scene('Kubun üzləri kvadratdır.', [(L.layer([(shape('square', 110, GREEN), 400, 430)]), 'kvadratdır', 'pop')], keep=True)
L.scene('Piramidanın yan üzləri üçbucaqdır.', [(L.layer([(shape('tri', 110, ORANGE), 650, 430)]), 'üçbucaqdır', 'pop')], keep=True)
fin(L); L.save()

# 122 Vurmanın xassələri
L = Lesson(B, 122)
L.scene('Mötərizədə 3 üstəgəl 9, vur 5.', [(L.layer([(T('(3 + 9) · 5', 72, INK), 400, 70)]), 0.1, 'pop'), (L.layer(dots(5, 3, 130, 160, 40, 40, RED, 15) + dots(5, 9, 300, 160, 40, 40, BLUE, 15)), 0.4, 'pop')])
L.scene('Hər toplananı 5-ə vururuq: 3 vur 5 bərabərdir 15, 9 vur 5 bərabərdir 45.', [(L.layer([(T('3 · 5 = 15', 44, RED), 170, 400)]), '3 vur 5', 'pop'), (L.layer([(T('9 · 5 = 45', 44, BLUE), 460, 400)]), '9 vur 5', 'pop')], keep=True)
L.scene('Hasilləri toplayırıq: 15 üstəgəl 45 bərabərdir 60.', [(L.layer(eq_items(['15', '+', '45', '=', '60'], 500, 70)), 'Hasilləri', 'pop')], keep=True)
fin(L); L.save()

# 123 İkirəqəmli ədədin vurulması
L = Lesson(B, 123)
C = Col()
L.scene('32 vur 4-ü alt-alta vuraq.', [(L.layer(C.setup([32, 4], '·', 3)), 0.1, 'pop')])
L.scene('Əvvəlcə təklikləri vururuq: 2 vur 4 bərabərdir 8.', [(L.layer(C.ring(0, 0, 1)), 'təklikləri', 'pop'), (L.layer(C.digit(8, 0, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Sonra onluqları: 3 vur 4 bərabərdir 12. Cavab 128.', [(L.layer(C.ring(1, 0, 0, BLUE)), 'onluqları', 'pop'), (L.layer(C.digit(2, 1, 2) + C.digit(1, 2, 2)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 124 Üçrəqəmli ədədin vurulması
L = Lesson(B, 124)
C = Col()
L.scene('234 vur 2.', [(L.layer(C.setup([234, 2], '·', 3)), 0.1, 'pop')])
L.scene('Təkliklər: 4 vur 2 bərabərdir 8.', [(L.layer(C.ring(0, 0, 1)), 0.05, 'pop'), (L.layer(C.digit(8, 0, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Onluqlar: 3 vur 2 bərabərdir 6.', [(L.layer(C.ring(1, 0, 0, BLUE)), 0.05, 'pop'), (L.layer(C.digit(6, 1, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Yüzlüklər: 2 vur 2 bərabərdir 4. Cavab 468.', [(L.layer(C.ring(2, 0, 0, GREEN)), 0.05, 'pop'), (L.layer(C.digit(4, 2, 2)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 125 Qalıqlı bölmə
L = Lesson(B, 125)
L.scene('13 keks var. Hər boşqaba 3 keks qoyuruq.', [(L.layer([(E('🧁', 54), 100 + i * 50, 90) for i in range(13)]), 0.05, 'pop')])
px = [130, 300, 470, 640]
L.scene('4 boşqab doldu, 1 keks qaldı.', [(L.layer([(plate(0, 150), x, 280) for x in px]), 0.0, 'fade')] + seq([L.layer([(E('🧁', 44), x - 36 + j * 36, 275) for j in range(3)]) for x in px], 0.05, 0.4) + [(L.layer([(E('🧁', 54), 730, 430), (ring(90, 90, RED), 730, 430)]), 'qaldı', 'pop')])
L.scene('13 böl 3 bərabərdir 4, qalıq 1. Qalıq həmişə böləndən kiçikdir.', [(L.layer([(T('13 : 3 = 4 (qalıq 1)', 52, INK), 360, 440)]), 'bərabərdir', 'pop'), (L.layer([(label('1 < 3', 40, RED), 400, 515)]), 'Qalıq həmişə', 'pop')], keep=True)
fin(L); L.save()

# 126 İkirəqəmli ədədin bölünməsi
L = Lesson(B, 126)
L.scene('76 böl 2. Bu, 7 onluq və 6 təklikdir.', [(L.layer(eq_items(['76', ':', '2'], 70, 70)), 0.05, 'pop'), (L.layer(blocks(7, 6, 200, 230, 20, 8)), '7 onluq', 'pop')])
L.scene('7 onluğu 2-yə bölürük: hər tərəfə 3 onluq, 1 onluq qalır.', [(L.layer(blocks(3, 0, 120, 230, 20, 8) + blocks(3, 0, 470, 230, 20, 8)), 'hər tərəfə', 'fade'), (L.layer([(rod(20, RED), 340, 230)]), 'qalır', 'pop')])
L.scene('Qalan onluğu 10 təkliyə açırıq: 16 təklik. 16 böl 2 bərabərdir 8.', [(L.layer(blocks(3, 0, 120, 230, 20, 8) + blocks(3, 0, 470, 230, 20, 8)), 0.0, 'fade'), (L.layer([(unit(20), 230 + (i % 2) * 26, 150 + (i // 2) * 26) for i in range(8)] + [(unit(20), 580 + (i % 2) * 26, 150 + (i // 2) * 26) for i in range(8)]), 'bərabərdir', 'pop')])
L.scene('Hər tərəfdə 3 onluq və 8 təklik: 76 böl 2 bərabərdir 38.', [(L.layer(eq_items(['76', ':', '2', '=', '38'], 470, 76)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 127 Üçrəqəmli ədədin bölünməsi
L = Lesson(B, 127)
L.scene('732 böl 3.', [(L.layer(eq_items(['732', ':', '3', '=', '?'], 80, 76)), 0.1, 'pop')])
L.scene('Yüzlüklər: 7 böl 3 bərabərdir 2, qalıq 1 yüzlük.', [(L.layer([(T('7 : 3 = 2 (qalıq 1)', 46, GREEN), 400, 210)]), '7 böl 3', 'pop')], keep=True)
L.scene('Onluqlar: 13 böl 3 bərabərdir 4, qalıq 1 onluq.', [(L.layer([(T('13 : 3 = 4 (qalıq 1)', 46, BLUE), 400, 300)]), '13 böl 3', 'pop')], keep=True)
L.scene('Təkliklər: 12 böl 3 bərabərdir 4. Cavab 244.', [(L.layer([(T('12 : 3 = 4', 46, ORANGE), 400, 390)]), '12 böl 3', 'pop'), (L.layer([(T('732 : 3 = 244', 64, INK), 400, 500)]), 'Cavab', 'pop')], keep=True)
fin(L); L.save()

# 128 Vurmanın digər üsulları
L = Lesson(B, 128)
L.scene('52 vur 9. 52-ni 50 və 2-yə ayırırıq.', [(L.layer([(T('52 · 9', 76, INK), 400, 80)]), 0.05, 'pop'), (L.layer([(T('(50 + 2) · 9', 56, BLUE), 400, 170)]), 'ayırırıq', 'pop')])
L.scene('450 üstəgəl 18 bərabərdir 468.', [(L.layer(eq_items(['450', '+', '18', '=', '468'], 260, 60)), '450', 'pop')], keep=True)
L.scene('39 vur 6. 39 – bu, 40 çıx 1-dir: 240 çıx 6 bərabərdir 234.', [(L.layer([(T('39 · 6 = (40 − 1) · 6', 50, PURPLE), 400, 380)]), '40 çıx', 'pop'), (L.layer(eq_items(['240', '−', '6', '=', '234'], 480, 60)), '240', 'pop')], keep=True)
fin(L); L.save()

# 129 Kəsr
L = Lesson(B, 129)
L.scene('Zolağı 4 bərabər hissəyə bölürük.', [(L.layer([(fbar(4, 0), 400, 150)]), 0.1, 'fade')])
L.scene('Bir hissəni rəngləyirik. Bu, dörddə birdir.', [(L.layer([(fbar(4, 1), 400, 150)]), 'rəngləyirik', 'fade'), (L.layer([(frac(1, 4, 90), 400, 360)]), 'dörddə', 'pop')])
L.scene('Xəttin altındakı ədəd məxrəcdir: tam neçə hissəyə bölünüb.', [(L.layer([(fbar(4, 1), 400, 150), (frac(1, 4, 90), 400, 360)]), 0.0, 'fade'), (L.layer([(label('məxrəc', 36, RED), 560, 420)]), 'məxrəcdir', 'pop')])
L.scene('Üstdəki ədəd surətdir: neçə hissə götürülüb.', [(L.layer([(label('surət', 36, BLUE), 560, 300)]), 'surətdir', 'pop')], keep=True)
fin(L); L.save()

# 130 Ədədin hissəsi


def flag(color, h=90):
    im = Image.new('RGBA', (70, h + 6), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(10, 3), (10, h + 3)], fill=INK + (255,), width=6)
    d.polygon([(13, 6), (66, 22), (13, 40)], fill=color + (255,), outline=INK + (255,))
    return im


L = Lesson(B, 130)
L.scene('7 bayraq var. Onlardan 3-ü yaşıldır.', [(L.layer([(flag(GREEN if i < 3 else RED), 130 + i * 90, 130) for i in range(7)]), 0.05, 'pop'), (L.layer([(ring(270, 140, GREEN), 220, 130)]), '3-ü', 'pop')])
L.scene('Yaşıl bayraqlar bütün bayraqların yeddidə üç hissəsidir.', [(L.layer([(frac(3, 7, 80), 400, 300)]), 'yeddidə', 'pop')], keep=True)
L.scene('8-in yarısını tapmaq üçün 8-i 2-yə bölürük: 8 böl 2 bərabərdir 4.', [(L.layer([(E('🍎', 50), 120 + i * 55, 440) for i in range(4)] + [(E('🍏', 50), 450 + i * 55, 440) for i in range(4)]), 'yarısını', 'pop'), (L.layer([(T('8 : 2 = 4', 50, BLUE), 400, 515)]), '8 böl 2', 'pop')], keep=True)
fin(L); L.save()

# 131 Kəsrlərin müqayisəsi
L = Lesson(B, 131)
L.scene('İki zolaq 6 bərabər hissəyə bölünüb.', [(L.layer([(fbar(6, 0, 420, 70), 330, 140), (fbar(6, 0, 420, 70, GREEN), 330, 300)]), 0.1, 'fade')])
L.scene('Birində 5 hissə, o birində 2 hissə rənglənib: altıda beş və altıda iki.', [(L.layer([(fbar(6, 5, 420, 70), 330, 140)]), '5 hissə', 'fade'), (L.layer([(fbar(6, 2, 420, 70, GREEN), 330, 300)]), '2 hissə', 'fade'), (L.layer([(frac(5, 6, 50), 650, 140)]), 'altıda beş', 'pop'), (L.layer([(frac(2, 6, 50), 650, 300)]), 'altıda iki', 'pop')])
L.scene('Məxrəclər bərabərdirsə, surəti böyük olan kəsr böyükdür.', [(L.layer([(frac(5, 6, 70), 300, 480), (T('>', 70, BLUE), 400, 480), (frac(2, 6, 70), 500, 480)]), 'böyükdür', 'pop')], keep=True)
fin(L); L.save()

# 132 Dördrəqəmli ədədlər


def thou(s=34):
    """minlik kub"""
    im = Image.new('RGBA', (int(s * 4.4), int(s * 4.4)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    a, o = s * 3, s * 1.2
    F = [(4, o + 4), (a + 4, o + 4), (a + 4, a + o + 4), (4, a + o + 4)]
    Bk = [(x + o, y - o) for x, y in F]
    d.polygon([F[0], F[1], Bk[1], Bk[0]], fill=(250, 210, 210, 255), outline=RED + (255,), width=4)
    d.polygon([F[1], F[2], Bk[2], Bk[1]], fill=(240, 190, 190, 255), outline=RED + (255,), width=4)
    d.polygon(F, fill=(255, 200, 200, 255), outline=RED + (255,), width=4)
    for k in range(1, 10):
        d.line([(4 + a * k / 10, o + 4), (4 + a * k / 10, a + o + 4)], fill=RED + (120,), width=1)
        d.line([(4, o + 4 + a * k / 10), (a + 4, o + 4 + a * k / 10)], fill=RED + (120,), width=1)
    return im


L = Lesson(B, 132)
L.scene('10 yüzlük 1 minlik edir.', [(L.layer([(flat(4), 50 + i * 56, 130) for i in range(10)]), 0.05, 'pop'), (L.layer([(T('=', 60, BLUE), 640, 130), (thou(22), 725, 125)]), 'minlik', 'pop')])
L.scene('2324 ədədində sağdan dördüncü rəqəm minlikləri göstərir: 2 minlik.', [(L.layer([(txt('2', 110, RED), 280, 320), (txt('3', 110, GREEN), 360, 320), (txt('2', 110, BLUE), 440, 320), (txt('4', 110, ORANGE), 520, 320)]), 0.05, 'pop'), (L.layer([(ring(90, 140, RED), 280, 320)]), 'dördüncü', 'pop')], keep=True)
L.scene('2324 bərabərdir 2000 üstəgəl 300 üstəgəl 20 üstəgəl 4.', [(L.layer(eq_items(['2324', '=', '2000', '+', '300', '+', '20', '+', '4'], 490, 46, 12)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 133 Pullarla hesablamalar
L = Lesson(B, 133)
L.scene('1 manat 100 qəpikdir. 2 manat 68 qəpik 268 qəpikdir.', [(L.layer([(label('1 man = 100 qəp', 48, GREEN), 400, 90)]), 0.05, 'pop'), (L.layer([(label('2 man 68 qəp = 268 qəp', 48, BLUE), 400, 190)]), '2 manat', 'pop')])
L.scene('268 qəpik üstəgəl 345 qəpik bərabərdir 613 qəpik.', [(L.layer([(T('268 + 345 = 613 qəp', 56, INK), 400, 320)]), '268', 'pop')], keep=True)
L.scene('613 qəpik – 6 manat 13 qəpikdir.', [(L.layer([(label('613 qəp = 6 man 13 qəp', 52, RED), 400, 450)]), '6 manat', 'pop')], keep=True)
fin(L); L.save()

# 134 Gəlir, xərc, qazanc
L = Lesson(B, 134)
L.scene('Satıb əldə etdiyimiz pul gəlirdir: 150 manat.', [(L.layer([(E('💰', 90), 160, 130), (label('gəlir: 150 man', 44, GREEN), 450, 130)]), 'gəlirdir', 'pop')])
L.scene('Xərclədiyimiz pul xərcdir: 90 manat.', [(L.layer([(E('🛒', 90), 160, 260), (label('xərc: 90 man', 44, RED), 450, 260)]), 'xərcdir', 'pop')], keep=True)
L.scene('Gəlirdən xərci çıxanda qazanc qalır: 150 çıx 90 bərabərdir 60 manat.', [(L.layer([(T('150 − 90 = 60 man', 60, BLUE), 400, 400)]), '150', 'pop'), (L.layer([(label('qazanc', 44, BLUE), 400, 500)]), 'qazanc', 'pop')], keep=True)
fin(L); L.save()

# 135 Uzunluq


def ruler_mm(cm=4, px=150):
    im = Image.new('RGBA', (cm * px + 40, 110), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, cm * px + 38, 108], 8, fill=(255, 240, 190, 255), outline=INK + (255,), width=3)
    for i in range(cm * 10 + 1):
        x = 20 + i * px / 10
        h = 44 if i % 10 == 0 else 30 if i % 5 == 0 else 18
        d.line([(x, 0), (x, h)], fill=INK + (255,), width=3 if i % 10 == 0 else 2)
        if i % 10 == 0:
            d.text((x, 76), str(i // 10), font=font(28), fill=INK + (255,), anchor='mm')
    return im


L = Lesson(B, 135)
L.scene('Xətkeşdə 1 santimetr 10 kiçik bölgüdür. Hər bölgü 1 millimetrdir.', [(L.layer([(ruler_mm(), 400, 160)]), 0.05, 'fade'), (L.layer([(ring(170, 80, RED), 175, 130)]), '10 kiçik', 'pop'), (L.layer([(label('1 sm = 10 mm', 48, RED), 400, 290)]), 'millimetrdir', 'pop')])
L.scene('1 desimetr 10 santimetrdir. 1 metr 10 desimetr, yəni 100 santimetrdir.', [(L.layer([(label('1 dm = 10 sm', 42, BLUE), 400, 370)]), '1 desimetr', 'pop'), (L.layer([(label('1 m = 10 dm = 100 sm', 42, GREEN), 400, 440)]), '1 metr', 'pop')], keep=True)
L.scene('1 kilometr 1000 metrdir.', [(L.layer([(label('1 km = 1000 m', 42, PURPLE), 400, 510)]), 'kilometr', 'pop')], keep=True)
fin(L); L.save()

# 136 Perimetr və sahə


def rect_grid(wc, hc, cell=56, fillc=False):
    im = Image.new('RGBA', (wc * cell + 8, hc * cell + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for r in range(hc):
        for c in range(wc):
            d.rectangle([4 + c * cell, 4 + r * cell, 4 + (c + 1) * cell, 4 + (r + 1) * cell], fill=((200, 230, 255) if fillc else (255, 255, 255)) + (255,), outline=GREY + (255,), width=2)
    d.rectangle([4, 4, 4 + wc * cell, 4 + hc * cell], outline=BLUE + (255,), width=6)
    return im


L = Lesson(B, 136)
L.scene('Düzbucaqlının tərəfləri 6 santimetr və 3 santimetrdir.', [(L.layer([(rect_grid(6, 3), 400, 220)]), 0.05, 'fade'), (L.layer([(T('6 sm', 36, RED), 400, 110), (T('3 sm', 36, RED), 625, 220)]), '6 santimetr', 'pop')])
L.scene('Tərəflərin cəmi perimetrdir: 6 üstəgəl 3 üstəgəl 6 üstəgəl 3 bərabərdir 18 santimetr.', [(L.layer([(T('6 + 3 + 6 + 3 = 18 sm', 52, RED), 400, 420)]), '6 üstəgəl', 'pop')], keep=True)
L.scene('Fiqurun tutduğu kvadrat xanaların sayı sahədir: 18 xana.', [(L.layer([(rect_grid(6, 3, fillc=True), 400, 220)]), 'kvadrat', 'fade'), (L.layer([(label('sahə: 18 xana', 46, BLUE), 400, 520)]), 'sahədir', 'pop')], keep=True)
fin(L); L.save()

# 137 Kütlə
L = Lesson(B, 137)
L.scene('1 kiloqram 1000 qramdır.', [(L.layer([(label('1 kq = 1000 q', 56, BLUE), 400, 110)]), 0.05, 'pop')])
L.scene('Yarım kiloqram 500 qramdır. 1 kiloqram 200 qram 1200 qramdır.', [(L.layer([(label('yarım kq = 500 q', 44, GREEN), 400, 230)]), 'Yarım', 'pop'), (L.layer([(label('1 kq 200 q = 1200 q', 44, ORANGE), 400, 320)]), '1 kiloqram 200', 'pop')], keep=True)
L.scene('Çox ağır yükləri tonla ölçürük: 1 ton 1000 kiloqramdır.', [(L.layer([(E('🚚', 100), 200, 470)]), 'ağır', 'pop'), (L.layer([(label('1 t = 1000 kq', 48, RED), 500, 470)]), '1 ton', 'pop')], keep=True)
fin(L); L.save()

# 138 Tutum
L = Lesson(B, 138)
L.scene('Kiçik qabların tutumunu millilitrlə ölçürük: 1 litr 1000 millilitrdir.', [(L.layer([(E('🧴', 90), 160, 110)]), 'Kiçik', 'pop'), (L.layer([(label('1 l = 1000 ml', 54, BLUE), 470, 110)]), '1 litr', 'pop')])
L.scene('Yarım litr 500 millilitrdir.', [(L.layer([(label('yarım l = 500 ml', 46, GREEN), 400, 260)]), 'Yarım', 'pop')], keep=True)
L.scene('2 litr 500 millilitr 2500 millilitrdir.', [(L.layer([(label('2 l 500 ml = 2500 ml', 46, ORANGE), 400, 400)]), '2 litr', 'pop')], keep=True)
fin(L); L.save()

# 139 Saat


def digital(s, w=300):
    im = Image.new('RGBA', (w, 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 129], 20, fill=(40, 45, 55, 255))
    d.text((w / 2, 65), s, font=font(74), fill=(120, 255, 140, 255), anchor='mm')
    return im


L = Lesson(B, 139)
L.scene('Rəqəmsal saatda saat 12-yə qədər günün birinci yarısıdır.', [(L.layer([(digital('09:00'), 220, 130)]), 0.05, 'pop'), (L.layer([(E('🌅', 70), 220, 250)]), 'birinci', 'pop')])
L.scene('Saat 12-dən sonra günün ikinci yarısı başlayır.', [(L.layer([(digital('13:15'), 580, 130)]), 0.05, 'pop'), (L.layer([(E('🌇', 70), 580, 250)]), 'ikinci', 'pop')], keep=True)
L.scene('13 15 – günortadan sonra saat 1-i 15 dəqiqə keçir.', [(L.layer([(clock(1, 15, 230), 580, 430)]), 'saat 1', 'pop'), (L.layer([(ring(340, 150, RED), 580, 130)]), 0.05, 'pop')], keep=True)
fin(L); L.save()

# 140 Xətti diaqram


def linechart(vals, labels, upto=None, ymax=200):
    im, d = canvas()
    x0, y0, x1, y1 = 120, 470, 720, 120
    d.line([(x0, y0), (x1, y0)], fill=INK + (255,), width=4)
    d.line([(x0, y0), (x0, y1)], fill=INK + (255,), width=4)
    for v in range(0, ymax + 1, 50):
        y = y0 - (y0 - y1) * v / ymax
        d.line([(x0 - 8, y), (x1, y)], fill=(220, 220, 220, 255), width=1)
        d.text((x0 - 16, y), str(v), font=font(22), fill=INK + (255,), anchor='rm')
    n = len(vals)
    P = [(x0 + 60 + i * (x1 - x0 - 100) / (n - 1), y0 - (y0 - y1) * v / ymax) for i, v in enumerate(vals)]
    for i, lb in enumerate(labels):
        d.text((P[i][0], y0 + 26), lb, font=font(24), fill=INK + (255,), anchor='mm')
    k = n if upto is None else upto
    if k > 1:
        d.line(P[:k], fill=BLUE + (255,), width=6)
    for x, y in P[:k]:
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=RED + (255,))
    return im, P


vals, labs = [150, 100, 175, 125], ['yan', 'fev', 'mar', 'apr']
L = Lesson(B, 140)
im0, P = linechart(vals, labs, 0)
L.scene('Xətti diaqram kəmiyyətin zamana görə dəyişməsini göstərir.', [(L.layer([(im0, 400, 300)]), 0.05, 'fade')])
L.scene('Hər ay üçün nöqtə qoyuruq və nöqtələri xətlə birləşdiririk.', [(L.layer([(linechart(vals, labs, 1)[0], 400, 300)]), 'nöqtə', 'fade'), (L.layer([(linechart(vals, labs)[0], 400, 300)]), 'birləşdiririk', 'fade')])
L.scene('Yanvarda ekskursiyaya 150 şagird gedib.', [(L.layer([(linechart(vals, labs)[0], 400, 300)]), 0.0, 'fade'), (L.layer([(ring(70, 70, ORANGE), P[0][0], P[0][1]), (label('150', 34, ORANGE), P[0][0] + 70, P[0][1] - 40)]), '150', 'pop')])
fin(L); L.save()

# 141 Hadisələr


def bag(blue, red):
    im = Image.new('RGBA', (300, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 50, 280, 255], 50, fill=(210, 180, 140, 255), outline=(140, 100, 60, 255), width=6)
    d.rectangle([90, 20, 210, 60], fill=(190, 160, 120, 255), outline=(140, 100, 60, 255), width=5)
    cols = [BLUE] * blue + [RED] * red
    for i, c in enumerate(cols):
        x, y = 70 + (i % 3) * 80, 110 + (i // 3) * 75
        d.rectangle([x - 26, y - 26, x + 26, y + 26], fill=c + (255,), outline=INK + (255,), width=3)
    return im


L = Lesson(B, 141)
L.scene('Torbada 5 göy və 1 qırmızı kub var.', [(L.layer([(bag(5, 1), 220, 230)]), 0.05, 'pop')])
L.scene('Baxmadan bir kub çıxarırıq. Çox güman ki, göy olacaq.', [(L.layer([(label('çox güman ki', 40, BLUE), 560, 170)]), 'Çox güman', 'pop'), (L.layer([(box(70, 70, INK, BLUE), 560, 260)]), 'göy', 'pop')], keep=True)
L.scene('Qırmızı çıxması çətin ki, olsun. Yaşıl çıxması isə mümkün deyil.', [(L.layer([(label('çətin ki, olsun', 36, RED), 560, 360)]), 'çətin', 'pop'), (L.layer([(label('mümkün deyil', 36, GREY), 560, 450)]), 'mümkün', 'pop')], keep=True)
fin(L); L.save()

# 142 Məlumatların təsviri
L = Lesson(B, 142)
L.scene('Sorğu keçiririk: hamıya eyni sualı veririk.', [(L.layer([(E('🧒', 64), 90 + i * 80, 90) for i in range(8)]), 0.05, 'pop'), (L.layer([(label('Hansı fəsli sevirsiniz?', 36, ORANGE), 400, 180)]), 'eyni', 'pop')])
seas = [('☀️', 4, ORANGE), ('❄️', 3, BLUE), ('🌸', 1, PURPLE)]
L.scene('Cavabları cədvəldə qeyd edirik.', [(L.layer(sum([[(E(e, 50), 110, 280 + k * 75), (tally(n, 44), 230, 280 + k * 75)] for k, (e, n, c) in enumerate(seas)], [])), 'cədvəldə', 'pop')], keep=True)
L.scene('Diaqram qururuq.', [(L.layer([(bar(n * 60, 60, c), 480 + k * 90, 470 - n * 30) for k, (e, n, c) in enumerate(seas)] + [(E(e, 44), 480 + k * 90, 505) for k, (e, n, c) in enumerate(seas)]), 'Diaqram', 'fly')], keep=True)
L.scene('Diaqrama baxıb nəticə çıxarırıq: ən çox uşaq yayı sevir.', [(L.layer([(ring(90, 280, RED), 480, 340)]), 'ən çox', 'pop')], keep=True)
fin(L); L.save()
