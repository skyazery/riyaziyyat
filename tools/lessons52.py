"""5-2 kitabının qısa video dərsləri (mövzu 224–243). Run: python3 tools/lessons52.py"""
from lessons import *

B = '5-2'
E = em


def line(s, y, size=54, color=INK, x=400):
    return (T(s, size, color), x, y)


def ang(deg, cx, cy, r=130, color=BLUE, deg0=0, arc=RED, label=None):
    """deg0 bucağından deg0+deg bucağına qədər iki şüa"""
    im, d = canvas()
    for a in (deg0, deg0 + deg):
        t = math.radians(a)
        d.line([(cx, cy), (cx + r * math.cos(t), cy - r * math.sin(t))], fill=color + (255,), width=6)
    if arc:
        d.arc([cx - 40, cy - 40, cx + 40, cy + 40], -(deg0 + deg), -deg0, fill=arc + (255,), width=4)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=INK + (255,))
    if label:
        t = math.radians(deg0 + deg / 2)
        d.text((cx + 68 * math.cos(t), cy - 68 * math.sin(t)), label, font=font(26), fill=arc + (255,), anchor='mm')
    return (im, W / 2, H / 2)


def poly_im(pts, fillc=(220, 235, 255), outline=BLUE, width=5, extra=None):
    im, d = canvas()
    d.polygon(pts, fill=fillc + (255,), outline=outline + (255,), width=width)
    if extra:
        extra(d)
    return (im, W / 2, H / 2)


# 224 Dəyişəni olan ifadələr
L = Lesson(B, 224)
L.scene('3a yazılışı 3 vur a deməkdir.', [(L.layer([line('3a + 4', 100, 72)]), 0.03, 'pop'), (L.layer([(label('3a = 3 · a', 36, PURPLE), 400, 200)]), 'vur', 'pop')])
L.scene('a bərabərdir 5 olsun. Dəyişənin yerinə 5 yazırıq: 3 vur 5 üstəgəl 4.', [(L.layer([(label('a = 5', 40, RED), 400, 290)]), 'bərabərdir', 'pop'), (L.layer([line('3 · 5 + 4', 380, 60, BLUE)]), 'yazırıq', 'pop')], keep=True)
L.scene('15 üstəgəl 4 bərabərdir 19.', [(L.layer([line('= 15 + 4 = 19', 480, 60, GREEN)]), '15', 'pop')], keep=True)
fin(L); L.save()

# 225 Sadələşdirmə
L = Lesson(B, 225)
L.scene('Eyni hərf hissəsi olan toplananlar oxşardır: 3x üstəgəl 5x.', [(L.layer([line('3x + 5x', 100, 72)]), 0.03, 'pop'), (L.layer([(box(44, 44, BLUE, (200, 225, 255)), 150 + i * 52, 210) for i in range(3)] + [(box(44, 44, GREEN, (200, 240, 200)), 330 + i * 52, 210) for i in range(5)]), 'oxşardır', 'pop')])
L.scene('Əmsalları toplayırıq: 3 üstəgəl 5 bərabərdir 8. Cavab 8x.', [(L.layer([line('3x + 5x = 8x', 320, 64, GREEN)]), 'Əmsalları', 'pop')], keep=True)
L.scene('Mötərizəni açmaq üçün 4-ü hər toplanana vururuq: 4 vur, mötərizədə x üstəgəl 3, bərabərdir 4x üstəgəl 12.', [(L.layer([line('4(x + 3) = 4x + 12', 460, 60, PURPLE)]), 'Mötərizəni', 'pop')], keep=True)
fin(L); L.save()

