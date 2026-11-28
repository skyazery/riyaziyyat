"""4-1 kitabının qısa video dərsləri (mövzu 143–170). Run: python3 tools/lessons41.py"""
from lessons import *

B = '4-1'
E = em
K = [ORANGE, BLUE, GREEN, RED, PURPLE, (0, 150, 136)]  # təklik, onluq, yüzlük, minlik, onminlik, yüzminlik


def C5(**kw):
    a = dict(xr=600, dx=56, y0=120, dy=82, size=64)
    a.update(kw)
    return Col(**a)


def colstep(L, C, say, k, i1, digs, car=None, ringrows=(0, 1), keep=True, extra=()):
    lay = [(L.layer(C.ring(k, ringrows[0], ringrows[1], K[k % 6])), 0.03, 'pop')]
    items = []
    for kk, ch in digs:
        items += C.digit(ch, kk, i1)
    if items:
        lay.append((L.layer(items), 'yazırıq' if 'yazırıq' in say else 'bərabərdir', 'pop'))
    if car:
        lay.append((L.layer(C.carry(car[1], car[0])), 'keçir' if 'keçir' in say else 0.85, 'fly'))
    lay += list(extra)
    L.scene(say, lay, keep=keep)


# 143 Çoxrəqəmli ədədlər
L = Lesson(B, 143)
digs = '325236'
xs = [100, 215, 330, 470, 585, 700]
L.scene('325236 ədədində rəqəmlər sağdan üç-üç qruplaşdırılır.', [(L.layer([(txt(ch, 100, INK), x, 150) for ch, x in zip(digs, xs)]), 0.05, 'pop'), (L.layer([(ring(330, 150, GREEN), 585, 150), (ring(330, 150, RED), 215, 150)]), 'üç-üç', 'pop')])
L.scene('Sağdakı qrup təkliklər sinfi, soldakı qrup minliklər sinfidir.', [(L.layer([(label('təkliklər sinfi', 32, GREEN), 585, 270)]), 'təkliklər', 'pop'), (L.layer([(label('minliklər sinfi', 32, RED), 215, 270)]), 'minliklər', 'pop')], keep=True)
names = ['yüzminlik', 'onminlik', 'minlik', 'yüzlük', 'onluq', 'təklik']
L.scene('3 yüzminlik, 2 onminlik, 5 minlik, 2 yüzlük, 3 onluq və 6 təklik.', [(L.layer([(T(f'{ch}', 40, K[5 - i]), x, 370), (T(nm, 21, K[5 - i]), x, 410)]), nm, 'pop') for i, (ch, x, nm) in enumerate(zip(digs, xs, names))], keep=True)
fin(L); L.save()

# 144 Müqayisə
L = Lesson(B, 144)
L.scene('10042 və 9435. Rəqəmləri çox olan ədəd böyükdür.', [(L.layer([(T('10042', 72, INK), 250, 120), (T('9435', 72, INK), 560, 120)]), 0.05, 'pop'), (L.layer([(T('5 rəqəm', 30, BLUE), 250, 200), (T('4 rəqəm', 30, BLUE), 560, 200)]), 'Rəqəmləri', 'pop'), (L.layer([(T('>', 72, RED), 410, 120)]), 'böyükdür', 'pop')])
C = C5(xr=500, y0=300, dy=86, size=70, dx=60)
L.scene('14328 və 14426. Rəqəmlərin sayı eynidir, ən yüksək mərtəbədən başlayırıq.', [(L.layer(C.num(14328, 0) + C.num(14426, 1)), 0.05, 'pop'), (L.layer(C.ring(4, 0, 1, GREY) + C.ring(3, 0, 1, GREY)), 'ən yüksək', 'pop')], keep=True)
L.scene('Yüzlüklərdə 3 kiçikdir 4-dən. Deməli, 14328 kiçikdir 14426-dan.', [(L.layer(C.ring(2, 0, 1, GREEN)), 'Yüzlüklərdə', 'pop'), (L.layer([(T('14328 < 14426', 52, RED), 400, 510)]), 'Deməli', 'pop')], keep=True)
fin(L); L.save()

# 145 Yuvarlaqlaşdırma
L = Lesson(B, 145)
L.scene('32318-i minliklərə qədər yuvarlaqlaşdıraq. Minliklərin sağındakı rəqəmə baxırıq: 3.', [(L.layer([(txt(c, 90, RED if i == 1 else BLUE if i == 2 else INK), 220 + i * 70, 120) for i, c in enumerate('32318')]), 0.05, 'pop'), (L.layer([(ring(76, 120, BLUE), 360, 120)]), 'sağındakı', 'pop')])
L.scene('3 kiçikdir 5-dən: minliklər dəyişmir, sağdakılar sıfır olur. 32318 təqribən 32000.', [(L.layer([(T('32318 ≈ 32000', 64, GREEN), 400, 240)]), 'təqribən', 'pop')], keep=True)
L.scene('276925-i onminliklərə qədər yuvarlaqlaşdıraq: sağdakı rəqəm 6-dır, 5-dən böyükdür. 7 artıb 8 olur: 276925 təqribən 280000.', [(L.layer([(txt(c, 80, RED if i == 1 else BLUE if i == 2 else INK), 200 + i * 60, 390) for i, c in enumerate('276925')]), 0.02, 'pop'), (L.layer([(ring(66, 110, BLUE), 320, 390)]), 'sağdakı', 'pop'), (L.layer([(T('276925 ≈ 280000', 58, GREEN), 400, 500)]), 'təqribən', 'pop')], keep=True)
fin(L); L.save()

