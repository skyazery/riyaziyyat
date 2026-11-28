"""4-2 kitabının qısa video dərsləri (mövzu 171–190). Run: python3 tools/lessons42.py"""
from lessons import *

B = '4-2'
E = em


def fr(a, b, x, y, size=64, color=INK):
    return (frac(a, b, size, color), x, y)


# 171 Bərabər kəsrlər
L = Lesson(B, 171)
L.scene('2/3: zolağın 3 hissəsindən 2-si rənglənib.', [(L.layer([(fbar(3, 2, 420, 70), 330, 120)] + fline([(2, 3)], 120, 56, 640)), 0.05, 'pop')])
L.scene('Surəti və məxrəci 2-yə vursaq, 4/6 alınır. Rənglənən hissə eyni qalır.', [(L.layer([(fbar(6, 4, 420, 70), 330, 270)] + fline([(4, 6)], 270, 56, 640)), '4/6', 'pop'), (L.layer([(label('· 2', 30, PURPLE), 720, 195)]), 'vursaq', 'pop')], keep=True)
L.scene('Deməli, 2/3 bərabərdir 4/6. Surəti və məxrəci eyni ədədə bölmək isə kəsri ixtisar etməkdir: 9/12 bərabərdir 3/4.', [(L.layer(fline([(2, 3), '=', (4, 6)], 450, 70, 230)), 'Deməli', 'pop'), (L.layer(fline([(9, 12), '=', (3, 4)], 450, 70, 570)), '9/12', 'pop')], keep=True)
fin(L); L.save()

# 172 Kəsrlərin müqayisəsi
L = Lesson(B, 172)
L.scene('Məxrəcləri eyni olanda surəti böyük olan kəsr böyükdür: 5/8 böyükdür 3/8-dən.', [(L.layer([(fbar(8, 5, 400, 56), 260, 90), (fbar(8, 3, 400, 56, GREEN), 260, 170)]), 0.03, 'fade'), (L.layer(fline([(5, 8), '>', (3, 8)], 130, 56, 640)), '5/8', 'pop')])
L.scene('Surətləri eyni olanda məxrəci kiçik olan kəsr böyükdür: 1/3 böyükdür 1/5-dən.', [(L.layer([(fbar(3, 1, 400, 56, ORANGE), 260, 330), (fbar(5, 1, 400, 56, PURPLE), 260, 410)]), 0.03, 'fade'), (L.layer(fline([(1, 3), '>', (1, 5)], 370, 56, 640)), '1/3', 'pop')], keep=True)
L.scene('Bütövü az hissəyə bölsək, hər hissə böyük olur.', [(L.layer([(ring(150, 80, RED), 127, 330)]), 'hər hissə', 'pop')], keep=True)
fin(L); L.save()

# 173 Toplama və çıxma
L = Lesson(B, 173)
L.scene('2/7 üstəgəl 3/7. Məxrəclər eynidir, surətləri toplayırıq: 5/7.', [(L.layer([(fbar(7, 2, 420, 60), 400, 100)]), 0.03, 'fade'), (L.layer([(fbar(7, 5, 420, 60), 400, 100)]), 'toplayırıq', 'fade'), (L.layer(fline([(2, 7), '+', (3, 7), '=']+[' '], 230, 64)), '2/7', 'pop'), (L.layer(fline([(2, 7), '+', (3, 7), '=', (5, 7)], 230, 64)[4:]), '5/7', 'pop')])
L.scene('Məxrəc dəyişmir.', [(L.layer([(ring(70, 64, RED), fline([(2, 7), '+', (3, 7), '=', (5, 7)], 230, 64)[4][1], 262)]), 'Məxrəc', 'pop')], keep=True)
L.scene('5/9 çıx 2/9: surətləri çıxırıq, 3/9 alınır.', [(L.layer([(fbar(9, 5, 420, 60, GREEN), 400, 380)]), 0.03, 'fade'), (L.layer([(fbar(9, 3, 420, 60, GREEN), 400, 380)]), 'çıxırıq', 'fade'), (L.layer(fline([(5, 9), '−', (2, 9), '=', (3, 9)], 500, 60)), '3/9', 'pop')], keep=True)
fin(L); L.save()