# 226 Tənlik
L = Lesson(B, 226)
L.scene('3x üstəgəl 5 bərabərdir 26. Tənliyi doğru edən ədəd onun köküdür.', [(L.layer([line('3x + 5 = 26', 90, 70)]), 0.03, 'pop')])
L.scene('3x bərabərdir 26 çıx 5, yəni 21. x bərabərdir 21 böl 3, yəni 7.', [(L.layer([line('3x = 26 − 5 = 21', 210, 54, BLUE)]), '3x bərabərdir', 'pop'), (L.layer([line('x = 21 : 3 = 7', 300, 54, GREEN)]), 'x bərabərdir', 'pop')], keep=True)
L.scene('Yoxlama: 3 vur 7 üstəgəl 5 bərabərdir 26.', [(L.layer([line('3 · 7 + 5 = 26 ✓', 440, 56, GREEN)]), 'Yoxlama', 'pop')], keep=True)
fin(L); L.save()

# 227 Tənlik qurmaqla məsələ həlli
L = Lesson(B, 227)
L.scene('Bir ədədin 3 mislinə 12 əlavə etdikdə 45 alınır. Naməlum ədədi x ilə işarə edirik.', [(L.layer([(box(70, 70, PURPLE, (230, 210, 250)), 300 + i * 85, 130) for i in range(3)] + [(T('x', 40, PURPLE), 300 + i * 85, 130) for i in range(3)] + [(T('+ 12', 50, ORANGE), 600, 130)]), '3 mislinə', 'pop')])
L.scene('Tənlik: 3x üstəgəl 12 bərabərdir 45.', [(L.layer([line('3x + 12 = 45', 280, 64)]), 'Tənlik', 'pop')], keep=True)
L.scene('3x bərabərdir 33, x bərabərdir 11.', [(L.layer([line('3x = 33,   x = 11', 420, 58, GREEN)]), '3x', 'pop')], keep=True)
fin(L); L.save()

# 228 Bərabərsizliklər
L = Lesson(B, 228)
nl, X = nline(0, 10, y=250, size=28)
L.scene('x böyükdür 5. Bu bərabərsizliyin həlləri 5-dən böyük ədədlərdir.', [(L.layer([line('x > 5', 90, 70)]), 0.03, 'pop'), (L.layer([(nl, 400, 300)]), 'həlləri', 'fade'), (L.layer([(ring(34, 34, RED), X(5), 250)] + [(dot(GREEN, 12), X(v), 250) for v in range(6, 11)]), 'böyük ədədlərdir', 'pop')])
L.scene('5 özü həll deyil.', [(L.layer([(label('5 – həll deyil', 34, RED), X(5), 350)]), '5 özü', 'pop')], keep=True)
L.scene('Kiçik və ya bərabər, böyük və ya bərabər işarələri də var.', [(L.layer([line('≤   ≥', 470, 70, PURPLE)]), 'Kiçik', 'pop')], keep=True)
fin(L); L.save()

# 229 Asılı dəyişənlər
L = Lesson(B, 229)
L.scene('y bərabərdir 10x. Burada x asılı olmayan dəyişəndir.', [(L.layer([line('y = 10x', 100, 72)]), 0.03, 'pop'), (L.layer([(label('x – asılı olmayan', 30, BLUE), 250, 200), (label('y – x-dən asılı', 30, GREEN), 560, 200)]), 'asılı olmayan', 'pop')])
L.scene('x bərabərdir 3 olanda y bərabərdir 30.', [(L.layer([line('x = 3  →  y = 10 · 3 = 30', 320, 50, INK)]), 'x bərabərdir', 'pop')], keep=True)
L.scene('Gedilən yol sürətdən və zamandan asılıdır: S bərabərdir v vur t.', [(L.layer([line('S = v · t', 460, 64, PURPLE)]), 'yol', 'pop')], keep=True)
fin(L); L.save()

# 230 Konqruyent bucaqlar, tənbölən


