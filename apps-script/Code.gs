/**
 * 1-ci sinif riyaziyyat – şagird idarəsi (Google Apps Script)
 *
 * 이 코드는 선생님의 구글 시트에 붙여 넣어 쓰는 프로그램입니다.
 *  - 학생 명단(Şagirdlər)에서 학생마다 고유 코드·개인 링크·왓츠앱 보내기 링크를 만듭니다.
 *  - 학습지 사이트(1-1권: test.html, 1-2권: 1-2/test.html)가 보낸 시험 답안을 채점해 결과 탭에 저장합니다.
 *  - 시험은 책마다 학생당 1번만 저장되고, 저장되는 순간 선생님 텔레그램으로 알림을 보냅니다.
 *  - 레벨테스트(Səviyyə testi) 결과로 책마다 학생의 시작 단원을 정하고, 선생님이 시트에서 바꿀 수 있습니다.
 *  - 부모가 동의서(qeydiyyat.html)를 내면 Qeydiyyat 탭에 동의 기록이 남고, Şagirdlər 탭에 학생이
 *    자동으로 추가되며(코드·개인 링크·왓츠앱 보내기 링크까지), 선생님 텔레그램으로 알림이 갑니다.
 *  - 학생이 주제(10문제)를 끝낼 때마다 Gündəlik 탭에 기록됩니다. 개인 링크로 공부하는 학생은
 *    학생은 하루에 새 주제를 최대 GUNDELIK_LIMIT개(Ayarlar 탭, 기본 2)까지 할 수 있습니다. 끝낸 주제 복습은 제한 없음.
 *  - 📋 현황판: 학생마다 상태(잘하고 있음/살펴보기/연락 필요)·최근 7일·진도·정답률. 매시간 자동으로 새로 고침.
 *  - 🔍 학생 보기: 이름을 고르면 그 학생 정보와 최근 기록이 나옴.
 *  - 메뉴 「주간 리포트 만들기」(일요일 저녁) / 「월간 리포트 만들기」(월말)를 누르면 Hesabatlar 탭에 학생별 줄이 생깁니다.
 *    선생님 한마디를 적고 「💬 Göndər」를 누르면 부모님께 리포트 링크(hesabat.html)를 왓츠앱으로 보냅니다.
 *
 * Şagirdlər 탭 칸:  A~F 학생 정보 · G~K 1-1권 · L~P 1-2권 · Q 학년 · R 부모 이름 · S~W 2-1권 · X~AB 2-2권 · AC~AG 3-1권 · AH~AL 3-2권 · AM~AQ 4-1권 · AR~AV 4-2권 · AW~BA 5-1권 · BB~BF 5-2권 · BG~BK 6-1권 · BL~BP 6-2권
 * 개인정보(생년월일, 전화번호)는 이 시트 안에만 있고, 사이트에는 학생 이름만 전달됩니다.
 */

/* ---------------- 설정 ---------------- */
const SERVICE_NAME = 'Riyaziyyat Dostu';
const SH_STUDENTS = 'Şagirdlər';
const SH_SETTINGS = 'Ayarlar';
const SH_REG = 'Qeydiyyat';
const SH_DAILY = 'Gündəlik';
const TZ_LOCAL = 'Asia/Tbilisi'; // 하루가 바뀌는 기준 (학습지 사이트와 같아야 함)
const DAILY_HEADERS = ['Tarix (날짜)', 'Saat (시각)', 'Kod', 'Ad (이름)', 'Kitab (책)', 'Mövzu (주제)', 'Mövzu adı',
  'Ulduz (첫 시도 정답)', 'Tapşırıq (채점 문제 수)', 'Növ (새/복습/시작만)',
  'İkinci cəhddə düz (2번째 시도 정답)', 'Cavabı göstərildi (정답 봄)', 'Səhv tapşırıqlar (틀린 문제 번호)',
  'Dəftər düz/səhv/qeydsiz (공책 자기평가)', 'Vaxt, dəq (걸린 시간·분)', 'Həll etdi (푼 문제 수)'];
const K_NEW = 'Yeni (새 주제)', K_REV = 'Təkrar (복습)', K_START = 'Başladı (끝내지 못함)';
const SH_REPORTS = 'Hesabatlar';
const REPORT_HEADERS = ['Dövr (기간)', 'Növ (종류)', 'Kod', 'Ad (이름)', 'Oxuduğu gün (공부한 날)', 'Yeni mövzu (새 주제)',
  'Müəllimin qeydi (선생님 한마디 – 직접 입력)', 'Hesabat linki (리포트 링크)', 'WhatsApp (보내기)'];
const AYLAR = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avqust', 'sentyabr', 'oktyabr', 'noyabr', 'dekabr'];
const DONE = 'Tamamlandı';

// Şagirdlər 탭 열 순서 (1부터)
const C = { NAME: 1, BIRTH: 2, PHONE: 3, CODE: 4, LINK: 5, WA: 6, GRADE: 17, PARENT: 18 };
const NCOL = 68; // A~F 학생 · G~K 1-1권 · L~P 1-2권 · Q 학년 · R 부모 · S~W 2-1권 · X~AB 2-2권 · AC~AG 3-1권 · AH~AL 3-2권 · AM~AQ 4-1권 · AR~AV 4-2권 · AW~BA 5-1권 · BB~BF 5-2권 · BG~BK 6-1권 · BL~BP 6-2권
const REG_HEADERS = ['Tarix (제출 시각)', 'Şagirdin adı (이름)', 'Soyadı (성)', 'Doğum tarixi (생년월일)', 'Sinif (학년)',
  'Valideyn (부모 이름)', 'Telefon (전화)', 'Valideyn təsdiqi (보호자 확인)', 'Razılıq 1 (정보 이용)', 'Razılıq 2 (결과 저장·발송)',
  'Razılıq 3 – reklam (홍보, 선택)', 'Kod (코드)', 'Qeyd (메모)'];
const BASE_HEADERS = ['Ad (이름)', 'Doğum tarixi (생년월일)', 'Valideyn telefonu (부모 전화)', 'Kod (코드)', 'Şəxsi link (개인 링크)', 'WhatsApp (보내기)'];
const LEVEL_HEADERS = ['Tarix (날짜)', 'Kod', 'Ad (이름)', 'Doğum tarixi', 'Başlanğıc mövzu (시작 단원)', 'Mövzu adı', 'Bölmələr (단계별)', 'Düz / sual (정답 수)', 'Cavablar (기록)'];
const RESULT_HEADERS = ['Tarix (날짜)', 'Kod', 'Ad (이름)', 'Doğum tarixi', 'Bal (점수)', 'Nəticə (등급)', 'A', 'B', 'C', 'D', 'E', 'Səhv (틀린 문제)', 'Kömək (힌트 사용)', 'Cavablar (답안 기록)'];
const AREAS = ['A', 'B', 'C', 'D', 'E'];
const OVERALL = [[18, 'Əla'], [14, 'Yaxşı'], [10, 'Orta'], [0, 'Əlavə dəstək lazımdır']];

/* ---------------- 책별 설정 ----------------
   col: 그 책의 칸 번호 (시험 상태, 시험 날짜, 시작 단원, 레벨테스트 날짜, 재응시 허용)
   key: test.html 의 20문제 정답 (같은 순서)
   lvAll: 레벨테스트에서 모든 단계를 통과했을 때의 값 (마지막 단원 + 1)
   lvSections: 사이트의 6개 단계 (첫 단원, 마지막 단원) */
