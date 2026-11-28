"""5-1 kitabının qısa video dərsləri (mövzu 191–223). Run: python3 tools/lessons51.py"""
from lessons import *

B = '5-1'
E = em


def line(s, y, size=54, color=INK, x=400):
    return (T(s, size, color), x, y)


def steps(L, items, keep=True):
    """items: [(say, [(mətn, y, ölçü, rəng)], söz)]"""
    for k, (say, rows, word) in enumerate(items):
        L.scene(say, [(L.layer([line(t, y, sz, c) for t, y, sz, c in rows]), word, 'pop')], keep=keep and k > 0)


# 191 Natural ədədlər
L = Lesson(B, 191)
it, xs = chars('2 345 607', 400, 130, 96)
L.scene('Çoxrəqəmli ədədi sağdan üç-üç siniflərə ayırırıq.', [(L.layer(it), 0.03, 'pop')])
L.scene('Təkliklər, minliklər və milyonlar sinfi.', [(L.layer([(ring(220, 140, GREEN), (xs[6] + xs[8]) / 2, 130), (label('təkliklər', 28, GREEN), (xs[6] + xs[8]) / 2, 250)]), 'Təkliklər', 'pop'), (L.layer([(ring(220, 140, BLUE), (xs[2] + xs[4]) / 2, 130), (label('minliklər', 28, BLUE), (xs[2] + xs[4]) / 2, 250)]), 'minliklər', 'pop'), (L.layer([(ring(90, 140, RED), xs[0], 130), (label('milyonlar', 28, RED), xs[0], 250)]), 'milyonlar', 'pop')], keep=True)
L.scene('Belə oxunur: iki milyon üç yüz qırx beş min altı yüz yeddi.', [(L.layer([(label('iki milyon', 34, RED), 400, 350), (label('üç yüz qırx beş min', 34, BLUE), 400, 420), (label('altı yüz yeddi', 34, GREEN), 400, 490)]), 'iki milyon', 'pop')], keep=True)
fin(L); L.save()

# 192 Müqayisə
L = Lesson(B, 192)
L.scene('Rəqəmlərinin sayı çox olan natural ədəd böyükdür: 1000000 böyükdür 999999-dan.', [(L.layer([line('1 000 000 > 999 999', 120, 60)]), 'böyükdür', 'pop')])
C = Col(xr=620, dx=62, y0=280, dy=86, size=70)
L.scene('Rəqəmlərin sayı eyni olanda soldan başlayaraq müqayisə edirik: 3456789 və 3465789.', [(L.layer(C.num(3456789, 0) + C.num(3465789, 1)), 0.03, 'pop'), (L.layer(C.ring(6, 0, 1, GREY) + C.ring(5, 0, 1, GREY)), 'soldan', 'pop')], keep=True)
L.scene('Onminliklərdə 5 kiçikdir 6-dan. Deməli, 3456789 kiçikdir 3465789-dan.', [(L.layer(C.ring(4, 0, 1, RED)), 'Onminliklərdə', 'pop'), (L.layer([line('3 456 789 < 3 465 789', 510, 50, RED)]), 'Deməli', 'pop')], keep=True)
fin(L); L.save()

# 193 Yuvarlaqlaşdırma
L = Lesson(B, 193)
it, xs = chars('4678', 400, 130, 110, colors={1: RED, 2: BLUE})
L.scene('4678-i yüzlüklərə qədər yuvarlaqlaşdıraq. Yüzlüklərdən sağdakı rəqəmə baxırıq: 7.', [(L.layer(it), 0.03, 'pop'), (L.layer([(ring(80, 140, BLUE), xs[2], 130)]), 'sağdakı', 'pop')])
L.scene('7 – 5, 6, 7, 8, 9-dan biridir. Yüzlüklər bir vahid artır: 6 olur 7.', [(L.layer([(label('0 1 2 3 4 → dəyişmir', 32, GREY), 400, 270), (label('5 6 7 8 9 → +1', 32, GREEN), 400, 330)]), '5, 6', 'pop')], keep=True)
L.scene('Sağdakı rəqəmlər sıfırla əvəz olunur: 4678 təqribən 4700.', [(L.layer([line('4678 ≈ 4700', 460, 70, GREEN)]), 'təqribən', 'pop')], keep=True)
fin(L); L.save()