# 146 Toplama
L = Lesson(B, 146)
C = C5()
L.scene('44134 üstəgəl 7628-i alt-alta toplayaq. Eyni mərtəbələr bir-birinin altında yazılır.', [(L.layer(C.setup([44134, 7628], '+')), 0.05, 'pop')])
colstep(L, C, 'Təkliklər: 4 üstəgəl 8 bərabərdir 12. 2-ni yazırıq, 1 keçir.', 0, 2, [(0, 2)], (1, 1))
colstep(L, C, 'Onluqlar: 3 üstəgəl 2 üstəgəl 1 bərabərdir 6. Yüzlüklər: 1 üstəgəl 6 bərabərdir 7.', 1, 2, [(1, 6), (2, 7)], extra=[(L.layer(C.ring(2, 0, 1, K[2])), 'Yüzlüklər', 'pop')])
colstep(L, C, 'Minliklər: 4 üstəgəl 7 bərabərdir 11. 1-i yazırıq, 1 keçir. Sonra 4 üstəgəl 1 bərabərdir 5. Cavab 51762.', 3, 2, [(3, 1)], (4, 1), extra=[(L.layer(C.digit(5, 4, 2)), 'Sonra', 'pop'), (L.layer(C.ring(4, 0, 0, K[4])), 'Sonra', 'pop')])
fin(L); L.save()

# 147 Çıxma
L = Lesson(B, 147)
C = C5()
L.scene('36235 çıx 14363.', [(L.layer(C.setup([36235, 14363], '−')), 0.05, 'pop')])
colstep(L, C, 'Təkliklər: 5 çıx 3 bərabərdir 2.', 0, 2, [(0, 2)])
colstep(L, C, '3-dən 6 çıxmaq olmur. 1 yüzlük ayırırıq: 13 çıx 6 bərabərdir 7.', 1, 2, [(1, 7)], extra=[(L.layer(C.cross(2) + C.carry(1, 2) + C.carry(13, 1)), 'ayırırıq', 'pop')])
colstep(L, C, '1-dən 3 çıxmaq olmur. 1 minlik ayırırıq: 11 çıx 3 bərabərdir 8. Sonra 5 çıx 4 bərabərdir 1, 3 çıx 1 bərabərdir 2. Cavab 21872.', 2, 2, [(2, 8)], extra=[(L.layer(C.cross(3) + C.carry(5, 3) + [(label('11', 24, RED, 3), C.x(2), C.y(0) - 92)]), 'ayırırıq', 'pop'), (L.layer(C.digit(1, 3, 2) + C.ring(3, 0, 1, K[3])), '5 çıx 4', 'pop'), (L.layer(C.digit(2, 4, 2) + C.ring(4, 0, 1, K[4])), '3 çıx 1', 'pop')])
fin(L); L.save()

# 148 Digər üsullar
L = Lesson(B, 148)
L.scene('1999 üstəgəl 112. 1999-u 2000-ə tamamlayırıq: 112-dən 1 götürürük.', [(L.layer([(T('1999 + 112', 70, INK), 400, 100)]), 0.05, 'pop'), (L.layer([(label('+1', 36, GREEN), 330, 180), (label('−1', 36, RED), 500, 180)]), 'tamamlayırıq', 'pop')])
L.scene('2000 üstəgəl 111 bərabərdir 2111.', [(L.layer(eq_items(['2000', '+', '111', '=', '2111'], 260, 62)), '2000', 'pop')], keep=True)
L.scene('2312 çıx 997. Hər iki ədədə 3 əlavə edirik: 2315 çıx 1000 bərabərdir 1315.', [(L.layer([(T('2312 − 997', 62, INK), 400, 370)]), 0.03, 'pop'), (L.layer([(label('+3', 32, ORANGE), 300, 430), (label('+3', 32, ORANGE), 500, 430)]), 'əlavə', 'pop'), (L.layer(eq_items(['2315', '−', '1000', '=', '1315'], 510, 56)), '2315', 'pop')], keep=True)
fin(L); L.save()

# 149 Dördrəqəmli ədədin vurulması
L = Lesson(B, 149)
C = C5(xr=520)
L.scene('1127 vur 5.', [(L.layer(C.setup([1127, 5], '·', 4)), 0.05, 'pop')])
colstep(L, C, 'Təkliklər: 7 vur 5 bərabərdir 35. 5-i yazırıq, 3 onluq keçir.', 0, 2, [(0, 5)], (1, 3))
colstep(L, C, 'Onluqlar: 2 vur 5 bərabərdir 10, üstəgəl 3 bərabərdir 13. 3-ü yazırıq, 1 keçir.', 1, 2, [(1, 3)], (2, 1), ringrows=(0, 0))
colstep(L, C, 'Yüzlüklər: 1 vur 5 üstəgəl 1 bərabərdir 6. Minliklər: 1 vur 5 bərabərdir 5. Cavab 5635.', 2, 2, [(2, 6)], ringrows=(0, 0), extra=[(L.layer(C.ring(3, 0, 0, K[3]) + C.digit(5, 3, 2)), 'Minliklər', 'pop')])
fin(L); L.save()