def bisector(cx=300, cy=470, r=220):
    im, d = canvas()
    for a, col in ((0, PURPLE), (80, PURPLE), (40, GREEN)):
        t = math.radians(a)
        d.line([(cx, cy), (cx + r * math.cos(t), cy - r * math.sin(t))], fill=col + (255,), width=6)
    d.arc([cx - 50, cy - 50, cx + 50, cy + 50], -40, 0, fill=ORANGE + (255,), width=4)
    d.arc([cx - 62, cy - 62, cx + 62, cy + 62], -80, -40, fill=ORANGE + (255,), width=4)
    for a in (20, 60):
        t = math.radians(a)
        d.text((cx + 95 * math.cos(t), cy - 95 * math.sin(t)), '40°', font=font(26), fill=ORANGE + (255,), anchor='mm')
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=INK + (255,))
    return im


L = Lesson(B, 230)
L.scene('Dərəcə ölçüləri bərabər olan bucaqlar konqruyentdir.', [(L.layer([ang(50, 120, 230, 120, BLUE, 0, RED, '50°'), ang(50, 470, 230, 120, BLUE, 30, RED, '50°')]), 'bərabər', 'pop')])
L.scene('80°-li bucaq çəkək.', [(L.layer([ang(80, 300, 470, 220, PURPLE, 0, RED, '80°')]), '80', 'pop')])
L.scene('Tənbölən onu 40°-li iki bucağa bölür.', [(L.layer([(bisector(), 400, 300)]), 'Tənbölən', 'fade'), (L.layer([(label('tənbölən', 34, GREEN), 600, 260)]), 'Tənbölən', 'pop')])
fin(L); L.save()

# 231 Qonşu və qarşılıqlı bucaqlar
L = Lesson(B, 231)


def adj():
    im, d = canvas()
    d.line([(100, 260), (700, 260)], fill=BLUE + (255,), width=6)
    t = math.radians(60)
    d.line([(400, 260), (400 + 200 * math.cos(t), 260 - 200 * math.sin(t))], fill=BLUE + (255,), width=6)
    d.arc([360, 220, 440, 300], -60, 0, fill=RED + (255,), width=4)
    d.arc([350, 210, 450, 310], -180, -60, fill=GREEN + (255,), width=4)
    d.text((475, 225), '60°', font=font(28), fill=RED + (255,), anchor='mm')
    d.text((340, 200), '120°', font=font(28), fill=GREEN + (255,), anchor='mm')
    return im


def vert():
    im, d = canvas()
    for a in (30, 150):
        t = math.radians(a)
        d.line([(400 - 220 * math.cos(t), 420 + 220 * math.sin(t)), (400 + 220 * math.cos(t), 420 - 220 * math.sin(t))], fill=PURPLE + (255,), width=6)
    d.arc([350, 370, 450, 470], -150, -30, fill=RED + (255,), width=5)
    d.arc([350, 370, 450, 470], 30, 150, fill=RED + (255,), width=5)
    return im


L.scene('Bir tərəfi ortaq, digər tərəfləri düz xətt olan bucaqlar qonşudur. Onların cəmi 180°-dir.', [(L.layer([(adj(), 400, 300)]), 0.03, 'pop'), (L.layer([line('60° + 120° = 180°', 70, 44, INK)]), 'cəmi', 'pop')])
L.scene('İki düz xətt kəsişəndə qarşı-qarşıya duran bucaqlar qarşılıqlıdır.', [(L.layer([(vert(), 400, 300)]), 'kəsişəndə', 'pop')])
L.scene('Qarşılıqlı bucaqlar bərabərdir.', [(L.layer([(vert(), 400, 300), (label('bərabərdir', 36, RED), 400, 200)]), 0.0, 'fade')])
fin(L); L.save()