# 194 Toplama və çıxma
L = Lesson(B, 194)
C = Col(xr=560, dx=60, y0=110, dy=82, size=66)
L.scene('Eyni mərtəbələri bir-birinin altında yazırıq: 35648 üstəgəl 12371.', [(L.layer(C.setup([35648, 12371], '+')), 0.03, 'pop')])
L.scene('Hesablamanı təkliklərdən başlayırıq. Cavab 48019.', [(L.layer(C.ring(0, 0, 1)), 'təkliklərdən', 'pop'), (L.layer(C.num(48019, 2, GREEN) + C.carry(1, 2) + C.carry(1, 3)), 'Cavab', 'pop')], keep=True)
L.scene('Toplananların yerini dəyişdikdə cəm dəyişmir: a üstəgəl b bərabərdir b üstəgəl a.', [(L.layer([line('a + b = b + a', 480, 64, PURPLE)]), 'yerini', 'pop')], keep=True)
fin(L); L.save()

# 195 Kvadrat və kub
L = Lesson(B, 195)
L.scene('Ədədin kvadratı onun özünə vurulmasıdır: 5-in kvadratı 5 vur 5, yəni 25.', [(L.layer([line('5² = 5 · 5 = 25', 90, 38, INK, 200)]), 'kvadratı', 'pop'), (L.layer(dots(5, 5, 132, 170, 34, 34, BLUE, 13)), '5 vur 5', 'pop')])
L.scene('Ədədin kubu üç dəfə özünə vurulmasıdır: 2-nin kubu 2 vur 2 vur 2, yəni 8.', [(L.layer([line('2³ = 2 · 2 · 2 = 8', 90, 38, INK, 600)]), 'kubu', 'pop'), (L.layer([(box3(2, 2, 2, 50, 570, 300), 400, 300)]), '2 vur 2 vur 2', 'pop')], keep=True)
L.scene('Kvadratın sahəsi tərəfin kvadratına, kubun həcmi tilin kubuna bərabərdir.', [(L.layer([line('S = a²', 470, 50, GREEN, 260), line('V = a³', 470, 50, ORANGE, 560)]), 'sahəsi', 'pop')], keep=True)
fin(L); L.save()

# 196 Vurma və bölmə
L = Lesson(B, 196)
L.scene('9072 böl 9 bərabərdir 1008.', [(L.layer([line('9072 : 9 = 1008', 130, 64)]), 0.1, 'pop')])
L.scene('Bölməni yoxlamaq üçün qisməti bölənə vururuq: 1008 vur 9 bərabərdir 9072.', [(L.layer([line('1008 · 9 = 9072 ✓', 260, 58, GREEN)]), 'vururuq', 'pop')], keep=True)
L.scene('Vurmanı yoxlamaq üçün isə hasili vuruqlardan birinə bölürük.', [(L.layer([line('9072 : 9 = 1008 ✓', 390, 50, BLUE)]), 'hasili', 'pop')], keep=True)
fin(L); L.save()

# 197 Ədədi ifadələr
L = Lesson(B, 197)
L.scene('Mötərizə yoxdursa, əvvəl vurma: 48 çıx 6 vur 7. 6 vur 7 bərabərdir 42, 48 çıx 42 bərabərdir 6.', [(L.layer([line('48 − 6 · 7', 100, 64)]), 0.02, 'pop'), (L.layer([line('= 48 − 42 = 6', 190, 54, BLUE)]), '6 vur 7 bərabərdir', 'pop')])
L.scene('Mötərizə varsa, əvvəl mötərizənin içi: 48 çıx 6, vur 7. 42 vur 7 bərabərdir 294.', [(L.layer([line('(48 − 6) · 7', 330, 64)]), 0.02, 'pop'), (L.layer([line('= 42 · 7 = 294', 420, 54, GREEN)]), '42 vur 7', 'pop')], keep=True)
L.scene('Qüvvətə yüksəltmə vurmadan da əvvəl gəlir.', [(L.layer([(label('qüvvət → vurma, bölmə → toplama, çıxma', 30, PURPLE), 400, 520)]), 'Qüvvətə', 'pop')], keep=True)
fin(L); L.save()