# 150 Çoxrəqəmli ədədin vurulması
L = Lesson(B, 150)
C = C5()
L.scene('21354 vur 3. Mərtəbələri sağdan sola vururuq.', [(L.layer(C.setup([21354, 3], '·', 5)), 0.05, 'pop')])
colstep(L, C, '4 vur 3 bərabərdir 12: 2-ni yazırıq, 1 keçir. 5 vur 3 üstəgəl 1 bərabərdir 16: 6-nı yazırıq, 1 keçir.', 0, 2, [(0, 2)], (1, 1), extra=[(L.layer(C.ring(1, 0, 0, K[1]) + C.digit(6, 1, 2) + C.carry(1, 2)), '5 vur 3', 'pop')])
colstep(L, C, '3 vur 3 üstəgəl 1 bərabərdir 10: 0 yazırıq, 1 keçir. 1 vur 3 üstəgəl 1 bərabərdir 4. 2 vur 3 bərabərdir 6. Cavab 64062.', 2, 2, [(2, 0)], (3, 1), ringrows=(0, 0), extra=[(L.layer(C.ring(3, 0, 0, K[3]) + C.digit(4, 3, 2)), '1 vur 3', 'pop'), (L.layer(C.ring(4, 0, 0, K[4]) + C.digit(6, 4, 2)), '2 vur 3', 'pop')])
fin(L); L.save()