const BOOKS = {
  '1-1': {
    name: '1-1', color: '#FFE2C2',
    col: { STATUS: 7, DATE: 8, LV_START: 9, LV_DATE: 10, LV_RETRY: 11 },
    results: 'Nəticələr', level: 'Səviyyə', first: 1,
    key: [
      { a: 'A', k: 'choice', ans: 1 }, { a: 'A', k: 'choice', ans: 2 }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', k: 'choice', ans: 3 },
      { a: 'B', ans: [7] }, { a: 'B', ans: [15] }, { a: 'B', ans: [18] }, { a: 'B', ans: [13, 16] },
      { a: 'C', k: 'choice', ans: 1 }, { a: 'C', ans: ['>', '<'] }, { a: 'C', ans: [1, 3, 6, 9] }, { a: 'C', ans: [7, 9] },
      { a: 'D', ans: [3] }, { a: 'D', ans: [7] }, { a: 'D', ans: [9] }, { a: 'D', ans: [4] },
      { a: 'E', ans: [5] }, { a: 'E', ans: [3] }, { a: 'E', ans: [5] }, { a: 'E', ans: [6] }
    ],
    lvAll: 29,
    lvSections: [[1, 2], [3, 8], [9, 12], [13, 18], [19, 23], [24, 28]],
    topics: ["Əşyanın yeri", "Əşyanın əlaməti", "10-a qədər sayma", "0, 1 və 2 ədədləri", "3, 4 və 5 ədədləri", "6, 7 və 8 ədədləri", "9 və 10 ədədləri", "Sıra sayları", "Azdır, çoxdur", "Ədədlərin müqayisəsi", "Ədəd oxu", "Sıralama", "Ədəd üçlüyü", "Əlavə etmək, artırmaq", "Ədədlərin toplanması", "Ədəd oxu üzərində toplama", "Üç toplananlı ifadələr", "Toplamanın digər üsulları", "Azaltmaq, çıxmaq", "Ədədlərin çıxılması", "Ədəd oxu üzərində çıxma", "Toplama və çıxmanın əlaqəsi", "Məchulun tapılması", "20-yə qədər sayma", "İrəli və geri sayma", "Onluq və təklik", "Ədədlərin müqayisəsi (20-yə qədər)", "Sıralama (20-yə qədər)"]
  },
  '1-2': {
    name: '1-2', color: '#D7F0FF',
    col: { STATUS: 12, DATE: 13, LV_START: 14, LV_DATE: 15, LV_RETRY: 16 },
    results: 'Nəticələr 1-2', level: 'Səviyyə 1-2', first: 29,
    key: [
      { a: 'A', k: 'choice', ans: 2 }, { a: 'A', k: 'choice', ans: 2 }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', ans: [5] },
      { a: 'B', ans: [17] }, { a: 'B', ans: [13] }, { a: 'B', ans: [16] }, { a: 'B', ans: [15] },
      { a: 'C', ans: [12] }, { a: 'C', ans: [8] }, { a: 'C', ans: [8] }, { a: 'C', ans: [7] },
      { a: 'D', ans: [15, 25] }, { a: 'D', ans: [3, 6] }, { a: 'D', ans: [35] }, { a: 'D', ans: [4] },
      { a: 'E', k: 'choice', ans: 1 }, { a: 'E', ans: [7] }, { a: 'E', ans: [4] }, { a: 'E', ans: [5] }
    ],
    lvAll: 50,
    lvSections: [[29, 31], [32, 34], [35, 37], [38, 41], [42, 47], [48, 49]],
    topics: ["Üçbucaq, dairə, kvadrat, düzbucaqlı", "Fəza fiqurları", "Tam, yarı", "Ədədlərin toplanması", "10-a tamamlamaqla toplama", "Toplamanın digər üsulları", "Ədədlərin çıxılması", "10-a qədər azaltmaqla çıxma", "Toplama və çıxmanın əlaqəsi", "100-ə qədər sayma", "Onluq və təklik", "Qəpik, manat", "Alış-veriş", "Uzun, qısa", "Santimetr", "Ağır, yüngül", "Tutum", "Gün, həftə, ay", "Saat", "Cədvəl, piktoqram", "Diaqram"]
  },
  '2-1': {
    name: '2-1', color: '#FFE0CC',
    col: { STATUS: 19, DATE: 20, LV_START: 21, LV_DATE: 22, LV_RETRY: 23 },
    results: 'Nəticələr 2-1', level: 'Səviyyə 2-1', first: 50,
    key: [
      { a: 'A', k: 'choice', ans: 1 }, { a: 'A', ans: [48] }, { a: 'A', ans: [55, 50] }, { a: 'A', ans: [63] },
      { a: 'B', ans: [48] }, { a: 'B', ans: [80] }, { a: 'B', ans: [43] }, { a: 'B', ans: [83] },
      { a: 'C', ans: [63] }, { a: 'C', ans: [60] }, { a: 'C', ans: [43] }, { a: 'C', ans: [33] },
      { a: 'D', ans: [3] }, { a: 'D', ans: [10] }, { a: 'D', ans: [4] }, { a: 'D', k: 'choice', ans: 2 },
      { a: 'E', k: 'choice', ans: 1 }, { a: 'E', ans: [5] }, { a: 'E', ans: [8] }, { a: 'E', k: 'choice', ans: 2 }
    ],
    lvAll: 70,
    lvSections: [[50, 51], [52, 54], [55, 57], [58, 62], [63, 66], [67, 69]],
    topics: ["Ədədlərin müqayisəsi", "Sıralama", "İkirəqəmli ədədlə birrəqəmli ədədin toplanması", "Onluqların toplanması", "İkirəqəmli ədədlərin toplanması", "İkirəqəmli ədədlə birrəqəmli ədədin fərqi", "Onluqların çıxılması", "İkirəqəmli ədədlərin fərqi", "Təkrar toplama", "Vurma", "Bərabər paylama. Bölmə", "Təkrar çıxma", "Tək və cüt ədədlər", "Xətt, bucaq", "Çoxbucaqlı", "Üz, til və təpə", "Qruplaşdırma", "İkirəqəmli ədədlə birrəqəmli ədədin toplanması", "İkirəqəmli ədədlərin toplanması", "Üç toplananlı ifadələr"]
  },
  '2-2': {
    name: '2-2', color: '#E5DBFF',
    col: { STATUS: 24, DATE: 25, LV_START: 26, LV_DATE: 27, LV_RETRY: 28 },
    results: 'Nəticələr 2-2', level: 'Səviyyə 2-2', first: 70,
    key: [
      { a: 'A', ans: [28] }, { a: 'A', ans: [25] }, { a: 'A', ans: [36] }, { a: 'A', ans: [30] },
      { a: 'B', ans: [12] }, { a: 'B', ans: [35] }, { a: 'B', ans: [5] }, { a: 'B', ans: [6] },
      { a: 'C', ans: [324] }, { a: 'C', ans: [300, 310] }, { a: 'C', ans: [85] }, { a: 'C', ans: [43] },
      { a: 'D', ans: [8] }, { a: 'D', ans: [400] }, { a: 'D', ans: [6] }, { a: 'D', ans: [4] },
      { a: 'E', ans: [7] }, { a: 'E', k: 'choice', ans: 0 }, { a: 'E', k: 'choice', ans: 1 }, { a: 'E', ans: [9] }
    ],
    lvAll: 92,
    lvSections: [[70, 74], [75, 80], [81, 84], [85, 89], [90, 91]],
    topics: ["İkirəqəmli ədədlə birrəqəmli ədədin fərqi", "İkirəqəmli ədədlərin fərqi", "Toplama və çıxmanın əlaqəsi", "Mötərizəli ifadələr", "İkiaddımlı məsələlər", "Vurma", "2-yə və 3-ə vurma", "4-ə və 5-ə vurma", "Vurma cədvəli", "Bölmə", "Vurma və bölmənin əlaqəsi", "500-ə qədər sayma", "Yüzlük, onluq və təklik", "Pullar", "Alış-veriş", "Uzunluq", "Kütlə", "Tutum", "Təkrarlanan hadisələr", "Saat", "Cədvəl, piktoqram, diaqram", "Məlumatları necə toplamalı?"]
  },
  '3-1': {
    name: '3-1', color: '#C5F6FA',
    col: { STATUS: 29, DATE: 30, LV_START: 31, LV_DATE: 32, LV_RETRY: 33 },
    results: 'Nəticələr 3-1', level: 'Səviyyə 3-1', first: 92,
    key: [
      { a: 'A', ans: [243] }, { a: 'A', ans: [608] }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', ans: [350] },
      { a: 'B', ans: [587] }, { a: 'B', ans: [473] }, { a: 'B', ans: [624] }, { a: 'B', ans: [520] },
      { a: 'C', ans: [342] }, { a: 'C', ans: [235] }, { a: 'C', ans: [355] }, { a: 'C', ans: [335] },
      { a: 'D', ans: [42] }, { a: 'D', ans: [72] }, { a: 'D', ans: [8] }, { a: 'D', ans: [9] },
      { a: 'E', ans: [180] }, { a: 'E', ans: [50] }, { a: 'E', ans: [54] }, { a: 'E', ans: [8] }
    ],
    lvAll: 117,
    lvSections: [[92, 95], [96, 101], [102, 107], [108, 112], [113, 116]],
    topics: ["Üçrəqəmli ədədlər", "Ədədin yazılış formaları", "Ədədlərin müqayisəsi və sıralama", "Yuvarlaqlaşdırma", "Üçrəqəmli ədədlərin toplanması", "Üçrəqəmli ədədlərin toplanması (yeni onluğun yaranması)", "Üçrəqəmli ədədlərin toplanması (yeni yüzlüyün yaranması)", "Üçrəqəmli ədədlərin toplanması (yeni onluq və yüzlüyün yaranması)", "Üç və daha çox ədədin toplanması", "Toplamanın digər üsulları", "Üçrəqəmli ədədlərin çıxılması", "Üçrəqəmli ədədlərin çıxılması (onluğun ayrılması)", "Üçrəqəmli ədədlərin çıxılması (yüzlüyün ayrılması)", "Üçrəqəmli ədədlərin çıxılması (onluq və yüzlüyün ayrılması)", "Çıxmanın digər üsulları", "Təqribi toplama və çıxma", "6-ya və 7-yə vurma", "8, 9 və 10-a vurma", "2, 3, 4 və 5-ə bölmə", "6-ya və 7-yə bölmə", "8, 9 və 10-a bölmə", "Məchulun tapılması", "Əməllər ardıcıllığı", "Dəyişəni olan ifadələr", "Tənlik"]
  },
  '3-2': {
    name: '3-2', color: '#FFDEEB',
    col: { STATUS: 34, DATE: 35, LV_START: 36, LV_DATE: 37, LV_RETRY: 38 },
    results: 'Nəticələr 3-2', level: 'Səviyyə 3-2', first: 117,
    key: [
      { a: 'A', k: 'choice', ans: 1 }, { a: 'A', k: 'choice', ans: 0 }, { a: 'A', k: 'choice', ans: 0 }, { a: 'A', ans: [6] },
      { a: 'B', ans: [72] }, { a: 'B', ans: [636] }, { a: 'B', ans: [5, 3] }, { a: 'B', ans: [213] },
      { a: 'C', k: 'choice', ans: 0 }, { a: 'C', ans: [5] }, { a: 'C', k: 'choice', ans: 1 }, { a: 'C', ans: [10] },
      { a: 'D', ans: [3405] }, { a: 'D', ans: [325] }, { a: 'D', ans: [20] }, { a: 'D', ans: [2300] },
      { a: 'E', ans: [14, 20] }, { a: 'E', ans: [15] }, { a: 'E', k: 'choice', ans: 0 }, { a: 'E', ans: [18] }
    ],
    lvAll: 143,
    lvSections: [[117, 121], [122, 128], [129, 131], [132, 134], [135, 139], [140, 142]],
    topics: ["Kəsişən və paralel düz xətlər", "Müstəvi fiqurlar", "Simmetriya və yerdəyişmə", "Fəza fiqurları", "Müstəvi və fəza fiqurlarının əlaqəsi", "Vurmanın xassələri", "İkirəqəmli ədədin birrəqəmli ədədə vurulması", "Üçrəqəmli ədədin birrəqəmli ədədə vurulması", "Qalıqlı bölmə", "İkirəqəmli ədədin birrəqəmli ədədə bölünməsi", "Üçrəqəmli ədədin birrəqəmli ədədə bölünməsi", "Vurma və bölmənin digər üsulları", "Tam və bərabər hissələr. Kəsr", "Ədədin hissəsi", "Kəsrlərin müqayisəsi", "Dördrəqəmli ədədlər", "Pullarla hesablamalar", "Gəlir, xərc, qazanc", "Uzunluq", "Perimetr və sahə", "Kütlə", "Tutum", "Saat", "Xətti diaqram", "Hadisələr", "Məlumatların təsviri. Praktik dərs"]
  },
  '4-1': {
    name: '4-1', color: '#DBE4FF',
    col: { STATUS: 39, DATE: 40, LV_START: 41, LV_DATE: 42, LV_RETRY: 43 },
    results: 'Nəticələr 4-1', level: 'Səviyyə 4-1', first: 143,
    key: [
      { a: 'A', ans: [435207] }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', ans: [19000] },
      { a: 'B', ans: [63887] }, { a: 'B', ans: [1248] }, { a: 'B', ans: [2111] }, { a: 'B', ans: [19882] },
      { a: 'C', ans: [25266] }, { a: 'C', ans: [1346] }, { a: 'C', ans: [2875] }, { a: 'C', ans: [102] },
      { a: 'D', ans: [55] }, { a: 'D', ans: [171] }, { a: 'D', ans: [96] }, { a: 'D', ans: [192] },
      { a: 'E', ans: [14] }, { a: 'E', k: 'choice', ans: 2 }, { a: 'E', ans: [3] }, { a: 'E', ans: [12] }
    ],
    lvAll: 171,
    lvSections: [[143, 145], [146, 148], [149, 154], [155, 159], [160, 163], [164, 170]],
    topics: ["Çoxrəqəmli ədədlər", "Müqayisə və sıralama", "Yuvarlaqlaşdırma", "Çoxrəqəmli ədədlərin toplanması", "Çoxrəqəmli ədədlərin çıxılması", "Toplama və çıxmanın digər üsulları", "Dördrəqəmli ədədin birrəqəmli ədədə vurulması", "Çoxrəqəmli ədədin birrəqəmli ədədə vurulması", "Dördrəqəmli ədədin birrəqəmli ədədə bölünməsi", "Çoxrəqəmli ədədin birrəqəmli ədədə bölünməsi", "Ədədin bölənləri və bölünənləri", "Vurma və bölmənin digər üsulları", "Ədədi ifadələr", "Dəyişəni olan ifadələr", "Tənlik", "Tənlik qurmaqla məsələ həlli", "Riyazi qanunauyğunluq", "İkirəqəmli ədədə vurma", "Üçrəqəmli ədədə vurma", "İkirəqəmli ədədin ikirəqəmli ədədə bölünməsi", "Çoxrəqəmli ədədin ikirəqəmli ədədə bölünməsi", "Sadə həndəsi fiqurlar. Çevrə", "Bucaq. Bucağın ölçüsü", "Bucağın ölçülməsi. Transportir", "Koordinat şəbəkəsi", "Həndəsi ornamentlər", "Fəza fiqurlarının açılışı", "Fiqurların müxtəlif tərəflərdən görünüşü"]
  },
  '4-2': {
    name: '4-2', color: '#E9FAC8',
    col: { STATUS: 44, DATE: 45, LV_START: 46, LV_DATE: 47, LV_RETRY: 48 },
    results: 'Nəticələr 4-2', level: 'Səviyyə 4-2', first: 171,
    key: [
      { a: 'A', ans: [9] }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', ans: [5] }, { a: 'A', ans: [7] },
      { a: 'B', ans: [2, 3] }, { a: 'B', k: 'choice', ans: 1 }, { a: 'B', ans: [5, 2] }, { a: 'B', ans: [3, 4] },
      { a: 'C', ans: [250] }, { a: 'C', ans: [2] }, { a: 'C', ans: [3, 50] }, { a: 'C', ans: [120] },
      { a: 'D', ans: [2500] }, { a: 'D', ans: [34] }, { a: 'D', ans: [35] }, { a: 'D', ans: [180] },
      { a: 'E', ans: [40] }, { a: 'E', ans: [20] }, { a: 'E', ans: [12] }, { a: 'E', k: 'choice', ans: 0 }
    ],
    lvAll: 191,
    lvSections: [[171, 174], [175, 177], [178, 180], [181, 183], [184, 187], [188, 190]],
    topics: ["Bərabər kəsrlər", "Kəsrlərin müqayisəsi", "Məxrəcləri bərabər olan kəsrlərin toplanması və çıxılması", "Qarışıq ədədlər", "Onluq kəsrlər", "Onluq kəsrlərin müqayisəsi", "Onluq kəsrlərin toplanması və çıxılması", "Pullar və onluq kəsrlər", "Pullarla hesablamalar", "Dəyişən və dəyişməyən xərclər", "Uzunluq", "Perimetr", "Sahə", "Kütlə və tutum", "Həcm", "Zaman", "Sürət", "Cədvəl. Piktoqram", "Dairəvi diaqram", "Xətti diaqram"]
  },
  '5-1': {
    name: '5-1', color: '#FFE8CC',
    col: { STATUS: 49, DATE: 50, LV_START: 51, LV_DATE: 52, LV_RETRY: 53 },
    results: 'Nəticələr 5-1', level: 'Səviyyə 5-1', first: 191,
    key: [
      { a: 'A', ans: [3200040] }, { a: 'A', ans: [46000] }, { a: 'A', ans: [24] }, { a: 'A', k: 'choice', ans: 0 },
      { a: 'B', ans: [3, 2] }, { a: 'B', ans: [3, 4] }, { a: 'B', ans: [11, 12] }, { a: 'B', ans: [2, 2, 3] },
      { a: 'C', ans: [2, 3] }, { a: 'C', ans: [2] }, { a: 'C', ans: [18] }, { a: 'C', ans: [35] },
      { a: 'D', k: 'choice', ans: 1 }, { a: 'D', ans: [7, 35] }, { a: 'D', ans: [0, 6] }, { a: 'D', ans: [9] },
      { a: 'E', ans: [60] }, { a: 'E', ans: [50] }, { a: 'E', ans: [40] }, { a: 'E', ans: [45] }
    ],
    lvAll: 224,
    lvSections: [[191, 198], [199, 203], [204, 208], [209, 213], [214, 219], [220, 223]],
    topics: ["Natural ədədlər", "Natural ədədlərin müqayisəsi", "Natural ədədlərin yuvarlaqlaşdırılması", "Natural ədədlərin toplanması və çıxılması", "Natural ədədin kvadratı və kubu", "Natural ədədlərin vurulması və bölünməsi", "Ədədi ifadələr", "Ədədin bölənləri və bölünənləri", "Düzgün və düzgün olmayan kəsrlər", "Kəsrlərin müqayisəsi və sıralanması", "Məxrəcləri müxtəlif olan kəsrlərin toplanması və çıxılması", "Qarışıq ədədlərin toplanması", "Qarışıq ədədlərin çıxılması", "Adi kəsrlərin vurulması", "Qarışıq ədədlərin vurulması", "Adi kəsrlərin bölünməsi", "Qarışıq ədədlərin bölünməsi", "Ədədin hissəsinin və hissəsinə görə ədədin tapılması", "Onluq kəsrlər", "Onluq kəsrlərin müqayisəsi və sıralanması", "Onluq kəsrlərin yuvarlaqlaşdırılması", "Adi kəsrin onluq kəsrə və onluq kəsrin adi kəsrə çevrilməsi", "Onluq kəsrlərin toplanması və çıxılması", "Onluq kəsrlərin 10, 100, 1000-ə vurulması və bölünməsi", "Onluq kəsrin natural ədədə vurulması", "Onluq kəsrlərin vurulması", "Onluq kəsrin natural ədədə bölünməsi", "Ədədin onluq kəsrə bölünməsi", "Adi və onluq kəsrlər üzərində əməllər", "Faiz, adi kəsr, onluq kəsr", "Ədədin faizi", "Faizinə görə ədədin tapılması", "Kəmiyyətin faizlə artırılması və azaldılması"]
  },
  '5-2': {
    name: '5-2', color: '#C5F6FA',
    col: { STATUS: 54, DATE: 55, LV_START: 56, LV_DATE: 57, LV_RETRY: 58 },
    results: 'Nəticələr 5-2', level: 'Səviyyə 5-2', first: 224,
    key: [
      { a: 'A', ans: [19] }, { a: 'A', ans: [6] }, { a: 'A', ans: [7] }, { a: 'A', ans: [4] },
      { a: 'B', ans: [70] }, { a: 'B', ans: [115] }, { a: 'B', ans: [50] }, { a: 'B', k: 'choice', ans: 1 },
      { a: 'C', ans: [24] }, { a: 'C', ans: [26] }, { a: 'C', ans: [2] }, { a: 'C', ans: [24] },
      { a: 'D', ans: [96] }, { a: 'D', ans: [120] }, { a: 'D', ans: [300] }, { a: 'D', ans: [4000] },
      { a: 'E', ans: [9] }, { a: 'E', ans: [5] }, { a: 'E', ans: [8] }, { a: 'E', k: 'choice', ans: 1 }
    ],
    lvAll: 244,
    lvSections: [[224, 225], [226, 229], [230, 231], [232, 235], [236, 240], [241, 243]],
    topics: ["Dəyişəni olan ifadələr", "Birdəyişənli ifadələrin sadələşdirilməsi", "Bərabərlik və tənlik", "Tənlik qurmaqla məsələ həlli", "Bərabərsizliklər", "Asılı və asılı olmayan dəyişənlər", "Konqruyent bucaqlar. Bucağın tənböləni", "Qonşu və qarşılıqlı bucaqlar", "Düzbucaqlı üçbucağın sahəsi", "Mürəkkəb fiqurların sahəsi", "Paralel və perpendikulyar düz xətlər", "Üçbucaqların növləri və çəkilməsi", "Kub və kuboidin səthinin sahəsi", "Üçbucaqlı prizmanın səthinin sahəsi", "Düz prizmanın həcmi", "Sahə vahidləri", "Həcm vahidləri", "Ədədi orta", "Dairəvi diaqram", "Məlumatların təsviri"]
  },
  '6-1': {
    name: '6-1', color: '#F3D9FA',
    col: { STATUS: 59, DATE: 60, LV_START: 61, LV_DATE: 62, LV_RETRY: 63 },
    results: 'Nəticələr 6-1', level: 'Səviyyə 6-1', first: 244,
    key: [
      { a: 'A', ans: [81] }, { a: 'A', k: 'choice', ans: 1 }, { a: 'A', ans: [6] }, { a: 'A', ans: [18] },
      { a: 'B', ans: [4, 7] }, { a: 'B', ans: [20] }, { a: 'B', ans: [4] }, { a: 'B', ans: [8] },
      { a: 'C', ans: [15] }, { a: 'C', ans: [8] }, { a: 'C', ans: [40] }, { a: 'C', ans: [25] },
      { a: 'D', k: 'choice', ans: 1 }, { a: 'D', ans: [14] }, { a: 'D', ans: [7] }, { a: 'D', ans: [42] },
      { a: 'E', k: 'choice', ans: 0 }, { a: 'E', k: 'choice', ans: 3 }, { a: 'E', ans: [6] }, { a: 'E', k: 'choice', ans: 1 }
    ],
    lvAll: 267,
    lvSections: [[244, 247], [248, 252], [253, 256], [257, 259], [260, 263], [264, 266]],
    topics: ["Natural ədədin qüvvəti", "Sadə və mürəkkəb ədədlər", "Ən böyük ortaq bölən (ƏBOB)", "Ən kiçik ortaq bölünən (ƏKOB)", "Nisbət", "Kəmiyyətlərin nisbəti", "Kəmiyyətin verilən nisbətdə bölünməsi", "Tənasüb", "Miqyas", "Düz mütənasib asılılıq", "Tərs mütənasib asılılıq", "Nisbətin faizlə ifadəsi", "Kəmiyyətin dəyişməsinin faizlə ifadəsi", "Tam ədədlər", "Tam ədədlərin müqayisəsi", "Ədədin mütləq qiyməti", "Tam ədədlərin toplanması", "Tam ədədlərin çıxılması", "Tam ədədlərin vurulması və bölünməsi", "Tam ədədlər üzərində əməllər", "Düzbucaqlı koordinat sistemi", "Koordinat sistemində məsafə", "Koordinat sistemində simmetriya və yerdəyişmə"]
  },
  '6-2': {
    name: '6-2', color: '#FFE3E3',
    col: { STATUS: 64, DATE: 65, LV_START: 66, LV_DATE: 67, LV_RETRY: 68 },
    results: 'Nəticələr 6-2', level: 'Səviyyə 6-2', first: 267,
    key: [
      { a: 'A', ans: [5] }, { a: 'A', ans: [2] }, { a: 'A', ans: [5] }, { a: 'A', ans: [24] },
      { a: 'B', ans: [12] }, { a: 'B', ans: [4] }, { a: 'B', ans: [5] }, { a: 'B', ans: [4] },
      { a: 'C', ans: [9] }, { a: 'C', ans: [70] }, { a: 'C', ans: [60] }, { a: 'C', k: 'choice', ans: 1 },
      { a: 'D', ans: [30] }, { a: 'D', ans: [40] }, { a: 'D', ans: [62, 8] }, { a: 'D', ans: [31, 4] },
      { a: 'E', ans: [7] }, { a: 'E', ans: [7] }, { a: 'E', ans: [1, 6] }, { a: 'E', k: 'choice', ans: 2 }
    ],
    lvAll: 290,
    lvSections: [[267, 269], [270, 275], [276, 280], [281, 283], [284, 285], [286, 289]],
    topics: ["Çoxluq", "Çoxluqlar üzərində əməllər", "Eyler-Venn diaqramı ilə məsələ həlli", "Dəyişəni olan ifadələr", "Riyazi ifadələrdə mötərizələrin açılması", "Dəyişənli ifadələrin sadələşdirilməsi", "Tənliklər", "Tənlik qurmaqla məsələ həlli", "Bərabərsizliklər", "Üçbucağın medianı, tənböləni və hündürlüyü", "Üçbucaqların konqruyentlik əlamətləri", "Düz xətlərin paralelliyi", "Üçbucağın bucaqlarının cəmi", "Üç tərəfinə görə üçbucağın qurulması", "Üçbucağın sahəsi", "Paraleloqram və rombun sahəsi", "Çevrənin uzunluğu. Dairənin sahəsi", "Düzbucaqlı prizma və silindrin səthinin sahəsi", "Düzbucaqlı prizma və silindrin həcmi", "Median və moda", "Təsadüfi hadisə", "Hadisənin ehtimalı", "Məlumatların təsviri"]
  }
};

