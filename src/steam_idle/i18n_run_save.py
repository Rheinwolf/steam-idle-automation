"""Texts of the Save button for settings that build the list of a run anew (v3.1.6), in all 17 languages.

One row per key, in the order of ``LANGS``, merged into :data:`i18n.TEXTS`. What the phone apps say is in ``i18n_remote_settings``.
"""
from __future__ import annotations

from .i18n_relay import LANGS

_ROWS: dict[str, tuple[str, ...]] = {
    "save_title": (
        "Saving changes", "Änderungen speichern", "Enregistrer les modifications", "Guardar los cambios", "Salvare le modifiche", "Salvar alterações",
        "Wijzigingen opslaan", "Zapisywanie zmian", "Сохранение изменений", "Збереження змін", "Değişiklikleri kaydetme", "変更の保存",
        "保存更改", "儲存變更", "변경 사항 저장", "حفظ التغييرات", "बदलाव सहेजना"),
    "save_do": (
        "Save", "Speichern", "Enregistrer", "Guardar", "Salva", "Salvar", "Opslaan", "Zapisz", "Сохранить", "Зберегти", "Kaydet", "保存", "保存", "儲存",
        "저장", "حفظ", "सहेजें"),
    "save_drop": (
        "Discard", "Verwerfen", "Annuler les modifications", "Descartar", "Scarta", "Descartar", "Verwerpen", "Odrzuć", "Отменить изменения", "Скасувати зміни",
        "Vazgeç", "破棄", "放弃", "捨棄", "취소", "تجاهل", "छोड़ दें"),
    "save_open": (
        "Not saved yet: {n}", "Noch nicht gespeichert: {n}", "Pas encore enregistré : {n}", "Sin guardar: {n}", "Non ancora salvate: {n}", "Ainda não salvo: {n}",
        "Nog niet opgeslagen: {n}", "Jeszcze niezapisane: {n}", "Ещё не сохранено: {n}", "Ще не збережено: {n}", "Henüz kaydedilmedi: {n}", "未保存: {n}",
        "尚未保存：{n}", "尚未儲存：{n}", "아직 저장 안 됨: {n}", "لم يُحفظ بعد: {n}", "अभी सहेजा नहीं गया: {n}"),
    "save_open_run": (
        "Saving stops all running games and starts again with the new settings. The time they ran counts.",
        "Speichern stoppt alle laufenden Spiele und fängt mit den neuen Einstellungen neu an. Die gelaufene Zeit zählt.",
        "L'enregistrement arrête tous les jeux en cours et recommence avec les nouveaux réglages. Le temps déjà passé compte.",
        "Al guardar se detienen todos los juegos en marcha y se empieza de nuevo con los nuevos ajustes. El tiempo transcurrido cuenta.",
        "Salvando, tutti i giochi in corso si fermano e si riparte con le nuove impostazioni. Il tempo trascorso conta.",
        "Salvar para todos os jogos em execução e recomeça com as novas configurações. O tempo já rodado conta.",
        "Opslaan stopt alle draaiende games en begint opnieuw met de nieuwe instellingen. De gedraaide tijd telt mee.",
        "Zapisanie zatrzymuje wszystkie działające gry i zaczyna od nowa z nowymi ustawieniami. Czas, który już minął, się liczy.",
        "При сохранении все запущенные игры остановятся и всё начнётся заново с новыми настройками. Прошедшее время засчитывается.",
        "Збереження зупиняє всі запущені ігри й починає заново з новими налаштуваннями. Час, що минув, зараховується.",
        "Kaydetmek çalışan tüm oyunları durdurur ve yeni ayarlarla baştan başlar. Geçen süre sayılır.",
        "保存すると実行中のゲームがすべて止まり、新しい設定で最初から始まります。動いた時間は数えられます。",
        "保存会停止所有正在运行的游戏，并按新设置重新开始。已运行的时间会计入。",
        "儲存會停止所有執行中的遊戲，並按新設定重新開始。已執行的時間會計入。",
        "저장하면 실행 중인 게임이 모두 멈추고 새 설정으로 다시 시작합니다. 실행된 시간은 인정됩니다.",
        "يوقف الحفظ جميع الألعاب العاملة ويبدأ من جديد بالإعدادات الجديدة. ويُحتسب الوقت الذي عملته.",
        "सहेजने पर चल रहे सभी गेम रुकते हैं और नई सेटिंग के साथ फिर से शुरू होते हैं। चला हुआ समय गिना जाता है।"),
    "save_open_idle": (
        "Nothing changes before you save.", "Bis zum Speichern ändert sich nichts.", "Rien ne change avant l'enregistrement.", "Nada cambia hasta que guardes.",
        "Non cambia nulla finché non salvi.", "Nada muda até você salvar.", "Er verandert niets tot je opslaat.", "Nic się nie zmieni, dopóki nie zapiszesz.",
        "До сохранения ничего не изменится.", "До збереження нічого не зміниться.", "Kaydedene kadar hiçbir şey değişmez.", "保存するまで何も変わりません。",
        "保存之前不会有任何变化。", "儲存之前不會有任何變化。", "저장하기 전에는 아무것도 바뀌지 않습니다.", "لا يتغير شيء قبل الحفظ.", "सहेजने से पहले कुछ नहीं बदलता।"),
    "save_ask": (
        "Your changes are not saved yet. Save them now?", "Deine Änderungen sind noch nicht gespeichert. Jetzt speichern?",
        "Vos modifications ne sont pas encore enregistrées. Les enregistrer maintenant ?", "Tus cambios aún no están guardados. ¿Guardarlos ahora?",
        "Le modifiche non sono ancora salvate. Salvarle ora?", "Suas alterações ainda não foram salvas. Salvar agora?",
        "Je wijzigingen zijn nog niet opgeslagen. Nu opslaan?", "Zmiany nie są jeszcze zapisane. Zapisać je teraz?",
        "Изменения ещё не сохранены. Сохранить сейчас?", "Зміни ще не збережено. Зберегти зараз?", "Değişikliklerin henüz kaydedilmedi. Şimdi kaydedilsin mi?",
        "変更はまだ保存されていません。今すぐ保存しますか？", "更改尚未保存。现在保存吗？", "變更尚未儲存。現在儲存嗎？", "변경 사항이 아직 저장되지 않았습니다. 지금 저장할까요?",
        "لم تُحفظ تغييراتك بعد. هل تريد حفظها الآن؟", "आपके बदलाव अभी सहेजे नहीं गए हैं। अभी सहेजें?"),
    "save_left": (
        "Changes in the settings that are not saved yet: {n}. They only count once you save them there.",
        "Noch nicht gespeicherte Änderungen in den Einstellungen: {n}. Sie zählen erst, wenn du sie dort speicherst.",
        "Modifications des réglages pas encore enregistrées : {n}. Elles ne comptent qu'une fois enregistrées là-bas.",
        "Cambios sin guardar en los ajustes: {n}. Solo cuentan cuando los guardes allí.",
        "Modifiche non ancora salvate nelle impostazioni: {n}. Contano solo quando le salvi lì.",
        "Alterações ainda não salvas nas configurações: {n}. Elas só valem depois que você salvar lá.",
        "Nog niet opgeslagen wijzigingen in de instellingen: {n}. Ze tellen pas als je ze daar opslaat.",
        "Niezapisane zmiany w ustawieniach: {n}. Liczą się dopiero po zapisaniu ich tam.",
        "Несохранённых изменений в настройках: {n}. Они подействуют, только когда вы их там сохраните.",
        "Незбережених змін у налаштуваннях: {n}. Вони подіють, лише коли ви їх там збережете.",
        "Ayarlarda henüz kaydedilmemiş değişiklik: {n}. Ancak orada kaydedince geçerli olurlar.",
        "設定にまだ保存していない変更があります: {n}。そこで保存すると有効になります。",
        "设置中尚未保存的更改：{n}。在那里保存后才会生效。", "設定中尚未儲存的變更：{n}。在那裡儲存後才會生效。",
        "설정에 아직 저장하지 않은 변경 사항: {n}. 그곳에서 저장해야 적용됩니다.", "تغييرات غير محفوظة في الإعدادات: {n}. لا تسري إلا بعد حفظها هناك.",
        "सेटिंग में अभी न सहेजे गए बदलाव: {n}। वे वहाँ सहेजने पर ही लागू होंगे।"),
    "save_done": (
        "Settings saved. All games stop and start again with them: {restarted} were running, {waiting} waiting.",
        "Einstellungen gespeichert. Alle Spiele stoppen und fangen damit neu an: {restarted} liefen, {waiting} warten.",
        "Réglages enregistrés. Tous les jeux s'arrêtent et recommencent avec eux : {restarted} en cours, {waiting} en attente.",
        "Ajustes guardados. Todos los juegos se detienen y empiezan de nuevo con ellos: {restarted} en marcha, {waiting} en espera.",
        "Impostazioni salvate. Tutti i giochi si fermano e ripartono con esse: {restarted} in corso, {waiting} in attesa.",
        "Configurações salvas. Todos os jogos param e recomeçam com elas: {restarted} rodando, {waiting} esperando.",
        "Instellingen opgeslagen. Alle games stoppen en beginnen er opnieuw mee: {restarted} draaiden, {waiting} wachten.",
        "Ustawienia zapisane. Wszystkie gry zatrzymują się i zaczynają z nimi od nowa: działało {restarted}, czeka {waiting}.",
        "Настройки сохранены. Все игры останавливаются и начинают заново: шло {restarted}, ждут {waiting}.",
        "Налаштування збережено. Усі ігри зупиняються й починають заново: працювало {restarted}, чекають {waiting}.",
        "Ayarlar kaydedildi. Tüm oyunlar durup bunlarla yeniden başlıyor: {restarted} çalışıyordu, {waiting} bekliyor.",
        "設定を保存しました。すべてのゲームが止まり、新しい設定で始まります: 実行中だった {restarted}、待機中 {waiting}。",
        "设置已保存。所有游戏停止并按新设置重新开始：原有 {restarted} 个在运行，{waiting} 个等待中。",
        "設定已儲存。所有遊戲停止並按新設定重新開始：原有 {restarted} 個執行中，{waiting} 個等待中。",
        "설정을 저장했습니다. 모든 게임이 멈추고 새 설정으로 다시 시작합니다: 실행 중이던 {restarted}개, 대기 {waiting}개.",
        "حُفظت الإعدادات. تتوقف جميع الألعاب وتبدأ بها من جديد: كانت {restarted} تعمل، و{waiting} في الانتظار.",
        "सेटिंग सहेजी गई। सभी गेम रुककर इनके साथ फिर से शुरू होते हैं: {restarted} चल रहे थे, {waiting} इंतज़ार में।"),
    "save_done_phone": (
        "Saved. The running games stop and start again with the new settings.", "Gespeichert. Die laufenden Spiele stoppen und fangen mit den neuen Einstellungen neu an.",
        "Enregistré. Les jeux en cours s'arrêtent et recommencent avec les nouveaux réglages.", "Guardado. Los juegos en marcha se detienen y empiezan de nuevo con los nuevos ajustes.",
        "Salvato. I giochi in corso si fermano e ripartono con le nuove impostazioni.", "Salvo. Os jogos em execução param e recomeçam com as novas configurações.",
        "Opgeslagen. De draaiende games stoppen en beginnen opnieuw met de nieuwe instellingen.", "Zapisano. Działające gry zatrzymują się i zaczynają od nowa z nowymi ustawieniami.",
        "Сохранено. Запущенные игры останавливаются и начинают заново с новыми настройками.", "Збережено. Запущені ігри зупиняються й починають заново з новими налаштуваннями.",
        "Kaydedildi. Çalışan oyunlar durup yeni ayarlarla yeniden başlıyor.", "保存しました。実行中のゲームは止まり、新しい設定で始まります。",
        "已保存。正在运行的游戏会停止，并按新设置重新开始。", "已儲存。執行中的遊戲會停止，並按新設定重新開始。", "저장했습니다. 실행 중인 게임이 멈추고 새 설정으로 다시 시작합니다.",
        "تم الحفظ. تتوقف الألعاب العاملة وتبدأ من جديد بالإعدادات الجديدة.", "सहेजा गया। चल रहे गेम रुककर नई सेटिंग के साथ फिर से शुरू होते हैं।"),
    "save_done_idle": (
        "Saved.", "Gespeichert.", "Enregistré.", "Guardado.", "Salvato.", "Salvo.", "Opgeslagen.", "Zapisano.", "Сохранено.", "Збережено.", "Kaydedildi.", "保存しました。",
        "已保存。", "已儲存。", "저장했습니다.", "تم الحفظ.", "सहेजा गया।"),
    "run_save_restart": (
        "When you save while games are running", "Wenn du speicherst, während Spiele laufen", "Si vous enregistrez pendant que des jeux tournent",
        "Al guardar mientras hay juegos en marcha", "Quando salvi mentre i giochi girano", "Ao salvar com jogos em execução", "Als je opslaat terwijl games draaien",
        "Gdy zapisujesz, a gry działają", "Если сохранить, пока игры запущены", "Якщо зберегти, поки ігри запущені", "Oyunlar çalışırken kaydedince",
        "ゲームの実行中に保存したとき", "游戏运行时保存", "遊戲執行時儲存", "게임이 실행 중일 때 저장하면", "عند الحفظ أثناء عمل الألعاب", "गेम चलते समय सहेजने पर"),
    "run_save_restart_all": (
        "Stop all games, then start again", "Alle Spiele stoppen, dann neu anfangen", "Arrêter tous les jeux, puis recommencer", "Detener todos los juegos y empezar de nuevo",
        "Ferma tutti i giochi, poi riparti", "Parar todos os jogos e recomeçar", "Alle games stoppen, dan opnieuw beginnen", "Zatrzymaj wszystkie gry i zacznij od nowa",
        "Остановить все игры и начать заново", "Зупинити всі ігри й почати заново", "Tüm oyunları durdur, sonra yeniden başla", "すべて止めてから最初から始める",
        "停止所有游戏，然后重新开始", "停止所有遊戲，然後重新開始", "모든 게임을 멈춘 뒤 다시 시작", "إيقاف جميع الألعاب ثم البدء من جديد", "सभी गेम रोकें, फिर नए सिरे से शुरू करें"),
    "run_save_restart_needed": (
        "Restart only games whose time changes", "Nur Spiele neu starten, deren Zeit sich ändert", "Relancer seulement les jeux dont la durée change",
        "Reiniciar solo los juegos cuyo tiempo cambia", "Riavvia solo i giochi il cui tempo cambia", "Reiniciar só os jogos cujo tempo muda",
        "Alleen games herstarten waarvan de tijd verandert", "Uruchom ponownie tylko gry, których czas się zmienia", "Перезапустить только игры, у которых меняется время",
        "Перезапустити лише ігри, у яких змінюється час", "Yalnızca süresi değişen oyunları yeniden başlat", "時間が変わるゲームだけ再起動する",
        "仅重启时间有变化的游戏", "僅重新啟動時間有變化的遊戲", "시간이 바뀌는 게임만 다시 시작", "إعادة تشغيل الألعاب التي يتغير وقتها فقط", "केवल वे गेम फिर शुरू करें जिनका समय बदलता है"),
    "run_save_restart_hint": (
        "For the settings with a Save button. The time the games ran counts either way.", "Gilt für die Einstellungen mit Speichern-Knopf. Die gelaufene Zeit zählt so oder so.",
        "Pour les réglages avec un bouton Enregistrer. Le temps déjà passé compte dans les deux cas.", "Para los ajustes con botón Guardar. El tiempo transcurrido cuenta en ambos casos.",
        "Per le impostazioni con il pulsante Salva. Il tempo trascorso conta in ogni caso.", "Para as configurações com botão Salvar. O tempo já rodado conta de qualquer forma.",
        "Voor de instellingen met een knop Opslaan. De gedraaide tijd telt hoe dan ook mee.", "Dotyczy ustawień z przyciskiem Zapisz. Czas działania liczy się tak czy inaczej.",
        "Для настроек с кнопкой «Сохранить». Прошедшее время засчитывается в любом случае.", "Для налаштувань із кнопкою «Зберегти». Час, що минув, зараховується в будь-якому разі.",
        "Kaydet düğmesi olan ayarlar için geçerlidir. Geçen süre her durumda sayılır.", "保存ボタンのある設定に適用されます。動いた時間はどちらでも数えられます。",
        "适用于带“保存”按钮的设置。无论哪种方式，已运行的时间都会计入。", "適用於帶「儲存」按鈕的設定。無論哪種方式，已執行的時間都會計入。",
        "저장 버튼이 있는 설정에 적용됩니다. 실행된 시간은 어느 쪽이든 인정됩니다.", "للإعدادات التي لها زر حفظ. ويُحتسب وقت التشغيل في الحالتين.",
        "“सहेजें” बटन वाली सेटिंग के लिए। चला हुआ समय दोनों तरह से गिना जाता है।"),
}

assert all(len(row) == len(LANGS) for row in _ROWS.values())
TEXTS = {lang: {key: row[i] for key, row in _ROWS.items()} for i, lang in enumerate(LANGS)}