# 174 Qarışıq ədədlər
L = Lesson(B, 174)
L.scene('Bir bütöv pizza və pizzanın yeddidə ikisi.', [(L.layer([(pie(7, 7), 250, 200)]), 'bütöv', 'pop'), (L.layer([(pie(7, 2), 550, 200)]), 'yeddidə', 'pop')])
L.scene('Bunu 1 2/7 kimi yazırıq: 1 tam və 2/7.', [(L.layer(fline(['1', (2, 7)], 395, 84, 260, 6)), 'yazırıq', 'pop'), (L.layer(fline(['=', '1', '+', (2, 7)], 395, 64, 560)), '1 tam', 'pop')], keep=True)
L.scene('Belə oxunur: bir tam yeddidə iki.', [(L.layer([(label('bir tam yeddidə iki', 40, PURPLE), 400, 535)]), 'oxunur', 'pop')], keep=True)
fin(L); L.save()

# 175 Onluq kəsrlər


def grid10(k, cell=40, color=BLUE):
    im = Image.new('RGBA', (10 * cell + 8, cell + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(10):
        d.rectangle([4 + i * cell, 4, 4 + (i + 1) * cell, 4 + cell], fill=(tuple(int(v * 0.45 + 255 * 0.55) for v in color) if i < k else (255, 255, 255)) + (255,), outline=INK + (255,), width=3)
    return im


L = Lesson(B, 175)
L.scene('Bütövü 10 bərabər hissəyə bölək. Bir hissə 1/10 və ya 0,1-dir.', [(L.layer([(grid10(1), 260, 110)]), 0.03, 'fade'), (L.layer(fline([(1, 10), '=', '0,1'], 110, 54, 620)), '1/10', 'pop')])
L.scene('4 hissə 4/10, yəni 0,4-dür.', [(L.layer([(grid10(4), 260, 260)]), 0.03, 'fade'), (L.layer(fline([(4, 10), '=', '0,4'], 260, 54, 620)), '4/10', 'pop')], keep=True)
L.scene('Tam hissədən sonra vergül qoyulur: 2 3/10 bərabərdir 2,3. Vergüldən sonra birinci mərtəbə ondabirlərdir.', [(L.layer(fline(['2', (3, 10), '=', '2,3'], 410, 64)), 'vergül', 'pop'), (L.layer([(label('ondabirlər', 32, RED), 560, 510)]), 'ondabirlərdir', 'pop')], keep=True)
fin(L); L.save()

# 176 Müqayisə
L = Lesson(B, 176)
it1, x1 = chars('2,5 > 1,9', 400, 110, 72)
L.scene('Əvvəlcə tam hissələri müqayisə edirik: 2,5 böyükdür 1,9-dan.', [(L.layer(it1), 0.03, 'pop'), (L.layer([(ring(54, 96, RED), x1[0], 110), (ring(54, 96, RED), x1[6], 110)]), 'tam hissələri', 'pop')])
it2, x2 = chars('0,7 > 0,4', 400, 260, 72)
L.scene('Tam hissələr bərabər olanda ondabirlərə baxırıq: 0,7 böyükdür 0,4-dən.', [(L.layer(it2), 0.03, 'pop'), (L.layer([(ring(54, 96, BLUE), x2[2], 260), (ring(54, 96, BLUE), x2[8], 260)]), 'ondabirlərə', 'pop')], keep=True)
it3, x3 = chars('3,45 < 3,48', 400, 410, 72)
L.scene('Sonra yüzdəbirlərə: 3,45 kiçikdir 3,48-dən.', [(L.layer(it3), 0.03, 'pop'), (L.layer([(ring(54, 96, GREEN), x3[3], 410), (ring(54, 96, GREEN), x3[10], 410)]), 'yüzdəbirlərə', 'pop')], keep=True)
fin(L); L.save()

# 177 Onluq kəsrlərin toplanması və çıxılması
L = Lesson(B, 177)
C = Col(xr=380, dx=62, y0=120, dy=86, size=72)
L.scene('2,4 üstəgəl 1,3. Vergülü vergülün altında yazırıq.', [(L.layer(C.setup(['2,4', '1,3'], '+', 3)), 0.03, 'pop'), (L.layer(C.ring(1, 0, 1, RED)), 'Vergülü', 'pop')])
L.scene('Adi ədədlər kimi toplayırıq: 3,7.', [(L.layer(C.num('3,7', 2, GREEN)), 'toplayırıq', 'pop')], keep=True)
C2 = Col(xr=700, dx=62, y0=120, dy=86, size=72)
L.scene('5,6 çıx 2,3 bərabərdir 3,3. Cavabda vergülü eyni yerdə qoyuruq.', [(L.layer(C2.setup(['5,6', '2,3'], '−', 3)), 0.03, 'pop'), (L.layer(C2.num('3,3', 2, GREEN)), 'bərabərdir', 'pop'), (L.layer(C2.ring(1, 0, 2, RED)), 'vergülü', 'pop')], keep=True)
fin(L); L.save()

# 178 Pullar və onluq kəsrlər
L = Lesson(B, 178)
L.scene('1 manat 100 qəpikdir.', [(L.layer([(label('1 manat = 100 qəpik', 50, GREEN), 400, 100)]), 0.05, 'pop')])
L.scene('50 qəpik manatın yarısıdır: sıfır tam yüzdə əlli manat.', [(L.layer([(coin(50, 56), 110, 250), (T('50 qəpik = 0,50 manat', 44, BLUE), 450, 250)]), 'sıfır', 'pop')], keep=True)
L.scene('2 manat 35 qəpik iki tam yüzdə otuz beş manat kimi yazılır.', [(L.layer([(T('2 man 35 qəp = 2,35 manat', 44, ORANGE), 400, 400)]), 'yazılır', 'pop')], keep=True)
fin(L); L.save()

# 179 Pullarla hesablamalar
L = Lesson(B, 179)
L.scene('2 manat 60 qəpik üstəgəl 1 manat 70 qəpik.', [(L.layer([(T('2 man 60 qəp + 1 man 70 qəp', 42, INK), 400, 100)]), 0.05, 'pop')])
L.scene('Manatı manata toplayırıq: 3 manat. Qəpiyi qəpiyə: 130 qəpik.', [(L.layer([(T('2 + 1 = 3 man', 38, GREEN), 210, 230)]), 'Manatı', 'pop'), (L.layer([(T('60 + 70 = 130 qəp', 38, BLUE), 580, 230)]), 'Qəpiyi', 'pop')], keep=True)
L.scene('130 qəpik – 1 manat 30 qəpikdir. Cəmi 4 manat 30 qəpik.', [(L.layer([(T('130 qəp = 1 man 30 qəp', 44, BLUE), 400, 340)]), '130', 'pop'), (L.layer([(label('4 man 30 qəp', 54, RED), 400, 460)]), 'Cəmi', 'pop')], keep=True)
fin(L); L.save()

# 180 Dəyişən və dəyişməyən xərclər
L = Lesson(B, 180)
L.scene('Məbləği aydan-aya dəyişən xərclər: ərzaq, elektrik, qaz.', [(L.layer([(label('dəyişən xərclər', 32, ORANGE), 220, 90)]), 'dəyişən', 'pop')] + seq([L.layer([(E(e, 80), 120 + i * 100, 200)]) for i, e in enumerate(['🛒', '💡', '🔥'])], 0.5, 0.9))
L.scene('Məbləği dəyişməyən xərclər: internet, telefon abunəsi, kirayə.', [(L.layer([(label('dəyişməyən xərclər', 32, BLUE), 580, 90)]), 'dəyişməyən', 'pop')] + seq([L.layer([(E(e, 80), 480 + i * 100, 200)]) for i, e in enumerate(['🌐', '📱', '🏠'])], 0.45, 0.9), keep=True)
L.scene('Dəyişməyən xərc hər ay eyni olur.', [(L.layer([(T('yan  fev  mar', 34, INK), 580, 330), (T('20   20   20 man', 40, BLUE), 580, 390)]), 'hər ay', 'pop')], keep=True)
fin(L); L.save()

# 181 Uzunluq
L = Lesson(B, 181)
L.scene('1 kilometr 1000 metr, 1 metr 100 santimetr, 1 santimetr 10 millimetrdir.', [(L.layer([(label('1 km = 1000 m', 44, PURPLE), 400, 90)]), 'kilometr', 'pop'), (L.layer([(label('1 m = 100 sm', 44, GREEN), 400, 170)]), '1 metr', 'pop'), (L.layer([(label('1 sm = 10 mm', 44, RED), 400, 250)]), 'santimetr 10', 'pop')])
L.scene('Böyük vahidi kiçik vahidlə ifadə etmək üçün vururuq: 3 kilometr 3000 metrdir.', [(L.layer([(T('3 km = 3 · 1000 m = 3000 m', 42, INK), 400, 380)]), '3 kilometr', 'pop')], keep=True)
L.scene('5 metr 500 santimetrdir.', [(L.layer([(T('5 m = 5 · 100 sm = 500 sm', 42, INK), 400, 470)]), '5 metr', 'pop')], keep=True)
fin(L); L.save()

# 182 Perimetr


def rect(w, h, color=BLUE, lab=None):
    im, d = canvas()
    x0, y0 = 400 - w / 2, 230 - h / 2
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(220, 235, 255, 255), outline=color + (255,), width=6)
    return im


L = Lesson(B, 182)
L.scene('Perimetr fiqurun bütün tərəflərinin cəmidir.', [(L.layer([(rect(360, 180), 400, 300), (T('a', 44, RED), 400, 115), (T('b', 44, RED), 605, 230), (T('a', 44, RED), 400, 345), (T('b', 44, RED), 195, 230)]), 0.05, 'pop')])
L.scene('Düzbucaqlının perimetri: P bərabərdir a üstəgəl b, vur 2.', [(L.layer([(T('P = (a + b) · 2', 60, BLUE), 400, 430)]), 'P bərabərdir', 'pop')], keep=True)
L.scene('Kvadratın perimetri: P bərabərdir a vur 4.', [(L.layer([(T('P = a · 4', 56, GREEN), 400, 520)]), 'Kvadratın', 'pop')], keep=True)
fin(L); L.save()

# 183 Sahə


def rgrid(wc, hc, cell=50, y=230):
    im, d = canvas()
    x0, y0 = 400 - wc * cell / 2, y - hc * cell / 2
    for r in range(hc):
        for c in range(wc):
            d.rectangle([x0 + c * cell, y0 + r * cell, x0 + (c + 1) * cell, y0 + (r + 1) * cell], fill=(200, 230, 255, 255), outline=BLUE + (255,), width=2)
    return im


L = Lesson(B, 183)
L.scene('Sahə kvadrat vahidlərlə ölçülür. Hər xana 1 kvadrat santimetrdir.', [(L.layer([(rgrid(5, 3), 400, 300)]), 0.05, 'fade'), (L.layer([(label('1 kv. sm', 30, BLUE), 680, 120)]), 'Hər xana', 'pop')])
L.scene('Uzunluq 5, en 3. Sahə uzunluqla enin hasilidir: 5 vur 3 bərabərdir 15 kvadrat santimetr.', [(L.layer([(T('5 sm', 36, RED), 400, 135), (T('3 sm', 36, RED), 560, 230)]), 'Uzunluq', 'pop'), (L.layer([(T('S = a · b = 5 · 3 = 15 kv. sm', 46, INK), 400, 420)]), 'hasilidir', 'pop')], keep=True)
L.scene('Kvadratın sahəsi: S bərabərdir a vur a.', [(L.layer([(T('S = a · a', 54, GREEN), 400, 510)]), 'Kvadratın', 'pop')], keep=True)
fin(L); L.save()

# 184 Kütlə və tutum
L = Lesson(B, 184)
L.scene('1 ton 1000 kiloqram, 1 kiloqram 1000 qram, 1 litr 1000 millilitrdir.', [(L.layer([(label('1 t = 1000 kq', 44, RED), 400, 90)]), '1 ton', 'pop'), (L.layer([(label('1 kq = 1000 q', 44, BLUE), 400, 170)]), '1 kiloqram 1000', 'pop'), (L.layer([(label('1 l = 1000 ml', 44, GREEN), 400, 250)]), '1 litr', 'pop')])
L.scene('Böyük vahidi kiçik vahidlə ifadə etmək üçün 1000-ə vururuq: 3 kiloqram 3000 qramdır.', [(L.layer([(T('3 kq = 3000 q', 54, INK), 400, 380)]), '3 kiloqram', 'pop')], keep=True)
L.scene('2 litr 2000 millilitrdir.', [(L.layer([(T('2 l = 2000 ml', 54, INK), 400, 470)]), '2 litr', 'pop')], keep=True)
fin(L); L.save()

# 185 Həcm


def box3(a, b, c, cell=40, cx=330, cy=330, show_units=True):
    """a×b×c kublar (uzunluq, en, hündürlük)"""
    im, d = canvas()
    ox, oy = cell * 0.5, cell * 0.5
    for z in range(c):
        for y in range(b - 1, -1, -1):
            for x in range(a):
                X = cx - a * cell / 2 + x * cell + y * ox
                Y = cy - z * cell - y * oy
                d.polygon([(X, Y), (X + ox, Y - oy), (X + cell + ox, Y - oy), (X + cell, Y)], fill=(210, 230, 250, 255), outline=INK + (255,))
                d.polygon([(X + cell, Y), (X + cell + ox, Y - oy), (X + cell + ox, Y + cell - oy), (X + cell, Y + cell)], fill=(170, 200, 240, 255), outline=INK + (255,))
                d.rectangle([X, Y, X + cell, Y + cell], fill=(190, 215, 250, 255), outline=INK + (255,))
    return im


L = Lesson(B, 185)
L.scene('Həcm kub vahidlərlə ölçülür. Hər kub 1 kub santimetrdir.', [(L.layer([(box3(1, 1, 1, 70, 400, 260), 400, 300)]), 0.05, 'pop'), (L.layer([(label('1 kub sm', 34, BLUE), 600, 220)]), 'Hər kub', 'pop')])
L.scene('Uzunluğu 4, eni 2, hündürlüyü 3 olan paralelepiped.', [(L.layer([(box3(4, 2, 3), 400, 300)]), 'Uzunluğu', 'fade'), (L.layer([(T('4', 36, RED), 300, 395), (T('2', 36, RED), 455, 370), (T('3', 36, RED), 225, 290)]), 'eni', 'pop')])
L.scene('Həcm: V bərabərdir a vur b vur c. 4 vur 2 vur 3 bərabərdir 24 kub santimetr.', [(L.layer([(T('V = a · b · c = 4 · 2 · 3 = 24', 44, INK), 400, 500)]), 'V bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 186 Zaman
L = Lesson(B, 186)
L.scene('1 sutka 24 saat, 1 saat 60 dəqiqə, 1 dəqiqə 60 saniyədir.', [(L.layer([(label('1 sutka = 24 saat', 42, PURPLE), 400, 90)]), 'sutka', 'pop'), (L.layer([(label('1 saat = 60 dəq', 42, BLUE), 400, 170)]), '1 saat', 'pop'), (L.layer([(label('1 dəq = 60 san', 42, GREEN), 400, 250)]), '1 dəqiqə', 'pop')])
L.scene('1 ildə 12 ay var.', [(L.layer([(label('1 il = 12 ay', 42, ORANGE), 400, 330)]), '12 ay', 'pop')], keep=True)
L.scene('2 saat 120 dəqiqədir: 2 vur 60 bərabərdir 120.', [(L.layer([(T('2 saat = 2 · 60 = 120 dəq', 50, INK), 400, 450)]), '2 saat', 'pop')], keep=True)
fin(L); L.save()

# 187 Sürət
L = Lesson(B, 187)
nl_ = Image.new('RGBA', (1, 1))
L.scene('Avtomobil 1 saatda 60 kilometr gedir. Bu, onun sürətidir: 60 km/saat.', [(L.layer([(E('🚗', 80), 110, 150)]), 0.05, 'pop'), (L.layer([(label('60 km/saat', 40, BLUE), 400, 70)]), 'sürətidir', 'pop')])
L.scene('3 saatda nə qədər yol gedər? Yolu tapmaq üçün sürəti zamana vururuq.', seq([L.layer([(E('🚗', 80), 110 + (i + 1) * 190, 150), (label('60 km', 30, GREEN), 20 + 110 + i * 190 + 95, 230)]) for i in range(3)], 0.1, 0.6, 'fly'), keep=True)
L.scene('60 vur 3 bərabərdir 180 kilometr. Sürəti tapmaq üçün yolu zamana, zamanı tapmaq üçün yolu sürətə bölürük.', [(L.layer([(T('60 · 3 = 180 km', 56, INK), 400, 350)]), '60 vur', 'pop'), (L.layer([(T('sürət = yol : zaman', 38, PURPLE), 400, 440), (T('zaman = yol : sürət', 38, PURPLE), 400, 500)]), 'Sürəti', 'pop')], keep=True)
fin(L); L.save()

# 188 Cədvəl, piktoqram


def ticket():
    im = Image.new('RGBA', (70, 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([2, 2, 68, 42], 8, fill=(255, 210, 120, 255), outline=ORANGE + (255,), width=3)
    d.line([(22, 6), (22, 38)], fill=ORANGE + (255,), width=2)
    return im


L = Lesson(B, 188)
L.scene('Piktoqramda bir şəkil bir neçə vahidi göstərə bilər. Bir bilet şəkli 8 bilet deməkdir.', [(L.layer([(ticket(), 200, 110), (T('= 8 bilet', 48, INK), 380, 110)]), 'Bir bilet', 'pop')])
L.scene('Bazar ertəsi 3 bilet şəkli var.', [(L.layer([(T('B.e.', 34, INK), 120, 260)] + [(ticket(), 220 + i * 85, 260) for i in range(3)]), '3 bilet', 'pop')], keep=True)
L.scene('Deməli, 3 vur 8 bərabərdir 24 bilet satılıb.', [(L.layer([(T('3 · 8 = 24 bilet', 54, GREEN), 400, 400)]), 'vur', 'pop')], keep=True)
fin(L); L.save()

# 189 Dairəvi diaqram


def piechart(parts, r=150):
    im = Image.new('RGBA', (2 * r + 10, 2 * r + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    a = -90
    for frac_, col in parts:
        d.pieslice([5, 5, 5 + 2 * r, 5 + 2 * r], a, a + 360 * frac_, fill=col + (255,), outline=(255, 255, 255, 255), width=4)
        a += 360 * frac_
    return im


L = Lesson(B, 189)
L.scene('Dairəvi diaqramda bütöv dairə bütün məlumatı göstərir: sinifdə 24 şagird.', [(L.layer([(piechart([(1, (200, 200, 200))]), 260, 280)]), 0.05, 'pop'), (L.layer([(label('24 şagird', 40, INK), 600, 120)]), '24 şagird', 'pop')])
L.scene('Sektorlar onun hissələridir. Dairənin yarısı futbolu göstərir.', [(L.layer([(piechart([(0.5, GREEN), (0.25, BLUE), (0.25, ORANGE)]), 260, 280)]), 'Sektorlar', 'fade'), (L.layer([(label('futbol – yarısı', 36, GREEN), 600, 220)]), 'yarısı', 'pop')], keep=True)
L.scene('24-ün yarısı 12-dir. Deməli, 12 şagird futbolu seçib.', [(L.layer([(T('24 : 2 = 12', 54, GREEN), 600, 340)]), '24-ün', 'pop'), (L.layer([(E('⚽', 70), 600, 440)]), 'futbolu', 'pop')], keep=True)
fin(L); L.save()

# 190 Xətti diaqram


def lchart(vals, k=None, ymax=40):
    im, d = canvas()
    x0, y0, x1, y1 = 120, 470, 720, 110
    d.line([(x0, y0), (x1, y0)], fill=INK + (255,), width=4)
    d.line([(x0, y0), (x0, y1)], fill=INK + (255,), width=4)
    for v in range(0, ymax + 1, 10):
        y = y0 - (y0 - y1) * v / ymax
        d.line([(x0 - 8, y), (x1, y)], fill=(225, 225, 225, 255), width=1)
        d.text((x0 - 16, y), str(v), font=font(22), fill=INK + (255,), anchor='rm')
    n = len(vals)
    P = [(x0 + 50 + i * (x1 - x0 - 90) / (n - 1), y0 - (y0 - y1) * v / ymax) for i, v in enumerate(vals)]
    k = n if k is None else k
    for i in range(k - 1):
        col = GREEN if P[i + 1][1] < P[i][1] else RED
        d.line([P[i], P[i + 1]], fill=col + (255,), width=7)
    for x, y in P[:k]:
        d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=INK + (255,))
    return im


vals = [10, 20, 30, 25, 15]
L = Lesson(B, 190)
L.scene('Xətti diaqram kəmiyyətin zamanla necə dəyişdiyini göstərir.', [(L.layer([(lchart(vals, 1), 400, 300)]), 0.05, 'fade')])
L.scene('Xətt yuxarı qalxırsa, kəmiyyət artır.', [(L.layer([(lchart(vals, 3), 400, 300)]), 'qalxırsa', 'fade'), (L.layer([(label('artır ↗', 36, GREEN), 300, 120)]), 'artır', 'pop')])
L.scene('Aşağı enirsə, azalır.', [(L.layer([(lchart(vals), 400, 300), (label('artır ↗', 36, GREEN), 300, 120)]), 'enirsə', 'fade'), (L.layer([(label('azalır ↘', 36, RED), 620, 120)]), 'azalır', 'pop')])
fin(L); L.save()