# 151 Dördrəqəmli ədədin bölünməsi
L = Lesson(B, 151)
L.scene('5384 böl 4. Bölünəni hissələrə ayıraq: 4000, 1200, 160 və 24.', [(L.layer([(T('5384 : 4', 70, INK), 400, 80)]), 0.05, 'pop'), (L.layer([(T('5384 = 4000 + 1200 + 160 + 24', 38, BLUE), 400, 170)]), 'hissələrə', 'pop')])
parts = [('4000 : 4 = 1000', RED, '4000'), ('1200 : 4 = 300', GREEN, '1200'), ('160 : 4 = 40', BLUE, '160'), ('24 : 4 = 6', ORANGE, '24')]
L.scene('4000 böl 4 bərabərdir 1000. 1200 böl 4 bərabərdir 300. 160 böl 4 bərabərdir 40. 24 böl 4 bərabərdir 6.', [(L.layer([(T(t, 44, c), 400, 250 + i * 58)]), w + ' böl', 'pop') for i, (t, c, w) in enumerate(parts)], keep=True)
L.scene('Toplayırıq: 1000 üstəgəl 300 üstəgəl 40 üstəgəl 6 bərabərdir 1346.', [(L.layer([(T('5384 : 4 = 1346', 60, INK), 400, 520)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 152 Çoxrəqəmli ədədin bölünməsi
L = Lesson(B, 152)
L.scene('25632 böl 8. İlk rəqəm 2 kiçikdir 8-dən. Ona görə ilk iki rəqəmi birlikdə bölürük: 25.', [(L.layer([(txt(c, 84, INK), 200 + i * 62, 100) for i, c in enumerate('25632')] + [(T(': 8', 84, BLUE), 560, 100)]), 0.03, 'pop'), (L.layer([(ring(140, 120, RED), 231, 100)]), 'ilk iki', 'pop')])
steps = [('25 : 8 = 3 (qalıq 1)', '25 böl 8'), ('16 : 8 = 2', '16 böl 8'), ('3 : 8 = 0 (qalıq 3)', '3 böl 8'), ('32 : 8 = 4', '32 böl 8')]
L.scene('25 böl 8 bərabərdir 3, qalıq 1. 16 böl 8 bərabərdir 2. 3 böl 8 bərabərdir 0, qalıq 3. 32 böl 8 bərabərdir 4.', [(L.layer([(T(t, 42, BLUE), 400, 210 + i * 62)]), w, 'pop') for i, (t, w) in enumerate(steps)], keep=True)
L.scene('Cavab 3204.', [(L.layer([(T('25632 : 8 = 3204', 60, GREEN), 400, 520)]), 'Cavab', 'pop')], keep=True)
fin(L); L.save()

# 153 Bölənlər və bölünənlər
L = Lesson(B, 153)
L.scene('6-nı bərabər sətirlərə düzək: 1 sətir 6, 2 sətir 3 nöqtə. 6-nın bölənləri 1, 2, 3 və 6-dır.', [(L.layer(dots(1, 6, 90, 110, 40, 40, BLUE, 15)), '1 sətir', 'pop'), (L.layer(dots(2, 3, 440, 90, 50, 44, BLUE, 15)), '2 sətir', 'pop'), (L.layer([(label('1, 2, 3, 6', 44, BLUE), 400, 230)]), 'bölənləri', 'pop')])
nl, X = nline(0, 12, y=410, size=24, marks=(3, 6, 9, 12))
L.scene('3-ə tam bölünən ədədlər onun bölünənləridir: 3, 6, 9, 12 və sairə.', [(L.layer([(nl, 400, 300)]), 0.03, 'fade')] + seq([L.layer([(hop(X, v, v + 3, y=410, color=GREEN), 400, 300)]) for v in (0, 3, 6, 9)], 0.35, 0.85, 'fade'), keep=True)
L.scene('7-nin yalnız iki böləni var: 1 və 7. Belə ədəd sadə ədəddir.', [(L.layer([(label('7: 1 və 7 → sadə ədəd', 40, RED), 400, 530)]), '7-nin', 'pop')], keep=True)
fin(L); L.save()

# 154 Vurma və bölmənin digər üsulları
L = Lesson(B, 154)
L.scene('994 vur 7. 994 – bu, 1000 çıx 6-dır.', [(L.layer([(T('994 · 7 = (1000 − 6) · 7', 52, INK), 400, 100)]), 0.05, 'pop')])
L.scene('7000 çıx 42 bərabərdir 6958.', [(L.layer(eq_items(['7000', '−', '42', '=', '6958'], 210, 58)), '7000', 'pop')], keep=True)
L.scene('6324 böl 3: 6000 böl 3, 300 böl 3 və 24 böl 3. Cəmi 2000 üstəgəl 100 üstəgəl 8 bərabərdir 2108.', [(L.layer([(T('6000 : 3 + 300 : 3 + 24 : 3', 44, BLUE), 400, 360)]), '6000', 'pop'), (L.layer([(T('= 2000 + 100 + 8 = 2108', 44, GREEN), 400, 440)]), 'Cəmi', 'pop')], keep=True)
fin(L); L.save()

# 155 Ədədi ifadələr
L = Lesson(B, 155)
L.scene('Əvvəlcə mötərizənin içində bölmə: 35 böl 5 bərabərdir 7.', [(L.layer([(T('(17 − 35 : 5) · 4 + 15', 58, INK), 400, 90)]), 0.02, 'pop'), (L.layer([(T('35 : 5 = 7', 44, ORANGE), 400, 190)]), '35 böl 5', 'pop')])
L.scene('Sonra 17 çıx 7 bərabərdir 10.', [(L.layer([(T('17 − 7 = 10', 44, BLUE), 400, 270)]), '17', 'pop')], keep=True)
L.scene('Sonra vurma: 10 vur 4 bərabərdir 40. Ən sonda toplama: 40 üstəgəl 15 bərabərdir 55.', [(L.layer([(T('10 · 4 = 40', 44, PURPLE), 400, 350)]), 'vurma', 'pop'), (L.layer([(T('40 + 15 = 55', 54, GREEN), 400, 450)]), 'toplama', 'pop')], keep=True)
fin(L); L.save()

# 156 Dəyişəni olan ifadələr
L = Lesson(B, 156)
L.scene('a bərabərdir 15, b bərabərdir 3.', [(L.layer([(T('a : 5 + 8 · b − 1', 64, INK), 400, 90)]), 0.02, 'pop'), (L.layer([(label('a = 15', 40, RED), 300, 190), (label('b = 3', 40, BLUE), 500, 190)]), 'a bərabərdir', 'pop')])
L.scene('Hərflərin yerinə qiymətləri yazırıq: 15 böl 5 üstəgəl 8 vur 3 çıx 1.', [(L.layer([(T('15 : 5 + 8 · 3 − 1', 60, INK), 400, 300)]), 'yazırıq', 'pop')], keep=True)
L.scene('3 üstəgəl 24 çıx 1 bərabərdir 26.', [(L.layer(eq_items(['3', '+', '24', '−', '1', '=', '26'], 430, 62)), '3 üstəgəl', 'pop')], keep=True)
fin(L); L.save()

# 157 Tənlik
L = Lesson(B, 157)
L.scene('3 vur x bərabərdir 12. Məchul vuruğu tapmaq üçün hasili məlum vuruğa bölürük: x bərabərdir 4.', [(L.layer([(T('3 · x = 12', 50, INK), 190, 120)]), 0.02, 'pop'), (L.layer([(T('x = 12 : 3 = 4', 44, GREEN), 570, 120)]), 'bölürük', 'pop')])
L.scene('x böl 2 bərabərdir 4. Məchul bölünəni tapmaq üçün qisməti bölənə vururuq: x bərabərdir 8.', [(L.layer([(T('x : 2 = 4', 50, INK), 190, 270)]), 0.02, 'pop'), (L.layer([(T('x = 4 · 2 = 8', 44, GREEN), 570, 270)]), 'vururuq', 'pop')], keep=True)
L.scene('30 böl x bərabərdir 5. Məchul böləni tapmaq üçün bölünəni qismətə bölürük: x bərabərdir 6.', [(L.layer([(T('30 : x = 5', 50, INK), 190, 420)]), 0.02, 'pop'), (L.layer([(T('x = 30 : 5 = 6', 44, GREEN), 570, 420)]), 'bölürük', 'pop')], keep=True)
fin(L); L.save()

# 158 Tənlik qurmaqla məsələ həlli
L = Lesson(B, 158)
L.scene('Samir 2 qutu çay aldı. Bir qutunun qiymətini x ilə işarə edirik.', [(L.layer([(E('🍵', 80), 200, 120), (E('🍵', 80), 300, 120)]), '2 qutu', 'pop'), (L.layer([(label('x', 40, PURPLE), 200, 210), (label('x', 40, PURPLE), 300, 210)]), 'x ilə', 'pop')])
L.scene('O, 5 manat üstəgəl 1 manat ödədi. Tənlik: 2 vur x bərabərdir 5 üstəgəl 1.', [(L.layer([(label('5 man + 1 man', 40, ORANGE), 580, 160)]), '5 manat', 'pop'), (L.layer([(T('2 · x = 5 + 1', 60, INK), 400, 330)]), 'Tənlik', 'pop')], keep=True)
L.scene('2 vur x bərabərdir 6, x bərabərdir 3. Bir qutu çay 3 manatdır.', [(L.layer([(T('2 · x = 6,  x = 3', 56, GREEN), 400, 440)]), '2 vur', 'pop'), (L.layer([(label('1 qutu = 3 man', 40, GREEN), 400, 525)]), 'Bir qutu', 'pop')], keep=True)
fin(L); L.save()

# 159 Qanunauyğunluq
L = Lesson(B, 159)
s1 = [2, 5, 8, 11]
L.scene('2, 5, 8, 11. Hər dəfə 3 əlavə olunur.', [(L.layer(numcards(s1, 130, dx=160, size=60)), 0.03, 'pop')] + seq([L.layer([(label('+3', 30, GREEN), 160 + i * 160, 220)]) for i in range(3)], 0.5, 0.9))
s2 = [3, 12, 48, 192]
L.scene('3, 12, 48, 192. Burada hər ədəd 4-ə vurulur.', [(L.layer(numcards(s2, 340, dx=160, size=60)), 0.03, 'pop')] + seq([L.layer([(label('·4', 30, PURPLE), 160 + i * 160, 430)]) for i in range(3)], 0.5, 0.9), keep=True)
L.scene('Qaydanı bilərək növbəti ədədi tapırıq: 11 üstəgəl 3 bərabərdir 14.', [(L.layer([(label('+3 → 14', 34, RED), 640, 220)]), '14', 'pop')], keep=True)
fin(L); L.save()

# 160 İkirəqəmli ədədə vurma
L = Lesson(B, 160)
C = C5(xr=560, y0=100, dy=76, size=60)
L.scene('243 vur 32.', [(L.layer(C.setup([243, 32], '·')), 0.05, 'pop')])
L.scene('Əvvəlcə 243-ü 2-yə vururuq: 486.', [(L.layer(C.ring(0, 1, 1, ORANGE)), '2-yə', 'pop'), (L.layer(C.num(486, 2, BLUE)), '486', 'pop')], keep=True)
L.scene('Sonra 30-a vururuq: 7290.', [(L.layer(C.ring(1, 1, 1, BLUE)), '30-a', 'pop'), (L.layer(C.num(7290, 3, PURPLE)), '7290', 'pop')], keep=True)
L.scene('Natamam hasilləri toplayırıq: 486 üstəgəl 7290 bərabərdir 7776.', [(L.layer(C.num(7776, 4.3, GREEN)), 'bərabərdir', 'pop'), (L.layer([(T('+', 50, BLUE), C.x(4) - 20, C.y(3))]), 'toplayırıq', 'pop')], keep=True)
fin(L); L.save()

# 161 Üçrəqəmli ədədə vurma
L = Lesson(B, 161)
L.scene('214 vur 123. Üç natamam hasil tapırıq.', [(L.layer([(T('214 · 123', 70, INK), 400, 90)]), 0.03, 'pop')])
L.scene('214 vur 3 bərabərdir 642. 214 vur 20 bərabərdir 4280. 214 vur 100 bərabərdir 21400.', [(L.layer([(T('214 · 3 = 642', 46, ORANGE), 400, 190)]), '214 vur 3', 'pop'), (L.layer([(T('214 · 20 = 4280', 46, BLUE), 400, 260)]), '214 vur 20', 'pop'), (L.layer([(T('214 · 100 = 21400', 46, GREEN), 400, 330)]), '214 vur 100', 'pop')], keep=True)
L.scene('Toplayırıq: 642 üstəgəl 4280 üstəgəl 21400 bərabərdir 26322.', [(L.layer([(T('642 + 4280 + 21400 = 26322', 42, INK), 400, 450)]), 'Toplayırıq', 'pop')], keep=True)
fin(L); L.save()

# 162 İkirəqəmli ədədin ikirəqəmli ədədə bölünməsi
L = Lesson(B, 162)
L.scene('96 böl 32. Qisməti təxmin edirik: 3.', [(L.layer([(T('96 : 32 = ?', 64, INK), 400, 110)]), 0.03, 'pop'), (L.layer([(label('3?', 40, ORANGE), 650, 110)]), 'təxmin', 'pop')])
L.scene('Vurma ilə yoxlayırıq: 32 vur 3 bərabərdir 96. Deməli, 96 böl 32 bərabərdir 3.', [(L.layer([(T('32 · 3 = 96 ✓', 52, GREEN), 400, 220)]), 'yoxlayırıq', 'pop'), (L.layer([(T('96 : 32 = 3', 56, BLUE), 400, 310)]), 'Deməli', 'pop')], keep=True)
L.scene('84 böl 14 bərabərdir 6, çünki 14 vur 6 bərabərdir 84.', [(L.layer([(T('84 : 14 = 6', 56, BLUE), 400, 420)]), '84', 'pop'), (L.layer([(T('14 · 6 = 84 ✓', 46, GREEN), 400, 500)]), 'çünki', 'pop')], keep=True)
fin(L); L.save()

# 163 Çoxrəqəmli ədədin ikirəqəmli ədədə bölünməsi
L = Lesson(B, 163)
L.scene('2448 böl 24. İlk natamam bölünən 24-dür: 24 böl 24 bərabərdir 1.', [(L.layer([(txt(c, 80, INK), 210 + i * 60, 100) for i, c in enumerate('2448')] + [(T(': 24', 80, BLUE), 530, 100)]), 0.03, 'pop'), (L.layer([(ring(130, 110, RED), 240, 100)]), 'İlk', 'pop'), (L.layer([(T('24 : 24 = 1', 44, RED), 400, 220)]), 'bərabərdir 1', 'pop')])
L.scene('Sonra 4: 4 böl 24 bərabərdir 0.', [(L.layer([(T('4 : 24 = 0', 44, GREY), 400, 290)]), 'Sonra', 'pop')], keep=True)
L.scene('Sonra 48: 48 böl 24 bərabərdir 2. Cavab 102.', [(L.layer([(T('48 : 24 = 2', 44, BLUE), 400, 360)]), '48 böl', 'pop'), (L.layer([(T('2448 : 24 = 102', 58, GREEN), 400, 470)]), 'Cavab', 'pop')], keep=True)
fin(L); L.save()

# 164 Çevrə


def circ(stage):
    im, d = canvas()
    cx, cy, r = 330, 300, 170
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE + (255,), width=6)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=INK + (255,))
    d.text((cx - 22, cy + 26), 'O', font=font(32), fill=INK + (255,), anchor='mm')
    if stage >= 1:
        d.line([(cx, cy), (cx + r * 0.7071, cy - r * 0.7071)], fill=RED + (255,), width=6)
    if stage >= 2:
        d.line([(cx - r, cy), (cx + r, cy)], fill=GREEN + (255,), width=6)
    return im


L = Lesson(B, 164)
L.scene('Çevrənin bütün nöqtələri mərkəzdən eyni məsafədədir. O – mərkəzdir.', [(L.layer([(circ(0), 400, 300)]), 0.03, 'fade')])
L.scene('Mərkəzi çevrənin nöqtəsi ilə birləşdirən parça radiusdur.', [(L.layer([(circ(1), 400, 300)]), 'parça', 'fade'), (L.layer([(label('radius', 36, RED), 660, 160)]), 'radiusdur', 'pop')])
L.scene('Mərkəzdən keçən parça diametrdir. Diametr radiusdan 2 dəfə böyükdür.', [(L.layer([(circ(2), 400, 300), (label('radius', 36, RED), 660, 160)]), 0.0, 'fade'), (L.layer([(label('diametr', 36, GREEN), 660, 300)]), 'diametrdir', 'pop'), (L.layer([(label('d = 2 · r', 40, INK), 660, 420)]), '2 dəfə', 'pop')])
fin(L); L.save()

# 165 Bucaq


def angle(deg, cx, cy, r=110, color=BLUE, arc=True):
    im, d = canvas()
    d.line([(cx, cy), (cx + r, cy)], fill=color + (255,), width=6)
    a = math.radians(deg)
    d.line([(cx, cy), (cx + r * math.cos(a), cy - r * math.sin(a))], fill=color + (255,), width=6)
    if deg == 90:
        d.rectangle([cx, cy - 26, cx + 26, cy], outline=RED + (255,), width=4)
    elif arc:
        d.arc([cx - 34, cy - 34, cx + 34, cy + 34], -deg, 0, fill=RED + (255,), width=4)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=INK + (255,))
    return (im, W / 2, H / 2)


L = Lesson(B, 165)
L.scene('Bucaqlar dərəcə ilə ölçülür. Düz bucaq 90°-dir.', [(L.layer([angle(90, 90, 250, 110, RED)]), 'Düz', 'pop'), (L.layer([(T('90°', 34, RED), 145, 300)]), '90', 'pop')])
L.scene('90°-dən kiçik bucaq iti bucaqdır.', [(L.layer([angle(45, 270, 250, 110, BLUE)]), 'kiçik', 'pop'), (L.layer([(T('iti', 34, BLUE), 325, 300)]), 'iti', 'pop')], keep=True)
L.scene('90°-dən böyük, 180°-dən kiçik bucaq kor bucaqdır.', [(L.layer([angle(130, 520, 250, 110, PURPLE)]), 'böyük', 'pop'), (L.layer([(T('kor', 34, PURPLE), 520, 300)]), 'kor', 'pop')], keep=True)
L.scene('Açıq bucaq 180°-dir.', [(L.layer([angle(180, 400, 440, 150, GREEN)]), 'Açıq', 'pop'), (L.layer([(T('180°', 34, GREEN), 400, 490)]), '180', 'pop')], keep=True)
fin(L); L.save()

# 166 Transportir


def protractor(deg=None, cx=400, cy=430, r=250):
    im, d = canvas()
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(220, 235, 255, 230), outline=BLUE + (255,), width=4)
    for k in range(0, 181, 10):
        a = math.radians(k)
        x0, y0 = cx + r * math.cos(a), cy - r * math.sin(a)
        L_ = 22 if k % 30 == 0 else 12
        x1, y1 = cx + (r - L_) * math.cos(a), cy - (r - L_) * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=INK + (255,), width=3)
        if k % 30 == 0:
            d.text((cx + (r - 45) * math.cos(a), cy - (r - 45) * math.sin(a)), str(k), font=font(22), fill=INK + (255,), anchor='mm')
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED + (255,))
    return im


