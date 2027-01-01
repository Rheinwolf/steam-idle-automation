/** Words of the status line in the 31 languages of the program. */
export type Words = {
  running: string
  closed: string
  busy: string
  off: string
  key: string
  playtime: string
  achievements: string
  free: string
  now: string
  claimed: string
  idle: string
  about: string
  saved: string
  help: string
  reset: string
}

const NAMES = ['running', 'closed', 'busy', 'off', 'key', 'playtime', 'achievements', 'free', 'now', 'claimed', 'idle',
  'about', 'saved', 'help', 'reset'] as const

const row = (text: string): Words => {
  const parts = text.split('|')
  return Object.fromEntries(NAMES.map((name, i) => [name, parts[i] ?? ''])) as Words
}

export const WORDS: Record<string, Words> = {
  en: row(`loaded and running|closed or updating – reconnects by itself|busy, trying again|click “Connect Claude” in the program once|key changed – click “Connect Claude” again|Playtime|Achievements|Free Packages|{n} now|{n} new|nothing is idling right now|Status line of Steam Idle Automation: show, hide, adjust|Saved.|Status line above the prompt. Change it with /sia-bar followed by:|reset = recommended values`),
  de: row(`geladen und läuft|zu oder im Update – verbindet sich von selbst wieder|beschäftigt, neuer Versuch folgt|einmal im Programm auf „Claude verbinden“ klicken|Schlüssel geändert – nochmal „Claude verbinden“ klicken|Spielzeit|Achievements|Free Packages|{n} gerade|{n} neu|gerade idlet nichts|Statuszeile von Steam Idle Automation: zeigen, ausblenden, anpassen|Gespeichert.|Statuszeile über der Eingabe. Ändern mit /sia-bar und dahinter:|reset = empfohlene Werte`),
  fr: row(`chargé et actif|fermé ou en mise à jour – se reconnecte tout seul|occupé, nouvel essai en cours|cliquez une fois sur « Connecter Claude » dans le programme|clé modifiée – cliquez à nouveau sur « Connecter Claude »|Temps de jeu|Succès|Paquets gratuits|{n} en cours|{n} nouveaux|rien ne tourne pour le moment|Ligne d’état de Steam Idle Automation : afficher, masquer, régler|Enregistré.|Ligne d’état au-dessus de la saisie. À modifier avec /sia-bar suivi de :|reset = valeurs recommandées`),
  es: row(`cargado y en marcha|cerrado o actualizándose: se reconecta solo|ocupado, se reintenta|haz clic una vez en «Conectar Claude» en el programa|la clave cambió: vuelve a pulsar «Conectar Claude»|Tiempo de juego|Logros|Paquetes gratis|{n} ahora|{n} nuevos|ahora no hay nada en marcha|Línea de estado de Steam Idle Automation: mostrar, ocultar, ajustar|Guardado.|Línea de estado sobre la entrada. Cámbiala con /sia-bar seguido de:|reset = valores recomendados`),
  it: row(`caricato e attivo|chiuso o in aggiornamento – si riconnette da solo|occupato, nuovo tentativo|fai clic una volta su «Connetti Claude» nel programma|chiave cambiata – fai di nuovo clic su «Connetti Claude»|Tempo di gioco|Obiettivi|Pacchetti gratuiti|{n} ora|{n} nuovi|al momento non gira nulla|Riga di stato di Steam Idle Automation: mostra, nascondi, regola|Salvato.|Riga di stato sopra il campo di testo. Si cambia con /sia-bar seguito da:|reset = valori consigliati`),
  'pt-BR': row(`carregado e em execução|fechado ou atualizando – reconecta sozinho|ocupado, tentando de novo|clique uma vez em “Conectar o Claude” no programa|a chave mudou – clique de novo em “Conectar o Claude”|Tempo de jogo|Conquistas|Pacotes grátis|{n} agora|{n} novos|nada rodando agora|Linha de status do Steam Idle Automation: mostrar, ocultar, ajustar|Salvo.|Linha de status acima da entrada. Mude com /sia-bar seguido de:|reset = valores recomendados`),
  nl: row(`geladen en actief|gesloten of wordt bijgewerkt – verbindt vanzelf opnieuw|bezig, nieuwe poging volgt|klik één keer op ‘Claude verbinden’ in het programma|sleutel gewijzigd – klik opnieuw op ‘Claude verbinden’|Speeltijd|Achievements|Gratis pakketten|{n} nu|{n} nieuw|er draait nu niets|Statusregel van Steam Idle Automation: tonen, verbergen, aanpassen|Opgeslagen.|Statusregel boven de invoer. Wijzigen met /sia-bar gevolgd door:|reset = aanbevolen waarden`),
  pl: row(`wczytany i działa|zamknięty lub aktualizowany – połączy się sam|zajęty, kolejna próba|kliknij raz „Połącz Claude” w programie|klucz zmieniony – kliknij ponownie „Połącz Claude”|Czas gry|Osiągnięcia|Darmowe pakiety|{n} teraz|{n} nowych|teraz nic nie działa|Wiersz stanu Steam Idle Automation: pokaż, ukryj, dostosuj|Zapisano.|Wiersz stanu nad polem wpisywania. Zmienisz go przez /sia-bar i dalej:|reset = zalecane wartości`),
  ru: row(`загружена и работает|закрыта или обновляется – подключится сама|занята, повторная попытка|один раз нажмите «Подключить Claude» в программе|ключ изменён – снова нажмите «Подключить Claude»|Время в игре|Достижения|Бесплатные пакеты|сейчас: {n}|новых: {n}|сейчас ничего не запущено|Строка состояния Steam Idle Automation: показать, скрыть, настроить|Сохранено.|Строка состояния над полем ввода. Меняется командой /sia-bar и далее:|reset = рекомендуемые значения`),
  uk: row(`завантажено, працює|закрито або оновлюється – підключиться сама|зайнято, нова спроба|один раз натисніть «Під'єднати Claude» у програмі|ключ змінено – знову натисніть «Під'єднати Claude»|Час у грі|Досягнення|Безкоштовні пакети|зараз: {n}|нових: {n}|зараз нічого не запущено|Рядок стану Steam Idle Automation: показати, сховати, налаштувати|Збережено.|Рядок стану над полем введення. Змінюється командою /sia-bar і далі:|reset = рекомендовані значення`),
  tr: row(`yüklendi ve çalışıyor|kapalı veya güncelleniyor – kendiliğinden yeniden bağlanır|meşgul, yeniden deneniyor|programda bir kez “Claude'u bağla”ya tıklayın|anahtar değişti – yeniden “Claude'u bağla”ya tıklayın|Oynama süresi|Başarımlar|Ücretsiz paketler|şu an {n}|{n} yeni|şu anda çalışan bir şey yok|Steam Idle Automation durum satırı: göster, gizle, ayarla|Kaydedildi.|Giriş alanının üstündeki durum satırı. /sia-bar ve ardından şunlarla değiştirilir:|reset = önerilen değerler`),
  ja: row(`読み込み済み・実行中|終了中または更新中 – 自動で再接続します|処理中、再試行します|プログラムで「Claude を接続」を一度クリックしてください|キーが変わりました – もう一度「Claude を接続」をクリック|プレイ時間|実績|無料パッケージ|現在 {n}|新規 {n}|現在動作中のものはありません|Steam Idle Automation のステータス行：表示、非表示、調整|保存しました。|入力欄の上のステータス行です。/sia-bar に続けて次を入力すると変更できます：|reset = 推奨値`),
  'zh-CN': row(`已加载并正在运行|已关闭或正在更新 – 会自动重新连接|忙碌中，稍后重试|请在程序中点击一次“连接 Claude”|密钥已更改 – 请再次点击“连接 Claude”|游戏时长|成就|免费包|当前 {n}|新增 {n}|目前没有正在挂机的内容|Steam Idle Automation 状态行：显示、隐藏、调整|已保存。|输入框上方的状态行。用 /sia-bar 加以下内容来更改：|reset = 推荐值`),
  'zh-TW': row(`已載入並正在執行|已關閉或正在更新 – 會自動重新連線|忙碌中，稍後重試|請在程式中點選一次「連線 Claude」|金鑰已變更 – 請再次點選「連線 Claude」|遊戲時數|成就|免費套件|目前 {n}|新增 {n}|目前沒有正在掛機的內容|Steam Idle Automation 狀態列：顯示、隱藏、調整|已儲存。|輸入框上方的狀態列。用 /sia-bar 加上以下內容來變更：|reset = 建議值`),
  ko: row(`로드됨, 실행 중|닫혔거나 업데이트 중 – 자동으로 다시 연결됩니다|사용 중, 다시 시도합니다|프로그램에서 “Claude 연결”을 한 번 클릭하세요|키가 변경됨 – “Claude 연결”을 다시 클릭하세요|플레이 시간|도전 과제|무료 패키지|현재 {n}|신규 {n}|지금 실행 중인 항목 없음|Steam Idle Automation 상태 줄: 표시, 숨기기, 조정|저장되었습니다.|입력란 위의 상태 줄입니다. /sia-bar 뒤에 다음을 붙여 변경하세요:|reset = 권장 값`),
  ar: row(`محمّل ويعمل|مغلق أو قيد التحديث – يعيد الاتصال تلقائيًا|مشغول، ستتم إعادة المحاولة|انقر مرة واحدة على «ربط Claude» في البرنامج|تغيّر المفتاح – انقر مجددًا على «ربط Claude»|وقت اللعب|الإنجازات|الحزم المجانية|الآن {n}|جديد {n}|لا شيء يعمل الآن|سطر حالة Steam Idle Automation: إظهار وإخفاء وضبط|تم الحفظ.|سطر الحالة فوق حقل الكتابة. غيّره عبر ‎/sia-bar متبوعًا بـ:|reset = القيم الموصى بها`),
  hi: row(`लोड है और चल रहा है|बंद है या अपडेट हो रहा है – अपने आप फिर जुड़ेगा|व्यस्त, फिर कोशिश होगी|प्रोग्राम में एक बार “Claude जोड़ें” पर क्लिक करें|कुंजी बदल गई – फिर से “Claude जोड़ें” पर क्लिक करें|खेल का समय|उपलब्धियाँ|मुफ़्त पैकेज|अभी {n}|{n} नए|अभी कुछ नहीं चल रहा|Steam Idle Automation की स्थिति पंक्ति: दिखाएँ, छिपाएँ, बदलें|सहेजा गया।|इनपुट के ऊपर की स्थिति पंक्ति। /sia-bar के बाद यह लिखकर बदलें:|reset = सुझाए गए मान`),
  id: row(`dimuat dan berjalan|tertutup atau sedang diperbarui – terhubung lagi sendiri|sibuk, mencoba lagi|klik “Hubungkan Claude” sekali di program|kunci berubah – klik “Hubungkan Claude” lagi|Waktu bermain|Pencapaian|Free Packages|{n} sekarang|{n} baru|saat ini tidak ada yang idle|Baris status Steam Idle Automation: tampilkan, sembunyikan, sesuaikan|Disimpan.|Baris status di atas kolom input. Ubah dengan /sia-bar diikuti:|reset = nilai yang disarankan`),
  vi: row(`đã tải và đang chạy|đang đóng hoặc đang cập nhật – tự kết nối lại|đang bận, đang thử lại|bấm “Kết nối Claude” trong chương trình một lần|khóa đã đổi – bấm lại “Kết nối Claude”|Thời gian chơi|Thành tựu|Free Packages|{n} lúc này|{n} mới|lúc này không có gì đang treo|Dòng trạng thái của Steam Idle Automation: hiện, ẩn, chỉnh|Đã lưu.|Dòng trạng thái phía trên ô nhập. Thay đổi bằng /sia-bar, theo sau là:|reset = giá trị khuyên dùng`),
  th: row(`โหลดแล้วและกำลังรัน|ปิดอยู่หรือกำลังอัปเดต – เชื่อมต่อใหม่เอง|ไม่ว่าง กำลังลองใหม่|คลิก "เชื่อมต่อ Claude" ในโปรแกรมหนึ่งครั้ง|คีย์เปลี่ยนแล้ว – คลิก "เชื่อมต่อ Claude" อีกครั้ง|เวลาเล่น|รางวัลความสำเร็จ|Free Packages|{n} ตอนนี้|{n} ใหม่|ตอนนี้ไม่มีอะไรปั่นเวลาอยู่|บรรทัดสถานะของ Steam Idle Automation: แสดง ซ่อน ปรับแต่ง|บันทึกแล้ว|บรรทัดสถานะเหนือช่องพิมพ์ เปลี่ยนได้ด้วย /sia-bar ตามด้วย:|reset = ค่าที่แนะนำ`),
  bn: row(`লোড হয়েছে ও চলছে|বন্ধ বা আপডেট হচ্ছে – নিজে থেকেই আবার যুক্ত হবে|ব্যস্ত, আবার চেষ্টা হচ্ছে|প্রোগ্রামে একবার “Claude যুক্ত করুন” ক্লিক করুন|কী বদলেছে – আবার “Claude যুক্ত করুন” ক্লিক করুন|খেলার সময়|অ্যাচিভমেন্ট|Free Packages|এখন {n}টি|নতুন {n}টি|এখন কিছুই আইডল হচ্ছে না|Steam Idle Automation-এর স্ট্যাটাস লাইন: দেখান, লুকান, বদলান|সংরক্ষিত।|লেখার ঘরের ওপরে স্ট্যাটাস লাইন। বদলাতে /sia-bar লিখে তারপর:|reset = প্রস্তাবিত মান`),
  ur: row(`لوڈ ہو گیا اور چل رہا ہے|بند ہے یا اپ ڈیٹ ہو رہا ہے – خود دوبارہ جڑ جاتا ہے|مصروف، دوبارہ کوشش ہو رہی ہے|پروگرام میں ایک بار ”Claude کو جوڑیں“ پر کلک کریں|کلید بدل گئی – دوبارہ ”Claude کو جوڑیں“ پر کلک کریں|کھیل کا وقت|اچیومنٹس|Free Packages|ابھی {n}|{n} نئے|ابھی کچھ آئیڈل نہیں ہو رہا|Steam Idle Automation کی حالت کی لائن: دکھائیں، چھپائیں، بدلیں|محفوظ ہو گیا۔|ان پٹ کے اوپر حالت کی لائن۔ اسے /sia-bar اور اس کے بعد ان میں سے کچھ لکھ کر بدلیں:|reset = تجویز کردہ قدریں`),
  'es-419': row(`cargado y en marcha|cerrado o actualizándose: se reconecta solo|ocupado, se reintenta|haz clic una vez en “Conectar Claude” en el programa|la clave cambió: vuelve a presionar “Conectar Claude”|Tiempo de juego|Logros|Paquetes gratuitos|{n} ahora|{n} nuevos|ahora no hay nada en marcha|Línea de estado de Steam Idle Automation: mostrar, ocultar, ajustar|Guardado.|Línea de estado sobre la entrada. Cámbiala con /sia-bar seguido de:|reset = valores recomendados`),
  'pt-PT': row(`carregado e em execução|fechado ou a atualizar – volta a ligar sozinho|ocupado, a tentar de novo|clique uma vez em “Ligar o Claude” no programa|a chave mudou – clique de novo em “Ligar o Claude”|Tempo de jogo|Proezas|Pacotes grátis|{n} agora|{n} novos|nada a correr agora|Linha de estado do Steam Idle Automation: mostrar, ocultar, ajustar|Guardado.|Linha de estado acima da entrada. Mude com /sia-bar seguido de:|reset = valores recomendados`),
  ms: row(`dimuatkan dan berjalan|tertutup atau sedang dikemas kini – bersambung lagi sendiri|sibuk, mencuba lagi|klik “Sambungkan Claude” sekali dalam program|kunci berubah – klik “Sambungkan Claude” lagi|Masa bermain|Pencapaian|Free Packages|{n} sekarang|{n} baru|sekarang tiada yang idle|Baris status Steam Idle Automation: paparkan, sembunyikan, sesuaikan|Disimpan.|Baris status di atas lajur input. Ubah dengan /sia-bar diikuti:|tetap semula = nilai yang disyorkan`),
  cs: row(`načteno a běží|zavřeno nebo se aktualizuje – připojí se znovu samo|zaneprázdněno, zkouší se znovu|klikněte jednou v programu na „Připojit Claude“|klíč se změnil – klikněte znovu na „Připojit Claude“|Herní doba|Achievementy|Free Packages|teď: {n}|nových: {n}|teď se nic neidluje|Stavový řádek Steam Idle Automation: zobrazit, skrýt, upravit|Uloženo.|Stavový řádek nad příkazovým řádkem. Změníte ho pomocí /sia-bar a za to:|reset = doporučené hodnoty`),
  hu: row(`betöltve és fut|bezárva vagy frissül – magától újrakapcsolódik|foglalt, új próbálkozás|kattints egyszer a programban a „Claude csatlakoztatása” gombra|megváltozott a kulcs – kattints újra a „Claude csatlakoztatása” gombra|Játékidő|Teljesítmények|Free Packages|most {n}|{n} új|most semmi sem pörög|A Steam Idle Automation állapotsora: megjelenítés, elrejtés, beállítás|Elmentve.|Állapotsor a beviteli sor fölött. A /sia-bar paranccsal módosíthatod, utána írd ezt:|reset = ajánlott értékek`),
  ro: row(`încărcat și pornit|închis sau se actualizează – se reconectează singur|ocupat, se încearcă din nou|apasă o dată „Conectează Claude” în program|cheie schimbată – apasă din nou „Conectează Claude”|Timp de joc|Realizări|Free Packages|{n} acum|{n} noi|acum nimic nu este în idle|Rândul de stare Steam Idle Automation: arată, ascunde, ajustează|Salvat.|Rând de stare deasupra câmpului de scriere. Îl schimbi cu /sia-bar urmat de:|reset = valori recomandate`),
  sv: row(`inläst och igång|stängt eller uppdateras – ansluter igen av sig själv|upptaget, försöker igen|klicka en gång på ”Anslut Claude” i programmet|nyckeln har ändrats – klicka på ”Anslut Claude” igen|Speltid|Prestationer|Free Packages|{n} nu|{n} nya|inget idlas just nu|Statusraden för Steam Idle Automation: visa, dölj, anpassa|Sparat.|Statusrad ovanför inmatningen. Ändra den med /sia-bar följt av:|reset = rekommenderade värden`),
  el: row(`φορτωμένο και τρέχει|κλειστό ή ενημερώνεται – συνδέεται ξανά μόνο του|απασχολημένο, νέα προσπάθεια|πατήστε μία φορά «Σύνδεση του Claude» στο πρόγραμμα|το κλειδί άλλαξε – πατήστε ξανά «Σύνδεση του Claude»|Χρόνος παιχνιδιού|Επιτεύγματα|Free Packages|{n} τώρα|{n} νέα|αυτή τη στιγμή δεν γίνεται idling|Γραμμή κατάστασης του Steam Idle Automation: εμφάνιση, απόκρυψη, προσαρμογή|Αποθηκεύτηκε.|Γραμμή κατάστασης πάνω από την προτροπή. Αλλάζει με /sia-bar και μετά:|reset = συνιστώμενες τιμές`),
  bg: row(`заредено и работи|затворено или се обновява – свързва се отново само|заето, опитва се отново|щракнете веднъж върху „Свързване на Claude“ в програмата|ключът е сменен – щракнете отново върху „Свързване на Claude“|Игрово време|Постижения|Безплатни пакети|{n} сега|{n} нови|в момента нищо не трупа часове|Ред на състоянието на Steam Idle Automation: показване, скриване, настройване|Запазено.|Ред на състоянието над полето за въвеждане. Променяйте го с /sia-bar, следвано от:|reset = препоръчителни стойности`),
  bar: row(`gladn und lafft|zua oda im Update – vabindt si vo selba wieda|beschäftigt, neia Vasuach kimmt glei|oamoi im Programm auf „Claude vabindn“ klickn|Schlüssl gändert – no amoi „Claude vabindn“ klickn|Spuizeit|Achievements|Free Packages|{n} grod|{n} nei|grod idlt nix|Statuszeiln vo Steam Idle Automation: zoagn, ausblendn, opassn|Gspeichert.|Statuszeiln üba da Eigab. Ändern mid /sia-bar und dahinta:|reset = empfohlne Werte`),
  nds: row(`laadt un löppt|to oder in’t Update – verbinnt sik vun sülvst wedder|hett to doon, nieg Versöök kummt|eenmal in’t Programm op „Claude verbinnen“ klicken|Slötel ännert – nochmal „Claude verbinnen“ klicken|Speeltied|Achievements|Free Packages|{n} jüst|{n} nieg|jüst idelt nix|Statusreeg vun Steam Idle Automation: wiesen, utblennen, anpassen|Spiekert.|Statusreeg över de Ingaav. Ännern mit /sia-bar un dorachter:|reset = anraadte Weerten`),
  gsw: row(`glade und lauft|zue oder im Update – verbindt sich vo sälber wider|beschäftiget, neue Versuech chunnt|eimal im Programm uf „Claude verbinde“ klicke|Schlüssel gänderet – namal „Claude verbinde“ klicke|Spielziit|Achievements|Free Packages|{n} grad|{n} neu|grad idlet nüt|Statusziile vo Steam Idle Automation: zeige, usblände, aapasse|Gspeicheret.|Statusziile über de Iigab. Ändere mit /sia-bar und dehinder:|reset = empfoleni Wärt`),
}