# 232 Düzbucaqlı üçbucağın sahəsi
L = Lesson(B, 232)
cell = 50
x0, y0 = 250, 350
R = [(x0, y0 - 4 * cell), (x0 + 6 * cell, y0 - 4 * cell), (x0 + 6 * cell, y0), (x0, y0)]
L.scene('Düzbucaqlının tərəfləri 6 sm və 4 sm-dir. Sahəsi 24 sm².', [(L.layer([poly_im(R)]), 0.03, 'fade'), (L.layer([(T('6 sm', 32, RED), 400, y0 + 30), (T('4 sm', 32, RED), x0 - 50, y0 - 2 * cell)]), '6 sm', 'pop')])
L.scene('Diaqonal onu iki bərabər düzbucaqlı üçbucağa bölür.', [(L.layer([poly_im([R[0], R[2], R[3]], (255, 220, 170), ORANGE)]), 'Diaqonal', 'fade')], keep=True)
L.scene('Üçbucağın sahəsi katetlərin hasilinin yarısıdır: 6 vur 4 böl 2 bərabərdir 12 sm².', [(L.layer([line('S = 6 · 4 : 2 = 12 sm²', 470, 52, GREEN)]), 'hasilinin', 'pop')], keep=True)
fin(L); L.save()

# 233 Mürəkkəb fiqurlar


def lshape(split=False):
    im, d = canvas()
    c = 45
    ox, oy = 220, 110
    pts = [(ox, oy), (ox + 4 * c, oy), (ox + 4 * c, oy + 3 * c), (ox + 8 * c, oy + 3 * c), (ox + 8 * c, oy + 6 * c), (ox, oy + 6 * c)]
    d.polygon(pts, fill=(220, 235, 255, 255), outline=BLUE + (255,), width=5)
    if split:
        d.rectangle([ox, oy, ox + 4 * c, oy + 6 * c], fill=(200, 230, 200, 255), outline=GREEN + (255,), width=5)
        d.rectangle([ox + 4 * c, oy + 3 * c, ox + 8 * c, oy + 6 * c], fill=(255, 220, 170, 255), outline=ORANGE + (255,), width=5)
        d.text((ox + 2 * c, oy + 3 * c), '4·6', font=font(34), fill=GREEN + (255,), anchor='mm')
        d.text((ox + 6 * c, oy + 4.5 * c), '4·3', font=font(34), fill=ORANGE + (255,), anchor='mm')
    return im


L = Lesson(B, 233)
L.scene('Mürəkkəb fiqurun sahəsini tapaq.', [(L.layer([(lshape(), 400, 300)]), 0.03, 'fade')])
L.scene('Onu düzbucaqlılara bölürük: 4 vur 6 və 4 vur 3.', [(L.layer([(lshape(True), 400, 300)]), 'bölürük', 'fade')])
L.scene('Hissələrin sahələrini toplayırıq: 24 üstəgəl 12 bərabərdir 36.', [(L.layer([(lshape(True), 400, 300)]), 0.0, 'fade'), (L.layer([line('24 + 12 = 36', 520, 56, INK)]), 'toplayırıq', 'pop')])
fin(L); L.save()

# 234 Paralel və perpendikulyar
L = Lesson(B, 234)


def pp(kind):
    im, d = canvas()
    if kind == 'par':
        d.line([(80, 120), (340, 120)], fill=GREEN + (255,), width=6)
        d.line([(80, 200), (340, 200)], fill=GREEN + (255,), width=6)
        d.text((360, 120), 'a', font=font(30), fill=GREEN + (255,), anchor='lm')
        d.text((360, 200), 'b', font=font(30), fill=GREEN + (255,), anchor='lm')
    else:
        d.line([(470, 160), (720, 160)], fill=PURPLE + (255,), width=6)
        d.line([(595, 40), (595, 280)], fill=PURPLE + (255,), width=6)
        d.rectangle([595, 132, 623, 160], outline=RED + (255,), width=4)
    return im