# 198 Bölənlər və bölünənlər
L = Lesson(B, 198)
L.scene('3 ədədi 12-nin bölənidir, çünki 12 böl 3 bərabərdir 4, qalıq yoxdur.', [(L.layer(dots(3, 4, 120, 80, 44, 44, BLUE, 16)), 0.05, 'pop'), (L.layer([line('12 : 3 = 4', 130, 52, BLUE, 560)]), '12 böl 3', 'pop')])
L.scene('12 ədədi isə 3-ün bölünənidir.', [(L.layer([line('12 – 3-ün bölünənidir', 280, 46, PURPLE)]), 'bölünənidir', 'pop')], keep=True)
L.scene('Rəqəmlərinin cəmi 3-ə bölünürsə, ədəd 3-ə bölünür: 471 – 4 üstəgəl 7 üstəgəl 1 bərabərdir 12.', [(L.layer([line('471: 4 + 7 + 1 = 12', 410, 50)]), 'Rəqəmlərinin', 'pop'), (L.layer([(label('12 : 3 ✓  →  471 : 3 ✓', 34, GREEN), 400, 500)]), 'bərabərdir 12', 'pop')], keep=True)
fin(L); L.save()

# 199 Düzgün və düzgün olmayan kəsrlər
L = Lesson(B, 199)
L.scene('Surəti məxrəcindən kiçik olan kəsr düzgün kəsrdir: 4/5 kiçikdir 1-dən.', [(L.layer([(fbar(5, 4, 400, 60), 260, 100)] + fline([(4, 5), '<', '1'], 100, 54, 640)), '4/5', 'pop')])
L.scene('Surəti məxrəcindən böyük olan kəsr düzgün olmayan kəsrdir: 7/5 böyükdür 1-dən.', [(L.layer([(fbar(5, 5, 300, 50), 200, 260), (fbar(5, 2, 300, 50), 200, 330)] + fline([(7, 5), '>', '1'], 295, 54, 640)), '7/5', 'pop')], keep=True)
L.scene('Onu qarışıq ədəd kimi yazmaq olar: 7/5 bərabərdir 1 tam 2/5.', [(L.layer(fline([(7, 5), '=', '1', (2, 5)], 470, 64)), 'qarışıq', 'pop')], keep=True)
fin(L); L.save()

# 200 Kəsrlərin müqayisəsi
L = Lesson(B, 200)
L.scene('2/3 və 3/4-ü müqayisə edək. Məxrəclər müxtəlifdir.', [(L.layer(fline([(2, 3), '?', (3, 4)], 100, 64)), 0.05, 'pop')])
L.scene('Ortaq məxrəcə gətiririk: 2/3 bərabərdir 8/12, 3/4 bərabərdir 9/12.', [(L.layer(fline([(2, 3), '=', (8, 12)], 260, 56, 230) + [(fbar(12, 8, 300, 40), 230, 350)]), '8/12', 'pop'), (L.layer(fline([(3, 4), '=', (9, 12)], 260, 56, 570) + [(fbar(12, 9, 300, 40, GREEN), 570, 350)]), '9/12', 'pop')], keep=True)
L.scene('Deməli, 2/3 kiçikdir 3/4-dən.', [(L.layer(fline([(2, 3), '<', (3, 4)], 480, 64)), 'Deməli', 'pop')], keep=True)
fin(L); L.save()

# 201 Müxtəlif məxrəcli kəsrlərin toplanması
L = Lesson(B, 201)
L.scene('1/2 üstəgəl 1/3. Ortaq məxrəc 6-dır.', [(L.layer(fline([(1, 2), '+', (1, 3)], 100, 64)), 0.03, 'pop'), (L.layer([(label('ortaq məxrəc: 6', 32, PURPLE), 400, 200)]), 'Ortaq', 'pop')])
L.scene('1/2 bərabərdir 3/6, 1/3 bərabərdir 2/6.', [(L.layer([(fbar(6, 3, 300, 44), 230, 300), (fbar(6, 2, 300, 44, GREEN), 570, 300)] + fline([(3, 6)], 380, 44, 230) + fline([(2, 6)], 380, 44, 570)), '3/6', 'pop')], keep=True)
L.scene('Surətləri toplayırıq: 3/6 üstəgəl 2/6 bərabərdir 5/6.', [(L.layer(fline([(3, 6), '+', (2, 6), '=', (5, 6)], 500, 60)), 'toplayırıq', 'pop')], keep=True)
fin(L); L.save()