/** Where Portuguese is the one of Portugal. */
const PORTUGAL = new Set(['ao', 'ch', 'cv', 'fr', 'gq', 'gw', 'lu', 'mo', 'mz', 'pt', 'st', 'tl'])

/** Where Spanish is the one of Latin America. */
const LATIN = new Set(['419', 'ar', 'bo', 'br', 'bz', 'cl', 'co', 'cr', 'cu', 'do', 'ec', 'gt', 'hn', 'mx', 'ni', 'pa', 'pe', 'pr', 'py', 'sv', 'us', 'uy', 've'])

/** How a dialect writes its numbers. */
export const DIALECT_OF: Record<string, string> = { bar: 'de', nds: 'de', gsw: 'de' }

/** "de-AT" → de, "zh-Hant-HK" → zh-TW, "pt" → pt-BR, "pt-AO" → pt-PT, "es-MX" → es-419; unknown → en. */
export function languageOf(tag: string | undefined): string {
  const t = (tag ?? '').replace('_', '-')
  if (WORDS[t]) return t
  const low = t.toLowerCase()
  if (low.startsWith('zh')) return /hant|tw|hk|mo/.test(low) ? 'zh-TW' : 'zh-CN'
  if (/^pt\b/.test(low)) return low.split('-').slice(1).some((part) => PORTUGAL.has(part)) ? 'pt-PT' : 'pt-BR'
  if (/^es-/.test(low)) return low.split('-').some((part) => LATIN.has(part)) ? 'es-419' : 'es'
  const base = low.split('-')[0] ?? ''
  return WORDS[base] ? base : 'en'
}