function book_(b) { return BOOKS[String(b || '1-1')] || BOOKS['1-1']; }
function topicName_(bk, n) { return bk.topics[n - bk.first] || ''; }

/* ---------------- 시트 메뉴 ---------------- */
function onOpen() {
  SpreadsheetApp.getUi().createMenu('📐 학생 관리')
    .addItem('① 처음 설정 (탭 만들기)', 'setup')
    .addItem('② 새 학생 링크 만들기', 'makeLinks')
    .addItem('📋 현황판 새로 고침', 'refreshPanelNow')
    .addItem('🎨 시트 보기 좋게 정리 (처음 한 번)', 'tidySheets')
    .addSeparator()
    .addItem('📊 주간 리포트 만들기 (이번 주)', 'makeWeeklyReports')
    .addItem('📅 월간 리포트 만들기', 'makeMonthlyReports')
    .addItem('⏰ 리포트 텔레그램 알림 켜기', 'reminderOn')
    .addItem('🔕 리포트 텔레그램 알림 끄기', 'reminderOff')
    .addSeparator()
    .addItem('텔레그램: 내 채팅 ID 찾기', 'findTelegramChat')
    .addItem('텔레그램: 시험 메시지 보내기', 'testTelegram')
    .addToUi();
}

function setup() {
  const ss = SpreadsheetApp.getActive();
  let st = ss.getSheetByName(SH_STUDENTS) || ss.insertSheet(SH_STUDENTS, 0);
  if (!st.getRange(1, 1).getValue()) {
    st.getRange(1, 1, 1, BASE_HEADERS.length).setValues([BASE_HEADERS]).setFontWeight('bold').setBackground('#FFF0C2');
    st.setFrozenRows(1);
    st.getRange('B:C').setNumberFormat('@'); // 생년월일·전화번호를 글자 그대로 저장
    st.setColumnWidths(1, 6, 150);
  }
  // 책마다 5칸 (예전에 만든 시트에도 빈 칸에만 추가됩니다)
  Object.keys(BOOKS).forEach(id => {
    const bk = BOOKS[id], c = bk.col;
    const heads = ['Test ' + id + ' (테스트)', 'Test tarixi ' + id + ' (날짜)', 'Başlanğıc mövzu ' + id + ' (시작 단원)', 'Səviyyə tarixi ' + id + ' (레벨테스트 날짜)', 'Yenidən ' + id + ' (레벨테스트 재응시)'];
    if (!st.getRange(1, c.STATUS).getValue() || id === '1-1') {
      st.getRange(1, c.STATUS, 1, 5).setValues([heads]).setFontWeight('bold').setBackground(bk.color);
    }
    st.setColumnWidths(c.STATUS, 5, 160);
    st.getRange(2, c.LV_RETRY, Math.max(1, st.getMaxRows() - 1), 1).insertCheckboxes();
    let rs = ss.getSheetByName(bk.results) || ss.insertSheet(bk.results);
    if (!rs.getRange(1, 1).getValue()) {
      rs.getRange(1, 1, 1, RESULT_HEADERS.length).setValues([RESULT_HEADERS]).setFontWeight('bold').setBackground('#E3F7EA');
      rs.setFrozenRows(1);
    }
    let lv = ss.getSheetByName(bk.level) || ss.insertSheet(bk.level);
    if (!lv.getRange(1, 1).getValue()) {
      lv.getRange(1, 1, 1, LEVEL_HEADERS.length).setValues([LEVEL_HEADERS]).setFontWeight('bold').setBackground(bk.color);
      lv.setFrozenRows(1);
    }
  });
  let se = ss.getSheetByName(SH_SETTINGS) || ss.insertSheet(SH_SETTINGS);
  if (!se.getRange(1, 1).getValue()) {
    se.getRange(1, 1, 3, 3).setValues([
      ['SAYT_LINKI', 'https://skyazery.github.io/riyaziyyat/', '학습지 사이트 주소'],
      ['TELEGRAM_BOT_TOKEN', '', 'BotFather 에게 받은 봇 토큰 (다른 사람에게 보여 주지 마세요)'],
      ['TELEGRAM_CHAT_ID', '', '메뉴 「텔레그램: 내 채팅 ID 찾기」로 자동 입력']
    ]);
    se.getRange('A1:A3').setFontWeight('bold');
    se.setColumnWidth(2, 380);
  }
  // 동의서 화면에 보일 연락처 (예전 시트에는 없으면 맨 아래에 추가)
  if (!hasSetting_('ELAQE_NOMRESI')) {
    SETTINGS_ = null;
    se.appendRow(['ELAQE_NOMRESI', '', '동의서에 보일 왓츠앱 번호 (예: +995 555 12 34 56)']);
    se.getRange(se.getLastRow(), 1).setFontWeight('bold');
  }
  if (!hasSetting_('GUNDELIK_LIMIT')) {
    SETTINGS_ = null;
    se.appendRow(['GUNDELIK_LIMIT', 2, '학생이 하루에 할 수 있는 새 주제(학습지) 최대 수 (0 = 제한 없음)']);
    se.getRange(se.getLastRow(), 1).setFontWeight('bold');
  }
  setupRegistration_(ss);
  setupDaily_(ss);
  setupReports_(ss);
  SpreadsheetApp.getUi().alert('준비 완료! Şagirdlər 탭에 학생 이름·생년월일·부모 전화번호를 적고 「② 새 학생 링크 만들기」를 누르세요.\n\n' +
    '동의서(qeydiyyat.html)로 등록한 학생은 자동으로 추가되고 링크도 자동으로 만들어집니다. Ayarlar 탭 ELAQE_NOMRESI 칸에 연락처를 넣어 주세요.\n\n' +
    '칸 안내: G~K = 1-1권, L~P = 1-2권, Q = 학년, R = 부모 이름, S~W = 2-1권, X~AB = 2-2권, AC~AG = 3-1권, AH~AL = 3-2권, AM~AQ = 4-1권, AR~AV = 4-2권, AW~BA = 5-1권, BB~BF = 5-2권, BG~BK = 6-1권, BL~BP = 6-2권.\n' +
    '「시작 단원」칸은 학생이 레벨테스트를 보면 자동으로 채워집니다. 숫자를 직접 바꾸면 그 단원부터 시작하고(1-1권 1~28, 1-2권 29~49, 2-1권 50~69, 2-2권 70~91, 3-1권 92~116, 3-2권 117~142, 4-1권 143~170, 4-2권 171~190, 5-1권 191~223, 5-2권 224~243, 6-1권 244~266, 6-2권 267~289), 비우면 레벨테스트를 다시 봅니다. 「재응시」칸에 체크하면 한 번 더 볼 수 있습니다.');
}

/* ---------------- 학생 링크 만들기 ---------------- */
function makeLinks() {
  const st = sheet_(SH_STUDENTS);
  const site = setting_('SAYT_LINKI') || 'https://skyazery.github.io/riyaziyyat/';
  const last = st.getLastRow();
  if (last < 2) { SpreadsheetApp.getUi().alert('Şagirdlər 탭 2번째 줄부터 학생을 적어 주세요.'); return; }
  const rows = st.getRange(2, 1, last - 1, NCOL).getValues();
  const used = {};
  rows.forEach(r => { if (r[C.CODE - 1]) used[String(r[C.CODE - 1])] = true; });
  let made = 0;
  rows.forEach((r, i) => {
    const name = String(r[C.NAME - 1]).trim();
    if (!name) return;
    const row = i + 2;
    let code = String(r[C.CODE - 1]).trim();
    if (!code) {
      do { code = newCode_(); } while (used[code]);
      used[code] = true;
      st.getRange(row, C.CODE).setValue(code);
      made++;
    }
    writeLinks_(st, row, name, r[C.PHONE - 1], code, site);
  });
  SpreadsheetApp.getUi().alert('새 링크 ' + made + '개를 만들었어요. F칸의 「💬 Göndər」를 누르면 왓츠앱이 열립니다.');
}

// 한 학생 줄에 개인 링크(E칸)와 왓츠앱 보내기 링크(F칸)를 씁니다
function writeLinks_(st, row, name, phoneRaw, code, site) {
  const link = site.replace(/\/?$/, '/') + '?s=' + code;
  st.getRange(row, C.LINK).setValue(link);
  const phone = waPhone_(phoneRaw);
  const cell = st.getRange(row, C.WA);
  if (phone) {
    const msg = 'Salam! Bu, ' + name + ' üçün riyaziyyat tapşırıqlarının şəxsi linkidir:\n' + link +
      '\n\nLinki ilk dəfə açanda qısa səviyyə testi olacaq – uşağın hansı mövzudan başlamalı olduğunu göstərir.' +
      '\nTapşırıqları istədiyiniz qədər həll edə bilərsiniz. Hər hissənin sonunda olan yoxlama testi isə yalnız bir dəfə edilir.' +
      '\n2-ci hissə də eyni linkdən açılır (səhifənin aşağısında).' +
      '\nNəticəni sonra da bu linklə görə bilərsiniz. Xahiş edirik, linki başqası ilə paylaşmayın.';
    const url = 'https://wa.me/' + phone + '?text=' + encodeURIComponent(msg);
    cell.setRichTextValue(SpreadsheetApp.newRichTextValue().setText('💬 Göndər').setLinkUrl(url).build());
  } else {
    cell.setValue('전화번호 확인');
  }
}

function newCode_() {
  const A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; // 헷갈리는 글자(0,O,1,I) 제외
  let s = '';
  for (let i = 0; i < 6; i++) s += A.charAt(Math.floor(Math.random() * A.length));
  return s;
}

// 조지아 번호 → 왓츠앱 형식 (예: 555 12 34 56 → 995555123456)
function waPhone_(v) {
  let d = String(v || '').replace(/\D/g, '');
  if (!d) return '';
  if (d.indexOf('00') === 0) d = d.slice(2);
  if (d.charAt(0) === '0') d = d.slice(1);
  if (d.length === 9) d = '995' + d;
  return d.length >= 10 ? d : '';
}