L.scene('Kəsişməyən düz xətlər paraleldir: a paraleldir b-yə.', [(L.layer([(pp('par'), 400, 300)]), 'Kəsişməyən', 'pop'), (L.layer([line('a ∥ b', 300, 50, GREEN, 210)]), 'paraleldir b', 'pop')])
L.scene('Düz bucaq altında kəsişən düz xətlər perpendikulyardır.', [(L.layer([(pp('perp'), 400, 300)]), 'Düz bucaq', 'pop'), (L.layer([line('a ⊥ b', 330, 50, PURPLE, 595)]), 'perpendikulyardır', 'pop')], keep=True)
L.scene('Düzbucaqlının qarşı tərəfləri paralel, qonşu tərəfləri perpendikulyardır.', [(L.layer([poly_im([(250, 400), (550, 400), (550, 540), (250, 540)], (220, 235, 255), BLUE)]), 'Düzbucaqlının', 'fade'), (L.layer([(label('∥', 30, GREEN), 400, 400), (label('∥', 30, GREEN), 400, 540), (label('⊥', 30, PURPLE), 550, 400)]), 'paralel', 'pop')], keep=True)
fin(L); L.save()

# 235 Üçbucaqların növləri
L = Lesson(B, 235)
T1 = [(60, 260), (240, 260), (130, 100)]
T2 = [(330, 260), (480, 260), (330, 110)]
T3 = [(550, 260), (760, 260), (600, 190)]
L.scene('Bucaqlarına görə: itibucaqlı, düzbucaqlı və korbucaqlı.', [(L.layer([poly_im(T1, (220, 235, 255), BLUE), (T('itibucaqlı', 26, BLUE), 150, 295)]), 'itibucaqlı', 'pop'), (L.layer([poly_im(T2, (255, 220, 220), RED, extra=lambda d: d.rectangle([330, 234, 356, 260], outline=RED + (255,), width=4)), (T('düzbucaqlı', 26, RED), 405, 295)]), 'düzbucaqlı', 'pop'), (L.layer([poly_im(T3, (230, 210, 250), PURPLE), (T('korbucaqlı', 26, PURPLE), 655, 295)]), 'korbucaqlı', 'pop')])
L.scene('Tərəflərinə görə: bərabərtərəfli, bərabəryanlı və müxtəliftərəfli.', [(L.layer([poly_im([(80, 480), (220, 480), (150, 359)], (200, 230, 255), BLUE), (T('bərabərtərəfli', 24, BLUE), 150, 515)]), 'bərabərtərəfli', 'pop'), (L.layer([poly_im([(340, 480), (460, 480), (400, 330)], (200, 240, 200), GREEN), (T('bərabəryanlı', 24, GREEN), 400, 515)]), 'bərabəryanlı', 'pop'), (L.layer([poly_im([(560, 480), (760, 480), (610, 380)], (255, 225, 180), ORANGE), (T('müxtəliftərəfli', 24, ORANGE), 655, 515)]), 'müxtəliftərəfli', 'pop')], keep=True)
fin(L); L.save()

# 236 Kub və kuboidin səthi
L = Lesson(B, 236)
L.scene('Kubun 6 bərabər kvadrat üzü var: səthinin sahəsi 6 a kvadrat.', [(L.layer([(cube3(200, 200, 140, 50), 400, 300)]), 0.03, 'pop'), (L.layer([line('S = 6a²', 200, 56, GREEN, 560)]), 'səthinin', 'pop')])
L.scene('Kuboidin qarşı üzləri bərabərdir: S bərabərdir 2, mötərizədə ab üstəgəl bc üstəgəl ac.', [(L.layer([line('S = 2(ab + bc + ac)', 370, 52, ORANGE)]), 'Kuboidin', 'pop')], keep=True)
L.scene('Ölçüləri 4, 3, 2 sm olan kuboid: 2 vur, 12 üstəgəl 6 üstəgəl 8, bərabərdir 52 sm².', [(L.layer([line('2(12 + 6 + 8) = 52 sm²', 470, 50, INK)]), 'Ölçüləri', 'pop')], keep=True)
fin(L); L.save()

# 237 Üçbucaqlı prizma


def dashed(d, p, q, col=INK, w=3, n=16):
    for k in range(0, n, 2):
        d.line([(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n), (p[0] + (q[0] - p[0]) * (k + 1) / n, p[1] + (q[1] - p[1]) * (k + 1) / n)], fill=col + (255,), width=w)