# 202 Qarışıq ədədlərin toplanması
L = Lesson(B, 202)
L.scene('3 tam 2/7 üstəgəl 4 tam 6/7.', [(L.layer(fline(['3', (2, 7), '+', '4', (6, 7)], 100, 64)), 0.03, 'pop')])
L.scene('Tam hissələri ayrıca, kəsr hissələri ayrıca toplayırıq: 7 tam 8/7.', [(L.layer(fline(['3 + 4 = 7'], 230, 46, 230)), 'Tam', 'pop'), (L.layer(fline([(2, 7), '+', (6, 7), '=', (8, 7)], 230, 46, 570)), 'kəsr', 'pop'), (L.layer(fline(['=', '7', (8, 7)], 350, 56)), '7 tam', 'pop')], keep=True)
L.scene('8/7 düzgün olmayan kəsrdir: ondan 1 tam ayırırıq. Cavab 8 tam 1/7.', [(L.layer(fline(['=', '8', (1, 7)], 480, 64, color=GREEN)), 'Cavab', 'pop')], keep=True)
fin(L); L.save()

# 203 Qarışıq ədədlərin çıxılması
L = Lesson(B, 203)
L.scene('4 tam 1/4 çıx 1 tam 3/4. 1/4-dən 3/4 çıxmaq olmur.', [(L.layer(fline(['4', (1, 4), '−', '1', (3, 4)], 100, 64)), 0.03, 'pop')])
L.scene('Tam hissədən bir vahid ayırırıq: 4 tam 1/4 bərabərdir 3 tam 5/4.', [(L.layer(fline(['4', (1, 4), '=', '3', (5, 4)], 250, 58, color=BLUE)), 'ayırırıq', 'pop')], keep=True)
L.scene('3 tam 5/4 çıx 1 tam 3/4 bərabərdir 2 tam 2/4, yəni 2 tam 1/2.', [(L.layer(fline(['3', (5, 4), '−', '1', (3, 4), '=', '2', (2, 4), '=', '2', (1, 2)], 430, 52)), '3 tam 5/4 çıx', 'pop')], keep=True)
fin(L); L.save()

# 204 Adi kəsrlərin vurulması
L = Lesson(B, 204)
L.scene('Kəsrləri vurmaq üçün surəti surətə, məxrəci məxrəcə vururuq.', [(L.layer(fline([(2, 3), '·', (4, 5)], 110, 70)), 0.03, 'pop')])
L.scene('2 vur 4 bərabərdir 8, 3 vur 5 bərabərdir 15: cavab 8/15.', [(L.layer(fline([('2 · 4', '3 · 5'), '=', (8, 15)], 280, 64, color=BLUE)), '2 vur 4', 'pop')], keep=True)
L.scene('Kəsri natural ədədə vurduqda surəti həmin ədədə vururuq: 2/7 vur 3 bərabərdir 6/7.', [(L.layer(fline([(2, 7), '·', '3', '=', (6, 7)], 450, 60, color=GREEN)), 'natural', 'pop')], keep=True)
fin(L); L.save()

# 205 Qarışıq ədədlərin vurulması
L = Lesson(B, 205)
L.scene('1 tam 1/3 vur 1 tam 1/2.', [(L.layer(fline(['1', (1, 3), '·', '1', (1, 2)], 110, 68)), 0.03, 'pop')])
L.scene('Qarışıq ədədləri düzgün olmayan kəsr şəklində yazırıq: 4/3 vur 3/2.', [(L.layer(fline(['=', (4, 3), '·', (3, 2)], 280, 64, color=BLUE)), '4/3', 'pop')], keep=True)
L.scene('4 vur 3 bərabərdir 12, 3 vur 2 bərabərdir 6. 12/6 bərabərdir 2.', [(L.layer(fline(['=', (12, 6), '=', '2'], 450, 64, color=GREEN)), '12/6', 'pop')], keep=True)
fin(L); L.save()