/* ---------------- 사이트와 주고받기 ---------------- */
function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.action === 'student') return json_(studentInfo_(cleanCode_(p.s), book_(p.b)));
  if (p.action === 'info') return json_({ ok: true, name: SERVICE_NAME, phone: setting_('ELAQE_NOMRESI') });
  if (p.action === 'report') return json_(reportData_(cleanCode_(p.s), String(p.h || '')));
  return json_({ ok: true, app: 'riyaziyyat' });
}

function doPost(e) {
  let body = {};
  try { body = JSON.parse(e.postData.contents); } catch (err) { return json_({ ok: false, error: 'bad' }); }
  if (body.action === 'register') return saveRegister_(body);
  const bk = book_(body.b);
  if (body.action === 'level') return saveLevel_(body, bk);
  if (body.action === 'topic' || body.action === 'start' || body.action === 'progress') return saveTopic_(body, bk);
  if (body.action !== 'submit') return json_({ ok: false, error: 'bad' });
  const code = cleanCode_(body.s);
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return json_({ ok: false, error: 'busy' }); // 너무 붐비면 사이트가 나중에 다시 보냄
  try {
    const found = findStudent_(code, bk);
    if (!found) return json_({ ok: false, error: 'notfound' });
    if (found.status === DONE) {
      // 이미 시험을 봤으면 새 답안은 저장하지 않고 처음 결과를 돌려줍니다
      return json_(Object.assign({ already: true }, studentInfo_(code, bk, true)));
    }
    const ans = sanitizeAns_(body.ans, bk.key);
    const hints = (Array.isArray(body.hints) ? body.hints : []).map(Number).filter(n => n >= 0 && n < bk.key.length);
    const sc = score_(ans, bk.key);
    const now = new Date();
    const tz = Session.getScriptTimeZone();
    const dateStr = Utilities.formatDate(now, tz, 'dd.MM.yyyy');
    const birth = fmtBirth_(found.birth);
    sheet_(bk.results).appendRow([
      Utilities.formatDate(now, tz, 'yyyy-MM-dd HH:mm'), code, found.name, birth, sc.total, sc.level,
      sc.per.A, sc.per.B, sc.per.C, sc.per.D, sc.per.E,
      sc.wrong.length ? sc.wrong.join(', ') : '-', hints.length,
      JSON.stringify({ ans: ans, hints: hints, date: dateStr })
    ]);
    const st = sheet_(SH_STUDENTS);
    st.getRange(found.row, bk.col.STATUS).setValue(DONE);
    st.getRange(found.row, bk.col.DATE).setValue(dateStr);
    SpreadsheetApp.flush();
    notify_(bk, found.name, birth, sc, hints.length);
    return json_({ ok: true, b: bk.name, name: found.name, done: true, result: { ans: ans, hints: hints, date: dateStr } });
  } finally {
    lock.releaseLock();
  }
}

function studentInfo_(code, bk, locked) {
  const f = findStudent_(code, bk);
  if (!f) return { ok: false, error: 'notfound' };
  const out = { ok: true, b: bk.name, name: f.name, done: f.status === DONE, level: levelInfo_(f, bk), daily: dailyInfo_(code, locked) };
  if (out.done) out.result = lastResult_(code, bk);
  return out;
}

/* ---------------- 매일 기록(Gündəlik) ----------------
   사이트가 주제를 끝낼 때마다 보냅니다. 새 주제(시작 단원 이상, 처음 끝낸 것)는 「Yeni」, 나머지는 「Təkrar」.
   사이트는 이 기록으로 하루에 열 수 있는 새 주제 수를 계산합니다. */
function setupDaily_(ss) {
  let dg = ss.getSheetByName(SH_DAILY) || ss.insertSheet(SH_DAILY);
  // 예전에 만든 탭에는 새 칸 제목이 없으므로 마지막 칸 제목이 없으면 제목 줄을 다시 씁니다
  if (!dg.getRange(1, DAILY_HEADERS.length).getValue()) {
    dg.getRange(1, 1, 1, DAILY_HEADERS.length).setValues([DAILY_HEADERS]).setFontWeight('bold').setBackground('#E8F1FF');
    dg.setFrozenRows(1);
    dg.getRange('A:B').setNumberFormat('@');
    dg.getRange('E:E').setNumberFormat('@'); // 책 칸 ('1-1'이 날짜로 바뀌지 않게)
  }
  return dg;
}

function dailyLimit_() {
  if (!hasSetting_('GUNDELIK_LIMIT')) return 2;
  const v = parseInt(setting_('GUNDELIK_LIMIT'), 10);
  return v >= 0 ? v : 2;
}

// 이 학생의 기록: new = 새 주제를 끝낸 [날짜, 책, 주제] 목록 (사이트가 열림 계산에 씀)
function dailyRows_(code) {
  const dg = SpreadsheetApp.getActive().getSheetByName(SH_DAILY);
  if (!dg || dg.getLastRow() < 2) return [];
  return dg.getRange(2, 1, dg.getLastRow() - 1, DAILY_HEADERS.length).getValues()
    .map(dailyRow_).filter(r => r.code === code);
}

function dailyRow_(r, i) {
  return { row: i + 2, code: String(r[2]), d: fmtDay_(r[0]), t: String(r[1]), b: bookOf_(r[4]), n: Number(r[5]), name: String(r[6]),
    kind: String(r[9]), isNew: String(r[9]).indexOf('Yeni') === 0, start: String(r[9]).indexOf('Başladı') === 0,
    stars: Number(r[7]) || 0, total: Number(r[8]) || 0, second: Number(r[10]) || 0, shown: Number(r[11]) || 0,
    wrong: String(r[12] || ''), min: Number(r[14]) || 0, done: String(r[15] || '') };
}

function dailyInfo_(code, locked) {
  const dg = SpreadsheetApp.getActive().getSheetByName(SH_DAILY);
  return dailyInfoFrom_(dg ? dailyLite_(code, dg, locked).rows.map(liteObj_) : []);
}

function dailyInfoFrom_(rows) {
  return { limit: dailyLimit_(), today: Utilities.formatDate(new Date(), TZ_LOCAL, 'yyyy-MM-dd'),
    news: rows.filter(r => r.isNew).map(r => [r.d, r.b, r.n]),
    days: Array.from(new Set(rows.map(r => r.d))).length };
}

/* ---------- Gündəlik 빠른 읽기 (캐시) ----------
   학습지 사이트가 열릴 때마다, 주제를 끝낼 때마다 이 학생의 기록이 필요합니다.
   예전에는 매번 Gündəlik 탭 전체를 읽어서 기록이 쌓일수록 느려졌습니다.
   이제는 학생별로 꼭 필요한 것(줄 번호, 날짜, 책, 주제, 종류)만 캐시에 넣어 두고 씁니다.
   · 캐시는 최대 6시간 유지되고, 사라지면 탭을 한 번 다시 읽어서 채웁니다.
   · 선생님이 탭에서 줄을 지우거나 칸을 고치면 캐시를 버리고 다시 읽습니다 (줄 수 비교 + onEdit).
   · 기존 줄을 고쳐 쓰기 전에는 그 줄이 맞는지 한 번 더 확인합니다 (정렬해도 안전).
   · 탭의 데이터 자체는 예전과 똑같이 저장됩니다. */
const DC_META = 'dg:meta2', DC_TTL = 21600; // meta2: 책 칸 수정 뒤 예전 캐시를 버리려고 이름을 바꿈
function dcache_() { try { return CacheService.getScriptCache(); } catch (e) { return null; } }
// 캐시에 넣는 짧은 형태: [줄 번호, 날짜, 책, 주제, 종류(0 복습 · 1 새 주제 · 2 시작만)]
function liteOf_(r, row) {
  const k = String(r[9]);
  return [row, fmtDay_(r[0]), bookOf_(r[4]), Number(r[5]), k.indexOf('Yeni') === 0 ? 1 : k.indexOf('Başladı') === 0 ? 2 : 0];
}
function liteObj_(a) { return { row: a[0], d: a[1], b: a[2], n: a[3], isNew: a[4] === 1, start: a[4] === 2 }; }

function dailyCacheClear_() { const c = dcache_(); if (c) try { c.remove(DC_META); } catch (e) {} }

// 이 학생의 짧은 기록. locked = 이미 잠금을 잡고 있음 (쓰기 중)
function dailyLite_(code, dg, locked) {
  const cache = dcache_();
  const last = dg.getLastRow();
  if (cache) {
    try {
      const meta = JSON.parse(cache.get(DC_META) || 'null');
      if (meta && meta.last === last) {
        const e = JSON.parse(cache.get('dg:' + code) || 'null');
        if (e && e.ep === meta.ep) return { rows: e.rows, meta: meta };
      }
    } catch (e) {}
  }
  // 캐시에 없음: 탭을 한 번 읽고, 잠금을 잡을 수 있으면 모든 학생 것을 캐시에 넣습니다
  const lock = locked ? null : LockService.getScriptLock();
  const got = locked || lock.tryLock(5000);
  try {
    const n = got && !locked ? dg.getLastRow() : last; // 기다리는 동안 줄이 늘었을 수 있음
    const all = {};
    if (n >= 2) dg.getRange(2, 1, n - 1, 10).getValues().forEach((r, i) => {
      const c = String(r[2]);
      if (c) (all[c] = all[c] || []).push(liteOf_(r, i + 2));
    });
    const mine = all[code] || [];
    if (!got || !cache) return { rows: mine, meta: null };
    const meta = { last: n, ep: Date.now() + '-' + Math.floor(Math.random() * 1e6) };
    try {
      const put = {};
      put['dg:' + code] = JSON.stringify({ ep: meta.ep, rows: mine });
      Object.keys(all).forEach(c => { put['dg:' + c] = JSON.stringify({ ep: meta.ep, rows: all[c] }); });
      cache.putAll(put, DC_TTL);
      cache.put(DC_META, JSON.stringify(meta), DC_TTL);
      return { rows: mine, meta: meta };
    } catch (e) { return { rows: mine, meta: null }; }
  } finally {
    if (lock && got) lock.releaseLock();
  }
}

// 쓰기 뒤에 이 학생의 캐시를 고칩니다 (잠금 안에서만 부름)
function dailyLiteSave_(code, rows, meta, last) {
  const cache = dcache_();
  if (!cache || !meta) return;
  try {
    meta.last = last;
    cache.put('dg:' + code, JSON.stringify({ ep: meta.ep, rows: rows }), DC_TTL);
    cache.put(DC_META, JSON.stringify(meta), DC_TTL);
  } catch (e) { dailyCacheClear_(); }
}

function fmtDay_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, TZ_LOCAL, 'yyyy-MM-dd');
  return String(v || '').trim();
}

/* Gündəlik 탭의 「Kitab (책)」 칸 읽기.
   예전에는 이 칸이 글자 형식이 아니어서, 시트가 '1-1'을 1월 1일, '3-2'를 3월 2일 같은 날짜로 바꿔 저장했습니다.
   (화면에는 '1-1'로 보이지만 프로그램이 읽으면 날짜가 나와서, 복습이 새 주제로 잡히고 「Başladı」 줄이 남았습니다.)
   날짜로 저장된 예전 기록도 다시 '1-1' 같은 책 이름으로 돌려 읽습니다. 새 기록은 글자로 저장됩니다. */
let SHEET_TZ_ = null;
function bookOf_(v) {
  if (v instanceof Date) {
    SHEET_TZ_ = SHEET_TZ_ || SpreadsheetApp.getActive().getSpreadsheetTimeZone() || TZ_LOCAL;
    return Utilities.formatDate(v, SHEET_TZ_, 'M-d');
  }
  return String(v || '').trim();
}

function int_(v, lo, hi) { const n = parseInt(v, 10); return isNaN(n) ? lo : Math.max(lo, Math.min(hi, n)); }

function dayOf_(body, now) {
  // 인터넷이 없어서 늦게 보낸 기록은 실제로 푼 날짜(최근 7일 안)로 저장
  const today = Utilities.formatDate(now, TZ_LOCAL, 'yyyy-MM-dd');
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(body.d || ''));
  if (m) {
    const diff = (Date.parse(today) - Date.parse(m[0])) / 864e5;
    if (diff >= 0 && diff <= 7) return m[0];
  }
  return today;
}

// 사이트가 보낸 자세한 기록 (2번째 시도 정답, 정답 본 수, 틀린 문제, 공책 자기평가, 시간, 푼 문제 수)
function extras_(x, total) {
  x = x && typeof x === 'object' ? x : {};
  const wrong = (Array.isArray(x.wrong) ? x.wrong : []).map(v => parseInt(v, 10)).filter(v => v >= 1 && v <= 20).slice(0, 20);
  const self = Array.isArray(x.self) ? x.self : [];
  const min = Math.max(0, Math.min(180, Number(x.min) || 0));
  return [int_(x.second, 0, total || 20), int_(x.shown, 0, total || 20), wrong.length ? wrong.join(', ') : '-',
    int_(self[0], 0, 20) + ' / ' + int_(self[1], 0, 20) + ' / ' + int_(self[2], 0, 20),
    Math.round(min * 10) / 10, int_(x.done, 0, 20) + ' / ' + int_(x.count, 0, 20)];
}

/* action: 'start' – 주제 문제를 시작함(「시작만」 줄), 'progress' – 끝내지 않고 나감(그 줄을 고침),
           'topic' – 주제를 끝냄(같은 날 「시작만」 줄이 있으면 그 줄을 완료 기록으로 바꿈) */