def prism():
    im, d = canvas()
    A, Bp, Cp = (170, 400), (350, 400), (170, 230)
    o = (240, -80)
    A2, B2, C2 = [(p[0] + o[0], p[1] + o[1]) for p in (A, Bp, Cp)]
    d.polygon([Bp, B2, C2, Cp], fill=(210, 230, 255, 255), outline=INK + (255,), width=4)
    d.polygon([A, Bp, Cp], fill=(255, 210, 170, 255), outline=ORANGE + (255,), width=5)
    dashed(d, A, A2, GREY)
    dashed(d, A2, B2, GREY)
    dashed(d, A2, C2, GREY)
    d.rectangle([A[0], A[1] - 24, A[0] + 24, A[1]], outline=RED + (255,), width=3)
    return im


L = Lesson(B, 237)
L.scene('Oturacağı düzbucaqlı üçbucaq olan düz prizma.', [(L.layer([(prism(), 400, 300)]), 0.03, 'pop')])
L.scene('Onun 2 üçbucaq oturacağı və 3 düzbucaqlı yan üzü var.', [(L.layer([(label('2 oturacaq', 32, ORANGE), 640, 120), (label('3 yan üz', 32, BLUE), 640, 190)]), '2 üçbucaq', 'pop')], keep=True)
L.scene('Səthin sahəsi: 2 vur oturacağın sahəsi üstəgəl perimetr vur hündürlük.', [(L.layer([line('S = 2 · S otur. + P · h', 460, 48, INK)]), 'Səthin', 'pop')], keep=True)
fin(L); L.save()