# 206 Adi kəsrlərin bölünməsi
L = Lesson(B, 206)
L.scene('3/4 kəsrinin tərsi 4/3 kəsridir: surət və məxrəc yer dəyişir.', [(L.layer(fline([(3, 4), '→', (4, 3)], 100, 64)), 'tərsi', 'pop')])
L.scene('Kəsri kəsrə bölmək üçün bölünəni bölənin tərsinə vururuq: 2/5 böl 4/7 bərabərdir 2/5 vur 7/4.', [(L.layer(fline([(2, 5), ':', (4, 7), '=', (2, 5), '·', (7, 4)], 270, 58)), '2/5 böl', 'pop')], keep=True)
L.scene('14/20, ixtisar etsək 7/10.', [(L.layer(fline(['=', (14, 20), '=', (7, 10)], 440, 64, color=GREEN)), '14/20', 'pop')], keep=True)
fin(L); L.save()

# 207 Qarışıq ədədlərin bölünməsi
L = Lesson(B, 207)
L.scene('4 tam 1/2 böl 1 tam 1/2.', [(L.layer(fline(['4', (1, 2), ':', '1', (1, 2)], 100, 68)), 0.03, 'pop')])
L.scene('Düzgün olmayan kəsr şəklində yazırıq: 9/2 böl 3/2.', [(L.layer(fline(['=', (9, 2), ':', (3, 2)], 260, 62, color=BLUE)), '9/2', 'pop')], keep=True)
L.scene('Bölənin tərsinə vururuq: 9/2 vur 2/3 bərabərdir 3.', [(L.layer(fline(['=', (9, 2), '·', (2, 3), '=', '3'], 430, 62, color=GREEN)), 'vururuq', 'pop')], keep=True)
fin(L); L.save()

# 208 Ədədin hissəsi
L = Lesson(B, 208)
L.scene('60-ın 2/3 hissəsini tapaq.', [(L.layer([(fbar(3, 2, 420, 60), 400, 90)] + fline(['60'], 160, 44)), 0.05, 'pop')])
L.scene('Ədədi həmin kəsrə vururuq: 60 vur 2/3 bərabərdir 40.', [(L.layer(fline(['60', '·', (2, 3), '=', '40'], 270, 60, color=BLUE)), 'vururuq', 'pop')], keep=True)
L.scene('1/4 hissəsi 12 olan ədədi tapmaq üçün 12-ni 1/4-ə bölürük: 48.', [(L.layer(fline(['12', ':', (1, 4), '=', '48'], 440, 60, color=GREEN)), 'bölürük', 'pop')], keep=True)
fin(L); L.save()

# 209 Onluq kəsrlər
L = Lesson(B, 209)
it, xs = chars('1,125', 400, 110, 110, colors={2: RED, 3: BLUE, 4: GREEN})
L.scene('1,125 ədədinə baxaq.', [(L.layer(it), 0.05, 'pop')])
L.scene('Vergüldən sonra birinci rəqəm ondabirləri, ikinci yüzdəbirləri, üçüncü mindəbirləri göstərir.', [(L.layer([(T('ondabir', 26, RED), xs[2], 200)]), 'ondabirləri', 'pop'), (L.layer([(T('yüzdəbir', 26, BLUE), xs[3], 240)]), 'yüzdəbirləri', 'pop'), (L.layer([(T('mindəbir', 26, GREEN), xs[4], 200)]), 'mindəbirləri', 'pop')], keep=True)
L.scene('1,125 bərabərdir 1 üstəgəl 0,1 üstəgəl 0,02 üstəgəl 0,005. Oxunur: bir tam mində yüz iyirmi beş.', [(L.layer([line('1 + 0,1 + 0,02 + 0,005', 350, 52)]), 'bərabərdir', 'pop'), (L.layer([(label('bir tam mində yüz iyirmi beş', 34, PURPLE), 400, 470)]), 'Oxunur', 'pop')], keep=True)
fin(L); L.save()

# 210 Onluq kəsrlərin müqayisəsi
L = Lesson(B, 210)
L.scene('Əvvəl tam hissələri, sonra ondabirləri, yüzdəbirləri müqayisə edirik: 2,47 kiçikdir 2,5-dən.', [(L.layer([line('2,47 ? 2,5', 110, 64)]), 0.02, 'pop'), (L.layer([line('2,47 < 2,50', 220, 64, BLUE)]), 'ondabirləri', 'pop')])
L.scene('Onluq kəsrin sağına sıfır yazdıqda kəsr dəyişmir: 0,8 bərabərdir 0,80.', [(L.layer([line('0,8 = 0,80', 380, 64, GREEN)]), 'sıfır', 'pop'), (L.layer([(fbar(10, 8, 400, 44), 400, 470)]), 'dəyişmir', 'pop')], keep=True)
fin(L); L.save()

