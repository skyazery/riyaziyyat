"""6-2 kitabının qısa video dərsləri (mövzu 267–289). Run: python3 tools/lessons62.py"""
from lessons import *

B = '6-2'
E = em


def line(s, y, size=54, color=INK, x=400):
    return (T(s, size, color), x, y)


def venn(a_items, b_items, both, la='A', lb='B', hl=None):
    im, d = canvas()
    ca, cb, r = (310, 300), (490, 300), 170
    fills = {'A': (200, 225, 255, 160), 'B': (255, 220, 180, 160)}
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    if hl in ('A', 'U'):
        od.ellipse([ca[0] - r, ca[1] - r, ca[0] + r, ca[1] + r], fill=fills['A'])
    if hl in ('B', 'U'):
        od.ellipse([cb[0] - r, cb[1] - r, cb[0] + r, cb[1] + r], fill=fills['B'])
    if hl == 'I':
        m1 = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m1).ellipse([ca[0] - r, ca[1] - r, ca[0] + r, ca[1] + r], fill=255)
        m2 = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m2).ellipse([cb[0] - r, cb[1] - r, cb[0] + r, cb[1] + r], fill=255)
        from PIL import ImageChops
        m = ImageChops.multiply(m1, m2)
        od.bitmap((0, 0), m, fill=(200, 240, 200, 220))
    im.alpha_composite(ov)
    d = ImageDraw.Draw(im)
    d.ellipse([ca[0] - r, ca[1] - r, ca[0] + r, ca[1] + r], outline=BLUE + (255,), width=5)
    d.ellipse([cb[0] - r, cb[1] - r, cb[0] + r, cb[1] + r], outline=ORANGE + (255,), width=5)
    d.text((ca[0] - 120, ca[1] - 150), la, font=font(36), fill=BLUE + (255,), anchor='mm')
    d.text((cb[0] + 120, cb[1] - 150), lb, font=font(36), fill=ORANGE + (255,), anchor='mm')
    for i, v in enumerate(a_items):
        d.text((ca[0] - 70, ca[1] - 50 + i * 50), str(v), font=font(34), fill=INK + (255,), anchor='mm')
    for i, v in enumerate(both):
        d.text((400, ca[1] - 25 + i * 50), str(v), font=font(34), fill=INK + (255,), anchor='mm')
    for i, v in enumerate(b_items):
        d.text((cb[0] + 70, cb[1] - 50 + i * 50), str(v), font=font(34), fill=INK + (255,), anchor='mm')
    return im


# 267 Çoxluq
L = Lesson(B, 267)
L.scene('Müəyyən əlamətə görə birləşdirilmiş obyektlər çoxluqdur: A bərabərdir 2, 4, 6, 8.', [(L.layer([line('A = {2, 4, 6, 8}', 110, 66)]), 'çoxluqdur', 'pop')])
L.scene('4 A çoxluğunun elementidir.', [(L.layer([line('4 ∈ A', 260, 64, GREEN)]), 'elementidir', 'pop')], keep=True)
L.scene('Heç bir elementi olmayan çoxluq boş çoxluqdur.', [(L.layer([line('{ }  –  boş çoxluq', 420, 54, GREY)]), 'boş', 'pop')], keep=True)
fin(L); L.save()

# 268 Əməllər
L = Lesson(B, 268)
L.scene('A bərabərdir 1, 2, 3, 4. B bərabərdir 3, 4, 5.', [(L.layer([(venn([1, 2], [5], [3, 4]), 400, 320)]), 0.05, 'fade')])
L.scene('Ortaq elementlər kəsişmədir: 3 və 4.', [(L.layer([(venn([1, 2], [5], [3, 4], hl='I'), 400, 320)]), 'kəsişmədir', 'fade'), (L.layer([(label('A ∩ B = {3, 4}', 36, GREEN), 400, 60)]), 'kəsişmədir', 'pop')])
L.scene('Bütün elementlər birləşmədir: 1, 2, 3, 4, 5.', [(L.layer([(venn([1, 2], [5], [3, 4], hl='U'), 400, 320)]), 'birləşmədir', 'fade'), (L.layer([(label('A ∪ B = {1, 2, 3, 4, 5}', 36, PURPLE), 400, 60)]), 'birləşmədir', 'pop')])
fin(L); L.save()