function saveTopic_(body, bk) {
  const code = cleanCode_(body.s);
  const n = parseInt(body.n, 10);
  const last = bk.first + bk.topics.length - 1;
  if (!(n >= bk.first && n <= last)) return json_({ ok: false, error: 'bad' });
  const act = body.action;
  const total = int_(body.total, 0, 20);
  const stars = Math.min(total, int_(body.stars, 0, 20));
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return json_({ ok: false, error: 'busy' }); // 너무 붐비면 사이트가 나중에 다시 보냄
  try {
    const found = findStudent_(code, bk);
    if (!found) return json_({ ok: false, error: 'notfound' });
    const dg = setupDaily_(SpreadsheetApp.getActive());
    const now = new Date();
    const day = dayOf_(body, now);
    let L = dailyLite_(code, dg, true), rows, open;
    const pickOpen = () => { rows = L.rows.map(liteObj_); open = rows.filter(r => r.b === bk.name && r.n === n && r.d === day && r.start).pop(); };
    pickOpen();
    // 고쳐 쓸 줄이 아직 그 「시작만」 줄인지 확인 (선생님이 탭을 정렬했거나 줄을 지웠을 수 있음)
    if (open) {
      const r = dg.getRange(open.row, 1, 1, 10).getValues()[0];
      if (!(String(r[2]) === code && fmtDay_(r[0]) === day && bookOf_(r[4]) === bk.name && Number(r[5]) === n && String(r[9]).indexOf('Başladı') === 0)) {
        dailyCacheClear_();
        L = dailyLite_(code, dg, true);
        pickOpen();
      }
    }
    const write = (kind, st, tot, ex) => {
      const row = open ? open.row : dg.getLastRow() + 1;
      dg.getRange(row, 1, 1, 5).setNumberFormat('@'); // 날짜·시각·코드·이름·책: 글자 그대로 ('1-1'이 날짜로 바뀌지 않게)
      dg.getRange(row, 1, 1, DAILY_HEADERS.length).setValues([[
        day, Utilities.formatDate(now, TZ_LOCAL, 'HH:mm'), code, found.name,
        bk.name, n, topicName_(bk, n), st, tot, kind].concat(ex)]);
      SpreadsheetApp.flush();
      const flag = kind === K_NEW ? 1 : kind === K_START ? 2 : 0;
      const lite = L.rows.filter(a => a[0] !== row).concat([[row, day, bk.name, n, flag]]).sort((a, b) => a[0] - b[0]);
      dailyLiteSave_(code, lite, L.meta, open ? L.meta && L.meta.last : row);
      return lite;
    };
    const ex = extras_(body.x, total);
    if (act === 'start' || act === 'progress') {
      if (act === 'start' && open) return json_({ ok: true });
      if (act === 'progress' && !open) return json_({ ok: true });
      write(K_START, stars, total, ex);
      return json_({ ok: true });
    }
    const start = levelInfo_(found, bk).start;
    const before = rows.some(r => r.b === bk.name && r.n === n && !r.start);
    const isNew = start != null && n >= start && !before;
    const lite = write(isNew ? K_NEW : K_REV, stars, total, ex);
    return json_({ ok: true, isNew: isNew, daily: dailyInfoFrom_(lite.map(liteObj_)) });
  } finally {
    lock.releaseLock();
  }
}

/* ---------------- 주간·월간 리포트 ----------------
   기간 열쇠: 주간 'w-YYYY-MM-DD'(그 주 월요일), 월간 'm-YYYY-MM'.
   hesabat.html?s=코드&h=열쇠 가 action=report 로 이 학생의 기록 전체를 받아 화면에서 계산합니다. */
function setupReports_(ss) {
  let rp = ss.getSheetByName(SH_REPORTS) || ss.insertSheet(SH_REPORTS);
  if (!rp.getRange(1, 1).getValue()) {
    rp.getRange(1, 1, 1, REPORT_HEADERS.length).setValues([REPORT_HEADERS]).setFontWeight('bold').setBackground('#EFE9FF');
    rp.setFrozenRows(1);
    rp.getRange('A:A').setNumberFormat('@');
    rp.setColumnWidth(7, 360);
    rp.getRange('G:G').setWrap(true);
  }
  return rp;
}

function ymd_(dt) { return dt.toISOString().slice(0, 10); }
function addDays_(day, k) { const d = new Date(day + 'T00:00:00Z'); d.setUTCDate(d.getUTCDate() + k); return ymd_(d); }

// 열쇠 → { kind, key, from, to, label }
function period_(h) {
  let m = /^w-(\d{4}-\d{2}-\d{2})$/.exec(h);
  if (m) {
    const from = m[1], to = addDays_(from, 6);
    const f = from.split('-'), t = to.split('-');
    const label = f[1] === t[1] ? (+f[2]) + '–' + (+t[2]) + ' ' + AYLAR[+t[1] - 1]
      : (+f[2]) + ' ' + AYLAR[+f[1] - 1] + ' – ' + (+t[2]) + ' ' + AYLAR[+t[1] - 1];
    return { kind: 'w', key: h, from: from, to: to, label: label };
  }
  m = /^m-(\d{4})-(\d{2})$/.exec(h);
  if (m) {
    const y = +m[1], mo = +m[2];
    const last = new Date(Date.UTC(y, mo, 0)).getUTCDate();
    return { kind: 'm', key: h, from: m[1] + '-' + m[2] + '-01', to: m[1] + '-' + m[2] + '-' + String(last).padStart(2, '0'),
      label: AYLAR[mo - 1] + ' ' + y };
  }
  return null;
}

function todayLocal_() { return Utilities.formatDate(new Date(), TZ_LOCAL, 'yyyy-MM-dd'); }
function thisWeekKey_() {
  const t = todayLocal_(), dow = new Date(t + 'T00:00:00Z').getUTCDay(); // 0=bazar(일)
  return 'w-' + addDays_(t, -((dow + 6) % 7));
}
// 25일 이후에 누르면 이번 달, 그 전에 누르면 지난달
function monthKey_() {
  const t = todayLocal_(), y = +t.slice(0, 4), mo = +t.slice(5, 7), d = +t.slice(8, 10);
  if (d >= 25) return 'm-' + t.slice(0, 7);
  const p = new Date(Date.UTC(y, mo - 2, 1));
  return 'm-' + p.toISOString().slice(0, 7);
}

function reportNote_(key, code) {
  const rp = SpreadsheetApp.getActive().getSheetByName(SH_REPORTS);
  if (!rp || rp.getLastRow() < 2) return '';
  const rows = rp.getRange(2, 1, rp.getLastRow() - 1, 7).getValues();
  for (let i = rows.length - 1; i >= 0; i--) if (String(rows[i][0]) === key && String(rows[i][2]) === code) return String(rows[i][6] || '').trim();
  return '';
}

function reportData_(code, h) {
  if (!code) return { ok: false, error: 'notfound' };
  const per = period_(h) || period_(thisWeekKey_());
  const hit = findStudentRow_(code); // 학생 줄은 한 번만 읽고 책마다 나눠 씀
  const f = studentOf_(hit, BOOKS['1-1']);
  if (!f) return { ok: false, error: 'notfound' };
  const grade = String(hit.raw[C.GRADE - 1] || '').trim();
  const levels = {};
  Object.keys(BOOKS).forEach(id => {
    const L = levelInfo_(studentOf_(hit, BOOKS[id]), BOOKS[id]);
    levels[id] = { start: L.start, date: L.date };
  });
  const rows = dailyRows_(code).map(r => [r.d, r.t, r.b, r.n, r.name, r.start ? 's' : r.isNew ? 'n' : 'r',
    r.stars, r.total, r.second, r.shown, r.wrong, r.min, r.done]);
  return { ok: true, name: f.name, grade: grade, period: per, today: todayLocal_(), levels: levels, rows: rows,
    note: reportNote_(per.key, code), limit: dailyLimit_(), phone: setting_('ELAQE_NOMRESI') };
}

function makeWeeklyReports() { makeReports_(thisWeekKey_()); }
function makeMonthlyReports() { makeReports_(monthKey_()); }

function makeReports_(key, silent) {
  const ss = SpreadsheetApp.getActive();
  const per = period_(key);
  const st = sheet_(SH_STUDENTS);
  const rp = setupReports_(ss);
  const dg = setupDaily_(ss);
  const site = (setting_('SAYT_LINKI') || 'https://skyazery.github.io/riyaziyyat/').replace(/\/?$/, '/');
  const last = st.getLastRow();
  if (last < 2) { if (!silent) SpreadsheetApp.getUi().alert('학생이 없어요.'); return null; }
  const studs = st.getRange(2, 1, last - 1, C.CODE).getValues()
    .map(r => ({ name: String(r[C.NAME - 1]).trim(), phone: r[C.PHONE - 1], code: String(r[C.CODE - 1]).trim() }))
    .filter(x => x.name && x.code);
  const all = dg.getLastRow() >= 2 ? dg.getRange(2, 1, dg.getLastRow() - 1, DAILY_HEADERS.length).getValues().map(dailyRow_) : [];
  const byCode = groupByCode_(all);
  const existing = {};
  if (rp.getLastRow() >= 2) rp.getRange(2, 1, rp.getLastRow() - 1, 3).getValues()
    .forEach((r, i) => { if (String(r[0]) === key) existing[String(r[2])] = i + 2; });
  let made = 0;
  const summary = [];
  studs.forEach(x => {
    const mine = (byCode[x.code] || []).filter(r => r.d >= per.from && r.d <= per.to);
    const days = new Set(mine.map(r => r.d)).size;
    const news = mine.filter(r => r.isNew).length;
    summary.push({ name: x.name, days: days, news: news });
    const link = site + 'hesabat.html?s=' + x.code + '&h=' + key;
    const first = x.name.split(' ')[0];
    let msg;
    if (per.kind === 'w') {
      msg = days ? 'Salam! ' + first + ' üçün bu həftənin (' + per.label + ') riyaziyyat hesabatı hazırdır: ' + days + ' gün oxudu, ' + news + ' yeni mövzu öyrəndi.'
        : 'Salam! ' + first + ' bu həftə (' + per.label + ') riyaziyyat tapşırıqlarını etməyib. Gəlin, sabahdan yenə hər gün 10 dəqiqə oxuyaq! 🦊';
    } else {
      msg = 'Salam! ' + first + ' üçün ' + per.label.split(' ')[0] + ' ayının riyaziyyat hesabatı hazırdır: ' + days + ' gün oxudu, ' + news + ' yeni mövzu öyrəndi.';
    }
    msg += '\nƏtraflı hesabat: ' + link;
    const row = existing[x.code] || Math.max(rp.getLastRow(), 1) + 1;
    rp.getRange(row, 1).setNumberFormat('@');
    rp.getRange(row, 1, 1, 6).setValues([[key, per.kind === 'w' ? 'Həftəlik (주간) ' + per.label : 'Aylıq (월간) ' + per.label, x.code, x.name, days, news]]);
    rp.getRange(row, 8).setValue(link);
    const phone = waPhone_(x.phone);
    const cell = rp.getRange(row, 9);
    if (phone) cell.setRichTextValue(SpreadsheetApp.newRichTextValue().setText('💬 Göndər').setLinkUrl('https://wa.me/' + phone + '?text=' + encodeURIComponent(msg)).build());
    else cell.setValue('전화번호 확인');
    if (!existing[x.code]) made++;
  });
  if (silent) return { per: per, list: summary };
  rp.activate();
  SpreadsheetApp.getUi().alert((per.kind === 'w' ? '주간' : '월간') + ' 리포트 (' + per.label + '): 학생 ' + studs.length + '명' + (made < studs.length ? ' (새 줄 ' + made + '개)' : '') + '\n\n' +
    'G칸에 선생님 한마디를 적으면 리포트에 바로 나옵니다 (비워 두면 여우 선생님 자동 응원 문장).\n' +
    'I칸 「💬 Göndər」를 누르면 왓츠앱이 열립니다.');
  return { per: per, list: summary };
}

/* ---------------- 리포트 텔레그램 알림 ----------------
   일요일 REMIND_HOUR시: 이번 주 리포트 줄을 미리 만들고 선생님 텔레그램으로 알림
   매일 REMIND_HOUR시에 확인해서 그달 마지막 날이면: 월간 리포트 줄을 만들고 알림 */
const REMIND_HOUR = 19;

function reminderOn() {
  const ui = SpreadsheetApp.getUi();
  if (!setting_('TELEGRAM_BOT_TOKEN') || !setting_('TELEGRAM_CHAT_ID')) {
    ui.alert('Ayarlar 탭에 텔레그램 봇 토큰과 채팅 ID가 먼저 있어야 해요.'); return;
  }
  deleteReminders_();
  ScriptApp.newTrigger('weeklyReminder').timeBased().onWeekDay(ScriptApp.WeekDay.SUNDAY).atHour(REMIND_HOUR).inTimezone(TZ_LOCAL).create();
  ScriptApp.newTrigger('monthEndCheck').timeBased().everyDays(1).atHour(REMIND_HOUR).inTimezone(TZ_LOCAL).create();
  sendTelegram_('⏰ 리포트 알림을 켰어요!\n· 매주 일요일 ' + REMIND_HOUR + '시쯤: 주간 리포트\n· 매달 마지막 날 ' + REMIND_HOUR + '시쯤: 월간 리포트');
  ui.alert('알림을 켰어요. 매주 일요일과 매달 마지막 날 저녁 ' + REMIND_HOUR + '시쯤 텔레그램으로 알려 드려요. (텔레그램에 확인 메시지를 보냈어요)');
}

function reminderOff() {
  const n = deleteReminders_();
  SpreadsheetApp.getUi().alert(n ? '리포트 알림을 껐어요.' : '켜져 있는 알림이 없어요.');
}

function deleteReminders_() {
  let n = 0;
  ScriptApp.getProjectTriggers().forEach(t => {
    if (['weeklyReminder', 'monthEndCheck'].indexOf(t.getHandlerFunction()) >= 0) { ScriptApp.deleteTrigger(t); n++; }
  });
  return n;
}

function weeklyReminder() { remind_(thisWeekKey_()); }

function monthEndCheck() {
  const t = todayLocal_();
  if (addDays_(t, 1).slice(8, 10) === '01') remind_('m-' + t.slice(0, 7));
}

function remind_(key) {
  const r = makeReports_(key, true);
  const url = SpreadsheetApp.getActive().getUrl();
  if (!r) { sendTelegram_('📊 리포트 보낼 날이에요. 아직 학생이 없어요.'); return; }
  const w = r.per.kind === 'w';
  const did = r.list.filter(x => x.days > 0), not = r.list.filter(x => !x.days);
  const lines = [
    (w ? '📊 주간 리포트 보낼 시간이에요! (' : '📅 월간 리포트 보낼 시간이에요! (') + r.per.label + ')',
    '',
    '공부한 학생 ' + did.length + ' / ' + r.list.length + '명'
  ];
  did.slice().sort((a, b) => b.days - a.days).forEach(x => lines.push('✅ ' + x.name + ' – ' + x.days + '일, 새 주제 ' + x.news + '개'));
  not.forEach(x => lines.push('⚪ ' + x.name + ' – 이번 ' + (w ? '주' : '달') + ' 안 함'));
  lines.push('', '① 시트 Hesabatlar 탭을 여세요: ' + url,
    '② 하고 싶은 말은 G칸에 적고 (안 적어도 돼요)',
    '③ I칸 「💬 Göndər」를 누르면 부모님께 왓츠앱이 열려요.');
  sendTelegram_(lines.join('\n'));
}

/* ---------------- 동의서(Qeydiyyat) 저장 ----------------
   qeydiyyat.html 이 보낸 내용을 확인하고
   ① Qeydiyyat 탭에 동의 기록  ② Şagirdlər 탭에 학생 추가(코드·링크 자동)  ③ 텔레그램 알림 */
function setupRegistration_(ss) {
  let rg = ss.getSheetByName(SH_REG) || ss.insertSheet(SH_REG);
  if (!rg.getRange(1, 1).getValue()) {
    rg.getRange(1, 1, 1, REG_HEADERS.length).setValues([REG_HEADERS]).setFontWeight('bold').setBackground('#FDE7EF');
    rg.setFrozenRows(1);
    rg.getRange('D:D').setNumberFormat('@');
    rg.getRange('G:G').setNumberFormat('@');
  }
  const st = ss.getSheetByName(SH_STUDENTS);
  if (st && !st.getRange(1, C.GRADE).getValue()) {
    st.getRange(1, C.GRADE, 1, 2).setValues([['Sinif (학년)', 'Valideyn (부모 이름)']]).setFontWeight('bold').setBackground('#FDE7EF');
    st.setColumnWidths(C.GRADE, 2, 140);
  }
  return rg;
}