# 211 Yuvarlaqlaşdırma
L = Lesson(B, 211)
it, xs = chars('3,47', 400, 120, 110, colors={2: RED, 3: BLUE})
L.scene('3,47-ni ondabirlərə qədər yuvarlaqlaşdıraq. Sağdakı rəqəm 7-dir.', [(L.layer(it), 0.03, 'pop'), (L.layer([(ring(80, 140, BLUE), xs[3], 120)]), 'Sağdakı', 'pop')])
L.scene('7 böyükdür 5-dən: ondabirlər bir vahid artır, 4 olur 5.', [(L.layer([(label('4 → 5', 40, RED), 400, 260)]), 'artır', 'pop')], keep=True)
L.scene('Sağdakı rəqəmlər atılır: 3,47 təqribən 3,5.', [(L.layer([line('3,47 ≈ 3,5', 400, 72, GREEN)]), 'təqribən', 'pop')], keep=True)
fin(L); L.save()

# 212 Çevirmə
L = Lesson(B, 212)
L.scene('3/4-ü onluq kəsrə çevirək: məxrəci 100 olan kəsr şəklində yazırıq.', [(L.layer(fline([(3, 4), '=', (75, 100), '=', '0,75'], 120, 62)), 'məxrəci', 'pop')])
L.scene('Surəti məxrəcə bölmək də olar: 3 böl 4 bərabərdir 0,75.', [(L.layer([line('3 : 4 = 0,75', 260, 54, BLUE)]), 'bölmək', 'pop')], keep=True)
L.scene('0,6-nı adi kəsr şəklində yazıb ixtisar edirik: 6/10 bərabərdir 3/5.', [(L.layer(fline(['0,6', '=', (6, 10), '=', (3, 5)], 420, 62, color=GREEN)), '6/10', 'pop')], keep=True)
fin(L); L.save()

# 213 Onluq kəsrlərin toplanması
L = Lesson(B, 213)
C = Col(xr=500, dx=62, y0=130, dy=88, size=74)
L.scene('3,45 üstəgəl 2,70. Vergül vergülün altında olmaqla yazırıq.', [(L.layer(C.setup(['3,45', '2,70'], '+')), 0.03, 'pop'), (L.layer(C.ring(2, 0, 1, RED)), 'Vergül', 'pop')])
L.scene('Natural ədədlər kimi toplayırıq.', [(L.layer(C.num('6,15', 2, GREEN) + C.carry(1, 3)), 'toplayırıq', 'pop')], keep=True)
L.scene('Cavabda vergülü həmin yerdə qoyuruq: 6,15.', [(L.layer(C.ring(2, 0, 2, RED)), 'vergülü', 'pop')], keep=True)
fin(L); L.save()

# 214 10, 100, 1000-ə vurma və bölmə
L = Lesson(B, 214)
it, xs = chars('3,45 · 10 = 34,5', 400, 120, 64)
L.scene('10-a vurduqda vergülü 1 rəqəm sağa keçiririk: 3,45 vur 10 bərabərdir 34,5.', [(L.layer(it), 'bərabərdir', 'pop'), (L.layer([arrow(xs[1], 60, xs[3], 60, GREEN)]), 'sağa', 'fade')])
it2, xs2 = chars('7,5 : 100 = 0,075', 400, 330, 64)
L.scene('100-ə böldükdə vergülü 2 rəqəm sola keçiririk: 7,5 böl 100 bərabərdir 0,075.', [(L.layer(it2), 'bərabərdir', 'pop'), (L.layer([arrow(xs2[1], 270, xs2[0] - 50, 270, RED)]), 'sola', 'fade')], keep=True)
L.scene('Neçə sıfır varsa, vergül o qədər yer dəyişir.', [(L.layer([(label('10 → 1 rəqəm, 100 → 2 rəqəm, 1000 → 3 rəqəm', 30, PURPLE), 400, 480)]), 'sıfır', 'pop')], keep=True)
fin(L); L.save()

