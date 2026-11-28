"""3-1 kitabının qısa video dərsləri (mövzu 92–116). Run: python3 tools/lessons31.py"""
from lessons import *

B = '3-1'
E = em
YG, TB, UO = GREEN, BLUE, ORANGE  # yüzlük, onluq, təklik rəngləri


def cnum(s, y, size=130, colors=(GREEN, BLUE, ORANGE), dx=None):
    """rəqəmləri ayrı rənglərlə: sağdan birinci təklik (narıncı)…"""
    s = str(s)
    dx = dx or size * 0.62
    n = len(s)
    cols = list(colors)[-n:]
    return [(txt(ch, size, c), W / 2 + (i - (n - 1) / 2) * dx, y) for i, (ch, c) in enumerate(zip(s, cols))]


def add_col(L, a, b, steps, intro):
    """sütunla toplama. steps: [(say, [(k, rəqəm)], keçən rəqəm (k, r) və ya None, ring k)]"""
    C = Col()
    L.scene(intro, [(L.layer(C.setup([a, b], '+')), 0.1, 'pop')])
    for say, digs, car, k in steps:
        lay = [(L.layer(C.ring(k, 0, 1, ORANGE if k == 0 else BLUE if k == 1 else GREEN)), 0.05, 'pop')]
        items = []
        for kk, ch in digs:
            items += C.digit(ch, kk, 2)
        lay.append((L.layer(items), 'yazırıq' if 'yazırıq' in say else 'bərabərdir', 'pop'))
        if car:
            lay.append((L.layer(C.carry(car[1], car[0])), 'keçir' if 'keçir' in say else 0.8, 'fly'))
        L.scene(say, lay, keep=True)
    return C