// 공개 양식에서 온 글이 = + - @ 로 시작하면 시트가 수식으로 실행하므로 앞의 기호를 떼어 냅니다
function noFormula_(s) { return String(s).replace(/^[=+\-@\s]+/, ''); }

function cleanText_(v, max) {
  return String(v == null ? '' : v).replace(/\s+/g, ' ').trim().slice(0, max || 60);
}

// 'YYYY-MM-DD' → 'dd.MM.yyyy' (만 4~15살 범위만 받음, 초1~6학년)
function cleanBirth_(v) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(v || '').trim());
  if (!m) return '';
  const y = +m[1], mo = +m[2], d = +m[3];
  const dt = new Date(y, mo - 1, d);
  if (dt.getFullYear() !== y || dt.getMonth() !== mo - 1 || dt.getDate() !== d) return '';
  const age = (new Date() - dt) / (365.25 * 24 * 3600 * 1000);
  if (age < 4 || age > 15) return '';
  return m[3] + '.' + m[2] + '.' + m[1];
}

function saveRegister_(body) {
  if (body.hp) return json_({ ok: true }); // 자동 스팸 프로그램이 숨은 칸을 채운 경우: 저장하지 않음
  const nameOk = s => s.length >= 2 && /^[\p{L}][\p{L} '’\-]*$/u.test(s);
  const ad = cleanText_(body.ad), soyad = cleanText_(body.soyad), parent = noFormula_(cleanText_(body.valideyn, 80));
  const birth = cleanBirth_(body.dogum);
  const grade = ['1', '2', '3', '4', '5', '6'].indexOf(String(body.sinif)) >= 0 ? String(body.sinif) : '';
  const gradeName = grade ? grade + ({ '3': '-cü', '4': '-cü', '6': '-cı' }[grade] || '-ci') + ' sinif' : '';
  const wa = waPhone_(body.telefon);
  const c = Array.isArray(body.razi) ? body.razi.map(x => x === true) : [];
  const bad = [];
  if (!nameOk(ad)) bad.push('ad');
  if (!nameOk(soyad)) bad.push('soyad');
  if (!birth) bad.push('dogum');
  if (!grade) bad.push('sinif');
  if (parent.length < 2) bad.push('valideyn');
  if (!/^995\d{9}$/.test(wa)) bad.push('telefon');
  if (!(c[0] && c[1] && c[2])) bad.push('razi');
  if (bad.length) return json_({ ok: false, error: 'invalid', fields: bad });

  const phone = '+995 ' + wa.slice(3, 6) + ' ' + wa.slice(6, 8) + ' ' + wa.slice(8, 10) + ' ' + wa.slice(10, 12);
  const full = ad + ' ' + soyad;
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return json_({ ok: false, error: 'busy' }); // 너무 붐비면 사이트가 나중에 다시 보냄
  try {
    const ss = SpreadsheetApp.getActive();
    const rg = setupRegistration_(ss);
    const st = sheet_(SH_STUDENTS);
    const site = setting_('SAYT_LINKI') || 'https://skyazery.github.io/riyaziyyat/';
    const last = st.getLastRow();
    const rows = last >= 2 ? st.getRange(2, 1, last - 1, C.CODE).getValues() : [];
    const used = {};
    let dupRow = 0, code = '', lastNamed = 1; // 재응시 체크박스가 시트 끝까지 있어서 이름이 있는 마지막 줄을 따로 찾습니다
    rows.forEach((r, i) => {
      if (String(r[C.NAME - 1]).trim()) lastNamed = i + 2;
      if (r[C.CODE - 1]) used[String(r[C.CODE - 1])] = true;
      if (!dupRow && String(r[C.NAME - 1]).trim().toLowerCase() === full.toLowerCase() && fmtBirth_(r[C.BIRTH - 1]) === birth) {
        dupRow = i + 2; code = String(r[C.CODE - 1]).trim();
      }
    });
    let note = '';
    if (dupRow) {
      note = 'Təkrar qeydiyyat (이미 ' + dupRow + '번째 줄에 있음)';
      if (!code) {
        do { code = newCode_(); } while (used[code]);
        st.getRange(dupRow, C.CODE).setValue(code);
        writeLinks_(st, dupRow, full, st.getRange(dupRow, C.PHONE).getValue() || phone, code, site);
      }
    } else {
      do { code = newCode_(); } while (used[code]);
      const row = lastNamed + 1;
      st.getRange(row, C.BIRTH, 1, 2).setNumberFormat('@');
      st.getRange(row, 1, 1, C.CODE).setValues([[full, birth, phone, code]]);
      st.getRange(row, C.GRADE, 1, 2).setValues([[gradeName, parent]]);
      Object.keys(BOOKS).forEach(id => st.getRange(row, BOOKS[id].col.LV_RETRY).insertCheckboxes());
      writeLinks_(st, row, full, phone, code, site);
    }
    const tz = Session.getScriptTimeZone();
    const r0 = rg.getLastRow() + 1;
    rg.getRange(r0, 4).setNumberFormat('@');
    rg.getRange(r0, 7).setNumberFormat('@');
    rg.getRange(r0, 1, 1, REG_HEADERS.length).setValues([[
      Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd HH:mm'), ad, soyad, birth, gradeName, parent, phone,
      'Bəli', 'Bəli', 'Bəli', c[3] ? 'Bəli' : 'Xeyr', code, note
    ]]);
    SpreadsheetApp.flush();
    sendTelegram_('📝 새 동의서 · ' + full + ' (' + grade + '학년, ' + birth + ')\n' +
      '부모: ' + parent + ' · 홍보 동의: ' + (c[3] ? '예' : '아니오') + '\n' +
      (dupRow ? '⚠️ 이미 등록된 학생입니다 (' + dupRow + '번째 줄)\n' : '') +
      '→ Şagirdlər 탭 F칸 「💬 Göndər」로 개인 링크를 보내 주세요.');
    return json_({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

/* ---------------- 레벨테스트 저장 ---------------- */
function levelInfo_(f, bk) {
  const start = parseInt(f.lvStart, 10);
  const ok = start >= bk.first && start <= bk.lvAll;
  return { done: ok, start: ok ? start : null, date: fmtBirth_(f.lvDate), retry: f.lvRetry === true };
}

function saveLevel_(body, bk) {
  const code = cleanCode_(body.s);
  const start = parseInt(body.start, 10);
  if (!(start >= bk.first && start <= bk.lvAll)) return json_({ ok: false, error: 'bad' });
  const log = (Array.isArray(body.log) ? body.log : []).slice(0, 12)
    .map(e => (Array.isArray(e) ? [Number(e[0]) || 0, Number(e[1]) || 0, e[2] ? 1 : 0] : null))
    .filter(e => e && e[0] >= bk.first && e[0] < bk.lvAll);
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return json_({ ok: false, error: 'busy' }); // 너무 붐비면 사이트가 나중에 다시 보냄
  try {
    const found = findStudent_(code, bk);
    if (!found) return json_({ ok: false, error: 'notfound' });
    const cur = levelInfo_(found, bk);
    if (cur.done && !cur.retry) return json_({ ok: true, already: true, level: cur });
    const now = new Date();
    const tz = Session.getScriptTimeZone();
    const dateStr = Utilities.formatDate(now, tz, 'dd.MM.yyyy');
    const birth = fmtBirth_(found.birth);
    const steps = levelSteps_(log, bk);
    const right = log.filter(e => e[2]).length;
    const all = start >= bk.lvAll;
    const tname = all ? 'Hamısı keçildi (모든 단원 통과)' : topicName_(bk, start);
    sheet_(bk.level).appendRow([
      Utilities.formatDate(now, tz, 'yyyy-MM-dd HH:mm'), code, found.name, birth, all ? 'Hamısı' : start, tname,
      steps, right + ' / ' + log.length, JSON.stringify(log)
    ]);
    const st = sheet_(SH_STUDENTS);
    st.getRange(found.row, bk.col.LV_START).setValue(start);
    st.getRange(found.row, bk.col.LV_DATE).setValue(dateStr);
    st.getRange(found.row, bk.col.LV_RETRY).setValue(false);
    SpreadsheetApp.flush();
    sendTelegram_('🧭 레벨테스트 ' + bk.name + '권 · ' + found.name + (birth ? ' (' + birth + ')' : '') + '\n' +
      (all ? '모든 단계 통과 → 복습 후 최종 테스트 가능' : '시작 단원: Mövzu ' + start + '. ' + tname) + '\n' +
      steps + '\n정답 ' + right + ' / ' + log.length + (cur.done ? ' · 재응시' : ''));
    return json_({ ok: true, level: { done: true, start: start, date: dateStr, retry: false } });
  } finally {
    lock.releaseLock();
  }
}

// 단계별 결과: 예) "1✓ 2✓ 3✗" (단계 = 사이트의 6개 bölmə)
function levelSteps_(log, bk) {
  const res = {};
  log.forEach(e => {
    const i = bk.lvSections.findIndex(r => e[0] >= r[0] && e[0] <= r[1]);
    if (i < 0) return;
    res[i] = (res[i] === undefined ? true : res[i]) && !!e[2];
  });
  return Object.keys(res).map(Number).sort((a, b) => a - b).map(i => (i + 1) + (res[i] ? '✓' : '✗')).join(' ') || '-';
}

/* 학생 찾기: 코드 칸(D)만 읽어서 줄을 찾고, 그 한 줄만 읽습니다.
   (재응시 체크박스가 시트 끝까지 있어서 전체를 읽으면 1000줄 × 23칸을 매번 읽게 됩니다) */
function findStudentRow_(code) {
  if (!code) return null;
  const st = sheet_(SH_STUDENTS);
  const last = st.getLastRow();
  if (last < 2) return null;
  const codes = st.getRange(2, C.CODE, last - 1, 1).getValues();
  for (let i = 0; i < codes.length; i++) {
    if (String(codes[i][0]).trim().toUpperCase() === code) return { row: i + 2, raw: st.getRange(i + 2, 1, 1, NCOL).getValues()[0] };
  }
  return null;
}

function studentOf_(hit, bk) {
  if (!hit) return null;
  const r = hit.raw, c = bk.col;
  return { row: hit.row, name: String(r[C.NAME - 1]).trim(), birth: r[C.BIRTH - 1], status: String(r[c.STATUS - 1]).trim(),
    lvStart: r[c.LV_START - 1], lvDate: r[c.LV_DATE - 1], lvRetry: r[c.LV_RETRY - 1] };
}

function findStudent_(code, bk) { return studentOf_(findStudentRow_(code), bk); }

function lastResult_(code, bk) {
  const rs = SpreadsheetApp.getActive().getSheetByName(bk.results);
  if (!rs) return null;
  const last = rs.getLastRow();
  if (last < 2) return null;
  const rows = rs.getRange(2, 1, last - 1, RESULT_HEADERS.length).getValues();
  for (let i = rows.length - 1; i >= 0; i--) {
    if (String(rows[i][1]) === code) {
      try { return JSON.parse(rows[i][RESULT_HEADERS.length - 1]); } catch (e) { return null; }
    }
  }
  return null;
}

/* ---------------- 채점 ---------------- */
function sanitizeAns_(raw, KEY) {
  const out = {};
  if (!raw || typeof raw !== 'object') return out;
  KEY.forEach((it, k) => {
    const v = raw[k];
    if (v === undefined || v === null) return;
    if (it.k === 'choice') { if (typeof v === 'number') out[k] = v; }
    else if (Array.isArray(v)) out[k] = v.slice(0, it.ans.length).map(x => (x === null ? null : String(x).slice(0, 8))); // 4-cü sinif: 7 rəqəmə qədər
  });
  return out;
}

function score_(ans, KEY) {
  const per = { A: 0, B: 0, C: 0, D: 0, E: 0 };
  const wrong = [];
  let total = 0;
  KEY.forEach((it, k) => {
    const a = ans[k];
    let ok = false;
    if (a !== undefined) ok = it.k === 'choice' ? a === it.ans : it.ans.every((v, j) => String(a[j]) === String(v));
    if (ok) { per[it.a]++; total++; } else wrong.push(k + 1);
  });
  const level = OVERALL.find(o => total >= o[0])[1];
  return { total: total, per: per, wrong: wrong, level: level };
}

/* ---------------- 텔레그램 ---------------- */
function notify_(bk, name, birth, sc, hints) {
  const text = '📊 ' + bk.name + '권 시험 · ' + name + (birth ? ' (' + birth + ')' : '') + '\n' +
    sc.total + '/20 · ' + sc.level + '\n' +
    AREAS.map(a => a + ' ' + sc.per[a] + '/4').join(' · ') + '\n' +
    '틀린 문제: ' + (sc.wrong.length ? sc.wrong.join(', ') : '없음') + ' · 힌트: ' + hints;
  sendTelegram_(text);
}

function sendTelegram_(text) {
  const token = setting_('TELEGRAM_BOT_TOKEN'), chat = setting_('TELEGRAM_CHAT_ID');
  if (!token || !chat) return false;
  try {
    const r = UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage',
      { method: 'post', payload: { chat_id: chat, text: text }, muteHttpExceptions: true });
    return r.getResponseCode() === 200;
  } catch (e) { return false; }
}

function findTelegramChat() {
  const ui = SpreadsheetApp.getUi();
  const token = setting_('TELEGRAM_BOT_TOKEN');
  if (!token) { ui.alert('Ayarlar 탭 B2 칸에 봇 토큰을 먼저 넣어 주세요.'); return; }
  const r = UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/getUpdates', { muteHttpExceptions: true });
  const data = JSON.parse(r.getContentText() || '{}');
  if (!data.ok) { ui.alert('토큰이 맞지 않아요. BotFather 에게 받은 토큰을 다시 확인해 주세요.'); return; }
  const msgs = (data.result || []).map(u => u.message || u.my_chat_member || u.channel_post).filter(Boolean);
  if (!msgs.length) { ui.alert('텔레그램에서 내 봇을 열고 /start 또는 아무 메시지를 보낸 뒤 다시 눌러 주세요.'); return; }
  const chat = msgs[msgs.length - 1].chat;
  sheet_(SH_SETTINGS).getRange('B3').setValue(String(chat.id));
  ui.alert('채팅 ID 저장 완료: ' + (chat.title || chat.first_name || '') + '\n이제 「텔레그램: 시험 메시지 보내기」로 확인해 보세요.');
}

function testTelegram() {
  const ok = sendTelegram_('✅ 학생 관리 알림 연결 완료! 시험 결과가 여기로 옵니다.');
  SpreadsheetApp.getUi().alert(ok ? '텔레그램을 확인해 보세요!' : '보내지 못했어요. Ayarlar 탭의 토큰과 채팅 ID를 확인해 주세요.');
}

/* ---------------- 도우미 ---------------- */
function sheet_(name) {
  const s = SpreadsheetApp.getActive().getSheetByName(name);
  if (!s) throw new Error('「' + name + '」 탭이 없어요. 메뉴 ① 처음 설정을 먼저 눌러 주세요.');
  return s;
}

// Ayarlar 탭은 한 번 실행할 때 한 번만 읽습니다 (setup 이 줄을 추가하면 다시 읽음)
let SETTINGS_ = null;
function settingsRows_() {
  if (SETTINGS_) return SETTINGS_;
  const s = SpreadsheetApp.getActive().getSheetByName(SH_SETTINGS);
  if (!s) return [];
  SETTINGS_ = s.getRange(1, 1, Math.max(1, s.getLastRow()), 2).getValues();
  return SETTINGS_;
}

function setting_(key) {
  for (const r of settingsRows_()) if (String(r[0]).trim() === key) return String(r[1]).trim();
  return '';
}

function hasSetting_(key) {
  return settingsRows_().some(r => String(r[0]).trim() === key);
}

function cleanCode_(s) {
  const c = String(s || '').trim().toUpperCase();
  return /^[A-Z0-9]{6}$/.test(c) ? c : '';
}

function fmtBirth_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), 'dd.MM.yyyy');
  return String(v || '').trim();
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}


/* ================= 📋 현황판 · 🔍 학생 보기 · 탭 정리 =================
   보기 전용 탭입니다. 데이터(Şagirdlər, Gündəlik …)는 바꾸지 않고 읽기만 합니다. */
const SH_PANEL = '📋 현황판';
const SH_DETAIL = '🔍 학생 보기';
const ALL_TOPICS = Object.keys(BOOKS).reduce((a, id) => a + BOOKS[id].topics.length, 0); // 지금 69 (책을 추가하면 자동으로 늘어남)
const COL = { brand: '#5145E6', brandSoft: '#ECEAFF', sun: '#FFF4D6', sunInk: '#9A5B00', ok: '#1E8E3E', okSoft: '#E6F4EA',
  warn: '#B06000', warnSoft: '#FEF7E0', bad: '#C5221F', badSoft: '#FCE8E6', grey: '#BDC1C6', muted: '#5F6368', edit: '#FFF8C5' };
const STATUS = { bad: ['연락 필요', COL.bad, COL.badSoft], warn: ['살펴보기', COL.warn, COL.warnSoft], ok: ['잘하고 있음', COL.ok, COL.okSoft] };

function bookByTopic_(n) { const ids = Object.keys(BOOKS); for (let i = ids.length - 1; i > 0; i--) if (n >= BOOKS[ids[i]].first) return BOOKS[ids[i]]; return BOOKS[ids[0]]; } // mövzu nömrəsinə görə kitab (kitablar sıra ilə)

// 학생 한 명의 요약 (현황판·학생 보기가 같이 씀)
function studentSummary_(stu, rows, today) {
  const comp = rows.filter(r => !r.start);
  const levels = {};
  Object.keys(BOOKS).forEach(id => {
    const bk = BOOKS[id], c = bk.col;
    const start = parseInt(stu.raw[c.LV_START - 1], 10);
    levels[id] = { start: start >= bk.first && start <= bk.lvAll ? start : null, date: fmtBirth_(stu.raw[c.LV_DATE - 1]), test: String(stu.raw[c.STATUS - 1]).trim() === DONE, testDate: fmtBirth_(stu.raw[c.DATE - 1]) };
  });
  const known = new Set(comp.map(r => r.n));
  Object.keys(BOOKS).forEach(id => { const L = levels[id].start; if (L != null) for (let n = BOOKS[id].first; n < Math.min(L, BOOKS[id].lvAll); n++) known.add(n); });
  // 학생이 처음 레벨 테스트를 본 책부터 이어서 진행 (예: 2학년은 2-1권부터 시작할 수 있음)
  let next = null;
  const ids = Object.keys(BOOKS), firstBook = ids.findIndex(id => levels[id].start != null);
  if (firstBook >= 0) {
    outer: for (const id of ids.slice(firstBook)) {
      const bk = BOOKS[id], from = Math.max(bk.first, levels[id].start != null ? levels[id].start : bk.first);
      for (let n = from; n < bk.lvAll; n++) if (!known.has(n)) { next = n; break outer; }
    }
    if (next == null) next = 'all';
  }
  const days7 = []; for (let k = 6; k >= 0; k--) days7.push(addDays_(today, -k));
  const week = days7.map(d => { const rs = rows.filter(r => r.d === d); return rs.some(r => !r.start) ? 1 : rs.length ? 0.5 : 0; });
  const w = rows.filter(r => r.d >= days7[0] && r.d <= today), wc = w.filter(r => !r.start);
  const tt = wc.reduce((a, r) => a + r.total, 0), ss = wc.reduce((a, r) => a + r.stars, 0);
  const wdays = new Set(w.map(r => r.d)).size;
  // 레벨 테스트 본 날도 「공부한 날」로 봅니다
  const lvDays = Object.keys(levels).map(id => levels[id].date).filter(Boolean).map(d => d.split('.').reverse().join('-'));
  const actDays = rows.map(r => r.d).concat(lvDays);
  const last = actDays.length ? actDays.reduce((m, d) => (d > m ? d : m), actDays[0]) : null;
  const ago = last ? Math.round((Date.parse(today) - Date.parse(last)) / 864e5) : null;
  const acc = tt ? Math.round(ss / tt * 100) : null;
  const allT = comp.reduce((a, r) => a + r.total, 0), allS = comp.reduce((a, r) => a + r.stars, 0);
  let status, why;
  if (firstBook < 0) { status = 'bad'; why = '레벨 테스트 전'; }
  else if (ago == null || ago >= 3) { status = 'bad'; why = ago == null ? '아직 시작 안 함' : ago + '일째 쉼'; }
  else if (ago === 2 || (acc != null && acc < 70)) { status = 'warn'; why = ago === 2 ? '2일째 쉼' : '정답률 낮음'; }
  else { status = 'ok'; why = ''; }
  return { levels, known: known.size, done: new Set(comp.map(r => r.n)).size, reviews: comp.filter(r => r.kind.indexOf('Təkrar') === 0).length,
    next, week, wdays, newWeek: w.filter(r => r.isNew).length, acc, accAll: allT ? Math.round(allS / allT * 100) : null,
    min: wdays ? Math.round(w.reduce((a, r) => a + r.min, 0) / wdays) : null, last, ago, status, why };
}

function nextLabel_(next) {
  if (next == null) return '레벨 테스트 전';
  if (next === 'all') return '모든 주제 끝 → 최종 테스트';
  return 'Mövzu ' + next + '. ' + topicName_(bookByTopic_(next), next);
}
function agoLabel_(ago) { return ago == null ? '—' : ago === 0 ? '오늘' : ago === 1 ? '어제' : ago + '일 전'; }

function readStudents_() {
  const st = sheet_(SH_STUDENTS), last = st.getLastRow();
  if (last < 2) return [];
  const w = Math.max(C.PARENT, NCOL);
  return st.getRange(2, 1, last - 1, w).getValues().map((r, i) => ({
    row: i + 2, raw: r, name: String(r[C.NAME - 1]).trim(), birth: fmtBirth_(r[C.BIRTH - 1]), phone: String(r[C.PHONE - 1] || '').trim(),
    code: String(r[C.CODE - 1]).trim(), link: String(r[C.LINK - 1] || '').trim(), grade: String(r[C.GRADE - 1] || '').trim(), parent: String(r[C.PARENT - 1] || '').trim()
  })).filter(x => x.name);
}
function groupByCode_(rows) { const m = {}; rows.forEach(r => { (m[r.code] = m[r.code] || []).push(r); }); return m; }

function readDaily_() {
  const dg = SpreadsheetApp.getActive().getSheetByName(SH_DAILY);
  if (!dg || dg.getLastRow() < 2) return [];
  return dg.getRange(2, 1, dg.getLastRow() - 1, DAILY_HEADERS.length).getValues().map(dailyRow_).filter(r => r.code);
}
function link_(text, url) { return SpreadsheetApp.newRichTextValue().setText(text).setLinkUrl(url).build(); }

function refreshPanelNow() { refreshPanel(); SpreadsheetApp.getActive().getSheetByName(SH_PANEL).activate(); }

function refreshPanel() {
  const ss = SpreadsheetApp.getActive();
  const today = todayLocal_();
  const studs = readStudents_(), byCode = groupByCode_(readDaily_());
  const list = studs.map(x => ({ x, s: studentSummary_(x, byCode[x.code] || [], today) }));
  const order = { bad: 0, warn: 1, ok: 2 };
  list.sort((a, b) => order[a.s.status] - order[b.s.status] || a.x.name.localeCompare(b.x.name));
  let sh = ss.getSheetByName(SH_PANEL);
  if (!sh) { sh = ss.insertSheet(SH_PANEL, 0); }
  sh.getRange(1, 1, sh.getMaxRows(), sh.getMaxColumns()).breakApart();
  sh.clear();
  try { sh.clearNotes(); } catch (e) {} // 학생 수가 줄었을 때 예전 메모가 남지 않게
  const NC = 12, widths = [96, 170, 84, 110, 140, 132, 80, 250, 150, 92, 84, 76];
  widths.forEach((w, i) => sh.setColumnWidth(i + 1, w));
  sh.setHiddenGridlines(true);
  // 제목
  const now = Utilities.formatDate(new Date(), TZ_LOCAL, 'yyyy-MM-dd HH:mm');
  sh.getRange(1, 1, 1, NC).merge().setValue('📋 학생 현황판 · Riyaziyyat Dostu').setFontSize(18).setFontWeight('bold').setBackground(COL.sun).setFontColor('#1F2433').setVerticalAlignment('middle');
  sh.getRange(2, 1, 1, NC).merge().setValue(now + ' 기준 · 매시간 자동으로 새로 고쳐져요 · 바로 새로 고치려면 메뉴 「📐 학생 관리 → 📋 현황판 새로 고침」')
    .setFontColor(COL.sunInk).setBackground(COL.sun).setFontSize(10);
  sh.setRowHeight(1, 40);
  // 숫자 카드
  const kp = [
    [studs.length, '전체 학생', null],
    [list.filter(o => o.s.ago === 0).length, '오늘 공부한 학생', 'ok'],
    [list.filter(o => o.s.wdays > 0).length, '최근 7일 공부한 학생', null],
    [list.filter(o => o.s.status === 'bad').length, '연락이 필요한 학생', 'bad'],
    [list.reduce((a, o) => a + o.s.newWeek, 0), '최근 7일 새 주제 합계', null],
    [list.filter(o => o.s.acc != null).length ? Math.round(list.filter(o => o.s.acc != null).reduce((a, o) => a + o.s.acc, 0) / list.filter(o => o.s.acc != null).length) + '%' : '—', '최근 7일 평균 정답률', null]];
  kp.forEach((k, i) => {
    const c = i * 2 + 1, bg = k[2] === 'ok' ? COL.okSoft : k[2] === 'bad' ? COL.badSoft : '#F8F9FA', fg = k[2] === 'ok' ? COL.ok : k[2] === 'bad' ? COL.bad : '#202124';
    sh.getRange(4, c, 1, 2).merge().setValue(k[0]).setFontSize(22).setFontWeight('bold').setFontColor(fg).setBackground(bg).setHorizontalAlignment('left');
    sh.getRange(5, c, 1, 2).merge().setValue(k[1]).setFontSize(10).setFontColor(COL.muted).setBackground(bg);
  });
  sh.setRowHeight(4, 38);
  // 표
  const H = ['상태', '이름', '학년', '부모님', '왓츠앱', '최근 7일 (6일 전→오늘)', '마지막 공부', '지금 주제', '진도 (' + ALL_TOPICS + '주제)', '최근 7일 정답률', '하루 평균', '개인 링크'];
  const hr = 7;
  sh.getRange(hr, 1, 1, NC).setValues([H]).setBackground(COL.brand).setFontColor('#FFFFFF').setFontWeight('bold').setFontSize(10).setWrap(true).setVerticalAlignment('middle');
  sh.setRowHeight(hr, 34);
  sh.setFrozenRows(hr);
  if (!list.length) { sh.getRange(hr + 1, 1, 1, NC).merge().setValue('아직 학생이 없어요. 동의서로 등록하면 여기에 나와요.').setFontColor(COL.muted); return; }
  const vals = list.map(o => [STATUS[o.s.status][0] + (o.s.why ? '\n' + o.s.why : ''), o.x.name, o.x.grade || '—', o.x.parent || '—', '', '',
    agoLabel_(o.s.ago), nextLabel_(o.s.next), '', o.s.acc == null ? '—' : o.s.acc / 100, o.s.min == null ? '—' : o.s.min + '분', '']);
  const body = sh.getRange(hr + 1, 1, list.length, NC);
  body.setValues(vals).setVerticalAlignment('middle').setFontSize(10);
  sh.getRange(hr + 1, 10, list.length, 1).setNumberFormat('0%').setHorizontalAlignment('right');
  sh.getRange(hr + 1, 11, list.length, 1).setHorizontalAlignment('right');
  sh.getRange(hr + 1, 1, list.length, 1).setWrap(true).setFontWeight('bold').setHorizontalAlignment('center');
  sh.getRange(hr + 1, 2, list.length, 1).setFontWeight('bold');
  // 줄마다 따로 칠하지 않고 한 번에 씁니다 (학생이 많아도 빠름)
  const NO = SpreadsheetApp.newRichTextValue().setText('').build();
  const bg = [], fc = [], fw = [], rich = [], links = [], forms = [], notes = [];
  list.forEach((o, i) => {
    const stc = STATUS[o.s.status], zebra = i % 2 ? '#F8F9FA' : null;
    const b = [stc[2]], f = [stc[1]], w = ['bold', 'bold'];
    for (let k = 1; k < NC; k++) { b.push(zebra); f.push('#000000'); if (k > 1) w.push('normal'); }
    // 왓츠앱
    const ph = waPhone_(o.x.phone);
    const wa = ph ? link_('💬 ' + ph.slice(3, 6) + ' ' + ph.slice(6, 8) + ' ' + ph.slice(8, 10) + ' ' + ph.slice(10), 'https://wa.me/' + ph)
      : SpreadsheetApp.newRichTextValue().setText('전화번호 확인').build();
    if (!ph) f[4] = COL.bad;
    // 최근 7일 점
    const txt = o.s.week.map(v => (v === 1 ? '●' : v ? '◐' : '○')).join(' ');
    let rt = SpreadsheetApp.newRichTextValue().setText(txt);
    o.s.week.forEach((v, k) => {
      const color = v === 1 ? COL.ok : v ? '#E37400' : COL.grey;
      rt = rt.setTextStyle(k * 2, k * 2 + 1, SpreadsheetApp.newTextStyle().setForegroundColor(color).setFontSize(13).build());
    });
    rich.push([wa, rt.build()]);
    if (o.s.ago == null || o.s.ago >= 3) { f[6] = COL.bad; w[6] = 'bold'; }
    else if (o.s.ago === 2) { f[6] = COL.warn; w[6] = 'bold'; }
    // 진도 막대
    forms.push(['=SPARKLINE(' + o.s.known + ',{"charttype","bar";"max",' + ALL_TOPICS + ';"color1","' + COL.brand + '"})']);
    notes.push([o.s.known + ' / ' + ALL_TOPICS + ' 주제 (레벨 테스트로 아는 주제 포함)']);
    if (o.s.acc != null && o.s.acc < 70) { f[9] = COL.warn; w[9] = 'bold'; }
    links.push([o.x.link ? link_('열기', o.x.link) : NO]);
    bg.push(b); fc.push(f); fw.push(w);
  });
  const n = list.length;
  sh.setRowHeights(hr + 1, n, 34);
  body.setBackgrounds(bg).setFontColors(fc).setFontWeights(fw);
  sh.getRange(hr + 1, 5, n, 2).setRichTextValues(rich);
  sh.getRange(hr + 1, 9, n, 1).setFormulas(forms).setNotes(notes);
  sh.getRange(hr + 1, 12, n, 1).setRichTextValues(links);
  // 안내
  const lg = hr + list.length + 2;
  sh.getRange(lg, 1, 1, NC).merge().setValue('● 주제를 끝낸 날   ◐ 시작만 한 날   ○ 안 한 날   ·   연락 필요: 3일 이상 쉼 또는 레벨 테스트 전   ·   살펴보기: 2일째 쉼 또는 최근 정답률 70% 미만')
    .setFontColor(COL.muted).setFontSize(9);
  // 학생 보기 드롭다운도 최신으로
  try { updateDetailList_(); renderDetail_(); } catch (e) {}
}

/* ---------- 🔍 학생 보기 ---------- */
function setupDetail_() {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(SH_DETAIL);
  if (!sh) sh = ss.insertSheet(SH_DETAIL, 1);
  sh.setHiddenGridlines(true);
  [110, 220, 24, 86, 250, 90, 70, 60, 60, 110, 60].forEach((w, i) => sh.setColumnWidth(i + 1, w));
  sh.getRange(1, 1, 1, 11).merge().setValue('🔍 학생 보기 – 이름을 고르면 기록이 바로 나와요').setFontSize(16).setFontWeight('bold').setBackground(COL.sun).setFontColor('#1F2433');
  sh.setRowHeight(1, 36);
  sh.getRange(3, 1).setValue('학생 선택 ▸').setFontWeight('bold').setHorizontalAlignment('right');
  sh.getRange(3, 2).setBackground(COL.brandSoft).setFontColor(COL.brand).setFontWeight('bold').setFontSize(12)
    .setBorder(true, true, true, true, false, false, COL.brand, SpreadsheetApp.BorderStyle.SOLID_MEDIUM);
  updateDetailList_();
  return sh;
}
function updateDetailList_() {
  const sh = SpreadsheetApp.getActive().getSheetByName(SH_DETAIL);
  if (!sh) return;
  const names = readStudents_().map(x => x.name).sort((a, b) => a.localeCompare(b));
  const cell = sh.getRange(3, 2);
  if (!names.length) { cell.clearDataValidations(); return; }
  cell.setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(names, true).setAllowInvalid(false).build());
  if (!cell.getValue() || names.indexOf(String(cell.getValue())) < 0) cell.setValue(names[0]);
}
// 드롭다운을 바꾸면 자동 실행 (간단 트리거)
function onEdit(e) {
  try {
    // 선생님이 Gündəlik 탭을 직접 고치면 빠른 읽기 캐시를 버립니다
    if (e && e.range && e.range.getSheet().getName() === SH_DAILY) { dailyCacheClear_(); return; }
    if (e && e.range && e.range.getSheet().getName() === SH_DETAIL && e.range.getRow() === 3 && e.range.getColumn() === 2) renderDetail_();
  } catch (err) {}
}
function renderDetail_() {
  const sh = SpreadsheetApp.getActive().getSheetByName(SH_DETAIL);
  if (!sh) return;
  const name = String(sh.getRange(3, 2).getValue()).trim();
  const area = sh.getRange(5, 1, Math.max(sh.getMaxRows() - 4, 1), 11);
  area.clear(); area.breakApart();
  const x = readStudents_().find(s => s.name === name);
  if (!x) { sh.getRange(5, 1).setValue('학생을 골라 주세요.').setFontColor(COL.muted); return; }
  const today = todayLocal_();
  const rows = readDaily_().filter(r => r.code === x.code);
  const s = studentSummary_(x, rows, today);
  const stc = STATUS[s.status];
  const reg = (function () {
    const rg = SpreadsheetApp.getActive().getSheetByName(SH_REG);
    if (!rg || rg.getLastRow() < 2) return '';
    const v = rg.getRange(2, 1, rg.getLastRow() - 1, 12).getValues().filter(r => String(r[11]) === x.code);
    return v.length ? String(v[0][0]).slice(0, 10) : '';
  })();
  const info = [
    ['상태', stc[0] + (s.why ? ' (' + s.why + ')' : '')],
    ['학년', x.grade || '—'], ['생년월일', x.birth || '—'], ['부모님', x.parent || '—'], ['왓츠앱', ''],
    ['등록일', reg || '—'], ['코드', x.code || '—'],
    ['레벨 테스트', Object.keys(BOOKS).filter(id => s.levels[id].start != null).map(id => id + '권 ' + (s.levels[id].date || '') + ' → ' + (s.levels[id].start >= BOOKS[id].lvAll ? '전부 통과' : 'Mövzu ' + s.levels[id].start + '부터')).join(' · ') || '아직'],
    ['지금 주제', nextLabel_(s.next)],
    ['진도', s.known + ' / ' + ALL_TOPICS + ' 주제 (직접 끝낸 주제 ' + s.done + '개, 복습 ' + s.reviews + '번)'],
    ['마지막 공부', agoLabel_(s.ago) + (s.last ? ' (' + s.last + ')' : '')],
    ['최근 7일', s.wdays + '일 공부 · 정답률 ' + (s.acc == null ? '—' : s.acc + '%') + ' · 하루 평균 ' + (s.min == null ? '—' : s.min + '분')],
    ['전체 정답률', s.accAll == null ? '—' : s.accAll + '%'],
    ['최종 테스트', Object.keys(BOOKS).map(id => id + '권 ' + (s.levels[id].test ? '완료 (' + s.levels[id].testDate + ')' : '아직')).join(' · ')]];
  sh.getRange(5, 1, 1, 2).merge().setValue('학생 정보').setFontWeight('bold').setBackground(COL.sun).setFontColor(COL.sunInk);
  sh.getRange(6, 1, info.length, 2).setValues(info).setVerticalAlignment('middle').setWrap(true).setFontSize(10)
    .setBorder(true, true, true, true, true, true, '#E2E3E3', SpreadsheetApp.BorderStyle.SOLID);
  sh.getRange(6, 1, info.length, 1).setFontColor(COL.muted);
  sh.getRange(6, 2).setFontColor(stc[1]).setBackground(stc[2]).setFontWeight('bold');
  const ph = waPhone_(x.phone);
  if (ph) sh.getRange(10, 2).setRichTextValue(link_('💬 ' + ph.slice(3, 6) + ' ' + ph.slice(6, 8) + ' ' + ph.slice(8, 10) + ' ' + ph.slice(10), 'https://wa.me/' + ph));
  if (x.link) sh.getRange(5 + info.length + 2, 1, 1, 2).merge().setRichTextValue(link_('🔗 이 학생의 학습지 열기', x.link));
  // 최근 기록 (최신 30줄)
  const H = ['날짜', '주제', '종류', '첫 시도', '2번째', '정답 봄', '틀린 문제', '시간'];
  sh.getRange(5, 4, 1, H.length).setValues([H]).setBackground(COL.brand).setFontColor('#FFFFFF').setFontWeight('bold').setFontSize(10);
  const recent = rows.slice().sort((a, b) => (b.d + b.t).localeCompare(a.d + a.t)).slice(0, 30);
  if (!recent.length) { sh.getRange(6, 4, 1, H.length).merge().setValue('아직 공부 기록이 없어요.').setFontColor(COL.muted); return; }
  const vals = recent.map(r => [r.d.slice(5).replace('-', '.') + ' ' + r.t, 'Mövzu ' + r.n + '. ' + r.name,
    r.start ? '시작만 (' + (r.done || '-').replace(/\s/g, '') + ')' : r.isNew ? '새 주제' : '복습',
    r.start ? '—' : r.stars + '/' + r.total, r.start ? '—' : r.second, r.start ? '—' : r.shown, r.wrong || '-', r.min ? r.min + '분' : '—']);
  sh.getRange(6, 4, vals.length, H.length).setValues(vals).setFontSize(10).setVerticalAlignment('middle')
    .setBorder(true, true, true, true, true, true, '#E2E3E3', SpreadsheetApp.BorderStyle.SOLID);
  recent.forEach((r, i) => {
    const c = sh.getRange(6 + i, 6);
    if (r.isNew) c.setBackground(COL.okSoft).setFontColor(COL.ok).setFontWeight('bold');
    else if (r.start) c.setBackground(COL.warnSoft).setFontColor(COL.warn);
    if (!r.start && r.total && r.stars / r.total < 0.7) sh.getRange(6 + i, 7).setFontColor(COL.warn).setFontWeight('bold');
  });
}