# 215 Onluq kəsrin natural ədədə vurulması
L = Lesson(B, 215)
L.scene('0,35 vur 6. Vergülə fikir vermədən vururuq: 35 vur 6 bərabərdir 210.', [(L.layer([line('0,35 · 6', 100, 64)]), 0.03, 'pop'), (L.layer([line('35 · 6 = 210', 210, 56, BLUE)]), 'vururuq', 'pop')])
L.scene('0,35-də vergüldən sonra 2 rəqəm var. Hasildə sağdan 2 rəqəmi ayırırıq: 2,10.', [(L.layer([line('2,10', 340, 70, GREEN)]), '2,10', 'pop')], keep=True)
L.scene('Sondakı sıfırı atmaq olar: 2,1.', [(L.layer([line('0,35 · 6 = 2,1', 460, 60, GREEN)]), 'atmaq', 'pop')], keep=True)
fin(L); L.save()

# 216 Onluq kəsrlərin vurulması
L = Lesson(B, 216)
L.scene('1,5 vur 0,4. Vergülsüz vururuq: 15 vur 4 bərabərdir 60.', [(L.layer([line('1,5 · 0,4', 100, 64)]), 0.03, 'pop'), (L.layer([line('15 · 4 = 60', 210, 56, BLUE)]), 'Vergülsüz', 'pop')])
L.scene('Hər iki vuruqda vergüldən sonra cəmi 2 rəqəm var. Hasildə 2 rəqəm ayırırıq: 0,60.', [(L.layer([(label('1 + 1 = 2 rəqəm', 34, PURPLE), 400, 310), line('0,60', 400, 70, GREEN)]), 'cəmi', 'pop')], keep=True)
L.scene('Yəni 1,5 vur 0,4 bərabərdir 0,6.', [(L.layer([line('1,5 · 0,4 = 0,6', 510, 56, GREEN)]), 'Yəni', 'pop')], keep=True)
fin(L); L.save()

# 217 Onluq kəsrin natural ədədə bölünməsi
L = Lesson(B, 217)
L.scene('8,4 böl 4. Tam hissəni bölürük: 8 böl 4 bərabərdir 2. Qismətdə vergül qoyuruq.', [(L.layer([line('8,4 : 4', 100, 64)]), 0.03, 'pop'), (L.layer([line('8 : 4 = 2,', 200, 54, BLUE)]), 'vergül', 'pop')])
L.scene('Sonra 4 böl 4 bərabərdir 1. Cavab 2,1.', [(L.layer([line('8,4 : 4 = 2,1', 300, 60, GREEN)]), 'Cavab', 'pop')], keep=True)
L.scene('Lazım olsa, sağa sıfır yazırıq: 3 böl 8 bərabərdir 0,375.', [(L.layer([line('3 : 8 = 3,000 : 8 = 0,375', 450, 48, PURPLE)]), 'sıfır', 'pop')], keep=True)
fin(L); L.save()