# 269 Eyler-Venn
L = Lesson(B, 269)
L.scene('Futbol oynayan 17, şahmat oynayan 13 şagird var. 5-i hər ikisini oynayır.', [(L.layer([(venn([12], [8], [5], 'futbol 17', 'şahmat 13'), 400, 320)]), 0.05, 'fade')])
L.scene('Ortaq hissə kəsişmədir: 5 şagird.', [(L.layer([(venn([12], [8], [5], 'futbol 17', 'şahmat 13', hl='I'), 400, 320)]), 'Ortaq', 'fade')])
L.scene('Cəmi: 17 üstəgəl 13 çıx 5 bərabərdir 25 şagird.', [(L.layer([(venn([12], [8], [5], 'futbol 17', 'şahmat 13', hl='I'), 400, 320)]), 0.0, 'fade'), (L.layer([(label('17 + 13 − 5 = 25', 40, INK), 400, 50)]), 'Cəmi', 'pop')])
fin(L); L.save()

# 270 Dəyişəni olan ifadələr
L = Lesson(B, 270)
L.scene('Dəyişənin qiyməti mənfi ədəd də ola bilər: a bərabərdir mənfi 2.', [(L.layer([line('3a + 10', 100, 70)]), 0.03, 'pop'), (L.layer([(label('a = −2', 40, RED), 400, 200)]), 'a bərabərdir', 'pop')])
L.scene('3 vur mənfi 2 üstəgəl 10.', [(L.layer([line('3 · (−2) + 10', 320, 60, BLUE)]), '3 vur', 'pop')], keep=True)
L.scene('Mənfi 6 üstəgəl 10 bərabərdir 4.', [(L.layer([line('= −6 + 10 = 4', 440, 60, GREEN)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 271 Mötərizələrin açılması
L = Lesson(B, 271)
L.scene('Mötərizə qarşısında müsbət ədəd varsa, işarələr dəyişmir: 3x üstəgəl 12.', [(L.layer([line('3(x + 4) = 3x + 12', 110, 58, GREEN)]), 'müsbət', 'pop')])
L.scene('Mənfi işarə varsa, işarələr əksinə dəyişir: mənfi x üstəgəl 7.', [(L.layer([line('−(x − 7) = −x + 7', 260, 58, RED)]), 'Mənfi', 'pop')], keep=True)
L.scene('Mənfi 2, mötərizədə a çıx 5, bərabərdir mənfi 2a üstəgəl 10.', [(L.layer([line('−2(a − 5) = −2a + 10', 410, 58, RED)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 272 Sadələşdirmə
L = Lesson(B, 272)
L.scene('4, mötərizədə 2a çıx 1, çıx 3, mötərizədə a çıx 2.', [(L.layer([line('4(2a − 1) − 3(a − 2)', 100, 58)]), 0.03, 'pop')])
L.scene('Mötərizələri açırıq: 8a çıx 4 çıx 3a üstəgəl 6.', [(L.layer([line('= 8a − 4 − 3a + 6', 230, 56, BLUE)]), 'açırıq', 'pop')], keep=True)
L.scene('Oxşar toplananları toplayırıq: 5a üstəgəl 2.', [(L.layer([line('= 5a + 2', 370, 64, GREEN)]), 'Oxşar', 'pop')], keep=True)
fin(L); L.save()

# 273 Tənliklər
L = Lesson(B, 273)
L.scene('5x üstəgəl 4 bərabərdir 2x üstəgəl 19.', [(L.layer([line('5x + 4 = 2x + 19', 90, 62)]), 0.03, 'pop')])
L.scene('Toplananı o biri tərəfə keçirəndə işarəsini dəyişirik: 5x çıx 2x bərabərdir 19 çıx 4.', [(L.layer([line('5x − 2x = 19 − 4', 210, 56, BLUE)]), 'keçirəndə', 'pop')], keep=True)
L.scene('3x bərabərdir 15, x bərabərdir 5.', [(L.layer([line('3x = 15', 330, 56)]), '3x', 'pop'), (L.layer([line('x = 5', 440, 64, GREEN)]), 'x bərabərdir 5', 'pop')], keep=True)
fin(L); L.save()

# 274 Məsələ həlli
L = Lesson(B, 274)
L.scene('İki ədədin cəmi 64-dür. Biri digərindən 12 çoxdur.', [(L.layer([(box(160, 60, BLUE, (200, 225, 255)), 300, 120), (T('x', 34, BLUE), 300, 120), (box(220, 60, ORANGE, (255, 225, 180)), 330, 200), (T('x + 12', 30, ORANGE), 330, 200), (T('= 64', 44, INK), 560, 160)]), 0.05, 'pop')])
L.scene('Tənlik: x üstəgəl, mötərizədə x üstəgəl 12, bərabərdir 64.', [(L.layer([line('x + (x + 12) = 64', 320, 56)]), 'Tənlik', 'pop')], keep=True)
L.scene('2x bərabərdir 52, x bərabərdir 26. O biri ədəd 38-dir.', [(L.layer([line('2x = 52,  x = 26', 430, 52, GREEN)]), '2x', 'pop'), (L.layer([(label('26 və 38', 36, GREEN), 400, 520)]), 'O biri', 'pop')], keep=True)
fin(L); L.save()

# 275 Bərabərsizliklər
L = Lesson(B, 275)
L.scene('x üstəgəl 5 böyükdür 9. Tənlik kimi həll edirik: x böyükdür 4.', [(L.layer([line('x + 5 > 9  →  x > 4', 90, 54)]), 'həll', 'pop')])
nl, X = nline(0, 9, y=230, size=26)
L.scene('Həllər 4-dən böyük ədədlərdir. Ən kiçik tam həll 5-dir.', [(L.layer([(nl, 400, 300)]), 0.03, 'fade'), (L.layer([(ring(34, 34, RED), X(4), 230)] + [(dot(GREEN, 11), X(v), 230) for v in range(5, 10)]), 'böyük', 'pop'), (L.layer([(ring(60, 60, GREEN), X(5), 230)]), 'Ən kiçik', 'pop')], keep=True)
nl2, X2 = nline(-4, 4, y=430, size=26)
L.scene('Mənfi 3 kiçikdir x kiçikdir 2: tam həllər mənfi 2, mənfi 1, 0 və 1-dir.', [(L.layer([(nl2, 400, 300)]), 0.03, 'fade'), (L.layer([(dot(GREEN, 11), X2(v), 430) for v in (-2, -1, 0, 1)] + [(ring(34, 34, RED), X2(-3), 430), (ring(34, 34, RED), X2(2), 430)]), 'tam həllər', 'pop'), (L.layer([line('−3 < x < 2', 350, 44, PURPLE)]), 'Mənfi 3', 'pop')], keep=True)
fin(L); L.save()

# 276 Median, tənbölən, hündürlük


def tri3(kind):
    im, d = canvas()
    A, Bp, Cp = (180, 470), (640, 470), (300, 140)
    d.polygon([A, Bp, Cp], fill=(230, 240, 255, 255), outline=BLUE + (255,), width=5)
    for p, n in ((A, 'A'), (Bp, 'B'), (Cp, 'C')):
        d.text((p[0] + (-20 if n == 'A' else 20 if n == 'B' else 0), p[1] + (20 if n != 'C' else -22)), n, font=font(28), fill=INK + (255,), anchor='mm')
    if kind == 'median':
        M = ((A[0] + Bp[0]) / 2, A[1])
        d.line([Cp, M], fill=GREEN + (255,), width=5)
        for x in (A[0] + (M[0] - A[0]) / 2, M[0] + (Bp[0] - M[0]) / 2):
            d.line([(x, A[1] - 12), (x, A[1] + 12)], fill=GREEN + (255,), width=4)
    if kind == 'bis':
        a1 = math.atan2(A[1] - Cp[1], A[0] - Cp[0]); a2 = math.atan2(Bp[1] - Cp[1], Bp[0] - Cp[0])
        am = (a1 + a2) / 2
        # kəsişmə AB ilə
        t = (A[1] - Cp[1]) / math.sin(am)
        P = (Cp[0] + t * math.cos(am), A[1])
        d.line([Cp, P], fill=ORANGE + (255,), width=5)
        d.arc([Cp[0] - 50, Cp[1] - 50, Cp[0] + 50, Cp[1] + 50], math.degrees(am), math.degrees(a1), fill=RED + (255,), width=4)
        d.arc([Cp[0] - 60, Cp[1] - 60, Cp[0] + 60, Cp[1] + 60], math.degrees(a2), math.degrees(am), fill=RED + (255,), width=4)
    if kind == 'h':
        H_ = (Cp[0], A[1])
        d.line([Cp, H_], fill=PURPLE + (255,), width=5)
        d.rectangle([H_[0], H_[1] - 24, H_[0] + 24, H_[1]], outline=RED + (255,), width=3)
    return im


L = Lesson(B, 276)
L.scene('Təpəni qarşı tərəfin orta nöqtəsi ilə birləşdirən parça mediandır.', [(L.layer([(tri3('median'), 400, 300)]), 'orta', 'fade'), (L.layer([(label('median', 34, GREEN), 640, 120)]), 'mediandır', 'pop')])
L.scene('Təpədəki bucağı yarıya bölən parça tənböləndir.', [(L.layer([(tri3('bis'), 400, 300)]), 'yarıya', 'fade'), (L.layer([(label('tənbölən', 34, ORANGE), 640, 120)]), 'tənböləndir', 'pop')])
L.scene('Təpədən qarşı tərəfə çəkilən perpendikulyar hündürlükdür. Hər üçbucağın 3 medianı, 3 tənböləni, 3 hündürlüyü var.', [(L.layer([(tri3('h'), 400, 300)]), 'perpendikulyar', 'fade'), (L.layer([(label('hündürlük', 34, PURPLE), 640, 120)]), 'hündürlükdür', 'pop')])
fin(L); L.save()

# 277 Konqruyentlik


def tpair(mark):
    im, d = canvas()
    for ox in (0, 400):
        A, Bp, Cp = (60 + ox, 400), (330 + ox, 400), (140 + ox, 190)
        d.polygon([A, Bp, Cp], fill=(230, 240, 255, 255), outline=BLUE + (255,), width=5)
        if 'T1' in mark:
            d.line([(A[0] + Bp[0]) / 2, A[1] - 12, (A[0] + Bp[0]) / 2, A[1] + 12], fill=RED + (255,), width=5)
        if 'T2' in mark:
            mx, my = (A[0] + Cp[0]) / 2, (A[1] + Cp[1]) / 2
            for k in (-5, 5):
                d.line([mx - 12 + k, my - 4, mx + 12 + k, my + 4], fill=RED + (255,), width=4)
        if 'T3' in mark:
            mx, my = (Bp[0] + Cp[0]) / 2, (Bp[1] + Cp[1]) / 2
            for k in (-8, 0, 8):
                d.line([mx - 10 + k, my - 10, mx + 10 + k, my + 10], fill=RED + (255,), width=3)
        if 'B' in mark:
            d.arc([A[0] - 40, A[1] - 40, A[0] + 40, A[1] + 40], -69, 0, fill=GREEN + (255,), width=4)
        if 'B2' in mark:
            d.arc([Bp[0] - 40, Bp[1] - 40, Bp[0] + 40, Bp[1] + 40], 180, 218, fill=ORANGE + (255,), width=4)
    return im


L = Lesson(B, 277)
L.scene('İki tərəfi və onların arasındakı bucaq bərabərdirsə, üçbucaqlar konqruyentdir: TBT.', [(L.layer([(tpair({'T1', 'T2', 'B'}), 400, 300)]), 0.05, 'fade'), (L.layer([(label('TBT', 40, GREEN), 400, 90)]), 'TBT', 'pop')])
L.scene('Bir tərəfi və ona bitişik iki bucağı bərabərdirsə: BTB.', [(L.layer([(tpair({'T1', 'B', 'B2'}), 400, 300), (label('BTB', 40, ORANGE), 400, 90)]), 'BTB', 'fade')])
L.scene('Üç tərəfi bərabərdirsə: TTT.', [(L.layer([(tpair({'T1', 'T2', 'T3'}), 400, 300), (label('TTT', 40, RED), 400, 90)]), 'TTT', 'fade')])
fin(L); L.save()

# 278 Paralel düz xətlər


def parcut():
    im, d = canvas()
    d.line([(80, 200), (720, 200)], fill=BLUE + (255,), width=5)
    d.line([(80, 400), (720, 400)], fill=BLUE + (255,), width=5)
    d.line([(250, 540), (550, 60)], fill=PURPLE + (255,), width=5)
    return im


P1 = (250 + (550 - 250) * (540 - 200) / 480, 200)
P2 = (250 + (550 - 250) * (540 - 400) / 480, 400)
L = Lesson(B, 278)
L.scene('İki paralel düz xətti üçüncü düz xətt kəsir.', [(L.layer([(parcut(), 400, 300)]), 0.05, 'fade')])
L.scene('Uyğun bucaqlar bərabərdir. Daxili çarpaz bucaqlar da bərabərdir.', [(L.layer([(T('1', 30, RED), P1[0] + 40, P1[1] - 22), (T('5', 30, RED), P2[0] + 40, P2[1] - 22)]), 'Uyğun', 'pop'), (L.layer([(T('3', 30, GREEN), P1[0] - 40, P1[1] + 24)]), 'çarpaz', 'pop'), (L.layer([(label('∠1 = ∠5,  ∠3 = ∠5', 30, INK), 190, 60)]), 'bərabərdir', 'pop')], keep=True)
L.scene('Birtərəfli daxili bucaqların cəmi 180°-dir.', [(L.layer([(T('4', 30, ORANGE), P1[0] + 40, P1[1] + 24), (label('∠4 + ∠5 = 180°', 30, ORANGE), 610, 60)]), 'Birtərəfli', 'pop')], keep=True)
fin(L); L.save()

# 279 Bucaqların cəmi
L = Lesson(B, 279)
A, Bp, Cp = (150, 450), (650, 450), (330, 140)
L.scene('Hər üçbucağın bucaqlarının cəmi 180°-dir.', [(L.layer([(tri3(None), 400, 300)]), 0.05, 'fade'), (L.layer([(label('∠A + ∠B + ∠C = 180°', 36, INK), 400, 60)]), 'cəmi', 'pop')])
L.scene('İki bucaq 50° və 60°-dirsə, üçüncü bucaq 180° çıx 50° çıx 60°, yəni 70°-dir.', [(L.layer([line('180° − 50° − 60° = 70°', 520, 42, GREEN)]), 'üçüncü', 'pop')], keep=True)
L.scene('Bərabərtərəfli üçbucağın hər bucağı 60°-dir.', [(L.layer([(label('60° + 60° + 60° = 180°', 28, BLUE), 610, 230)]), 'Bərabərtərəfli', 'pop')], keep=True)
fin(L); L.save()

# 280 Üçbucağın qurulması
L = Lesson(B, 280)


def segs(lens, y, color, scale=40):
    im, d = canvas()
    x = 80
    for n in lens:
        d.line([(x, y), (x + n * scale, y)], fill=color + (255,), width=10)
        d.text((x + n * scale / 2, y - 26), str(n), font=font(26), fill=color + (255,), anchor='mm')
        x += n * scale + 30
    return im


L.scene('Üçbucağın hər tərəfi digər iki tərəfin cəmindən kiçikdir.', [(L.layer([(label('a < b + c', 44, PURPLE), 400, 90)]), 'kiçikdir', 'pop')])
L.scene('3, 4 və 8 sm-dən üçbucaq olmaz, çünki 3 üstəgəl 4 kiçikdir 8-dən.', [(L.layer([(segs([3, 4, 8], 230, RED), 400, 300)]), '3, 4', 'pop'), (L.layer([(label('3 + 4 < 8 ✗', 34, RED), 400, 290)]), 'çünki', 'pop')], keep=True)
L.scene('5, 6 və 10 sm-dən isə olar.', [(L.layer([(segs([5, 6, 10], 420, GREEN, 30), 400, 300)]), '5, 6', 'pop'), (L.layer([(label('5 + 6 > 10 ✓', 34, GREEN), 400, 480)]), 'olar', 'pop')], keep=True)
fin(L); L.save()

# 281 Üçbucağın sahəsi


def trih(show_h=True):
    im, d = canvas()
    A, Bp, Cp = (150, 420), (650, 420), (320, 120)
    d.polygon([A, Bp, Cp], fill=(230, 240, 255, 255), outline=BLUE + (255,), width=5)
    if show_h:
        d.line([Cp, (Cp[0], A[1])], fill=PURPLE + (255,), width=4)
        d.rectangle([Cp[0], A[1] - 22, Cp[0] + 22, A[1]], outline=RED + (255,), width=3)
    return im


L = Lesson(B, 281)
L.scene('Oturacaq 10 sm, hündürlük 6 sm.', [(L.layer([(trih(), 400, 300)]), 0.05, 'fade'), (L.layer([(T('a = 10 sm', 32, BLUE), 400, 455), (__import__('draw').frame(T('h = 6 sm', 32, PURPLE), 6, PURPLE, 3, 12, (255, 255, 255, 255)), 420, 345)]), 'Oturacaq', 'pop')])
L.scene('Üçbucağın sahəsi oturacaqla hündürlüyün hasilinin yarısıdır: S bərabərdir a vur h böl 2.', [(L.layer([line('S = a · h : 2', 60, 50, INK)]), 'S bərabərdir', 'pop')], keep=True)
L.scene('10 vur 6 böl 2 bərabərdir 30 sm².', [(L.layer([line('10 · 6 : 2 = 30 sm²', 530, 50, GREEN)]), '10 vur', 'pop')], keep=True)
fin(L); L.save()

# 282 Paraleloqram və romb
L = Lesson(B, 282)


def para():
    im, d = canvas()
    pts = [(120, 300), (420, 300), (500, 140), (200, 140)]
    d.polygon(pts, fill=(230, 240, 255, 255), outline=BLUE + (255,), width=5)
    d.line([(200, 140), (200, 300)], fill=PURPLE + (255,), width=4)
    d.text((270, 325), 'a', font=font(30), fill=BLUE + (255,), anchor='mm')
    d.text((180, 220), 'h', font=font(30), fill=PURPLE + (255,), anchor='mm')
    return im


def rhomb2():
    im, d = canvas()
    c = (560, 430)
    pts = [(c[0], c[1] - 110), (c[0] + 170, c[1]), (c[0], c[1] + 110), (c[0] - 170, c[1])]
    d.polygon(pts, fill=(255, 230, 200, 255), outline=ORANGE + (255,), width=5)
    d.line([pts[0], pts[2]], fill=RED + (255,), width=4)
    d.line([pts[1], pts[3]], fill=GREEN + (255,), width=4)
    d.text((c[0] + 22, c[1] - 50), 'd₂', font=font(26), fill=RED + (255,), anchor='mm')
    d.text((c[0] + 80, c[1] + 22), 'd₁', font=font(26), fill=GREEN + (255,), anchor='mm')
    return im


L.scene('Paraleloqramın sahəsi oturacaqla hündürlüyün hasilidir: S bərabərdir a vur h.', [(L.layer([(para(), 400, 300)]), 0.05, 'fade'), (L.layer([line('S = a · h', 220, 48, BLUE, 640)]), 'S bərabərdir', 'pop')])
L.scene('Rombun sahəsi diaqonalların hasilinin yarısıdır.', [(L.layer([(rhomb2(), 400, 300)]), 'Rombun', 'fade'), (L.layer([line('S = d₁ · d₂ : 2', 430, 40, ORANGE, 190)]), 'diaqonalların', 'pop')], keep=True)
fin(L); L.save()

# 283 Çevrə və dairə


def circ2(fill=False):
    im, d = canvas()
    c, r = (280, 300), 160
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(220, 235, 255, 255) if fill else None, outline=BLUE + (255,), width=6)
    d.line([c, (c[0] + r, c[1])], fill=RED + (255,), width=5)
    d.text((c[0] + r / 2, c[1] - 22), 'r', font=font(30), fill=RED + (255,), anchor='mm')
    d.ellipse([c[0] - 6, c[1] - 6, c[0] + 6, c[1] + 6], fill=INK + (255,))
    return im


L = Lesson(B, 283)
L.scene('Çevrənin uzunluğu C bərabərdir 2 pi r.', [(L.layer([(circ2(), 400, 300)]), 0.05, 'fade'), (L.layer([line('C = 2πr', 150, 54, BLUE, 600)]), 'C bərabərdir', 'pop')])
L.scene('Dairənin sahəsi S bərabərdir pi r kvadrat. Pi təqribən 3,14-dür.', [(L.layer([(circ2(True), 400, 300)]), 'Dairənin', 'fade'), (L.layer([line('C = 2πr', 150, 54, BLUE, 600), line('S = πr²', 250, 54, GREEN, 600), (label('π ≈ 3,14', 36, PURPLE), 600, 340)]), 'S bərabərdir', 'pop')])
L.scene('Radiusu 5 sm olan çevrə: 2 vur 3,14 vur 5 bərabərdir 31,4 sm.', [(L.layer([line('2 · 3,14 · 5 = 31,4 sm', 520, 46, INK)]), 'Radiusu', 'pop')], keep=True)
fin(L); L.save()

# 284 Prizma və silindrin səthi


def cylnet():
    im, d = canvas()
    d.rectangle([250, 170, 650, 380], fill=(220, 235, 255, 255), outline=BLUE + (255,), width=5)
    d.ellipse([150, 160, 240, 250], fill=(255, 225, 180, 255), outline=ORANGE + (255,), width=4)
    d.ellipse([150, 300, 240, 390], fill=(255, 225, 180, 255), outline=ORANGE + (255,), width=4)
    d.text((450, 400), '2πr', font=font(30), fill=BLUE + (255,), anchor='mm')
    d.text((675, 275), 'h', font=font(30), fill=BLUE + (255,), anchor='mm')
    return im


L = Lesson(B, 284)
L.scene('Silindrin yan səthi açılanda düzbucaqlı alınır.', [(L.layer([(cylnet(), 400, 300)]), 'düzbucaqlı', 'fade')])
L.scene('Onun tərəfləri 2 pi r və h-dır: yan səth 2 pi r h.', [(L.layer([line('S yan = 2πrh', 450, 48, BLUE)]), 'yan səth', 'pop')], keep=True)
L.scene('Tam səth: yan səth üstəgəl iki oturacaq: 2 pi r, mötərizədə r üstəgəl h.', [(L.layer([line('S = 2πr(r + h)', 520, 46, GREEN)]), 'Tam səth', 'pop')], keep=True)
fin(L); L.save()

# 285 Həcm
L = Lesson(B, 285)
L.scene('Prizmanın və silindrin həcmi oturacağın sahəsi ilə hündürlüyün hasilidir: V bərabərdir S vur h.', [(L.layer([line('V = S · h', 90, 58)]), 'V bərabərdir', 'pop')])
L.scene('Silindrin həcmi: V bərabərdir pi r kvadrat h.', [(L.layer([line('V = πr²h', 220, 58, BLUE)]), 'Silindrin', 'pop')], keep=True)
L.scene('Radiusu 2 sm, hündürlüyü 10 sm: 3,14 vur 4 vur 10 bərabərdir 125,6 sm³.', [(L.layer([line('3,14 · 4 · 10 = 125,6 sm³', 380, 46, GREEN)]), '3,14', 'pop')], keep=True)
fin(L); L.save()

# 286 Median və moda
L = Lesson(B, 286)
L.scene('Sıraya düzülmüş ədədlər: 2, 4, 6, 7, 9.', [(L.layer(numcards([2, 4, 6, 7, 9], 120, dx=120, size=52)), 0.05, 'pop')])
L.scene('Ortadakı ədəd mediandır: 6.', [(L.layer([(ring(100, 110, GREEN), 400, 120), (label('median = 6', 36, GREEN), 400, 230)]), 'mediandır', 'pop')], keep=True)
L.scene('Ən çox təkrarlanan ədəd modadır: 3, 5, 5, 8 sırasında moda 5-dir.', [(L.layer(numcards([3, 5, 5, 8], 380, dx=120, size=48)), '3, 5', 'pop'), (L.layer([(ring(220, 100, ORANGE), 400, 380), (label('moda = 5', 36, ORANGE), 400, 480)]), 'moda 5', 'pop')], keep=True)
fin(L); L.save()

# 287 Təsadüfi hadisə
L = Lesson(B, 287)
L.scene('Mütləq baş verən hadisə yəqin hadisədir.', [(L.layer([(label('yəqin', 36, GREEN), 200, 100)]), 'yəqin', 'pop')])
L.scene('Heç vaxt baş verməyən hadisə mümkün olmayan hadisədir.', [(L.layer([(label('mümkün olmayan', 36, RED), 560, 100)]), 'mümkün', 'pop')], keep=True)
L.scene('Baş verə də bilən, verməyə də bilən hadisə təsadüfidir. Zəri atanda 6 nəticə mümkündür.', [(L.layer([(label('təsadüfi', 36, ORANGE), 400, 200)]), 'təsadüfidir', 'pop'), (L.layer([(E('🎲', 120), 400, 380), (T('1  2  3  4  5  6', 44, INK), 400, 500)]), 'Zəri', 'pop')], keep=True)
fin(L); L.save()

# 288 Ehtimal
L = Lesson(B, 288)
L.scene('Ehtimal əlverişli nəticələrin sayının bütün nəticələrin sayına nisbətidir.', [(L.layer(fline(['P', '=', ('əlverişli', 'hamısı')], 100, 54)), 'nisbətidir', 'pop')])
L.scene('Zəri atanda 3 düşməsinin ehtimalı 1/6-dir.', [(L.layer([(E('🎲', 70), 160, 280)] + fline(['P(3)', '=', (1, 6)], 280, 50, 470)), '3 düşməsinin', 'pop')], keep=True)
L.scene('Cüt ədəd düşməsinin ehtimalı 3/6, yəni 1/2-dir.', [(L.layer(fline(['P(cüt)', '=', (3, 6), '=', (1, 2)], 430, 50)), 'Cüt', 'pop')], keep=True)
fin(L); L.save()

# 289 Məlumatların təsviri
L = Lesson(B, 289)


def ftable():
    im, d = canvas()
    rows = [('Qiymət', 'Tezlik'), ('3', '2'), ('4', '5'), ('5', '3')]
    for i, (a, b) in enumerate(rows):
        y = 120 + i * 60
        for j, t in enumerate((a, b)):
            x = 200 + j * 170
            d.rectangle([x - 85, y - 30, x + 85, y + 30], fill=((230, 240, 255) if i == 0 else (255, 255, 255)) + (255,), outline=GREY + (255,), width=2)
            d.text((x, y), t, font=font(28), fill=INK + (255,), anchor='mm')
    return im


L.scene('Tezlik cədvəlində hər qiymətin neçə dəfə təkrarlandığı yazılır.', [(L.layer([(ftable(), 400, 300)]), 'Tezlik', 'fade')])
L.scene('Məlumatları sütunlu diaqramla da göstərə bilərik.', [(L.layer([(bar(n * 50, 50, c), 560 + i * 70, 330 - n * 25) for i, (n, c) in enumerate([(2, BLUE), (5, GREEN), (3, ORANGE)])] + [(T(t, 26, INK), 560 + i * 70, 350) for i, t in enumerate('345')]), 'sütunlu', 'fly')], keep=True)
L.scene('Cədvəldən moda, median və ədədi ortanı tapmaq olar. Burada moda 4-dür.', [(L.layer([(ring(360, 70, ORANGE), 285, 240), (label('moda = 4', 36, ORANGE), 400, 470)]), 'moda 4', 'pop')], keep=True)
fin(L); L.save()