L = Lesson(B, 166)
L.scene('Bucağı transportirlə ölçürük.', [(L.layer([angle(60, 400, 430, 300, PURPLE, False)]), 0.05, 'pop'), (L.layer([(protractor(), 400, 300)]), 'transportirlə', 'fade')])
L.scene('Mərkəzi bucağın təpəsinə qoyuruq, sıfır xəttini bir tərəflə üst-üstə salırıq.', [(L.layer([(ring(60, 60, RED), 400, 430)]), 'təpəsinə', 'pop'), (L.layer([(ring(110, 60, ORANGE), 610, 430)]), 'sıfır', 'pop')], keep=True)
L.scene('Digər tərəf 60 bölgüsündən keçir. Bucaq 60°-dir.', [(L.layer([(ring(70, 60, GREEN), 400 + 205 * 0.5, 430 - 205 * 0.866)]), '60 bölgüsündən', 'pop'), (L.layer([(label('60°', 44, GREEN), 400, 520)]), 'Bucaq', 'pop')], keep=True)
fin(L); L.save()

# 167 Koordinat şəbəkəsi


def cgrid(n=6, cell=60, x0=160, y0=500):
    im, d = canvas()
    for i in range(n + 1):
        d.line([(x0 + i * cell, y0), (x0 + i * cell, y0 - n * cell)], fill=(210, 210, 210, 255), width=2)
        d.line([(x0, y0 - i * cell), (x0 + n * cell, y0 - i * cell)], fill=(210, 210, 210, 255), width=2)
        d.text((x0 + i * cell, y0 + 24), str(i), font=font(24), fill=INK + (255,), anchor='mm')
        if i:
            d.text((x0 - 22, y0 - i * cell), str(i), font=font(24), fill=INK + (255,), anchor='mm')
    d.line([(x0, y0), (x0 + n * cell + 20, y0)], fill=INK + (255,), width=4)
    d.line([(x0, y0), (x0, y0 - n * cell - 20)], fill=INK + (255,), width=4)
    return im