# 238 Düz prizmanın həcmi
L = Lesson(B, 238)
L.scene('Düz prizmanın həcmi oturacağın sahəsi ilə hündürlüyün hasilidir: V bərabərdir S vur h.', [(L.layer([line('V = S · h', 80, 60)]), 'həcmi', 'pop')])
L.scene('Ölçüləri 5, 4, 3 sm olan kuboid.', [(L.layer([(box3(5, 4, 3, 36, 330, 380), 400, 300)]), 'kuboid', 'fade')], keep=True)
L.scene('V bərabərdir 5 vur 4 vur 3, yəni 60 sm³.', [(L.layer([line('V = 5 · 4 · 3 = 60 sm³', 520, 48, GREEN)]), 'V bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 239 Sahə vahidləri
L = Lesson(B, 239)
L.scene('1 m² 100 dm²-dir, 1 dm² 100 sm²-dir.', [(L.layer([(label('1 m² = 100 dm²', 42, BLUE), 400, 90)]), '1 m²', 'pop'), (L.layer([(label('1 dm² = 100 sm²', 42, GREEN), 400, 170)]), '1 dm²', 'pop')])
L.scene('Deməli, 1 m² 10000 sm²-dir.', [(L.layer([(label('1 m² = 10 000 sm²', 42, PURPLE), 400, 250)]), 'Deməli', 'pop')], keep=True)
L.scene('Torpaq sahələri ar və hektarla ölçülür: 1 ar 100 m², 1 hektar 10000 m².', [(L.layer([(E('🌾', 70), 140, 400)]), 'Torpaq', 'pop'), (L.layer([(label('1 ar = 100 m²', 40, ORANGE), 450, 370)]), '1 ar', 'pop'), (L.layer([(label('1 ha = 10 000 m²', 40, RED), 450, 450)]), '1 hektar', 'pop')], keep=True)
fin(L); L.save()

# 240 Həcm vahidləri
L = Lesson(B, 240)
L.scene('1 dm³ 1000 sm³-dir. 1 m³ 1000 dm³-dir.', [(L.layer([(label('1 dm³ = 1000 sm³', 42, BLUE), 400, 100)]), '1 dm³', 'pop'), (L.layer([(label('1 m³ = 1000 dm³', 42, GREEN), 400, 190)]), '1 m³', 'pop')])
L.scene('Mayelərin həcmi litrlə ölçülür: 1 litr 1 dm³-dir.', [(L.layer([(E('🧃', 80), 200, 330), (label('1 l = 1 dm³', 44, ORANGE), 450, 330)]), 'litrlə', 'pop')], keep=True)
L.scene('1 litr 1000 ml-dir.', [(L.layer([(label('1 l = 1000 ml', 44, RED), 450, 430)]), '1000', 'pop')], keep=True)
fin(L); L.save()

# 241 Ədədi orta
L = Lesson(B, 241)
L.scene('4, 6 və 8 ədədlərinin ədədi ortasını tapaq.', [(L.layer([(bar(n * 30, 70, c), 250 + i * 150, 420 - n * 15) for i, (n, c) in enumerate([(4, BLUE), (6, GREEN), (8, ORANGE)])]), 0.03, 'fly'), (L.layer([(T(str(n), 40, INK), 250 + i * 150, 450) for i, n in enumerate([4, 6, 8])]), '4, 6', 'pop')])
L.scene('Cəmini ədədlərin sayına bölürük: 4 üstəgəl 6 üstəgəl 8, böl 3, bərabərdir 6.', [(L.layer([line('(4 + 6 + 8) : 3 = 6', 100, 52)]), 'Cəmini', 'pop')], keep=True)
L.scene('Sütunları bərabərləşdirsək, hər biri 6 olar.', [(L.layer([(bar(180, 70, PURPLE), 250 + i * 150, 330) for i in range(3)]), 'bərabərləşdirsək', 'fade')])
fin(L); L.save()

# 242 Dairəvi diaqram


def pchart(parts, r=150):
    im = Image.new('RGBA', (2 * r + 10, 2 * r + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    a = -90
    for f, col in parts:
        d.pieslice([5, 5, 5 + 2 * r, 5 + 2 * r], a, a + 360 * f, fill=col + (255,), outline=(255, 255, 255, 255), width=4)
        a += 360 * f
    return im


L = Lesson(B, 242)
L.scene('Bütün dairə 100%-dir.', [(L.layer([(pchart([(1, (200, 200, 200))]), 260, 300)]), 0.03, 'pop'), (L.layer([(label('100% = 360°', 40, INK), 600, 120)]), '100', 'pop')])
L.scene('Yarısı 50%, dörddə biri 25%-dir.', [(L.layer([(pchart([(0.5, GREEN), (0.25, BLUE), (0.25, ORANGE)]), 260, 300)]), 'Yarısı', 'fade'), (L.layer([(label('50% → 180°', 36, GREEN), 600, 230), (label('25% → 90°', 36, BLUE), 600, 300)]), 'dörddə', 'pop')], keep=True)
L.scene('1% 3,6°-yə uyğundur.', [(L.layer([(label('1% = 3,6°', 40, RED), 600, 400)]), '1%', 'pop')], keep=True)
fin(L); L.save()

# 243 Məlumatların təsviri
L = Lesson(B, 243)
L.scene('Sütunlu diaqram kəmiyyətləri müqayisə etmək üçün əlverişlidir.', [(L.layer([(bar(h, 40, c), 90 + i * 55, 260 - h / 2) for i, (h, c) in enumerate([(120, BLUE), (80, GREEN), (150, ORANGE)])] + [(T('müqayisə', 26, INK), 145, 290)]), 'Sütunlu', 'fly')])
L.scene('Xətti diaqram dəyişməni göstərir.', [(L.layer([arrow(310, 240, 380, 180, PURPLE), arrow(380, 180, 450, 200, PURPLE), (T('dəyişmə', 26, INK), 380, 290)]), 'Xətti', 'pop')], keep=True)
L.scene('Dairəvi diaqram bütövün hissələrini göstərir.', [(L.layer([(pchart([(0.5, GREEN), (0.3, BLUE), (0.2, ORANGE)], 80), 630, 190), (T('hissələr', 26, INK), 630, 290)]), 'Dairəvi', 'pop')], keep=True)
fin(L); L.save()