# 92 Üçrəqəmli ədədlər
L = Lesson(B, 92)
L.scene('Bu, 546 ədədidir.', [(L.layer(cnum(546, 110)), 0.1, 'pop')])
L.scene('Sağdan birinci rəqəm təklikləri göstərir: 6 təklik.', [(L.layer(hto(0, 0, 6, 650, 380)), '6 təklik', 'pop'), (L.layer([(label('6 təklik', 36, UO), 705, 520)]), '6 təklik', 'pop')], keep=True)
L.scene('İkinci rəqəm onluqları göstərir: 4 onluq.', [(L.layer(hto(0, 4, 0, 440, 380)), '4 onluq', 'pop'), (L.layer([(label('4 onluq', 36, TB), 480, 520)]), '4 onluq', 'pop')], keep=True)
L.scene('Üçüncü rəqəm yüzlükləri göstərir: 5 yüzlük.', [(L.layer([(flat(9), 110 + (i % 3) * 100, 335 + (i // 3) * 100) for i in range(5)]), '5 yüzlük', 'pop'), (L.layer([(label('5 yüzlük', 36, YG), 210, 520)]), '5 yüzlük', 'pop')], keep=True)
fin(L); L.save()

# 93 Ədədin yazılış formaları
L = Lesson(B, 93)
L.scene('Eyni ədədi üç cür yazmaq olar.', [(L.layer(hto(6, 2, 4, 40, 130, 9)), 0.1, 'pop')])
L.scene('Sözlərlə: altı yüz iyirmi dörd.', [(L.layer([(label('altı yüz iyirmi dörd', 46, PURPLE), 400, 270)]), 'altı', 'pop')], keep=True)
L.scene('Rəqəmlərlə: 624.', [(L.layer([(label('624', 64, INK), 400, 370)]), '624', 'pop')], keep=True)
L.scene('Açıq şəkildə: 600 üstəgəl 20 üstəgəl 4.', [(L.layer(eq_items(['600', '+', '20', '+', '4'], 480, 64)), '600', 'pop')], keep=True)
fin(L); L.save()

# 94 Müqayisə
L = Lesson(B, 94)
C = Col(xr=480, y0=150, dy=100, size=80)
L.scene('521 və 435 ədədlərini müqayisə edək.', [(L.layer(C.num(521, 0) + C.num(435, 1)), 0.1, 'pop')])
L.scene('Əvvəlcə yüzlükləri müqayisə edirik: 5 böyükdür 4-dən.', [(L.layer(C.ring(2, 0, 1, GREEN)), 'yüzlükləri', 'pop')], keep=True)
L.scene('Deməli, 521 böyükdür 435-dən.', [(L.layer(eq_items(['521', '>', '435'], 430, 76)), 'Deməli', 'pop')], keep=True)
C2 = Col(xr=480, y0=150, dy=100, size=80)
L.scene('Yüzlüklər bərabərdirsə, onluqlara baxırıq: 642 böyükdür 637-dən.', [(L.layer(C2.num(642, 0) + C2.num(637, 1)), 0.0, 'fade'), (L.layer(C2.ring(1, 0, 1, BLUE)), 'onluqlara', 'pop'), (L.layer(eq_items(['642', '>', '637'], 430, 76)), '642', 'pop')])
fin(L); L.save()

# 95 Yuvarlaqlaşdırma
L = Lesson(B, 95)
nl, X = nline(120, 130, y=250, size=22)
L.scene('123 ədədini onluqlara qədər yuvarlaqlaşdıraq.', [(L.layer([(nl, 400, 300)]), 0.0, 'fade'), (L.layer([(dot(RED, 14), X(123), 250)]), '123', 'pop')])
L.scene('Təklik 3-dür, 5-dən kiçikdir. 123 təqribən 120-dir.', [(L.layer([arrow(X(123), 215, X(120) + 8, 215, GREEN)]), 'kiçikdir', 'fade'), (L.layer(eq_items(['123', '≈', '120'], 430, 76)), 'təqribən', 'pop')], keep=True)
nl2, X2 = nline(260, 270, y=250, size=22)
L.scene('268-də təklik 8-dir, 5-dən böyükdür. Onluqlar 1 artır: 268 təqribən 270-dir.', [(L.layer([(nl2, 400, 300)]), 0.0, 'fade'), (L.layer([(dot(RED, 14), X2(268), 250)]), 0.05, 'pop'), (L.layer([arrow(X2(268), 215, X2(270) - 8, 215, GREEN)]), 'artır', 'fade'), (L.layer(eq_items(['268', '≈', '270'], 430, 76)), 'təqribən', 'pop')])
fin(L); L.save()

# 96 Toplama
L = Lesson(B, 96)
add_col(L, 324, 213, [
    ('Təklikləri toplayırıq: 4 üstəgəl 3 bərabərdir 7.', [(0, 7)], None, 0),
    ('Onluqları toplayırıq: 2 üstəgəl 1 bərabərdir 3.', [(1, 3)], None, 1),
    ('Yüzlükləri toplayırıq: 3 üstəgəl 2 bərabərdir 5. Cavab 537.', [(2, 5)], None, 2),
], '324 üstəgəl 213-ü sütunla toplayaq.')
fin(L); L.save()

# 97 Yeni onluq
L = Lesson(B, 97)
add_col(L, 245, 127, [
    ('Təkliklər: 5 üstəgəl 7 bərabərdir 12. 2-ni yazırıq, 1 onluq onluqlara keçir.', [(0, 2)], (1, 1), 0),
    ('Onluqlar: 4 üstəgəl 2 üstəgəl 1 bərabərdir 7.', [(1, 7)], None, 1),
    ('Yüzlüklər: 2 üstəgəl 1 bərabərdir 3. Cavab 372.', [(2, 3)], None, 2),
], '245 üstəgəl 127-ni toplayaq.')
fin(L); L.save()

# 98 Yeni yüzlük
L = Lesson(B, 98)
add_col(L, 253, 172, [
    ('Təkliklər: 3 üstəgəl 2 bərabərdir 5.', [(0, 5)], None, 0),
    ('Onluqlar: 5 üstəgəl 7 bərabərdir 12. 2-ni yazırıq, 1 yüzlük yüzlüklərə keçir.', [(1, 2)], (2, 1), 1),
    ('Yüzlüklər: 2 üstəgəl 1 üstəgəl 1 bərabərdir 4. Cavab 425.', [(2, 4)], None, 2),
], '253 üstəgəl 172-ni toplayaq.')
fin(L); L.save()

# 99 Yeni onluq və yüzlük
L = Lesson(B, 99)
add_col(L, 258, 167, [
    ('Təkliklər: 8 üstəgəl 7 bərabərdir 15. 5-i yazırıq, 1 onluq keçir.', [(0, 5)], (1, 1), 0),
    ('Onluqlar: 5 üstəgəl 6 üstəgəl 1 bərabərdir 12. 2-ni yazırıq, 1 yüzlük keçir.', [(1, 2)], (2, 1), 1),
    ('Yüzlüklər: 2 üstəgəl 1 üstəgəl 1 bərabərdir 4. Cavab 425.', [(2, 4)], None, 2),
], '258 üstəgəl 167-ni toplayaq.')
fin(L); L.save()

# 100 Üç ədədin toplanması
L = Lesson(B, 100)
C = Col(y0=110, dy=80, size=68)
L.scene('258, 419 və 164-ü alt-alta toplayaq.', [(L.layer(C.setup([258, 419, 164], '+')), 0.1, 'pop')])
L.scene('Təkliklər: 8 üstəgəl 9 üstəgəl 4 bərabərdir 21. 1-i yazırıq, 2 onluq keçir.', [(L.layer(C.ring(0, 0, 2)), 0.05, 'pop'), (L.layer(C.digit(1, 0, 3)), 'yazırıq', 'pop'), (L.layer(C.carry(2, 1)), 'keçir', 'fly')], keep=True)
L.scene('Onluqlar: 5 üstəgəl 1 üstəgəl 6 üstəgəl 2 bərabərdir 14. 4-ü yazırıq, 1 yüzlük keçir.', [(L.layer(C.ring(1, 0, 2, BLUE)), 0.05, 'pop'), (L.layer(C.digit(4, 1, 3)), 'yazırıq', 'pop'), (L.layer(C.carry(1, 2)), 'keçir', 'fly')], keep=True)
L.scene('Yüzlüklər: 2 üstəgəl 4 üstəgəl 1 üstəgəl 1 bərabərdir 8. Cavab 841.', [(L.layer(C.ring(2, 0, 2, GREEN)), 0.05, 'pop'), (L.layer(C.digit(8, 2, 3)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 101 Mərtəbələrə ayırma
L = Lesson(B, 101)
L.scene('267 üstəgəl 128.', [(L.layer(eq_items(['267', '+', '128'], 90, 76)), 0.1, 'pop')])
L.scene('Yüzlükləri ayrıca toplayırıq: 200 üstəgəl 100 bərabərdir 300.', [(L.layer([(T('200 + 100 = 300', 56, GREEN), 400, 210)]), 'Yüzlükləri', 'pop')], keep=True)
L.scene('Onluqları: 60 üstəgəl 20 bərabərdir 80. Təklikləri: 7 üstəgəl 8 bərabərdir 15.', [(L.layer([(T('60 + 20 = 80', 56, BLUE), 400, 300)]), 'Onluqları', 'pop'), (L.layer([(T('7 + 8 = 15', 56, ORANGE), 400, 390)]), 'Təklikləri', 'pop')], keep=True)
L.scene('Sonra toplayırıq: 300 üstəgəl 80 üstəgəl 15 bərabərdir 395.', [(L.layer(eq_items(['300', '+', '80', '+', '15', '=', '395'], 500, 54, 14)), '300', 'pop')], keep=True)
fin(L); L.save()


def sub_steps(L, C, steps):
    for say, layers in steps:
        L.scene(say, layers, keep=True)


# 102 Çıxma
L = Lesson(B, 102)
C = Col()
L.scene('587 çıx 243-ü sütunla hesablayaq.', [(L.layer(C.setup([587, 243], '−')), 0.1, 'pop')])
for k, (a, b, r), col, word in [(0, (7, 3, 4), ORANGE, 'Təkliklər'), (1, (8, 4, 4), BLUE, 'Onluqlar'), (2, (5, 2, 3), GREEN, 'Yüzlüklər')]:
    say = f'{word}: {a} çıx {b} bərabərdir {r}.' + (' Cavab 344.' if k == 2 else '')
    L.scene(say, [(L.layer(C.ring(k, 0, 1, col)), 0.05, 'pop'), (L.layer(C.digit(r, k, 2)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 103 Onluğun ayrılması
L = Lesson(B, 103)
C = Col()
L.scene('352 çıx 128-i hesablayaq.', [(L.layer(C.setup([352, 128], '−')), 0.1, 'pop')])
L.scene('2-dən 8 çıxmaq olmur. 1 onluq ayırırıq: 12 çıx 8 bərabərdir 4.', [(L.layer(C.ring(0, 0, 1)), 0.05, 'pop'), (L.layer(C.cross(1) + C.carry(4, 1) + C.carry(12, 0)), 'ayırırıq', 'pop'), (L.layer(C.digit(4, 0, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Onluqlarda 4 qaldı: 4 çıx 2 bərabərdir 2.', [(L.layer(C.ring(1, 0, 1, BLUE)), 0.05, 'pop'), (L.layer(C.digit(2, 1, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Yüzlüklər: 3 çıx 1 bərabərdir 2. Cavab 224.', [(L.layer(C.ring(2, 0, 1, GREEN)), 0.05, 'pop'), (L.layer(C.digit(2, 2, 2)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 104 Yüzlüyün ayrılması
L = Lesson(B, 104)
C = Col()
L.scene('528 çıx 173-ü hesablayaq.', [(L.layer(C.setup([528, 173], '−')), 0.1, 'pop')])
L.scene('Təkliklər: 8 çıx 3 bərabərdir 5.', [(L.layer(C.ring(0, 0, 1)), 0.05, 'pop'), (L.layer(C.digit(5, 0, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('2-dən 7 çıxmaq olmur. 1 yüzlük ayırırıq: 12 çıx 7 bərabərdir 5.', [(L.layer(C.ring(1, 0, 1, BLUE)), 0.05, 'pop'), (L.layer(C.cross(2) + C.carry(4, 2) + C.carry(12, 1)), 'ayırırıq', 'pop'), (L.layer(C.digit(5, 1, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Yüzlüklərdə 4 qaldı: 4 çıx 1 bərabərdir 3. Cavab 355.', [(L.layer(C.ring(2, 0, 1, GREEN)), 0.05, 'pop'), (L.layer(C.digit(3, 2, 2)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 105 Onluq və yüzlüyün ayrılması
L = Lesson(B, 105)
C = Col()
L.scene('511 çıx 188-i hesablayaq.', [(L.layer(C.setup([511, 188], '−')), 0.1, 'pop')])
L.scene('1-dən 8 çıxmaq olmur. 1 onluq ayırırıq: 11 çıx 8 bərabərdir 3.', [(L.layer(C.ring(0, 0, 1)), 0.05, 'pop'), (L.layer(C.cross(1) + C.carry(0, 1) + C.carry(11, 0)), 'ayırırıq', 'pop'), (L.layer(C.digit(3, 0, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Onluqlarda 0 qaldı. 1 yüzlük ayırırıq: 10 çıx 8 bərabərdir 2.', [(L.layer(C.ring(1, 0, 1, BLUE)), 0.05, 'pop'), (L.layer(C.cross(2) + [(label('10', 30, RED, 4), C.x(1), C.y(0) - 100)] + C.carry(4, 2)), 'ayırırıq', 'pop'), (L.layer(C.digit(2, 1, 2)), 'bərabərdir', 'pop')], keep=True)
L.scene('Yüzlüklər: 4 çıx 1 bərabərdir 3. Cavab 323.', [(L.layer(C.ring(2, 0, 1, GREEN)), 0.05, 'pop'), (L.layer(C.digit(3, 2, 2)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 106 Çıxmanın digər üsulları
L = Lesson(B, 106)
L.scene('173 çıx 46.', [(L.layer([(T('173 − 46', 80, INK), 400, 120)]), 0.1, 'pop')])
L.scene('Hər iki ədədə 4 əlavə edirik: 177 çıx 50.', [(L.layer([(label('+4', 40, ORANGE), 300, 220), (label('+4', 40, ORANGE), 500, 220)]), 'əlavə', 'pop'), (L.layer([(T('177 − 50', 80, BLUE), 400, 320)]), '177', 'pop')], keep=True)
L.scene('Fərq dəyişmir: 177 çıx 50 bərabərdir 127.', [(L.layer(eq_items(['177', '−', '50', '=', '127'], 470, 70)), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 107 Təqribi toplama
L = Lesson(B, 107)
L.scene('608 üstəgəl 271 təqribən neçə edir?', [(L.layer([(T('608 + 271', 80, INK), 400, 110)]), 0.1, 'pop')])
L.scene('608 təqribən 600-dür. 271 təqribən 300-dür.', [(L.layer([(T('≈ 600', 56, GREEN), 290, 230)]), '600', 'pop'), (L.layer([(T('≈ 300', 56, GREEN), 520, 230)]), '300', 'pop')], keep=True)
L.scene('600 üstəgəl 300 bərabərdir 900. Cavab təqribən 900-dür.', [(L.layer(eq_items(['600', '+', '300', '=', '900'], 380, 70)), '600', 'pop'), (L.layer([(label('≈ 900', 60, RED), 400, 500)]), 'Cavab', 'pop')], keep=True)
fin(L); L.save()

# 108 6-ya və 7-yə vurma
L = Lesson(B, 108)
L.scene('4 vur 6: hər sətirdə 6 nöqtə, 4 sətir.', [(L.layer(dots(4, 6, 180, 90, 50, 50)), 'hər', 'pop')])
L.scene('6 üstəgəl 6 üstəgəl 6 üstəgəl 6 bərabərdir 24.', [(L.layer([(T('6', 40, BLUE), 500, 90 + r * 50) for r in range(4)]), 0.05, 'pop'), (L.layer(eq_items(['4', '·', '6', '=', '24'], 340, 72)), 'bərabərdir', 'pop')], keep=True)
L.scene('7-yə də belə vururuq: 3 vur 7 bərabərdir 21.', [(L.layer(dots(3, 7, 110, 420, 46, 46, BLUE)), 0.1, 'pop'), (L.layer([(T('3 · 7 = 21', 56, BLUE), 610, 466)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 109 8, 9 və 10-a vurma
L = Lesson(B, 109)
L.scene('Ədədi 10-a vuranda sağına 0 yazırıq: 7 vur 10 bərabərdir 70.', [(L.layer([(rod(14), 120 + i * 30, 140) for i in range(7)]), 0.05, 'pop'), (L.layer([(T('7 · 10 =', 64, INK), 470, 140)]), 0.2, 'pop'), (L.layer([(T('7', 64, GREEN), 470 + T('7 · 10 =', 64).width / 2 + 40, 140)]), 'bərabərdir', 'pop'), (L.layer([(T('0', 64, RED), 470 + T('7 · 10 =', 64).width / 2 + 40 + T('7', 64).width + 4, 140)]), 'bərabərdir', 'pop')])
L.scene('8-ə və 9-a vuranda vurma cədvəlindən istifadə edirik: 8 vur 3 bərabərdir 24, 9 vur 4 bərabərdir 36.', [(L.layer([(T('8 · 3 = 24', 60, BLUE), 400, 360)]), '8 vur 3', 'pop'), (L.layer([(T('9 · 4 = 36', 60, PURPLE), 400, 460)]), '9 vur 4', 'pop')], keep=True)
fin(L); L.save()

# 110 2, 3, 4 və 5-ə bölmə
L = Lesson(B, 110)
L.scene('4 sətir, hər sətirdə 5 nöqtə: 4 vur 5 bərabərdir 20.', [(L.layer(dots(4, 5, 230, 90, 56, 56)), 0.05, 'pop'), (L.layer(eq_items(['4', '·', '5', '=', '20'], 340, 66)), 'vur', 'pop')])
L.scene('Deməli, 20 böl 4 bərabərdir 5 və 20 böl 5 bərabərdir 4.', [(L.layer([(T('20 : 4 = 5', 56, PURPLE), 230, 460)]), '20 böl 4', 'pop'), (L.layer([(T('20 : 5 = 4', 56, PURPLE), 570, 460)]), '20 böl 5', 'pop')], keep=True)
fin(L); L.save()

# 111 6-ya və 7-yə bölmə
L = Lesson(B, 111)
L.scene('6 sətir, hər sətirdə 7 nöqtə: 6 vur 7 bərabərdir 42.', [(L.layer(dots(6, 7, 140, 70, 40, 40)), 0.05, 'pop'), (L.layer([(T('6 · 7 = 42', 60, INK), 600, 170)]), 'vur', 'pop')])
L.scene('Ona görə də 42 böl 6 bərabərdir 7.', [(L.layer([(T('42 : 6 = 7', 60, PURPLE), 400, 400)]), '42', 'pop')], keep=True)
L.scene('42 böl 7 bərabərdir 6.', [(L.layer([(T('42 : 7 = 6', 60, PURPLE), 400, 490)]), '42', 'pop')], keep=True)
fin(L); L.save()

# 112 8, 9 və 10-a bölmə
L = Lesson(B, 112)
L.scene('24 böl 8 neçə edir?', [(L.layer(eq_items(['24', ':', '8', '=', '?'], 100, 80)), 0.1, 'pop')])
L.scene('8-i neçəyə vuranda 24 alınır? 8 vur 3 bərabərdir 24.', [(L.layer(dots(3, 8, 240, 220, 46, 50, BLUE)), 0.05, 'pop'), (L.layer([(T('8 · 3 = 24', 56, BLUE), 400, 400)]), '8 vur 3', 'pop')], keep=True)
L.scene('Deməli, 24 böl 8 bərabərdir 3.', [(L.layer(eq_items(['24', ':', '8', '=', '3'], 500, 72)), 'Deməli', 'pop')], keep=True)
fin(L); L.save()

# 113 Məchulun tapılması
L = Lesson(B, 113)
L.scene('5 vur neçə bərabərdir 35?', [(L.layer(eq_items(['5', '·', '□', '=', '35'], 110, 84)), 0.1, 'pop')])
L.scene('Məchul vuruğu tapmaq üçün hasili digər vuruğa bölürük: 35 böl 5 bərabərdir 7.', [(L.layer([(T('35 : 5 = 7', 64, GREEN), 400, 240)]), '35', 'pop')], keep=True)
L.scene('35 böl neçə bərabərdir 5? Bölünəni qismətə bölürük: 35 böl 5 bərabərdir 7.', [(L.layer(eq_items(['35', ':', '□', '=', '5'], 370, 84)), 0.05, 'pop'), (L.layer([(T('35 : 5 = 7', 64, GREEN), 400, 490)]), 'Bölünəni', 'pop')], keep=True)
fin(L); L.save()

# 114 Əməllər ardıcıllığı
L = Lesson(B, 114)
L.scene('12 üstəgəl 8 böl 4.', [(L.layer(eq_items(['12', '+', '8', ':', '4'], 120, 90)), 0.1, 'pop')])
L.scene('Əvvəlcə bölməni edirik: 8 böl 4 bərabərdir 2.', [(L.layer([(ring(270, 130, ORANGE), 520, 120)]), 'bölməni', 'pop'), (L.layer([(T('2', 64, ORANGE), 520, 240)]), 'bərabərdir', 'pop')], keep=True)
L.scene('Sonra toplamanı: 12 üstəgəl 2 bərabərdir 14.', [(L.layer(eq_items(['12', '+', '2', '=', '14'], 400, 84)), 'Sonra', 'pop')], keep=True)
fin(L); L.save()

# 115 Dəyişəni olan ifadələr
L = Lesson(B, 115)
L.scene('5 üstəgəl a. Burada a hərfi dəyişəndir.', [(L.layer(eq_items(['5', '+', 'a'], 120, 96)), 0.1, 'pop')])
L.scene('a bərabərdir 4 olsun.', [(L.layer([(label('a = 4', 60, RED), 400, 260)]), 'bərabərdir', 'pop')], keep=True)
L.scene('Onda 5 üstəgəl 4 bərabərdir 9.', [(L.layer(eq_items(['5', '+', '4', '=', '9'], 420, 96)), 'Onda', 'pop')], keep=True)
fin(L); L.save()

# 116 Tənlik


def balance(left, right, size=56):
    """bərabər tərəzi: left/right – emoji və ya şəkil siyahısı"""
    im, d = canvas()
    d.polygon([(400, 330), (360, 470), (440, 470)], fill=GREY + (255,))
    d.line([(170, 330), (630, 330)], fill=INK + (255,), width=10)
    for x in (170, 630):
        d.line([(x - 110, 380), (x + 110, 380)], fill=INK + (255,), width=8)
        d.line([(x, 330), (x - 110, 380)], fill=INK + (255,), width=3)
        d.line([(x, 330), (x + 110, 380)], fill=INK + (255,), width=3)
    for side, x in ((left, 170), (right, 630)):
        n = len(side)
        for i, p in enumerate(side):
            im.alpha_composite(p, (int(x - (n - 1) * 34 + i * 68 - p.width / 2), int(375 - p.height)))
    return im


L = Lesson(B, 116)
xbox = box(64, 64, PURPLE, (230, 210, 250))
ImageDraw.Draw(xbox).text((32, 32), 'x', font=font(40), fill=PURPLE + (255,), anchor='mm')
ball = dot(RED, 26)
L.scene('Məchulu olan bərabərlik tənlikdir: x üstəgəl 1 bərabərdir 3.', [(L.layer([(balance([xbox, ball], [ball, ball, ball]), 400, 300)]), 0.05, 'fade'), (L.layer(eq_items(['x', '+', '1', '=', '3'], 100, 80)), 'x üstəgəl', 'pop')])
L.scene('Hər tərəfdən 1 götürürük. Tərəzi yenə bərabərdir.', [(L.layer([(balance([xbox], [ball, ball]), 400, 300)]), 'götürürük', 'fade')])
L.scene('Deməli, x bərabərdir 3 çıx 1, yəni 2.', [(L.layer([(balance([xbox], [ball, ball]), 400, 300)]), 0.0, 'fade'), (L.layer([(T('x = 3 − 1', 64, PURPLE), 400, 90)]), 'x bərabərdir', 'pop'), (L.layer([(T('x = 2', 64, GREEN), 400, 520)]), 'yəni', 'pop')])
fin(L); L.save()
