"""6-1 kitabının qısa video dərsləri (mövzu 244–266). Run: python3 tools/lessons61.py"""
from lessons import *

B = '6-1'
E = em


def line(s, y, size=54, color=INK, x=400):
    return (T(s, size, color), x, y)


# 244 Qüvvət
L = Lesson(B, 244)
L.scene('Eyni vuruqların hasili: 2 vur 2 vur 2 vur 2 vur 2.', [(L.layer([line('2 · 2 · 2 · 2 · 2', 100, 66)]), 0.03, 'pop')])
L.scene('Qısa yazırıq: 2 üstü 5. Burada 2 qüvvətin əsası, 5 isə qüvvət üstüdür.', [(L.layer([line('= 2⁵', 230, 90, BLUE)]), 'Qısa', 'pop'), (L.layer([(label('əsas', 30, RED), 420, 330), (label('qüvvət üstü', 30, GREEN), 610, 170)]), 'əsası', 'pop')], keep=True)
L.scene('2 üstü 5 bərabərdir 32.', [(L.layer([line('2⁵ = 32', 450, 72, GREEN)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 245 Sadə və mürəkkəb ədədlər
L = Lesson(B, 245)
L.scene('Yalnız iki böləni olan ədəd sadə ədəddir: 2, 3, 5, 7, 11.', [(L.layer(numcards([2, 3, 5, 7, 11], 100, dx=130, size=48, color=GREEN)), 'sadə', 'pop')])
L.scene('İkidən çox böləni olan ədəd mürəkkəbdir: 4, 6, 9. 1 nə sadə, nə mürəkkəbdir.', [(L.layer(numcards([4, 6, 9], 230, dx=130, size=48, color=ORANGE)), 'mürəkkəbdir', 'pop'), (L.layer([(label('1 – nə sadə, nə mürəkkəb', 30, GREY), 400, 320)]), '1 nə', 'pop')], keep=True)


def ftree():
    im, d = canvas()
    nodes = {'60': (260, 380), '6': (160, 450), '10': (360, 450), '2a': (110, 525), '3': (210, 525), '2b': (310, 525), '5': (410, 525)}
    for a, b in [('60', '6'), ('60', '10'), ('6', '2a'), ('6', '3'), ('10', '2b'), ('10', '5')]:
        d.line([nodes[a], nodes[b]], fill=GREY + (255,), width=3)
    for k, (x, y) in nodes.items():
        v = k.rstrip('ab')
        col = GREEN if v in ('2', '3', '5') else INK
        d.ellipse([x - 26, y - 22, x + 26, y + 22], fill=(255, 255, 255, 255), outline=col + (255,), width=3)
        d.text((x, y), v, font=font(26), fill=col + (255,), anchor='mm')
    return im


L.scene('Mürəkkəb ədədi sadə vuruqlara ayırırıq: 60 bərabərdir 2 kvadrat vur 3 vur 5.', [(L.layer([(ftree(), 400, 300)]), 'ayırırıq', 'fade'), (L.layer([line('60 = 2² · 3 · 5', 450, 40, GREEN, 610)]), '60 bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 246 ƏBOB
L = Lesson(B, 246)
L.scene('12-nin bölənləri: 1, 2, 3, 4, 6, 12.', [(L.layer([line('12: 1, 2, 3, 4, 6, 12', 100, 50)]), 'bölənləri', 'pop')])
L.scene('18-in bölənləri: 1, 2, 3, 6, 9, 18. Ortaq bölənlərin ən böyüyü 6-dır.', [(L.layer([line('18: 1, 2, 3, 6, 9, 18', 190, 50)]), '18-in', 'pop'), (L.layer([line('ƏBOB(12, 18) = 6', 310, 58, GREEN)]), 'ən böyüyü', 'pop')], keep=True)
L.scene('ƏBOB-u 1 olan ədədlər qarşılıqlı sadədir: 8 və 9.', [(L.layer([(label('ƏBOB(8, 9) = 1 → qarşılıqlı sadə', 34, PURPLE), 400, 450)]), 'qarşılıqlı', 'pop')], keep=True)
fin(L); L.save()

# 247 ƏKOB
L = Lesson(B, 247)
L.scene('4-ün bölünənləri: 4, 8, 12, 16.', [(L.layer([line('4: 4, 8, 12, 16, ...', 110, 52)]), 'bölünənləri', 'pop')])
L.scene('6-nın bölünənləri: 6, 12, 18.', [(L.layer([line('6: 6, 12, 18, ...', 210, 52)]), '6-nın', 'pop')], keep=True)
L.scene('Ən kiçik ortaq bölünən 12-dir, çünki 12 həm 4-ə, həm də 6-ya bölünür.', [(L.layer([line('ƏKOB(4, 6) = 12', 350, 60, GREEN)]), 'Ən kiçik', 'pop'), (L.layer([(label('12 : 4 = 3,   12 : 6 = 2', 34, BLUE), 400, 450)]), 'çünki', 'pop')], keep=True)
fin(L); L.save()

# 248 Nisbət
L = Lesson(B, 248)
L.scene('İki ədədin qismətinə onların nisbəti deyilir: 12-nin 4-ə nisbəti 3-dür.', [(L.layer([line('12 : 4 = 3', 110, 66)]), 'nisbəti', 'pop'), (L.layer(dots(1, 12, 130, 210, 46, 40, BLUE, 15) + dots(1, 4, 130, 260, 46, 40, ORANGE, 15)), '12-nin', 'pop')])
L.scene('Nisbətin hər iki həddini eyni ədədə böldükdə nisbət dəyişmir: 15-in 25-ə nisbəti 3-ün 5-ə nisbətinə bərabərdir.', [(L.layer([line('15 : 25 = 3 : 5', 400, 62, GREEN)]), 'böldükdə', 'pop'), (L.layer([(label(': 5', 30, PURPLE), 300, 470), (label(': 5', 30, PURPLE), 500, 470)]), 'eyni ədədə', 'pop')], keep=True)
fin(L); L.save()

# 249 Kəmiyyətlərin nisbəti
L = Lesson(B, 249)
L.scene('1 metrin 25 santimetrə nisbəti. Əvvəlcə eyni vahidlə ifadə edirik: 100 santimetr.', [(L.layer([line('1 m : 25 sm', 100, 60)]), 0.03, 'pop'), (L.layer([line('= 100 sm : 25 sm = 4', 200, 52, BLUE)]), 'eyni vahidlə', 'pop')])
L.scene('2 kiloqramın 500 qrama nisbəti: 2000 qram böl 500 qram bərabərdir 4.', [(L.layer([line('2 kq : 500 q', 340, 60)]), '2 kiloqramın', 'pop'), (L.layer([line('= 2000 q : 500 q = 4', 440, 52, GREEN)]), '2000', 'pop')], keep=True)
fin(L); L.save()

# 250 Verilən nisbətdə bölmə
L = Lesson(B, 250)
L.scene('40-ı 3-ə 5 nisbətində bölək. 3 üstəgəl 5 bərabərdir 8 bərabər hissə.', [(L.layer([(fbar(8, 0, 560, 70), 400, 120)]), 0.03, 'fade'), (L.layer([line('3 + 5 = 8 hissə', 220, 48)]), '3 üstəgəl', 'pop')])
L.scene('Bir hissə: 40 böl 8 bərabərdir 5.', [(L.layer([line('40 : 8 = 5', 310, 52, BLUE)]), 'Bir hissə', 'pop')], keep=True)
L.scene('3 hissə 15, 5 hissə 25 edir.', [(L.layer([(fbar(8, 3, 560, 70), 400, 120)]), '3 hissə', 'fade'), (L.layer([line('3 · 5 = 15,   5 · 5 = 25', 430, 48, GREEN)]), '15', 'pop')], keep=True)
fin(L); L.save()

# 251 Tənasüb
L = Lesson(B, 251)
L.scene('İki nisbətin bərabərliyi tənasübdür: 2-nin 5-ə nisbəti 8-in 20-yə nisbətinə bərabərdir.', [(L.layer(chars('2 : 5 = 8 : 20', 400, 120, 70)[0]), 0.03, 'pop')])
it51, x51 = chars('2 : 5 = 8 : 20', 400, 120, 70)
L.scene('Kənar hədlər 2 və 20, orta hədlər 5 və 8-dir.', [(L.layer([(label('kənar', 28, RED), x51[0], 210), (label('kənar', 28, RED), (x51[12] + x51[13]) / 2, 210)]), 'Kənar', 'pop'), (L.layer([(label('orta', 28, BLUE), x51[4], 40), (label('orta', 28, BLUE), x51[8], 40)]), 'orta', 'pop')], keep=True)
L.scene('Kənar hədlərin hasili orta hədlərin hasilinə bərabərdir: 2 vur 20 bərabərdir 5 vur 8.', [(L.layer([line('2 · 20 = 5 · 8 = 40', 360, 58, GREEN)]), 'hasili', 'pop')], keep=True)
fin(L); L.save()

# 252 Miqyas
L = Lesson(B, 252)
L.scene('Miqyas xəritədəki məsafənin həqiqi məsafəyə nisbətidir.', [(L.layer([(E('🗺️', 130), 200, 200)]), 0.05, 'pop')])
L.scene('1-in 100000-ə nisbəti miqyasında xəritədə 1 santimetr həqiqətdə 100000 santimetrdir.', [(L.layer([line('1 : 100 000', 120, 54, BLUE, 540)]), 'miqyasında', 'pop'), (L.layer([line('1 sm → 100 000 sm', 220, 42, INK, 540)]), 'xəritədə', 'pop')], keep=True)
L.scene('100000 santimetr – bu, 1 kilometrdir.', [(L.layer([line('100 000 sm = 1 km', 380, 56, GREEN)]), 'kilometrdir', 'pop')], keep=True)
fin(L); L.save()

# 253 Düz mütənasib asılılıq
L = Lesson(B, 253)
L.scene('1 kiloqram 3 manatdır.', [(L.layer([(E('🍎', 70), 150, 130), line('1 kq → 3 man', 130, 48, INK, 440)]), 0.05, 'pop')])
L.scene('5 kiloqram 15 manatdır. Miqdar 5 dəfə artdı, dəyər də 5 dəfə artdı.', [(L.layer([(E('🍎', 50), 90 + i * 55, 260) for i in range(5)] + [line('5 kq → 15 man', 260, 48, INK, 560)]), '5 kiloqram', 'pop'), (L.layer([(label('· 5', 30, GREEN), 560, 195)]), '5 dəfə', 'pop')], keep=True)
L.scene('Belə kəmiyyətlər düz mütənasibdir.', [(L.layer([(label('düz mütənasib ↑ ↑', 40, GREEN), 400, 420)]), 'düz', 'pop')], keep=True)
fin(L); L.save()

# 254 Tərs mütənasib asılılıq
L = Lesson(B, 254)
L.scene('Eyni işi 4 fəhlə 6 günə görür.', [(L.layer([(E('👷', 60), 90 + i * 65, 130) for i in range(4)] + [line('4 fəhlə → 6 gün', 130, 46, INK, 560)]), 0.05, 'pop')])
L.scene('8 fəhlə isə 3 günə görər. Fəhlələr 2 dəfə artdı, günlər 2 dəfə azaldı.', [(L.layer([(E('👷', 40), 60 + i * 42, 270) for i in range(8)] + [line('8 fəhlə → 3 gün', 270, 44, INK, 600)]), '8 fəhlə', 'pop')], keep=True)
L.scene('Belə kəmiyyətlər tərs mütənasibdir.', [(L.layer([(label('tərs mütənasib ↑ ↓', 40, RED), 400, 420)]), 'tərs', 'pop')], keep=True)
fin(L); L.save()

# 255 Nisbətin faizlə ifadəsi
L = Lesson(B, 255)
L.scene('Nisbəti 100%-ə vururuq: 3-ün 4-ə nisbəti 0,75, yəni 75%.', [(L.layer([line('3 : 4 = 0,75 = 75%', 110, 58)]), 'Nisbəti', 'pop')])
L.scene('25 şagirddən 15-i neçə faizdir?', [(L.layer([(E('🧒', 34), 120 + (i % 13) * 44, 250 + (i // 13) * 50) for i in range(25)]), 0.05, 'pop'), (L.layer([(ring(44, 44, GREEN), 120 + (i % 13) * 44, 250 + (i // 13) * 50) for i in range(15)]), '15-i', 'pop')], keep=True)
L.scene('15 böl 25 vur 100% bərabərdir 60%.', [(L.layer([line('15 : 25 · 100% = 60%', 440, 52, GREEN)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 256 Dəyişmənin faizlə ifadəsi
L = Lesson(B, 256)
L.scene('Qiymət 50 manat idi, 60 manat oldu. Dəyişmə 10 manatdır.', [(L.layer([(bar(150, 80, BLUE), 250, 380 - 75), (bar(180, 80, GREEN), 400, 380 - 90)]), 0.05, 'fly'), (L.layer([(T('50', 36, INK), 250, 410), (T('60', 36, INK), 400, 410)]), '50', 'pop'), (L.layer([(label('+10', 34, RED), 560, 200)]), 'Dəyişmə', 'pop')])
L.scene('Dəyişməni ilkin qiymətə bölüb 100%-ə vururuq: 10 böl 50 vur 100% bərabərdir 20%.', [(L.layer([line('10 : 50 · 100% = 20%', 480, 52, GREEN)]), 'Dəyişməni', 'pop')], keep=True)
L.scene('Qiymət 20% artıb.', [(L.layer([(label('20% artıb', 40, GREEN), 600, 300)]), 'artıb', 'pop')], keep=True)
fin(L); L.save()

# 257 Tam ədədlər
L = Lesson(B, 257)
nl, X = nline(-5, 5, y=250, size=28)
L.scene('Tam ədədlər: natural ədədlər, onların əksi olan mənfi ədədlər və sıfır.', [(L.layer([(nl, 400, 300)]), 0.03, 'fade')])
L.scene('Ədəd oxunda mənfi ədədlər sıfırdan solda yerləşir.', [(L.layer([(ring(330, 70, RED), (X(-5) + X(-1)) / 2, 290), (label('mənfi', 32, RED), (X(-5) + X(-1)) / 2, 380)]), 'mənfi', 'pop'), (L.layer([(label('müsbət', 32, GREEN), (X(1) + X(5)) / 2, 380)]), 'solda', 'pop')], keep=True)
L.scene('5 və mənfi 5 əks ədədlərdir.', [(L.layer([(dot(BLUE, 14), X(-5), 250), (dot(BLUE, 14), X(5), 250), arrow(X(0), 190, X(5), 190, BLUE), arrow(X(0), 190, X(-5), 190, BLUE)]), 'əks', 'pop')], keep=True)
fin(L); L.save()

# 258 Müqayisə
L = Lesson(B, 258)
nl, X = nline(-8, 2, y=250, size=28)
L.scene('Ədəd oxunda sağdakı ədəd soldakından böyükdür.', [(L.layer([(nl, 400, 300)]), 0.03, 'fade'), (L.layer([arrow(X(-6), 190, X(1), 190, GREEN), (label('böyüyür', 30, GREEN), 400, 150)]), 'sağdakı', 'pop')])
L.scene('Mənfi 2 və mənfi 7: mənfi 2 sağdadır.', [(L.layer([(dot(RED, 14), X(-7), 250), (dot(BLUE, 14), X(-2), 250)]), 'Mənfi 2', 'pop')], keep=True)
L.scene('Deməli, mənfi 2 böyükdür mənfi 7-dən. Mütləq qiyməti kiçik olan mənfi ədəd böyükdür.', [(L.layer([line('−2 > −7', 420, 70, GREEN)]), 'Deməli', 'pop')], keep=True)
fin(L); L.save()

# 259 Mütləq qiymət
L = Lesson(B, 259)
nl, X = nline(-8, 8, y=250, size=22)
L.scene('Mütləq qiymət ədəd oxunda nöqtədən sıfıra qədər olan məsafədir.', [(L.layer([(nl, 400, 300)]), 0.03, 'fade')])
L.scene('Mənfi 8-in mütləq qiyməti 8-dir. 8-in mütləq qiyməti də 8-dir.', [(L.layer([(dot(RED, 12), X(-8), 250), (hop(X, -8, 0, y=250, color=RED, label='8'), 400, 300)]), 'Mənfi 8-in', 'fade'), (L.layer([(dot(BLUE, 12), X(8), 250), (hop(X, 0, 8, y=250, color=BLUE, label='8'), 400, 300)]), '8-in mütləq', 'fade'), (L.layer([line('|−8| = 8,   |8| = 8', 420, 52)]), 'Mənfi 8-in', 'pop')], keep=True)
L.scene('Mütləq qiymət heç vaxt mənfi olmur.', [(L.layer([(label('|a| ≥ 0', 40, GREEN), 400, 520)]), 'heç vaxt', 'pop')], keep=True)
fin(L); L.save()

# 260 Tam ədədlərin toplanması
L = Lesson(B, 260)
nl, X = nline(-9, 1, y=330, size=24)
L.scene('Mənfi 5 üstəgəl mənfi 3. İşarələr eynidir: mütləq qiymətləri toplayıb mənfi yazırıq: mənfi 8.', [(L.layer([(nl, 400, 300)]), 0.03, 'fade'), (L.layer([(hop(X, 0, -5, y=330, color=RED, label='−5'), 400, 300)]), 'Mənfi 5', 'fade'), (L.layer([(hop(X, -5, -8, y=330, color=PURPLE, label='−3'), 400, 300)]), 'mənfi 3', 'fade'), (L.layer([line('−5 + (−3) = −8', 470, 56)]), 'toplayıb', 'pop')])
nl2, X2 = nline(-8, 2, y=330, size=24)
L.scene('Mənfi 7 üstəgəl 4. İşarələr müxtəlifdir: 7-dən 4-ü çıxıb böyüyün işarəsini yazırıq: mənfi 3.', [(L.layer([(nl2, 400, 300)]), 0.03, 'fade'), (L.layer([(hop(X2, 0, -7, y=330, color=RED, label='−7'), 400, 300)]), 'Mənfi 7', 'fade'), (L.layer([arrow(X2(-7), 395, X2(-3), 395, GREEN), (label('+4', 28, GREEN), (X2(-7) + X2(-3)) / 2, 425)]), 'üstəgəl 4', 'fade'), (L.layer([line('−7 + 4 = −3', 500, 56, GREEN)]), 'çıxıb', 'pop')])
fin(L); L.save()

# 261 Çıxma
L = Lesson(B, 261)
L.scene('Bir ədəddən digərini çıxmaq üçün azalana çıxılanın əksini əlavə edirik.', [(L.layer([(label('a − b = a + (−b)', 44, PURPLE), 400, 100)]), 'əksini', 'pop')])
L.scene('3 çıx 8 bərabərdir 3 üstəgəl mənfi 8, yəni mənfi 5.', [(L.layer([line('3 − 8 = 3 + (−8) = −5', 250, 54)]), '3 çıx 8', 'pop')], keep=True)
L.scene('5 çıx mənfi 3 bərabərdir 5 üstəgəl 3, yəni 8.', [(L.layer([line('5 − (−3) = 5 + 3 = 8', 390, 54, GREEN)]), '5 çıx', 'pop')], keep=True)
fin(L); L.save()

# 262 Vurma və bölmə
L = Lesson(B, 262)
L.scene('İşarələri eyni olan ədədlərin hasili müsbətdir: mənfi 6 vur mənfi 3 bərabərdir 18.', [(L.layer([(label('− · − = +', 40, GREEN), 400, 80), line('−6 · (−3) = 18', 170, 56, GREEN)]), 'eyni', 'pop')])
L.scene('İşarələri müxtəlif olanda hasil mənfidir: mənfi 4 vur 5 bərabərdir mənfi 20.', [(L.layer([(label('− · + = −', 40, RED), 400, 280), line('−4 · 5 = −20', 370, 56, RED)]), 'müxtəlif', 'pop')], keep=True)
L.scene('Bölmədə də belədir: mənfi 36 böl 4 bərabərdir mənfi 9.', [(L.layer([line('−36 : 4 = −9', 480, 56, RED)]), 'Bölmədə', 'pop')], keep=True)
fin(L); L.save()

# 263 Tam ədədlər üzərində əməllər
L = Lesson(B, 263)
L.scene('Mənfi 3 vur 4 üstəgəl 10. Əvvəl vurma.', [(L.layer([line('−3 · 4 + 10', 110, 70)]), 0.03, 'pop')])
L.scene('Mənfi 3 vur 4 bərabərdir mənfi 12.', [(L.layer([line('= −12 + 10', 260, 60, BLUE)]), 'bərabərdir', 'pop')], keep=True)
L.scene('Sonra mənfi 12 üstəgəl 10 bərabərdir mənfi 2.', [(L.layer([line('= −2', 400, 70, GREEN)]), 'Sonra', 'pop')], keep=True)
fin(L); L.save()


def cplane(n=4, cell=55, cx=400, cy=300):
    im, d = canvas()
    for i in range(-n, n + 1):
        d.line([(cx + i * cell, cy - n * cell), (cx + i * cell, cy + n * cell)], fill=(220, 220, 220, 255), width=2)
        d.line([(cx - n * cell, cy + i * cell), (cx + n * cell, cy + i * cell)], fill=(220, 220, 220, 255), width=2)
        if i:
            d.text((cx + i * cell, cy + 18), str(i), font=font(18), fill=INK + (255,), anchor='mm')
            d.text((cx - 16, cy - i * cell), str(i), font=font(18), fill=INK + (255,), anchor='mm')
    d.line([(cx - n * cell - 15, cy), (cx + n * cell + 15, cy)], fill=INK + (255,), width=4)
    d.line([(cx, cy + n * cell + 15), (cx, cy - n * cell - 15)], fill=INK + (255,), width=4)
    d.text((cx + n * cell + 22, cy - 18), 'x', font=font(26), fill=INK + (255,), anchor='mm')
    d.text((cx + 20, cy - n * cell - 18), 'y', font=font(26), fill=INK + (255,), anchor='mm')
    return im


PX = lambda x: 400 + x * 55
PY = lambda y: 300 - y * 55

# 264 Koordinat sistemi
L = Lesson(B, 264)
L.scene('Koordinat müstəvisində hər nöqtənin iki koordinatı var: absis x və ordinat y.', [(L.layer([(cplane(), 400, 300)]), 0.03, 'fade')])
L.scene('A (3; 2) nöqtəsinə çatmaq üçün başlanğıcdan 3 vahid sağa, 2 vahid yuxarı gedirik.', [(L.layer([arrow(PX(0), PY(0) - 3, PX(3), PY(0) - 3, BLUE)]), 'sağa', 'fade'), (L.layer([arrow(PX(3), PY(0), PX(3), PY(2), GREEN)]), 'yuxarı', 'fade'), (L.layer([(dot(RED, 12), PX(3), PY(2)), (label('A (3; 2)', 28, RED), PX(3) + 70, PY(2) - 30)]), 'gedirik', 'pop')], keep=True)
L.scene('Oxlar müstəvini dörd rübə bölür.', [(L.layer([(T(t, 40, PURPLE), PX(x), PY(y)) for t, x, y in [('I', 2.5, 3.3), ('II', -2.5, 3.3), ('III', -2.5, -2.5), ('IV', 2.5, -2.5)]]), 'dörd', 'pop')], keep=True)
fin(L); L.save()

# 265 Məsafə
L = Lesson(B, 265)
L.scene('A mənfi 3 və 4, B 5 və 4 nöqtələri eyni üfüqi xətt üzərindədir.', [(L.layer([(cplane(5, 46), 400, 300)]), 0.03, 'fade'), (L.layer([(dot(RED, 11), 400 - 3 * 46, 300 - 4 * 46), (dot(BLUE, 11), 400 + 5 * 46, 300 - 4 * 46), (T('A', 26, RED), 400 - 3 * 46, 300 - 4 * 46 - 26), (T('B', 26, BLUE), 400 + 5 * 46, 300 - 4 * 46 - 26)]), 'nöqtələri', 'pop')])
L.scene('Məsafə absislərin fərqinin mütləq qiymətidir: 5 çıx mənfi 3, yəni 8.', [(L.layer([arrow(400 - 3 * 46, 300 - 4 * 46 + 22, 400 + 5 * 46, 300 - 4 * 46 + 22, GREEN)]), 'Məsafə', 'fade'), (L.layer([(label('|5 − (−3)| = 8', 32, GREEN), 400, 36)]), '5 çıx', 'pop')], keep=True)
fin(L); L.save()

# 266 Simmetriya
L = Lesson(B, 266)
L.scene('A (3; 2) nöqtəsi.', [(L.layer([(cplane(), 400, 300)]), 0.03, 'fade'), (L.layer([(dot(RED, 12), PX(3), PY(2)), (T('A', 28, RED), PX(3) + 22, PY(2) - 22)]), 0.3, 'pop')])
L.scene('x oxuna nəzərən simmetrik nöqtə 3 və mənfi 2, y oxuna nəzərən simmetrik nöqtə mənfi 3 və 2-dir.', [(L.layer([(dot(BLUE, 12), PX(3), PY(-2)), (label('(3; −2)', 24, BLUE), PX(3) + 60, PY(-2) + 26)]), 'x oxuna', 'pop'), (L.layer([(dot(GREEN, 12), PX(-3), PY(2)), (label('(−3; 2)', 24, GREEN), PX(-3) - 85, PY(2) - 30)]), 'y oxuna', 'pop')], keep=True)
L.scene('Başlanğıc nöqtəyə nəzərən simmetrik nöqtə mənfi 3 və mənfi 2-dir.', [(L.layer([(dot(PURPLE, 12), PX(-3), PY(-2)), (label('(−3; −2)', 24, PURPLE), PX(-3) - 90, PY(-2) + 30)]), 'Başlanğıc', 'pop')], keep=True)
fin(L); L.save()