GX = lambda v: 160 + v * 60
GY = lambda v: 500 - v * 60
L = Lesson(B, 167)
L.scene('Nöqtənin yerini iki ədədlə göstəririk. A (3; 2) nöqtəsini tapaq.', [(L.layer([(cgrid(), 400, 300)]), 0.03, 'fade'), (L.layer([(label('A (3; 2)', 40, RED), 650, 120)]), 'A', 'pop')])
L.scene('Əvvəlcə üfüqi ox üzrə sağa 3 vahid sayırıq.', [(L.layer([arrow(GX(0), GY(0) - 4, GX(3), GY(0) - 4, BLUE)]), 'sağa', 'fade')], keep=True)
L.scene('Sonra şaquli ox üzrə yuxarı 2 vahid. Bu, A nöqtəsidir.', [(L.layer([arrow(GX(3), GY(0), GX(3), GY(2), GREEN)]), 'yuxarı', 'fade'), (L.layer([(dot(RED, 14), GX(3), GY(2)), (T('A', 36, RED), GX(3) + 26, GY(2) - 26)]), 'Bu, A', 'pop')], keep=True)
fin(L); L.save()

# 168 Ornament


def rhomb(color, s=60):
    im = Image.new('RGBA', (2 * s + 4, 2 * s + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(s + 2, 2), (2 * s + 2, s + 2), (s + 2, 2 * s + 2), (2, s + 2)], fill=color + (255,), outline=INK + (255,))
    d.polygon([(s + 2, s * 0.5), (s * 1.5, s + 2), (s + 2, s * 1.5), (s * 0.5, s + 2)], fill=(250, 230, 160, 255))
    return im