/* ---------- 🎨 탭 정리 (처음 한 번) ---------- */
function tidySheets() {
  const ss = SpreadsheetApp.getActive();
  setupDaily_(ss); setupReports_(ss); setupRegistration_(ss);
  setupDetail_();
  refreshPanel();
  const order = [
    [SH_PANEL, '#5145E6'], [SH_DETAIL, '#E8790C'], [SH_STUDENTS, '#F6A623'], [SH_REPORTS, '#8E6CEF'], [SH_DAILY, '#3BA6F5'],
    [SH_REG, '#E35D7F'], [BOOKS['1-1'].level, '#9AA0A6'], [BOOKS['1-2'].level, '#9AA0A6'], [BOOKS['2-1'].level, '#9AA0A6'], [BOOKS['2-2'].level, '#9AA0A6'], [BOOKS['3-1'].level, '#9AA0A6'], [BOOKS['3-2'].level, '#9AA0A6'], [BOOKS['4-1'].level, '#9AA0A6'], [BOOKS['4-2'].level, '#9AA0A6'], [BOOKS['5-1'].level, '#9AA0A6'], [BOOKS['5-2'].level, '#9AA0A6'], [BOOKS['6-1'].level, '#9AA0A6'], [BOOKS['6-2'].level, '#9AA0A6'], [BOOKS['1-1'].results, '#9AA0A6'], [BOOKS['1-2'].results, '#9AA0A6'], [BOOKS['2-1'].results, '#9AA0A6'], [BOOKS['2-2'].results, '#9AA0A6'], [BOOKS['3-1'].results, '#9AA0A6'], [BOOKS['3-2'].results, '#9AA0A6'], [BOOKS['4-1'].results, '#9AA0A6'], [BOOKS['4-2'].results, '#9AA0A6'], [BOOKS['5-1'].results, '#9AA0A6'], [BOOKS['5-2'].results, '#9AA0A6'], [BOOKS['6-1'].results, '#9AA0A6'], [BOOKS['6-2'].results, '#9AA0A6'],
    [SH_SETTINGS, '#5F6368']];
  let pos = 1;
  order.forEach(([name, color]) => {
    const sh = ss.getSheetByName(name);
    if (!sh) return;
    sh.setTabColor(color);
    ss.setActiveSheet(sh); ss.moveActiveSheet(pos++);
    if (name === SH_PANEL || name === SH_DETAIL || name === SH_SETTINGS) return;
    // 제목 줄 고정 · 줄무늬 · 필터
    sh.setFrozenRows(1);
    const lastCol = Math.max(sh.getLastColumn(), 1);
    try { if (!sh.getBandings().length) sh.getRange(1, 1, sh.getMaxRows(), lastCol).applyRowBanding(SpreadsheetApp.BandingTheme.LIGHT_GREY, true, false); } catch (e) {}
    try { if (!sh.getFilter()) sh.getRange(1, 1, sh.getMaxRows(), lastCol).createFilter(); } catch (e) {}
    sh.getRange(1, 1, 1, lastCol).setWrap(true).setVerticalAlignment('middle').setFontWeight('bold');
    sh.setRowHeight(1, 42);
  });
  // 원장님이 직접 고치는 칸은 노란색 + 설명
  const st = ss.getSheetByName(SH_STUDENTS);
  if (st) {
    Object.keys(BOOKS).forEach(id => {
      const c = BOOKS[id].col;
      [c.LV_START, c.LV_RETRY].forEach(col => {
        st.getRange(2, col, Math.max(st.getMaxRows() - 1, 1), 1).setBackground(COL.edit);
        st.getRange(1, col).setNote(col === c.LV_START ? '✏️ 직접 고칠 수 있어요: 숫자를 바꾸면 그 주제부터 시작, 비우면 레벨 테스트를 다시 봐요.' : '✏️ 체크하면 레벨 테스트를 한 번 더 볼 수 있어요.');
      });
    });
    st.setColumnWidth(C.NAME, 170); st.setColumnWidth(C.LINK, 220);
  }
  const rp = ss.getSheetByName(SH_REPORTS);
  if (rp) { rp.getRange(2, 7, Math.max(rp.getMaxRows() - 1, 1), 1).setBackground(COL.edit); rp.getRange(1, 7).setNote('✏️ 선생님 한마디를 여기에 적으면 리포트에 바로 나와요.'); }
  const se = ss.getSheetByName(SH_SETTINGS);
  if (se) se.getRange(1, 2, Math.max(se.getLastRow(), 1), 1).setBackground(COL.edit);
  // 매시간 자동 새로 고침
  if (!ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === 'refreshPanel')) {
    ScriptApp.newTrigger('refreshPanel').timeBased().everyHours(1).create();
  }
  ss.getSheetByName(SH_PANEL).activate();
  SpreadsheetApp.getUi().alert('정리 완료! 🎨\n\n· 📋 현황판: 학생별 상태 (매시간 자동 새로 고침)\n· 🔍 학생 보기: B3칸에서 이름을 고르세요\n· 노란 칸 = 원장님이 직접 고쳐도 되는 칸\n· 각 탭 제목 줄의 ▼ 필터로 원하는 학생만 볼 수 있어요');
}