# 218 Onluq kəsrə bölmə
L = Lesson(B, 218)
L.scene('4,8 böl 0,6. Böləndə vergüldən sonra 1 rəqəm var.', [(L.layer([line('4,8 : 0,6', 110, 70)]), 0.03, 'pop')])
L.scene('Hər ikisində vergülü 1 rəqəm sağa keçiririk: 48 böl 6.', [(L.layer([(label('· 10', 34, ORANGE), 290, 210), (label('· 10', 34, ORANGE), 510, 210), line('48 : 6', 300, 70, BLUE)]), 'sağa', 'pop')], keep=True)
L.scene('48 böl 6 bərabərdir 8.', [(L.layer([line('4,8 : 0,6 = 48 : 6 = 8', 450, 54, GREEN)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 219 Adi və onluq kəsrlər
L = Lesson(B, 219)
L.scene('1/2 üstəgəl 0,3. Biri adi, biri onluq kəsrdir.', [(L.layer(fline([(1, 2), '+', '0,3'], 110, 68)), 0.03, 'pop')])
L.scene('Hər ikisini onluq kəsrə gətiririk: 1/2 bərabərdir 0,5.', [(L.layer(fline([(1, 2), '=', '0,5'], 270, 60, color=BLUE)), '0,5', 'pop')], keep=True)
L.scene('0,5 üstəgəl 0,3 bərabərdir 0,8.', [(L.layer([line('0,5 + 0,3 = 0,8', 430, 64, GREEN)]), 'bərabərdir', 'pop')], keep=True)
fin(L); L.save()

# 220 Faiz


def grid100(k, cell=22, color=BLUE):
    im = Image.new('RGBA', (10 * cell + 6, 10 * cell + 6), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(100):
        r, c = divmod(i, 10)
        d.rectangle([3 + c * cell, 3 + r * cell, 3 + (c + 1) * cell, 3 + (r + 1) * cell], fill=(tuple(int(v * 0.5 + 255 * 0.5) for v in color) if i < k else (255, 255, 255)) + (255,), outline=GREY + (255,), width=1)
    return im


L = Lesson(B, 220)
L.scene('Bir faiz tamın yüzdə bir hissəsidir: 1/100 bərabərdir 1%.', [(L.layer([(grid100(1), 190, 200)]), 0.05, 'fade'), (L.layer(fline([(1, 100), '=', '1%'], 200, 56, 560)), '1/100', 'pop')])
L.scene('100 hissədən 17-si 17%-dir.', [(L.layer([(grid100(17), 190, 200)]), '17-si', 'fade'), (L.layer([line('17%', 330, 56, BLUE, 560)]), '17%', 'pop')])
L.scene('Onluq kəsri faizlə yazmaq üçün 100-ə vururuq: 0,43 bərabərdir 43%.', [(L.layer([(grid100(43), 190, 200)]), 'vururuq', 'fade'), (L.layer([line('0,43 = 43%', 470, 60, GREEN)]), '0,43', 'pop')])
fin(L); L.save()

# 221 Ədədin faizi
L = Lesson(B, 221)
L.scene('200-ün 15%-ni tapaq.', [(L.layer([line('200-ün 15%-i = ?', 100, 60)]), 0.05, 'pop')])
L.scene('Faizi onluq kəsr şəklində yazırıq: 15% bərabərdir 0,15. 200 vur 0,15 bərabərdir 30.', [(L.layer([line('15% = 0,15', 220, 50, BLUE)]), 'onluq', 'pop'), (L.layer([line('200 · 0,15 = 30', 310, 56, GREEN)]), '200 vur', 'pop')], keep=True)
L.scene('Və ya 200-ü 100-ə bölüb 15-ə vururuq: 2 vur 15 bərabərdir 30.', [(L.layer([line('200 : 100 · 15 = 30', 450, 52, PURPLE)]), '100-ə', 'pop')], keep=True)
fin(L); L.save()

# 222 Faizinə görə ədəd
L = Lesson(B, 222)
L.scene('Ədədin 25%-i 12-dir. Ədədi tapaq.', [(L.layer([line('? -in 25%-i = 12', 100, 58)]), 0.05, 'pop')])
L.scene('12-ni faizin onluq kəsr şəklinə bölürük: 12 böl 0,25 bərabərdir 48.', [(L.layer([line('12 : 0,25 = 48', 240, 58, GREEN)]), 'bölürük', 'pop')], keep=True)
L.scene('Və ya 12-ni 25-ə bölüb 100-ə vururuq: 48.', [(L.layer([line('12 : 25 · 100 = 48', 380, 52, PURPLE)]), '25-ə', 'pop')], keep=True)
fin(L); L.save()

# 223 Faizlə artırma və azaltma
L = Lesson(B, 223)
L.scene('80-i 10% artırmaq üçün onun 110%-ni tapırıq: 80 vur 1,1 bərabərdir 88.', [(L.layer([(bar(160, 60, BLUE), 130, 300 - 80), (bar(176, 60, GREEN), 210, 300 - 88)]), 0.05, 'fly'), (L.layer([line('80 · 1,1 = 88', 220, 50, GREEN, 520)]), '80 vur', 'pop')])
L.scene('200-ü 25% azaltmaq üçün onun 75%-ni tapırıq: 200 vur 0,75 bərabərdir 150.', [(L.layer([(bar(200, 60, BLUE), 130, 540 - 100), (bar(150, 60, RED), 210, 540 - 75)]), 0.05, 'fly'), (L.layer([line('200 · 0,75 = 150', 470, 50, RED, 520)]), '200 vur', 'pop')], keep=True)
fin(L); L.save()