L = Lesson(B, 168)
L.scene('Ornament fiqurların qayda ilə təkrarlanmasından yaranır.', [(L.layer([(rhomb(RED), 130, 160)]), 0.05, 'pop')])
L.scene('Fiquru sürüşdürüb təkrarlayırıq.', seq([L.layer([(rhomb(RED), 130 + i * 135, 160)]) for i in range(1, 5)], 0.25, 0.9, 'fly'), keep=True)
L.scene('Simmetrik yerləşdirəndə gözəl naxış alınır. Azərbaycan xalçalarında belə naxışlar çoxdur.', [(L.layer([(rhomb(BLUE if i % 2 else GREEN, 45), 120 + i * 95, 380) for i in range(7)]), 'Simmetrik', 'pop'), (L.layer([(E('🧶', 70), 400, 510)]), 'xalçalarında', 'pop')], keep=True)
fin(L); L.save()

# 169 Açılış


def net(cell=90, x0=220, y0=60):
    im, d = canvas()
    cells = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]
    for i, (c, r) in enumerate(cells):
        d.rectangle([x0 + c * cell, y0 + r * cell, x0 + (c + 1) * cell, y0 + (r + 1) * cell], fill=(200, 230, 200, 255), outline=GREEN + (255,), width=5)
        d.text((x0 + c * cell + cell / 2, y0 + r * cell + cell / 2), str(i + 1), font=font(34), fill=GREEN + (255,), anchor='mm')
    return im




def cube3(cx, cy, s=130, o=50, color=(180, 225, 180)):
    im, d = canvas()
    F = [(cx - s / 2, cy - s / 2 + o / 2), (cx + s / 2, cy - s / 2 + o / 2), (cx + s / 2, cy + s / 2 + o / 2), (cx - s / 2, cy + s / 2 + o / 2)]
    Bk = [(x + o, y - o) for x, y in F]
    lt = tuple(min(255, v + 30) for v in color)
    d.polygon([F[0], F[1], Bk[1], Bk[0]], fill=lt + (255,), outline=INK + (255,), width=5)
    d.polygon([F[1], F[2], Bk[2], Bk[1]], fill=lt + (255,), outline=INK + (255,), width=5)
    d.polygon(F, fill=color + (255,), outline=INK + (255,), width=5)
    return im


def rnet(a=150, b=80, c=60, x0=None, y0=110):
    """düzbucaqlı paralelepipedin açılışı: 6 düzbucaqlı"""
    im, d = canvas()
    x0 = x0 if x0 is not None else 400 - (2 * a + 2 * c) / 2
    rects = [(c, 0, a, c), (0, c, c, b), (c, c, a, b), (c + a, c, c, b), (2 * c + a, c, a, b), (c, c + b, a, c)]
    for i, (x, y, w, h) in enumerate(rects):
        d.rectangle([x0 + x, y0 + y, x0 + x + w, y0 + y + h], fill=(250, 220, 170, 255), outline=ORANGE + (255,), width=5)
        d.text((x0 + x + w / 2, y0 + y + h / 2), str(i + 1), font=font(30), fill=ORANGE + (255,), anchor='mm')
    return im


L = Lesson(B, 169)
L.scene('Kubun bütün üzlərini müstəvi üzərinə açaq.', [(L.layer([(cube3(400, 260, 170, 60), 400, 300)]), 0.05, 'pop')])
L.scene('Bu, kubun açılışıdır. O, 6 bərabər kvadratdan ibarətdir.', [(L.layer([(net(), 400, 300)]), 'açılışıdır', 'fade'), (L.layer([(label('6 kvadrat', 40, GREEN), 400, 520)]), '6 bərabər', 'pop')])
L.scene('Düzbucaqlı paralelepipedin açılışı isə 6 düzbucaqlıdan ibarətdir.', [(L.layer([(rnet(), 400, 300)]), 'açılışı', 'fade'), (L.layer([(label('6 düzbucaqlı', 40, ORANGE), 400, 530)]), '6 düzbucaqlı', 'pop')])
fin(L); L.save()

# 170 Fiqurların görünüşü


def stack(cols, cell=60, x0=200, y0=480, front=False):
    """cols: hər sütunda neçə kub (önündən); front=True yalnız kvadratlar"""
    im, d = canvas()
    o = 0 if front else 22
    for c, n in enumerate(cols):
        for r in range(n):
            x, y = x0 + c * cell, y0 - (r + 1) * cell
            if not front:
                d.polygon([(x, y), (x + o, y - o), (x + cell + o, y - o), (x + cell, y)], fill=(200, 220, 250, 255), outline=INK + (255,), width=3)
                d.polygon([(x + cell, y), (x + cell + o, y - o), (x + cell + o, y + cell - o), (x + cell, y + cell)], fill=(170, 200, 240, 255), outline=INK + (255,), width=3)
            d.rectangle([x, y, x + cell, y + cell], fill=(140, 180, 235, 255) if not front else (255, 220, 150, 255), outline=INK + (255,), width=3)
    return im


L = Lesson(B, 170)
L.scene('Kublardan fiqur qurulub.', [(L.layer([(stack([3, 1, 2], x0=120), 400, 300)]), 0.05, 'pop')])
L.scene('Önündən baxanda hər sütunda neçə kub olduğunu sayırıq: 3, 1 və 2.', [(L.layer([(stack([3, 1, 2], x0=460, front=True), 400, 300)]), 'Önündən', 'fade'), (L.layer([(T(str(n), 40, RED), 490 + i * 60, 520) for i, n in enumerate([3, 1, 2])]), '3, 1', 'pop')], keep=True)
L.scene('Yanından və yuxarıdan baxanda başqa şəkillər görürük.', [(L.layer([(stack([3], cell=40, x0=120, y0=230, front=True), 400, 300), (T('yanından', 28, PURPLE), 140, 255)]), 'Yanından', 'pop'), (L.layer([(stack([1, 1, 1], cell=40, x0=520, y0=200, front=True), 400, 300), (T('yuxarıdan', 28, PURPLE), 580, 225)]), 'yuxarıdan', 'pop')], keep=True)
fin(L); L.save()
