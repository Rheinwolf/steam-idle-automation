"""What people say to the phone (v3.1.1), in all languages of the program; :mod:`steam_idle.voice` does the understanding.

Per language one block, per line one meaning and its phrases, separated by commas. Case, accents and punctuation do not matter.
``on`` and ``off`` are verbs that stand around the name ("mach … an"); ``fill`` is what may be left out at both ends;
``unlock`` starts the achievements and nothing else. ``numbers`` are 1 to 12 in this order, "zwei|zwoa" are two words for one.
``not`` only makes the program ask again. English is understood everywhere.
"""
from __future__ import annotations

_BLOCKS = {
    "en": """
start: start, launch, run, play, begin, resume, turn on, switch on, idle, fire up, start up
stop: stop, end, quit, close, halt, pause, kill, turn off, switch off, shut down, cancel
open: open, show, show me, tell me about, details of, how far is, look at
on: turn|on, switch|on, fire|up
off: turn|off, switch|off, shut|down
all: everything, all, all games, every game, the lot, all of them
playtime: playtime, play time, playtimes, hours, idling, collecting hours, farming hours, hour boosting
achievements: achievements, achievement, trophies, unlocking, unlocking achievements
unlock: unlock, unlocking
free: free packages, free games, free package, free stuff, freebies, free licenses, claiming
slots: at once, at the same time, in parallel, parallel, simultaneously, slots, places
around: games, game, set, to, change, use, run, start, make it, play, number of, idle
status: status, whats running, what is running, whats going on, how far are you, how long, how long to go, whats up, how is it going, how much longer
reload: reload library, refresh library, reload my games, reload games, update library, reload the library, library reload
fill: please, hey, ok, okay, now, the, the game, game, my, can you, could you, would you, for me, just, a, and, pc, on the pc, it, collecting, with
not: not, dont, do not, never
numbers: one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve
""",
    "de": """
start: starte, start, starten, startest, beginne, spiele, spiel, spielen, anmachen, einschalten, anschalten, fang an mit, leg los mit, idle, idlen, lass laufen, weiter mit, setze fort
stop: stopp, stoppe, stop, stoppen, beende, beenden, halte an, anhalten, ausmachen, ausschalten, abschalten, schließe, schließen, abbrechen, hör auf mit, schluss mit, pausiere, pause, pausieren
open: öffne, öffnen, zeige, zeig, zeig mir, zeige mir, anzeigen, wie weit ist, details zu, infos zu
on: mach|an, mache|an, schalte|ein, schalte|an, schalt|ein, schalt|an, wirf|an, lass|laufen, fang|an, starte|jetzt
off: mach|aus, mache|aus, schalte|aus, schalt|aus, schalte|ab, halte|an, halt|an, brich|ab, hör|auf
all: alles, alle, alle spiele, sämtliche spiele, jedes spiel, das ganze, komplett alles
playtime: spielzeit, spielzeiten, stunden, stunden sammeln, idlen, idling, das idlen, zeit sammeln, spielstunden, spielzeit sammeln
achievements: erfolge, erfolg, achievements, achievement, errungenschaften, trophäen, erfolge freischalten, freischalten
unlock: freischalten, schalte|frei, schalt|frei, freischaltung
free: gratis pakete, gratispakete, gratis spiele, gratisspiele, kostenlose pakete, kostenlose spiele, gratis lizenzen, gratis sachen, freie pakete, gratis
slots: gleichzeitig, parallel, auf einmal, zugleich, plätze, slots, parallele, gleichzeitige
around: spiele, spiel, spielen, setze, setz, stelle, stell, auf, lass, laufen, nimm, mach, starte, anzahl, zahl, die, der, idle
status: status, wie weit bist du, was läuft, was läuft gerade, wie lange noch, wie lange dauert es noch, wie ist der stand, stand, wie läufts, wie läuft es, wie weit ist es, was machst du, zwischenstand
reload: bibliothek neu laden, lade bibliothek neu, bibliothek aktualisieren, aktualisiere bibliothek, spiele neu laden, lade spiele neu, bibliothek laden, spieleliste neu laden, neu laden
fill: bitte, mal, jetzt, hey, ok, okay, das, die, der, den, dem, das spiel, dem spiel, spiel, mein, meine, meinen, mir, kannst du, könntest du, würdest du, für mich, sofort, gleich, einfach, doch, und, es, pc, am pc, auf dem pc, das sammeln, sammeln, mit, von, wieder, noch, ein, eine
not: nicht, kein, keine, niemals, nie
numbers: eins, zwei, drei, vier, fünf, sechs, sieben, acht, neun, zehn, elf, zwölf
""",
    "fr": """
start: lance, lancer, lancez, démarre, démarrer, démarrez, commence, commencer, joue à, jouer à, joue, active, activer, allume, allumer, mets en route, reprends, reprendre
stop: arrête, arrêter, arrêtez, stop, stoppe, stopper, termine, terminer, ferme, fermer, désactive, désactiver, éteins, éteindre, coupe, couper, pause, mets en pause, quitte
open: ouvre, ouvrir, montre, montre moi, affiche, afficher, où en est, détails de
on: mets|en route, mets|en marche
off: mets|en pause, mets|à l'arrêt
all: tout, tous, tous les jeux, toutes, chaque jeu, l'ensemble
playtime: temps de jeu, heures, heures de jeu, le temps, idle, collecte d'heures
achievements: succès, les succès, trophées, déblocage, déblocage des succès
unlock: débloque, débloquer, débloquez
free: paquets gratuits, jeux gratuits, packs gratuits, licences gratuites, gratuits
slots: en même temps, à la fois, en parallèle, simultanément, simultanés, emplacements, places
around: jeux, jeu, mets, mettre, règle, à, sur, passe, lance, fais tourner, joue, nombre de, les, de
status: statut, état, où en es tu, qu'est ce qui tourne, combien de temps, combien de temps encore, ça avance, comment ça va, qu'est ce qui est en cours
reload: recharge bibliothèque, recharger bibliothèque, actualise bibliothèque, actualiser bibliothèque, recharge jeux, mets à jour bibliothèque
fill: s'il te plaît, s'il vous plaît, stp, le, la, les, l, le jeu, jeu, du, de, des, d, mon, ma, mes, peux tu, pourrais tu, maintenant, un, une, et, moi, pour moi, sur le pc, pc, à, ok, la collecte
not: ne, pas, jamais
numbers: un, deux, trois, quatre, cinq, six, sept, huit, neuf, dix, onze, douze
""",
    "es": """
start: inicia, iniciar, empieza, empezar, comienza, comenzar, arranca, arrancar, lanza, lanzar, juega a, jugar a, juega, activa, activar, enciende, encender, pon, reanuda, ejecuta, abre el juego
stop: para, parar, detén, detener, deten, termina, terminar, cierra, cerrar, desactiva, desactivar, apaga, apagar, pausa, pausar, stop, quita
open: abre, abrir, muestra, muéstrame, mostrar, enséñame, cómo va, detalles de
on: pon|en marcha
off: pon|en pausa
all: todo, todos, todos los juegos, todas, cada juego
playtime: tiempo de juego, horas, horas de juego, acumular horas, idle
achievements: logros, los logros, trofeos, desbloqueo de logros, desbloquear logros
unlock: desbloquea, desbloquear
free: paquetes gratis, paquetes gratuitos, juegos gratis, juegos gratuitos, licencias gratuitas, gratis
slots: a la vez, al mismo tiempo, en paralelo, simultáneamente, simultáneos, plazas, ranuras
around: juegos, juego, pon, poner, ajusta, a, en, cambia, usa, inicia, juega, número de, los, de
status: estado, cómo vas, qué está en marcha, qué se está ejecutando, cuánto falta, cuánto queda, cómo va, qué haces, qué pasa
reload: recarga biblioteca, recargar biblioteca, actualiza biblioteca, actualizar biblioteca, recarga juegos, volver a cargar biblioteca
fill: por favor, el, la, los, las, el juego, juego, mi, mis, puedes, podrías, ahora, ya, un, una, y, de, del, a, en el pc, pc, oye, ok, me
not: no, nunca, jamás
numbers: uno, dos, tres, cuatro, cinco, seis, siete, ocho, nueve, diez, once, doce
""",
    "it": """
start: avvia, avviare, inizia, iniziare, lancia, lanciare, fai partire, gioca a, giocare a, gioca, attiva, attivare, accendi, accendere, comincia, riprendi, esegui
stop: ferma, fermare, arresta, arrestare, stop, termina, terminare, chiudi, chiudere, disattiva, disattivare, spegni, spegnere, interrompi, interrompere, pausa, metti in pausa, smetti
open: apri, aprire, mostra, mostrami, fammi vedere, a che punto è, dettagli di
on: metti|in funzione, fai|partire
off: metti|in pausa
all: tutto, tutti, tutti i giochi, tutte, ogni gioco
playtime: tempo di gioco, ore, ore di gioco, accumulare ore, idle
achievements: obiettivi, gli obiettivi, trofei, achievement, sblocco obiettivi, sbloccare obiettivi
unlock: sblocca, sbloccare
free: pacchetti gratuiti, pacchetti gratis, giochi gratuiti, giochi gratis, licenze gratuite, gratis
slots: insieme, contemporaneamente, alla volta, in parallelo, paralleli, simultaneamente, posti
around: giochi, gioco, imposta, metti, a, su, usa, avvia, gioca, numero di, i, di
status: stato, a che punto sei, cosa sta girando, cosa è in esecuzione, quanto manca, come va, cosa fai, che succede
reload: ricarica libreria, ricaricare libreria, aggiorna libreria, aggiornare libreria, ricarica giochi
fill: per favore, per piacere, il, lo, la, i, gli, le, l, il gioco, gioco, mio, mia, miei, puoi, potresti, adesso, ora, un, una, e, di, del, a, sul pc, pc, ehi, ok, mi
not: non, mai
numbers: uno, due, tre, quattro, cinque, sei, sette, otto, nove, dieci, undici, dodici
""",
    "pt-BR": """
start: inicie, inicia, iniciar, comece, começa, começar, abra o jogo, rode, roda, rodar, jogue, joga, jogar, ligue, liga, ligar, ative, ativa, ativar, execute, lance, retome, continue
stop: pare, para, parar, encerre, encerra, encerrar, termine, terminar, feche, fecha, fechar, desligue, desliga, desligar, desative, desativar, interrompa, pause, pausar, pausa, stop
open: abra, abre, abrir, mostre, mostra, mostrar, me mostra, como está, detalhes de
on: coloque|para rodar, bota|para rodar
off: coloque|em pausa
all: tudo, todos, todos os jogos, todas, cada jogo
playtime: tempo de jogo, horas, horas de jogo, acumular horas, idle
achievements: conquistas, as conquistas, troféus, desbloqueio de conquistas, desbloquear conquistas
unlock: desbloqueie, desbloqueia, desbloquear
free: pacotes grátis, pacotes gratuitos, jogos grátis, jogos gratuitos, licenças gratuitas, grátis
slots: ao mesmo tempo, de uma vez, em paralelo, paralelos, simultaneamente, simultâneos, vagas
around: jogos, jogo, defina, coloque, ajuste, para, em, use, rode, inicie, jogue, número de, os, de
status: status, estado, como você está, o que está rodando, quanto falta, como está indo, o que está acontecendo, quanto tempo falta
reload: recarregue biblioteca, recarregar biblioteca, atualize biblioteca, atualizar biblioteca, recarregue jogos, recarrega biblioteca
fill: por favor, o, a, os, as, o jogo, jogo, meu, minha, meus, você pode, pode, poderia, agora, já, um, uma, e, de, do, no pc, pc, ei, ok, me
not: não, nunca, jamais
numbers: um, dois, três, quatro, cinco, seis, sete, oito, nove, dez, onze, doze
""",
    "nl": """
start: start, starten, begin, beginnen, speel, spelen, draai, activeer, inschakelen, aanzetten, ga verder met, hervat, open het spel
stop: stop, stoppen, beëindig, beëindigen, sluit, sluiten, uitschakelen, uitzetten, afsluiten, pauzeer, pauzeren, pauze, annuleer
open: open, openen, toon, laat zien, laat me zien, bekijk, hoe ver is, details van
on: zet|aan, schakel|in, doe|aan
off: zet|uit, schakel|uit, doe|uit, zet|stop, laat|stoppen
all: alles, alle, alle spellen, alle games, elk spel, allemaal
playtime: speeltijd, uren, uren verzamelen, speeluren, idlen
achievements: prestaties, prestatie, achievements, trofeeën, prestaties ontgrendelen
unlock: ontgrendel, ontgrendelen
free: gratis pakketten, gratis spellen, gratis games, gratis licenties, gratis
slots: tegelijk, tegelijkertijd, parallel, gelijktijdig, plaatsen, slots
around: spellen, spel, games, game, zet, stel, op, in, gebruik, start, speel, aantal, laat, draaien
status: status, hoe ver ben je, wat draait er, wat loopt er, hoe lang nog, hoe gaat het, wat doe je, hoe staat het ervoor
reload: bibliotheek opnieuw laden, laad bibliotheek opnieuw, bibliotheek vernieuwen, vernieuw bibliotheek, spellen opnieuw laden, ververs bibliotheek
fill: alsjeblieft, alstublieft, de, het, een, het spel, spel, de game, game, mijn, kun je, kan je, zou je, nu, even, maar, voor mij, en, op de pc, pc, hé, ok, oké, van, met
not: niet, geen, nooit
numbers: een, twee, drie, vier, vijf, zes, zeven, acht, negen, tien, elf, twaalf
""",
    "pl": """
start: uruchom, uruchomić, włącz, włączyć, zacznij, zacząć, graj w, zagraj w, graj, rozpocznij, rozpocząć, startuj, start, odpal, wznów
stop: zatrzymaj, zatrzymać, wyłącz, wyłączyć, zakończ, zakończyć, stop, przerwij, przerwać, zamknij, zamknąć, wstrzymaj, pauza, skończ
open: otwórz, otworzyć, pokaż, pokaż mi, jak daleko jest, szczegóły
all: wszystko, wszystkie, wszystkie gry, wszystkich, każdą grę, całość
playtime: czas gry, czas w grze, godziny, nabijanie godzin, zbieranie godzin, idle
achievements: osiągnięcia, osiągnięć, osiągnięcie, trofea, odblokowywanie osiągnięć
unlock: odblokuj, odblokować
free: darmowe pakiety, darmowe gry, darmowych pakietów, bezpłatne pakiety, bezpłatne gry, darmowe licencje, darmowe
slots: naraz, jednocześnie, równocześnie, równolegle, miejsc, miejsca, sloty, slotów
around: gier, gry, gra, ustaw, na, zmień, użyj, uruchom, włącz, graj w, liczbę, liczba
status: status, stan, co działa, co jest uruchomione, jak daleko jesteś, ile jeszcze, jak idzie, co robisz, ile zostało
reload: odśwież bibliotekę, wczytaj bibliotekę ponownie, przeładuj bibliotekę, załaduj bibliotekę ponownie, odśwież gry, zaktualizuj bibliotekę
fill: proszę, teraz, grę, gra, gry, w grę, moją, moje, możesz, czy możesz, mi, dla mnie, i, na pc, na komputerze, pc, hej, ok, już, w, zbieranie
not: nie, nigdy
numbers: jeden, dwa, trzy, cztery, pięć, sześć, siedem, osiem, dziewięć, dziesięć, jedenaście, dwanaście
""",
    "ru": """
start: запусти, запустить, запускай, включи, включить, начни, начать, играй в, поиграй в, играть в, старт, стартуй, открой игру, продолжи, возобнови
stop: останови, остановить, стоп, выключи, выключить, закончи, закончить, заверши, завершить, закрой, закрыть, прекрати, прекратить, прерви, поставь на паузу, пауза, хватит
open: открой, открыть, покажи, покажи мне, показать, подробности
on: поставь|запускаться
off: поставь|на паузу
all: всё, все, все игры, всех, каждую игру, всё сразу, вообще всё
playtime: игровое время, время в игре, время игры, часы, накрутку часов, набор часов, сбор часов
achievements: достижения, достижений, ачивки, трофеи, открытие достижений
unlock: открой, открыть, разблокируй, разблокировать
free: бесплатные пакеты, бесплатные игры, бесплатных пакетов, бесплатные лицензии, бесплатные, халяву
slots: одновременно, сразу, параллельно, за раз, мест, слотов, слоты
around: игр, игры, игру, поставь, установи, на, сделай, запусти, включи, количество, число
status: статус, состояние, что запущено, что работает, как дела, сколько осталось, как далеко, что делаешь, как идёт, сколько ещё
reload: обнови библиотеку, перезагрузи библиотеку, загрузи библиотеку заново, обновить библиотеку, обнови игры, перезагрузить библиотеку
fill: пожалуйста, сейчас, игру, игра, мою, мои, мне, можешь, ты можешь, можно, и, на пк, на компьютере, пк, эй, ок, давай, а, ну, в, сбор
not: не, никогда
numbers: один, два, три, четыре, пять, шесть, семь, восемь, девять, десять, одиннадцать, двенадцать
""",
    "uk": """
start: запусти, запустити, запускай, увімкни, увімкнути, ввімкни, почни, почати, грай у, грай в, пограй у, грати в, старт, стартуй, продовж, віднови
stop: зупини, зупинити, стоп, вимкни, вимкнути, закінчи, закінчити, заверши, завершити, закрий, закрити, припини, припинити, перерви, постав на паузу, пауза, досить
open: відкрий, відкрити, покажи, покажи мені, показати, подробиці
off: постав|на паузу
all: все, усе, всі, усі, всі ігри, усі ігри, кожну гру, все одразу
playtime: ігровий час, час у грі, час гри, години, набір годин, збір годин
achievements: досягнення, досягнень, ачівки, трофеї, відкриття досягнень
unlock: відкрий, відкрити, розблокуй, розблокувати
free: безкоштовні пакети, безкоштовні ігри, безкоштовних пакетів, безкоштовні ліцензії, безкоштовні
slots: одночасно, одразу, відразу, паралельно, за раз, місць, слотів, слоти
around: ігор, ігри, гру, постав, встанови, на, зроби, запусти, увімкни, кількість, число
status: статус, стан, що запущено, що працює, як справи, скільки залишилося, як далеко, що робиш, як іде, скільки ще
reload: онови бібліотеку, перезавантаж бібліотеку, завантаж бібліотеку знову, оновити бібліотеку, онови ігри, перезавантажити бібліотеку
fill: будь ласка, зараз, гру, гра, мою, мої, мені, можеш, ти можеш, можна, і, та, на пк, на комп'ютері, пк, гей, ок, давай, а, ну, у, в, збір
not: не, ніколи
numbers: один, два, три, чотири, п'ять, шість, сім, вісім, дев'ять, десять, одинадцять, дванадцять
""",
    "tr": """
start: başlat, başla, başlatır mısın, çalıştır, oyna, aç oyunu, devam et, devam ettir, başlatsana
stop: durdur, dur, durdurur musun, kapat, bitir, sonlandır, duraklat, kes, stop, iptal et
open: aç, göster, bana göster, ne durumda, ayrıntıları
all: hepsini, her şeyi, tümünü, bütün oyunları, tüm oyunları, her şey, hepsi, tamamını
playtime: oyun süresi, oyun süresini, oyun zamanı, saatleri, saat, saat kasmayı, saat toplamayı, saat kasma
achievements: başarımlar, başarımları, başarım, kupaları, başarım açmayı
unlock: aç, kilidini aç
free: ücretsiz paketler, ücretsiz paketleri, ücretsiz oyunlar, ücretsiz oyunları, bedava oyunları, bedava paketleri, ücretsiz
slots: aynı anda, birden, paralel, eş zamanlı, yuva
around: oyun, oyunu, ayarla, yap, olsun, kullan, çalıştır, başlat, oyna, sayısını, sayısı
status: durum, durum ne, ne çalışıyor, ne kadar kaldı, nasıl gidiyor, ne yapıyorsun, neler oluyor
reload: kitaplığı yenile, kütüphaneyi yenile, kitaplığı yeniden yükle, kütüphaneyi yeniden yükle, oyunları yenile, kütüphaneyi güncelle
fill: lütfen, şimdi, oyununu, oyunu, oyun, benim, bana, bir, ve, hadi, pc, bilgisayarda, hey, tamam, hemen, toplamayı
not: değil, başlatma, durdurma, asla, sakın
numbers: bir, iki, üç, dört, beş, altı, yedi, sekiz, dokuz, on, on bir, on iki
""",
    "ja": """
start: 開始, 開始して, 開始する, を開始, 始めて, 始める, スタート, スタートして, 起動, 起動して, 起動する, 再生, プレイして, プレイ, 動かして, オンにして, つけて, 再開して, 再開
stop: 停止, 停止して, 停止する, 止めて, 止める, やめて, ストップ, ストップして, 終了, 終了して, 終了する, オフにして, 消して, 閉じて, 中止, 中止して, 一時停止, 一時停止して
open: 開いて, 開く, 見せて, 表示, 表示して, の詳細
all: 全部, すべて, 全て, 全ゲーム, すべてのゲーム, 全てのゲーム, 全部のゲーム, みんな
playtime: プレイ時間, 時間稼ぎ, 時間, プレイタイム, アイドル
achievements: 実績, 実績解除, トロフィー, 実績の解除
unlock: 解除, 解除して, 解除する
free: 無料パッケージ, 無料ゲーム, 無料のゲーム, 無料のパッケージ, 無料
slots: 同時に, 同時, 並行して, 並行, 一度に
around: 本, 個, つ, ゲーム, に, を, で, して, 設定, 設定して, 変更, 変更して, 起動, 起動して, プレイ, 実行, 数, の
status: 状態, ステータス, 今どう, 何が動いてる, 何が動いている, あとどれくらい, 進み具合, 状況, どこまで進んだ, 調子はどう
reload: ライブラリを再読み込み, ライブラリを更新, ライブラリ再読み込み, ライブラリ更新, ゲームを再読み込み, ライブラリを再読み込みして, ライブラリを更新して
fill: お願い, お願いします, ください, 今すぐ, ゲームの, というゲーム, ゲーム, を, は, が, の, ね, よ, で, パソコンの, pcの, ねえ, オーケー, 収集
not: しないで, ないで, しない
numbers: 一, 二, 三, 四, 五, 六, 七, 八, 九, 十, 十一, 十二
""",
    "zh-CN": """
start: 启动, 开始, 打开游戏, 运行, 玩, 开启, 继续, 开始玩, 挂, 挂机, 开始挂
stop: 停止, 停下, 停, 停掉, 关闭, 关掉, 结束, 暂停, 退出, 终止, 取消, 别玩
open: 打开, 显示, 查看, 看看, 看一下
on: 把|打开, 把|启动, 把|开启
off: 把|关掉, 把|关闭, 把|停掉, 把|停止
all: 全部, 所有, 所有游戏, 全部游戏, 一切, 所有的游戏, 全都, 都
playtime: 游戏时间, 时长, 游戏时长, 挂时长, 刷时长, 时间
achievements: 成就, 解锁成就, 奖杯, 成就解锁
unlock: 解锁
free: 免费包, 免费游戏, 免费礼包, 免费游戏包, 免费许可, 免费
slots: 同时, 并行, 一起, 一次, 位置
around: 个, 款, 游戏, 设为, 设置, 设置为, 设成, 改成, 改为, 运行, 启动, 开始, 玩, 挂, 数量, 到, 的, 把
status: 状态, 现在怎么样, 什么在运行, 在运行什么, 还要多久, 进度, 进度如何, 情况怎么样, 怎么样了, 还有多久
reload: 重新加载游戏库, 刷新游戏库, 更新游戏库, 重新载入游戏库, 刷新库, 重新加载库, 刷新游戏
fill: 请, 请帮我, 帮我, 现在, 游戏, 我的, 一下, 吧, 的, 在电脑上, 电脑上, 把, 给我, 你好, 可以, 能不能, 了
not: 不要, 别, 不
numbers: 一, 二, 三, 四, 五, 六, 七, 八, 九, 十, 十一, 十二
""",
    "zh-TW": """
start: 啟動, 開始, 打開遊戲, 執行, 玩, 開啟, 繼續, 開始玩, 掛, 掛機, 開始掛
stop: 停止, 停下, 停, 停掉, 關閉, 關掉, 結束, 暫停, 退出, 終止, 取消, 別玩
open: 打開, 顯示, 查看, 看看, 看一下
on: 把|打開, 把|啟動, 把|開啟
off: 把|關掉, 把|關閉, 把|停掉, 把|停止
all: 全部, 所有, 所有遊戲, 全部遊戲, 一切, 所有的遊戲, 全都, 都
playtime: 遊戲時間, 時數, 遊戲時數, 掛時數, 刷時數, 時間, 遊玩時間
achievements: 成就, 解鎖成就, 獎盃, 成就解鎖
unlock: 解鎖
free: 免費包, 免費遊戲, 免費套件, 免費禮包, 免費授權, 免費
slots: 同時, 並行, 一起, 一次, 位置
around: 個, 款, 遊戲, 設為, 設定, 設定為, 設成, 改成, 改為, 執行, 啟動, 開始, 玩, 掛, 數量, 到, 的, 把
status: 狀態, 現在怎麼樣, 什麼在執行, 在執行什麼, 還要多久, 進度, 進度如何, 情況怎麼樣, 怎麼樣了, 還有多久
reload: 重新載入遊戲庫, 重新整理遊戲庫, 更新遊戲庫, 重新載入收藏庫, 重新整理收藏庫, 更新收藏庫, 重新載入遊戲
fill: 請, 請幫我, 幫我, 現在, 遊戲, 我的, 一下, 吧, 的, 在電腦上, 電腦上, 把, 給我, 你好, 可以, 能不能, 了
not: 不要, 別, 不
numbers: 一, 二, 三, 四, 五, 六, 七, 八, 九, 十, 十一, 十二
""",
    "ko": """
start: 시작, 시작해, 시작해 줘, 시작해줘, 시작하기, 실행, 실행해, 실행해 줘, 실행해줘, 켜, 켜 줘, 켜줘, 플레이해 줘, 플레이해줘, 플레이, 돌려 줘, 돌려줘, 계속해 줘, 계속해줘, 스타트
stop: 중지, 중지해, 중지해 줘, 중지해줘, 정지, 정지해 줘, 정지해줘, 멈춰, 멈춰 줘, 멈춰줘, 종료, 종료해, 종료해 줘, 종료해줘, 꺼, 꺼 줘, 꺼줘, 그만, 그만해, 스톱, 중단, 중단해 줘, 중단해줘, 닫아 줘, 닫아줘, 일시정지
open: 열어, 열어 줘, 열어줘, 보여 줘, 보여줘, 표시해 줘, 표시해줘
all: 모두, 전부, 다, 모든 게임, 모든 것, 모든 걸, 전체, 전부 다
playtime: 플레이 시간, 플레이시간, 플레이타임, 게임 시간, 시간 쌓기, 시간
achievements: 도전 과제, 도전과제, 업적, 트로피, 도전 과제 해제
unlock: 해제, 해제해 줘, 해제해줘, 달성해 줘
free: 무료 패키지, 무료 게임, 무료 라이선스, 무료
slots: 동시에, 동시, 한꺼번에, 한 번에, 병렬로, 병렬, 자리
around: 개, 게임, 를, 을, 로, 으로, 의, 씩, 설정, 설정해 줘, 설정해줘, 바꿔 줘, 바꿔줘, 실행, 실행해 줘, 실행해줘, 돌려 줘, 돌려줘, 해 줘, 해줘, 플레이, 수
status: 상태, 지금 어때, 뭐가 실행 중이야, 뭐가 돌아가, 얼마나 남았어, 진행 상황, 어떻게 돼 가, 현황
reload: 라이브러리 새로 고침, 라이브러리 새로고침, 라이브러리 다시 불러오기, 라이브러리 다시 불러와, 라이브러리 새로고침해 줘, 라이브러리 새로고침해줘, 라이브러리 업데이트
fill: 제발, 지금, 게임, 이 게임, 내, 좀, 를, 을, 은, 는, 이, 가, 의, 컴퓨터에서, pc에서, 저기, 오케이, 바로, 모으기
not: 하지 마, 하지마, 말고
numbers: 하나, 둘, 셋, 넷, 다섯, 여섯, 일곱, 여덟, 아홉, 열, 열하나, 열둘
""",
    "ar": """
start: ابدأ, ابدا, شغل, شغّل, تشغيل, بدء, العب, افتح لعبة, تابع, استأنف, فعل, فعّل, ابدأ تشغيل, قم بتشغيل
stop: أوقف, اوقف, توقف, إيقاف, وقف, أنه, أنهِ, إنهاء, أغلق, اغلق, إغلاق, عطل, عطّل, أوقف تشغيل, قم بإيقاف, ستوب, إيقاف مؤقت
open: افتح, اعرض, أظهر, أرني, عرض, تفاصيل
all: كل شيء, كل شي, الكل, جميع الألعاب, كل الألعاب, كلها, جميعها
playtime: وقت اللعب, الساعات, ساعات اللعب, جمع الساعات, الوقت
achievements: الإنجازات, إنجازات, الجوائز, فتح الإنجازات, الانجازات
unlock: افتح, فتح
free: الحزم المجانية, الألعاب المجانية, حزم مجانية, ألعاب مجانية, التراخيص المجانية, المجانية
slots: في وقت واحد, في نفس الوقت, معا, معًا, بالتوازي, دفعة واحدة, خانات
around: ألعاب, لعبة, الألعاب, اضبط, اجعل, على, إلى, شغل, استخدم, عدد
status: الحالة, ما الحالة, ماذا يعمل الآن, ما الذي يعمل, كم بقي, كم تبقى, كيف الوضع, ما الوضع, كيف الحال
reload: أعد تحميل المكتبة, حدث المكتبة, تحديث المكتبة, إعادة تحميل المكتبة, أعد تحميل الألعاب
fill: من فضلك, لو سمحت, رجاء, الآن, لعبة, اللعبة, لي, هل يمكنك, و, على الحاسوب, على الكمبيوتر, الحاسوب, يا, حسنا, جمع
not: لا, ليس, عدم
numbers: واحد, اثنان, ثلاث, أربع, خمس, ست, سبع, ثماني, تسع, عشر, أحد عشر, اثنا عشر
""",
    "hi": """
start: शुरू करो, शुरू करें, शुरू कर दो, शुरू, चालू करो, चालू करें, चालू कर दो, चालू, चलाओ, चलाएँ, चलाएं, चला दो, खेलो, स्टार्ट करो, स्टार्ट करें, स्टार्ट, प्ले करो, जारी रखो
stop: रोको, रोकें, रोक दो, बंद करो, बंद करें, बंद कर दो, बंद, खत्म करो, खत्म करें, समाप्त करो, स्टॉप, स्टॉप करो, रुको, पॉज़ करो
open: खोलो, खोलें, दिखाओ, दिखाएँ, दिखाएं, मुझे दिखाओ
all: सब कुछ, सब, सभी, सभी गेम, सारे गेम, सब गेम, सारा, पूरा
playtime: खेल का समय, खेलने का समय, प्लेटाइम, प्ले टाइम, घंटे, समय, घंटे जमा करना
achievements: उपलब्धियाँ, उपलब्धियां, उपलब्धि, अचीवमेंट, अचीवमेंट्स, ट्रॉफी
unlock: अनलॉक करो, अनलॉक करें, अनलॉक
free: मुफ़्त पैकेज, मुफ्त पैकेज, फ्री पैकेज, मुफ़्त गेम, मुफ्त गेम, फ्री गेम, मुफ़्त, मुफ्त
slots: एक साथ, साथ में, साथ साथ, समानांतर, स्लॉट
around: गेम, खेल, को, पर, सेट करो, सेट करें, रखो, करो, करें, चलाओ, चलाएँ, चलाएं, की संख्या
status: स्थिति, स्टेटस, क्या चल रहा है, कितना समय बाकी है, कितना बाकी है, कैसा चल रहा है, क्या हाल है
reload: लाइब्रेरी फिर से लोड करो, लाइब्रेरी फिर से लोड करें, लाइब्रेरी रीलोड करो, लाइब्रेरी रीफ्रेश करो, लाइब्रेरी अपडेट करो, लाइब्रेरी अपडेट करें
fill: कृपया, प्लीज़, प्लीज, अभी, गेम, खेल, मेरा, मेरे, मेरी, को, का, की, के, ज़रा, जरा, और, पीसी पर, कंप्यूटर पर, अरे, ठीक है, जमा करना
not: मत, नहीं, ना
numbers: एक, दो, तीन, चार, पाँच, छह, सात, आठ, नौ, दस, ग्यारह, बारह
""",
    "id": """
start: mulai, mulailah, jalankan, mainkan, luncurkan, nyalakan, aktifkan, hidupkan, lanjutkan, idle
stop: hentikan, stop, berhenti, matikan, akhiri, tutup, jeda, nonaktifkan, batalkan
open: tampilkan, buka, lihat, tunjukkan, perlihatkan, ceritakan tentang, detail
all: semuanya, semua, semua game, seluruhnya, setiap game
playtime: waktu bermain, waktu main, jam bermain, jam main, idling
achievements: pencapaian, achievement, achievements, trofi, prestasi
unlock: buka pencapaian, bukakan, membuka
free: paket gratis, game gratis, free packages, gratisan, lisensi gratis, klaim
slots: sekaligus, bersamaan, pada saat yang sama, paralel, serentak, tempat
around: game, atur, setel, ke, jadi, menjadi, ubah, pakai, jalankan, mulai, mainkan, jumlah, buat
status: status, apa yang berjalan, apa yang sedang berjalan, berapa lama, berapa lama lagi, sejauh mana, sudah sampai mana, bagaimana kemajuannya, masih berapa lama
reload: muat ulang pustaka, segarkan pustaka, muat ulang game, perbarui pustaka, muat ulang library
fill: tolong, hei, hai, oke, ok, sekarang, game, permainan, gameku, dong, ya, coba, bisa, bisakah kamu, untukku, saja, dan, pc, di pc, itu, yang, dengan, kumpulkan
not: jangan, tidak, bukan, tak
numbers: satu, dua, tiga, empat, lima, enam, tujuh, delapan, sembilan, sepuluh, sebelas, dua belas
""",
    "vi": """
start: chạy, bắt đầu, khởi động, khởi chạy, cho chạy, bật, treo, chạy tiếp, tiếp tục, chơi
stop: dừng, dừng lại, ngừng, ngừng lại, ngưng, tắt, kết thúc, tạm dừng, hủy, đóng, thoát
open: cho xem, cho tôi xem, xem, mở, mở trang, hiện, chi tiết của, thông tin về, đến đâu rồi, tới đâu rồi
on: cho|chạy, để|chạy
off: cho|dừng, cho|dừng lại, cho|nghỉ, để|nghỉ
all: tất cả, mọi thứ, hết, toàn bộ, tất cả game, mọi game, tất cả các game, tất cả mọi thứ
playtime: thời gian chơi, giờ chơi, số giờ, treo giờ, gom giờ, cày giờ, tính giờ, việc treo
achievements: thành tựu, mở khóa, các thành tựu, mở khóa thành tựu, việc mở khóa, danh hiệu
unlock: mở khóa
free: gói miễn phí, game miễn phí, các gói miễn phí, đồ miễn phí, giấy phép miễn phí, nhận gói miễn phí, nhận game miễn phí, miễn phí
slots: cùng lúc, cùng một lúc, đồng thời, song song, chỗ
around: game, trò chơi, trò, đặt, thành, đổi, dùng, chạy, bắt đầu, cho, để, số, số game, treo, lên, xuống
status: trạng thái, tình hình, đang chạy gì, cái gì đang chạy, có gì đang chạy, đến đâu rồi, tới đâu rồi, bao lâu nữa, còn bao lâu, còn bao lâu nữa, khi nào xong, thế nào rồi
reload: tải lại thư viện, làm mới thư viện, cập nhật thư viện, tải lại game, tải lại các game, tải lại game của tôi
fill: làm ơn, vui lòng, này, ê, ok, được rồi, bây giờ, ngay, ngay bây giờ, đi, nhé, nha, giúp, giúp tôi, hãy, bạn, bạn có thể, cho tôi, trò chơi, trò, game, của tôi, và, với, pc, trên pc, máy tính, trên máy tính, nó, cái, các
not: không, không bao giờ, đừng dừng, đừng ngừng, khoan
numbers: một, hai, ba, bốn, năm, sáu, bảy, tám, chín, mười, mười một, mười hai
""",
    "th": """
start: เริ่ม, เริ่มต้น, เปิด, รัน, เล่น, สตาร์ท, สตาร์ต, ทำต่อ, เล่นต่อ, ปั่น, ปั่นเวลา, เปิดใช้
stop: หยุด, หยุดเล่น, หยุดพัก, เลิก, ปิด, จบ, พัก, ยกเลิก, ออกจาก, ดับ
open: แสดง, ขอดู, ดู, โชว์, เปิดดู, บอกเรื่อง, เล่าเรื่อง, รายละเอียดของ, รายละเอียด, ข้อมูลของ
on: ให้|เริ่ม, ให้|รัน, เอา|ขึ้นมา
off: ให้|หยุด, ให้|พัก, เอา|ลง
all: ทุกอย่าง, ทั้งหมด, ทุกเกม, เกมทั้งหมด, ทุกตัว, ให้หมด
playtime: เวลาเล่น, เวลาเล่นเกม, ชั่วโมงเล่น, ชั่วโมง, การปั่นเวลา, ปั่นชั่วโมง, เก็บชั่วโมง, สะสมชั่วโมง
achievements: รางวัลความสำเร็จ, ความสำเร็จ, รางวัล, ถ้วยรางวัล, ถ้วย, อะชีฟเมนต์, การปลดล็อก, ปลดล็อกรางวัล
unlock: ปลดล็อก, ปลดล็อค, ปลด
free: แพ็กเกจฟรี, แพคเกจฟรี, เกมฟรี, ของฟรี, ฟรีแพ็กเกจ, ไลเซนส์ฟรี, รับของฟรี, รับเกมฟรี
slots: พร้อมกัน, พร้อม ๆ กัน, ในเวลาเดียวกัน, ขนานกัน, ช่อง, ที่
around: เกม, ตั้ง, ตั้งเป็น, เป็น, เปลี่ยน, เปลี่ยนเป็น, ใช้, รัน, เริ่ม, เล่น, ให้, จำนวน, จำนวนเกม, ปั่น, ปั่นเวลา
status: สถานะ, อีกนานไหม, อีกนานแค่ไหน, อีกนานเท่าไร, นานแค่ไหน, อะไรรันอยู่, มีอะไรรันอยู่, เกมอะไรรันอยู่, ถึงไหนแล้ว, ไปถึงไหนแล้ว, เป็นยังไงบ้าง, เหลืออีกเท่าไร, เสร็จเมื่อไร, เมื่อไรจะเสร็จ
reload: โหลดคลังใหม่, รีเฟรชคลัง, อัปเดตคลัง, โหลดคลัง, โหลดเกมใหม่, โหลดเกมของฉันใหม่, โหลดคลังเกมใหม่
fill: ช่วย, หน่อย, ที, นะ, ครับ, ค่ะ, คะ, จ้ะ, เฮ้, โอเค, ตอนนี้, เลย, เดี๋ยวนี้, เกม, ของฉัน, ของผม, ให้ฉัน, ให้ผม, ให้หน่อย, แค่, และ, กับ, พีซี, บนพีซี, คอม, มัน, ด้วย, เก็บ, สะสม, โปรด, กรุณา
not: ไม่, อย่า, ไม่ต้อง, ห้าม, อย่าเพิ่ง
numbers: หนึ่ง, สอง, สาม, สี่, ห้า, หก, เจ็ด, แปด, เก้า, สิบ, สิบเอ็ด, สิบสอง
""",
    "bn": """
start: শুরু, শুরু করো, শুরু করুন, শুরু কর, চালু, চালু করো, চালু করুন, চালু কর, চালাও, চালান, চালা, চালিয়ে দাও, চালিয়ে দিন, চালু করে দাও, ছাড়ো, আবার শুরু করো, আবার চালু করো, স্টার্ট, স্টার্ট করো, আইডল করো
stop: থামাও, থামান, থামা, থামিয়ে দাও, থামিয়ে দিন, বন্ধ, বন্ধ করো, বন্ধ করুন, বন্ধ কর, বন্ধ করে দাও, শেষ করো, শেষ করুন, বিরতি দাও, বিরতি দিন, বাতিল করো, স্টপ, স্টপ করো
open: দেখাও, দেখান, দেখা, খোলো, খুলুন, খোল, আমাকে দেখাও, সম্পর্কে বলো, সম্পর্কে বলুন, বিবরণ, কতদূর, ওপেন করো
all: সব, সবকিছু, সব কিছু, সবগুলো, সব গেম, প্রতিটি গেম, সমস্ত, সমস্ত গেম, পুরোটা
playtime: খেলার সময়, খেলার ঘণ্টা, প্লেটাইম, প্লে টাইম, ঘণ্টা জমানো, সময় জমানো, আইডল, আইডলিং
achievements: অ্যাচিভমেন্ট, অ্যাচিভমেন্টগুলো, এচিভমেন্ট, অর্জন, ট্রফি, ট্রফিগুলো, অ্যাচিভমেন্ট আনলক
unlock: আনলক, আনলক করো, আনলক করুন, আনলক কর, খুলে দাও
free: ফ্রি প্যাকেজ, ফ্রি প্যাকেজগুলো, ফ্রি গেম, বিনামূল্যের গেম, বিনামূল্যের প্যাকেজ, ফ্রি জিনিস, ফ্রি লাইসেন্স
slots: একসঙ্গে, একসাথে, একই সঙ্গে, একই সাথে, একই সময়ে, পাশাপাশি, স্লট, জায়গা
around: গেম, গেমস, টি, টা, খানা, করো, করুন, কর, ঠিক করো, সেট করো, বদলে, ব্যবহার করো, চালাও, চালান, শুরু করো, চালু করো, খেলো, সংখ্যা, গেমের সংখ্যা
status: অবস্থা, স্ট্যাটাস, কী চলছে, কি চলছে, এখন কী চলছে, এখন কি চলছে, কতদূর, কত দূর, কতদূর হলো, আর কতক্ষণ, আর কতক্ষণ লাগবে, কতক্ষণ লাগবে, আর কত সময়, কত বাকি, কখন শেষ হবে, কী খবর, কি খবর, কেমন চলছে
reload: লাইব্রেরি আবার লোড করো, লাইব্রেরি আবার লোড করুন, লাইব্রেরি রিফ্রেশ করো, লাইব্রেরি রিফ্রেশ করুন, লাইব্রেরি আপডেট করো, লাইব্রেরি রিলোড করো, লাইব্রেরি রিলোড, গেম আবার লোড করো, আমার গেম আবার লোড করো, গেমগুলো রিফ্রেশ করো
fill: দয়া করে, প্লিজ, একটু, এই, হ্যালো, শোনো, ওকে, ঠিক আছে, আচ্ছা, এখন, এখনই, গেম, গেমটি, গেমটা, আমার, আমাকে, আমার জন্য, তুমি কি, আপনি কি, পারবে, পারবেন, তো, শুধু, একটি, একটা, আর, ও, এবং, এর, পিসি, পিসিতে, কম্পিউটার, কম্পিউটারে, এটা, এটি, ওটা, দিয়ে, নিয়ে, দাও, দিন
not: না, কোরো না, করো না, করবেন না, করবে না, কখনও না, কখনো না
numbers: এক, দুই, তিন, চার, পাঁচ, ছয়, সাত, আট, নয়, দশ, এগারো, বারো
""",
    "ur": """
start: شروع کرو, شروع کر دو, شروع کریں, شروع, چلاؤ, چلا دو, چلائیں, چالو کرو, چالو کر دو, آن کرو, آن کر دو, لگا دو, جاری رکھو, جاری رکھیں, کھیلو, اسٹارٹ کرو, اسٹارٹ کر دو, اسٹارٹ, آئیڈل کرو
stop: روکو, روک دو, روکیں, روک دیں, بند کرو, بند کر دو, بند کریں, ختم کرو, ختم کر دو, آف کرو, آف کر دو, وقفہ دو, منسوخ کرو, اسٹاپ کرو, اسٹاپ
open: دکھاؤ, دکھا دو, دکھائیں, کھولو, کھول دو, کھولیں, کے بارے میں بتاؤ, کی تفصیل, کہاں تک پہنچی, کہاں تک پہنچا
all: سب کچھ, سب, تمام, ساری, سارے, تمام گیمز, سب گیمز, ساری گیمز, ہر گیم, سبھی
playtime: کھیل کا وقت, کھیلنے کا وقت, کھیل کے وقت, پلے ٹائم, گھنٹے, آئیڈلنگ, آئیڈل, گھنٹے جمع کرنا, وقت جمع کرنا
achievements: اچیومنٹس, اچیومنٹ, اچیومینٹس, ٹرافیاں, ٹرافی, کامیابیاں, اچیومنٹس ان لاک کرنا, ان لاک کرنا
unlock: ان لاک کرو, ان لاک کر دو, ان لاک کریں, ان لاک, انلاک
free: مفت پیکیج, مفت پیکج, مفت پیکیجز, فری پیکیج, فری پیکجز, مفت گیمز, فری گیمز, مفت چیزیں, مفت لائسنس, مفت لینا, مفت
slots: ایک ساتھ, ایک وقت میں, ایک ہی وقت میں, بیک وقت, اکٹھی, اکٹھے, جگہیں, سلاٹس
around: گیمز, گیم, تعداد, مقرر کرو, سیٹ کرو, کر دو, کرو, کریں, بدلو, بدل دو, استعمال کرو, چلاؤ, چلا دو, شروع کرو, رکھو, آئیڈل
status: اور کتنی دیر, کتنی دیر, کتنی دیر اور, کتنا وقت باقی ہے, کتنا باقی ہے, کیا چل رہا ہے, ابھی کیا چل رہا ہے, کیا ہو رہا ہے, کیا حال ہے, کہاں تک پہنچے, حالت, صورتحال, اسٹیٹس, کب ختم ہو گا, کب مکمل ہو گا
reload: لائبریری دوبارہ لوڈ کرو, لائبریری پھر لوڈ کرو, لائبریری ری لوڈ کرو, لائبریری تازہ کرو, لائبریری ریفریش کرو, لائبریری اپ ڈیٹ کرو, گیمز دوبارہ لوڈ کرو, میری گیمز دوبارہ لوڈ کرو, گیمز پھر لوڈ کرو
fill: پلیز, براہ کرم, مہربانی, ذرا, اوکے, اچھا, ٹھیک ہے, سنو, ارے, ابھی, اب, کو, کا, کی, کے, یہ, وہ, والی, گیم, میری, میرے, میرا, مجھے, کیا آپ, کیا تم, سکتے ہو, سکتے ہیں, بس, اور, پی سی, پی سی پر, کمپیوٹر, کمپیوٹر پر, پر, سے, جی
not: نہیں, نہ, مت, کبھی نہیں, نا
numbers: ایک, دو, تین, چار, پانچ, چھ, سات, آٹھ, نو, دس, گیارہ, بارہ
""",
    "bar": """
start: start, starte, starten, startn, beginne, beginnen, ofanga, fang an, fang o, idle, idl, idln, spiel, spui, schalte ein, einschalten, eischoitn, mach an, mach o, los, auf gehts, pack mas
stop: stop, stopp, hoit o, hoid o, hoitn, mach zua, stoppe, stoppen, stoppn, beende, beenden, halte an, pausiere, pause, ausschalten, ausschoitn, schluss, schluss jetz, aufhörn, hör auf, basta, aus is
open: öffne, öffnen, zeige, zeig, zeig mir, zoag, zoag ma, zoagn, aufmacha, mach auf, wie weit ist, wia weit is, schau, schaug
on: schalte|ein, schalte|an, mach|an, schoit|ei, schoit|o, mach|o
off: schalte|aus, mach|aus, schoit|aus, hoit|o, mach|zua
all: alles, alle, alle spiele, ois, olle, olle spui, des ganze glump, de ganze blosn
playtime: spielzeit, spielzeiten, spuizeit, stunden, stund, idlen, idln, stunden sammeln, stund sammln
achievements: erfolge, erfolg, achievements, achievement, trophäen, erfoig, erfoige, freischalten, freischoitn
unlock: freischalten, freischoitn, schalte frei, schoit frei
free: gratis pakete, gratispakete, gratis spiele, gratisspiele, gratis spui, kostenlose spiele, kostnlose spui, freispui, geschenkte spiele, gschenkte spui
slots: gleichzeitig, auf einmal, auf oamoi, parallel, nebeneinander, nebnanand, plätze, plätz
around: spiele, spiel, spui, setze, setz, auf, ändere, änder, nimm, starte, start, mach, lass, lasse, lass laffa, laffa, anzahl, ozoi
status: status, was läuft, wos lafft, was läuft gerade, wos lafft grod, wos laaft, wos laaft grod, wie weit, wia weit, wie lange noch, wia lang no, wie lange, wia lang, wie stehts, wia schaugts aus, wia schauts aus, wos is los, wia gehts
reload: bibliothek neu laden, bibliothek nei ladn, lade bibliothek neu, lad bibliothek nei, spiele neu laden, spui nei ladn, bibliothek aktualisieren, bibliothek auffrischn
fill: bitte, bittschön, bittsche, hey, he, ok, okay, jetzt, jetz, das, des, den, die, de, der, da, das spiel, des spui, spiel, spui, mein, mei, meine, kannst du, kannst, könntest du, kanntst, mir, ma, mal, moi, a moi, ein, eine, a, an, und, pc, am pc, es, mit, mid, dua, gfälligst, gell, oida
not: nicht, ned, net, nie, nia, kein, koa
numbers: eins|oans, zwei|zwoa, drei, vier|viere, fünf|fünfe, sechs|sechse, sieben|siebne, acht|achte, neun|neine, zehn|zehne, elf|elfe, zwölf|zwölfe
""",
    "nds": """
start: starte, start, starten, startest, beginne, beginnen, spiele, spiel, spielen, anmachen, einschalten, anschalten, fang an mit, leg los mit, idle, idlen, lass laufen, weiter mit, setze fort, speel, speelen, spelen, anmaken, inschalten, fang an, legg los, legg los mit, laat lopen, lat lopen, maak wieder mit, mak wieder mit, wieder mit
stop: stopp, stoppe, stop, stoppen, beende, beenden, halte an, anhalten, ausmachen, ausschalten, abschalten, schließe, schließen, abbrechen, hör auf mit, schluss mit, pausiere, pause, pausieren, beenn, beennen, holl an, anhollen, utmaken, utschalten, afschalten, afbreken, höör op, höör op mit, sluss mit, maak paus, mak paus, paus
open: öffne, öffnen, zeige, zeig, zeig mir, zeige mir, anzeigen, wie weit ist, details zu, infos zu, wies, wies mi, wiesen, maak op, mak op, opmaken, wo wiet is, vertell mi wat över, kiek na
on: mach|an, mache|an, schalte|ein, schalte|an, schalt|ein, schalt|an, wirf|an, lass|laufen, fang|an, maak|an, mak|an, schalt|in, smiet|an, laat|lopen, lat|lopen
off: mach|aus, mache|aus, schalte|aus, schalt|aus, schalte|ab, halte|an, halt|an, brich|ab, hör|auf, maak|ut, mak|ut, schalt|ut, schalt|af, holl|an, breek|af, höör|op
all: alles, alle, alle spiele, sämtliche spiele, jedes spiel, das ganze, komplett alles, allens, all, all spelen, all de spelen, jeed speel, dat hele, dat ganze, kumplett allens
playtime: spielzeit, spielzeiten, stunden, stunden sammeln, idlen, idling, das idlen, spielstunden, spielzeit sammeln, speeltied, spieltied, speeltieden, stünnen, stünnen sammeln, dat idlen, tied sammeln, speelstünnen, speeltied sammeln
achievements: erfolge, erfolg, achievements, achievement, errungenschaften, trophäen, erfolge freischalten, freischalten, freeschalten, achievements freeschalten
unlock: freischalten, schalte|frei, schalt|frei, freischaltung, freeschalten, schalt|free
free: gratis pakete, gratispakete, gratis spiele, gratisspiele, kostenlose pakete, kostenlose spiele, gratis lizenzen, gratis sachen, freie pakete, gratis, gratis paketen, gratispaketen, gratis spelen, gratisspelen, gratis saken, spelen för ümsünst, paketen för ümsünst, ümsünst
slots: gleichzeitig, parallel, auf einmal, zugleich, plätze, slots, parallele, gleichzeitige, togliek, to gliek, op eenmal, op einmal, tosamen, tosammen, plätz
around: spiele, spiel, spielen, setze, setz, stelle, stell, auf, lass, laufen, nimm, mach, starte, anzahl, zahl, die, der, idle, spelen, speel, sett, op, laat, lat, lopen, maak, mak, start, tall, de
status: status, wie weit bist du, was läuft, was läuft gerade, wie lange noch, wie lange dauert es noch, wie ist der stand, stand, wie läufts, wie läuft es, wie weit ist es, was machst du, zwischenstand, wo lang noch, wo lange noch, wo lang duert dat noch, wo wiet büst du, wo wiet is dat, wat löppt, wat löppt jüst, woans löppt dat, wo löppt dat, wat maakst du, wat is los, wo steiht dat
reload: bibliothek neu laden, lade bibliothek neu, bibliothek aktualisieren, aktualisiere bibliothek, spiele neu laden, lade spiele neu, bibliothek laden, spieleliste neu laden, neu laden, bibliothek nieg laden, laad bibliothek nieg, lad bibliothek nieg, bibliothek opfrischen, frisch bibliothek op, spelen nieg laden, laad spelen nieg, speellist nieg laden, nieg laden
fill: bitte, mal, jetzt, hey, ok, okay, das, die, der, den, dem, das spiel, dem spiel, spiel, mein, meine, meinen, mir, kannst du, könntest du, würdest du, für mich, sofort, gleich, einfach, doch, und, es, pc, am pc, auf dem pc, das sammeln, sammeln, mit, von, wieder, noch, ein, eine, moin, bidde, man, nu, dat, de, dat speel, speel, mien, mi, kannst, kunnst du, för mi, foorts, gau, eenfach, un, an pc, op den pc, op pc, dat sammeln, vun, wedder, een, en, denn, du, digger
not: nicht, kein, keine, niemals, nie, nich, keen, nix
numbers: eins|een, zwei|twee, drei|dree, vier|veer, fünf|fief, sechs|söss, sieben|söven, acht, neun|negen, zehn|teihn, elf|ölven, zwölf|twölf
""",
    "gsw": """
start: starte, start, starten, startest, startisch, beginne, beginnen, aafange, fang aa, fang aa mit, fang an mit, spiele, spiel, spielen, spil, spile, anmachen, aamache, einschalten, iischalte, anschalten, aaschalte, leg los mit, leg los, los mit, idle, idlen, lass laufen, laa laufe, weiter mit, wiiter mit, setze fort, mach wiiter mit
stop: stopp, stoppe, stop, stoppen, beende, beenden, beänd, beände, halte an, anhalten, halt aa, aahalte, ausmachen, usmache, uusmache, ausschalten, usschalte, abschalten, abschalte, schließe, schließen, mach zu, mach zue, zuemache, abbrechen, abbräche, hör auf mit, hör uf mit, hör uf, schluss mit, schluss, fertig mit, pausiere, pause, pausieren
open: öffne, öffnen, mach auf, mach uf, ufmache, uftue, tue uf, zeige, zeig, zeig mir, zeig mer, zeige mir, anzeigen, aazeige, lueg, lueg aa, wie weit ist, wie wiit isch, details zu, infos zu
on: mach|an, mache|an, mach|aa, schalte|ein, schalte|an, schalt|ein, schalt|an, schalt|ii, schalt|aa, wirf|an, wirf|aa, lass|laufen, laa|laufe, fang|an, fang|aa, starte|jetzt, start|jetzt
off: mach|aus, mache|aus, mach|us, mach|uus, schalte|aus, schalt|aus, schalt|us, schalte|ab, schalt|ab, halte|an, halt|an, halt|aa, brich|ab, hör|auf, hör|uf, mach|zu, mach|zue
all: alles, alle, alli, alle spiele, alli spiel, sämtliche spiele, sämtlichi spiel, jedes spiel, das ganze, s ganze, alles zäme, alles miteinander, alles mitenand, komplett alles
playtime: spielzeit, spielziit, spielzeiten, spielziite, stunden, stunde, stunden sammeln, stunde sammle, idlen, idling, das idlen, s idlen, zeit sammeln, ziit sammle, spielstunden, spielstunde, spielzeit sammeln, spielziit sammle
achievements: erfolge, erfolg, erfölg, achievements, achievement, errungenschaften, errungeschafte, trophäen, trophäe, erfolge freischalten, erfolge freischalte, erfölg freischalte, freischalten, freischalte
unlock: freischalten, freischalte, schalte|frei, schalt|frei, freischaltung, freischaltig
free: gratis pakete, gratispakete, gratis paket, gratis spiele, gratis spiel, gratisspiele, gratisspiel, kostenlose pakete, kostenlose spiele, gratis lizenzen, gratis lizänze, gratis sachen, gratis sache, freie pakete, gratis züüg, gratis
slots: gleichzeitig, gliichziitig, parallel, auf einmal, uf eimal, uf einisch, zugleich, zuglich, mitenand, plätze, plätz, slots, parallele, gleichzeitige, gliichziitigi
around: spiele, spiel, spielen, spile, setze, setz, stelle, stell, auf, uf, lass, laa, laufen, laufe, nimm, mach, starte, start, anzahl, aazahl, zahl, die, der, de, d, idle
status: status, wie weit bist du, wie wiit bisch, wie wiit bisch du, was läuft, was lauft, was läuft gerade, was lauft grad, wie lange noch, wie lang noch, wie lang no, wie lang gaats no, wie lange dauert es noch, wie lang duurets no, wie ist der stand, wie isch de stand, stand, wie läufts, wie laufts, wie läuft es, wie lauft es, wie weit ist es, wie wiit isch es, was machst du, was machsch, was machsch du, zwischenstand, zwüschestand
reload: bibliothek neu laden, bibliothek neu lade, lade bibliothek neu, lad bibliothek neu, bibliothek aktualisieren, bibliothek aktualisiere, aktualisiere bibliothek, aktualisier bibliothek, spiele neu laden, spiel neu lade, lade spiele neu, lad spiel neu, bibliothek laden, bibliothek lade, spieleliste neu laden, spiellischte neu lade, neu laden, neu lade
fill: bitte, bitti, mal, emal, mal schnell, schnäll, jetzt, hey, he, hoi, ok, okay, das, die, der, den, dem, de, d, s, em, das spiel, dem spiel, s spiel, em spiel, spiel, mein, meine, meinen, min, mini, mis, mir, mer, kannst du, könntest du, würdest du, chasch, chasch du, chönntsch, chönntsch du, für mich, für mi, sofort, gleich, einfach, eifach, doch, und, es, pc, am pc, auf dem pc, uf em pc, das sammeln, s sammle, sammeln, sammle, mit, von, vo, wieder, wider, noch, no, ein, eine, e, en, gäll, oder
not: nicht, nöd, nid, kein, keine, kei, keis, niemals, nie
numbers: eins|eis, zwei|zwöi, drei|drü, vier|vieri, fünf|föif, sechs|sächs, sieben|sibe, acht, neun|nüün, zehn|zäh, elf|elfi, zwölf|zwölfi
""",
    "es-419": """
start: inicia, iniciar, iniciá, empieza, empezar, empezá, comienza, comenzar, comenzá, arranca, arrancar, arrancá, lanza, lanzar, lanzá, juega a, jugar a, jugá a, juega, jugá, corre, correr, activa, activar, activá, enciende, encender, prende, prender, prendé, pon, poné, reanuda, ejecuta, ejecutá, abre el juego, abrí el juego
stop: para, parar, pará, detén, detener, deten, detené, termina, terminar, terminá, cierra, cerrar, cerrá, desactiva, desactivar, desactivá, apaga, apagar, apagá, pausa, pausar, pausá, stop, quita, quitá
open: abre, abrir, abrí, muestra, muéstrame, mostrar, mostrame, mostrá, enséñame, cómo va, detalles de
on: pon|en marcha, poné|en marcha
off: pon|en pausa, poné|en pausa
all: todo, todos, todos los juegos, todas, cada juego
playtime: tiempo de juego, horas, horas de juego, acumular horas, idle
achievements: logros, los logros, trofeos, desbloqueo de logros, desbloquear logros
unlock: desbloquea, desbloquear, desbloqueá
free: paquetes gratis, paquetes gratuitos, juegos gratis, juegos gratuitos, licencias gratuitas, gratis
slots: a la vez, al mismo tiempo, en paralelo, simultáneamente, simultáneos, ranuras, plazas, lugares
around: juegos, juego, pon, poner, poné, ajusta, ajustá, a, en, cambia, usa, usá, inicia, juega, número de, los, de
status: estado, cómo vas, qué está en marcha, qué se está ejecutando, qué está corriendo, cuánto falta, cuánto queda, cómo va, qué haces, qué hacés, qué pasa
reload: recarga biblioteca, recargar biblioteca, recargá biblioteca, actualiza biblioteca, actualizar biblioteca, recarga juegos, volver a cargar biblioteca
fill: por favor, el, la, los, las, el juego, juego, mi, mis, puedes, podés, podrías, ahora, ya, un, una, y, de, del, a, en la pc, en el pc, en la computadora, pc, oye, ok, me
not: no, nunca, jamás
numbers: uno, dos, tres, cuatro, cinco, seis, siete, ocho, nueve, diez, once, doce
""",
    "pt-PT": """
start: inicia, inicie, iniciar, começa, comece, começar, arranca, arranque, arrancar, abre o jogo, abra o jogo, corre, corra, correr, joga, jogue, jogar, liga, ligue, ligar, ativa, ative, ativar, executa, execute, executar, lança, lance, lançar, retoma, retome, continua, continue, põe a correr
stop: para, pare, parar, pára, termina, termine, terminar, encerra, encerre, encerrar, fecha, feche, fechar, desliga, desligue, desligar, desativa, desative, desativar, interrompe, interrompa, pausa, pause, pausar, stop
open: abre, abra, abrir, mostra, mostre, mostrar, mostra-me, mostre-me, como está, detalhes de
on: põe|a correr, ponha|a correr
off: põe|em pausa, ponha|em pausa, coloca|em pausa, coloque|em pausa
all: tudo, todos, todos os jogos, todas, cada jogo
playtime: tempo de jogo, horas, horas de jogo, acumular horas, idle
achievements: proezas, as proezas, conquistas, troféus, desbloqueio de proezas, desbloquear proezas
unlock: desbloqueia, desbloqueie, desbloquear
free: pacotes grátis, pacotes gratuitos, jogos grátis, jogos gratuitos, licenças gratuitas, grátis
slots: ao mesmo tempo, de uma vez, de uma só vez, em paralelo, paralelos, simultaneamente, simultâneos, vagas, lugares
around: jogos, jogo, define, defina, põe, ponha, coloca, coloque, ajusta, ajuste, para, em, usa, use, corre, inicia, inicie, joga, número de, os, de, a
status: status, estado, como estás, como está, o que está a correr, o que está a decorrer, quanto falta, como vai isso, como está a correr, o que se passa, quanto tempo falta
reload: recarrega biblioteca, recarregue biblioteca, recarregar biblioteca, atualiza biblioteca, atualize biblioteca, atualizar biblioteca, recarrega jogos
fill: por favor, se faz favor, faz favor, o, a, os, as, o jogo, jogo, meu, minha, meus, minhas, podes, pode, podias, poderia, agora, já, um, uma, e, de, do, da, no pc, no computador, pc, olá, olha, ok, me
not: não, nunca, jamais
numbers: um, dois, três, quatro, cinco, seis, sete, oito, nove, dez, onze, doze
""",
    "ms": """
start: mula, mulakan, mulai, jalankan, mainkan, main, lancarkan, hidupkan, aktifkan, teruskan, sambung, idle
stop: hentikan, stop, berhenti, henti, matikan, tamatkan, tutup, jeda, jedakan, nyahaktifkan, batalkan
open: paparkan, tunjukkan, buka, lihat, ceritakan tentang, butiran
all: semuanya, semua, semua permainan, kesemuanya, setiap permainan
playtime: masa bermain, masa main, jam bermain, jam main, idling
achievements: pencapaian, achievement, achievements, trofi
unlock: buka pencapaian, bukakan, buka kunci
free: pakej percuma, permainan percuma, game percuma, free packages, lesen percuma, tuntut
slots: sekali gus, serentak, bersama-sama, pada masa yang sama, selari, tempat
around: permainan, game, tetapkan, laraskan, kepada, ke, jadi, menjadi, ubah, guna, gunakan, jalankan, mula, mulakan, mainkan, jumlah, bilangan, buat
status: status, apa yang berjalan, apa yang sedang berjalan, berapa lama, berapa lama lagi, sejauh mana, sudah sampai mana, bagaimana kemajuannya, tinggal berapa lama
reload: muat semula pustaka, segar semula pustaka, segarkan pustaka, muat semula permainan, kemas kini pustaka, muat semula library
fill: tolong, sila, hei, hai, okey, ok, sekarang, permainan, game, permainan saya, ya, cuba, boleh, bolehkah anda, boleh tak, untuk saya, sahaja, je, dan, pc, di pc, itu, yang, dengan, kumpulkan
not: jangan, tidak, bukan, tak
numbers: satu, dua, tiga, empat, lima, enam, tujuh, lapan, sembilan, sepuluh, sebelas, dua belas
""",
    "cs": """
start: spusť, spusťte, spustit, pusť, pustit, zapni, zapněte, zapnout, začni, začněte, začít, hraj, zahraj, hrát, rozjeď, startuj, nastartuj, start, pokračuj, idluj
stop: zastav, zastavte, zastavit, vypni, vypněte, vypnout, ukonči, ukončete, ukončit, stop, přestaň, přestat, zavři, zavřít, pozastav, pozastavit, pauza, skonči
open: otevři, otevřete, otevřít, ukaž, ukaž mi, ukázat, zobraz, zobrazit, jak daleko je, podrobnosti, detaily
all: všechno, vše, všechny, všechny hry, všech, všech her, každou hru, úplně všechno
playtime: herní doba, herní dobu, herní čas, hodiny, sbírání hodin, nabíhání hodin, idlování, idle
achievements: achievementy, achievementů, achievement, úspěchy, úspěchů, trofeje, odemykání achievementů
unlock: odemkni, odemkněte, odemknout, odemykej
free: balíčky zdarma, hry zdarma, balíčků zdarma, bezplatné balíčky, bezplatné hry, bezplatné licence, licence zdarma, free packages, zdarma
slots: najednou, současně, zároveň, naráz, souběžně, míst, místa, slotů, sloty
around: her, hry, hra, hru, nastav, na, změň, použij, spusť, pusť, zapni, hraj, počet
status: stav, status, co běží, co právě běží, co teď běží, jak daleko jsi, jak to jde, kolik ještě zbývá, jak dlouho ještě, jak dlouho to ještě potrvá, co děláš
reload: obnov knihovnu, načti knihovnu znovu, znovu načti knihovnu, aktualizuj knihovnu, obnov hry, načti hry znovu, aktualizuj hry
fill: prosím, prosím tě, teď, hned, hru, hra, hry, tu hru, ve hře, moji, moje, můžeš, mohl bys, mi, pro mě, a, na pc, na počítači, pc, hej, ahoj, ok, dobře, už, v, sbírání
not: ne, nikdy, nespouštěj, nezapínej, nezastavuj, nevypínej
numbers: jedna, dvě, tři, čtyři, pět, šest, sedm, osm, devět, deset, jedenáct, dvanáct
""",
    "hu": """
start: indítása, elindítása, indítsd el, indítsd, indítsa el, indítani, elindítani, elindítod, indíts el, indíts, indítás, kezdd el, kezdd, kezdeni, kapcsold be, bekapcsolni, pörgesd, pörgess, pörgetni, játszd, játssz, futtasd, futtatni, folytasd, start, mehet
stop: leállítása, megállítása, állítsd le, állítsa le, állíts le, leállítani, leállítod, leállítás, állj le, állítsd meg, állíts meg, megállítani, kapcsold ki, kikapcsolni, fejezd be, hagyd abba, zárd be, bezárni, szüneteltesd, szüneteltetni, szünet, stop, állj
open: megnyitása, mutasd, mutasd meg, mutasd meg nekem, megmutatni, megmutatod, nyisd meg, megnyitni, megnyitod, nyisd ki, hol tart, hol tart a, részletek, részletei
all: minden, mindent, mindet, összes, összeset, az összeset, minden játékot, az összes játékot, minden játék, mindegyiket
playtime: játékidő, játékidőt, a játékidőt, játékidő gyűjtése, játékidő gyűjtését, órák, órákat, óragyűjtés, óragyűjtést, pörgetés, pörgetést, idle
achievements: teljesítmények, teljesítményeket, a teljesítményeket, teljesítmény, teljesítményt, teljesítménymód, teljesítménymódot, teljesítmények feloldása, trófeák, trófeákat
unlock: feloldása, oldd fel, oldja fel, feloldani, feloldod, feloldás
free: ingyenes csomagok, ingyenes csomagokat, ingyenes játékok, ingyenes játékokat, ingyenes licencek, ingyenes licenceket, ingyen játékok, ingyen játékokat, free packages, free packagest, ingyenes
slots: egyszerre, egy időben, egyidejűleg, párhuzamosan, egymás mellett, hely, helyet, helyek
around: játék, játékot, játékok, állítsd, állítsd be, állítsd át, legyen, fusson, indíts, pörgess, változtasd, játssz, futtass
status: állapot, mi fut, mi fut most, mi fut éppen, mi megy most, hol tartasz, hogy állsz, hogy állunk, mennyi van még hátra, mennyi van hátra, mennyi ideig tart még, meddig tart még, mit csinálsz, mit csinálsz most
reload: frissítsd a könyvtárat, töltsd újra a könyvtárat, olvasd be újra a könyvtárat, könyvtár frissítése, frissítsd a játékokat, töltsd újra a játékokat
fill: kérlek, légy szíves, légyszi, most, rögtön, azonnal, a, az, el, le, meg, ezt, azt, játék, játékot, a játékot, nekem, tudnád, a pc-n, pc-n, a gépen, gépen, hé, szia, oké, jó, már
not: ne, soha, ne indítsd, ne indítsd el, ne állítsd le, ne kapcsold be, ne kapcsold ki
numbers: egy, kettő, három, négy, öt, hat, hét, nyolc, kilenc, tíz, tizenegy, tizenkettő
""",
    "ro": """
start: pornește, pornește-l, pornește-mi, porni, pornești, să pornești, pornire, pornirea, începe, începi, să începi, lansează, lansezi, activează, activezi, rulează, rulezi, joacă, joci, continuă, reia, dă drumul la, dă drumul, bagă, start
stop: oprește, oprește-l, oprești, să oprești, opri, oprire, oprirea, stop, stai, încheie, închei, închide, închizi, dezactivează, întrerupe, întrerupi, pauză, pune pauză, pune pe pauză, termină, gata cu
open: arată, arată-mi, arăți, să arăți, deschide, deschide-mi, deschizi, să deschizi, afișează, afișează-mi, cât de departe este, cum stă, detalii, detalii despre, detaliile
all: tot, totul, toate, toate jocurile, toți, orice, fiecare joc
playtime: timp de joc, timpul de joc, timpului de joc, ore, orele, adunarea orelor, strângerea orelor, adună ore, idle, idle-ul
achievements: realizări, realizările, realizărilor, realizare, realizarea, modul realizări, modul de realizări, deblocarea realizărilor, trofee, trofeele, achievement, achievements
unlock: deblochează, deblochezi, să deblochezi, debloca, deblocare, deblocarea
free: pachete gratuite, pachetele gratuite, jocuri gratuite, jocurile gratuite, licențe gratuite, licențele gratuite, jocuri gratis, pachete gratis, free packages, gratuite
slots: deodată, simultan, în același timp, în paralel, în același moment, locuri, locurile
around: joc, jocuri, de jocuri, jocurile, setează, pune, schimbă, să fie, să ruleze, pornește, rulează, joacă, treci la
status: stare, starea, status, ce rulează, ce rulează acum, ce merge, ce merge acum, ce se întâmplă, cum merge, cum stăm, cât mai durează, cât mai este, cât mai e, cât timp mai este, cât a mai rămas, ce faci, ce faci acum
reload: reîncarcă biblioteca, actualizează biblioteca, citește din nou biblioteca, reîncărcarea bibliotecii, actualizează jocurile, reîncarcă jocurile
fill: te rog, vă rog, acum, imediat, repede, la, pe, cu, pentru, mie, îmi, mi, îl, o, le, jocul, joc, poți, poți să, ai putea, aș vrea, vreau, pe pc, pe calculator, pc-ul, hei, salut, ok, bine, și, deja, să
not: nu, niciodată, nu porni, nu opri, nu deschide, nu debloca
numbers: unu, doi, trei, patru, cinci, șase, șapte, opt, nouă, zece, unsprezece, doisprezece
""",
    "sv": """
start: starta, startar, starta upp, kör, kör igång, köra, sätt igång, sätt på, slå på, börja, börja med, spela, fortsätt, fortsätt med, återuppta, aktivera, idla, start
stop: stoppa, stoppar, stanna, stanna av, avsluta, avbryt, stäng, stäng av, slå av, sluta, sluta med, pausa, paus, stopp, avaktivera, stop
open: visa, visa mig, öppna, hur långt har, hur långt är, detaljer, detaljer om, uppgifter om, titta på
all: allt, alltihop, alla, alla spel, allting, samtliga, samtliga spel, varje spel
playtime: speltid, speltiden, timmar, timmarna, samla timmar, timsamling, timsamlingen, idlande, idlandet, idlingen
achievements: prestationer, prestationerna, prestation, prestationen, prestationsläget, troféer, troféerna, upplåsningen av prestationer, achievement, achievements
unlock: lås upp, låsa upp, låser upp, upplåsning
free: gratispaket, gratispaketen, gratisspel, gratisspelen, gratislicenser, gratislicenserna, free packages, gratis paket, gratis spel
slots: samtidigt, på samma gång, på en gång, parallellt, åt gången, platser, platserna
around: spel, spelen, ställ in, ställ in på, sätt, ändra, ändra till, byt till, på, till, kör, starta, antal
status: läge, läget, status, vad körs, vad körs nu, vad körs just nu, vad är igång, vad är igång nu, vad händer, hur går det, hur länge till, hur lång tid till, hur lång tid är det kvar, hur mycket är kvar, vad gör du, vad gör du nu
reload: läs in biblioteket igen, läs in biblioteket på nytt, uppdatera biblioteket, ladda om biblioteket, uppdatera spelen, läs in spelen igen
fill: snälla, tack, nu, genast, direkt, i, med, för, mig, åt mig, mina, min, mitt, spelet, spel, kan du, kan ni, skulle du kunna, jag vill, på datorn, datorn, hej, hallå, ok, okej, bra, och, då, redan, att, en, ett
not: inte, aldrig, ej, starta inte, stoppa inte, öppna inte, lås inte upp
numbers: ett, två, tre, fyra, fem, sex, sju, åtta, nio, tio, elva, tolv
""",
    "el": """
start: ξεκίνα, ξεκινα, ξεκίνησε, ξεκινήστε, ξεκινάς, έναρξη, άρχισε, αρχίστε, άρχισε με, τρέξε, τρέξτε, βάλε μπρος, βάλε μπροστά, ενεργοποίησε, ενεργοποιήστε, παίξε, παίξτε, συνέχισε, συνεχίστε, συνέχισε με, συνέχεια, start
stop: σταμάτα, σταμάτησε, σταματήστε, σταμάτα με, διακοπή, διέκοψε, διακόψτε, τερμάτισε, τερματισμός, κλείσε, κλείστε, απενεργοποίησε, παύση, κάνε παύση, τέλος, στοπ, stop
open: δείξε, δείξε μου, δείξτε, δείξτε μου, άνοιξε, ανοίξτε, άνοιγμα, πόσο έχει προχωρήσει, πού βρίσκεται, λεπτομέρειες, λεπτομέρειες για, στοιχεία για, κοίτα
all: όλα, τα όλα, τα πάντα, όλα τα παιχνίδια, κάθε παιχνίδι, το σύνολο
playtime: χρόνος παιχνιδιού, χρόνο παιχνιδιού, χρόνου παιχνιδιού, χρόνοι παιχνιδιού, ώρες, ώρες παιχνιδιού, ωρών, συλλογή ωρών, idle, idling
achievements: επιτεύγματα, επίτευγμα, επιτευγμάτων, λειτουργία επιτευγμάτων, τρόπαια, τροπαίων, ξεκλείδωμα επιτευγμάτων, achievement, achievements
unlock: ξεκλείδωσε, ξεκλειδώστε, ξεκλείδωμα, ξεκλειδώνω
free: δωρεάν πακέτα, δωρεάν πακέτων, δωρεάν παιχνίδια, δωρεάν παιχνιδιών, δωρεάν άδειες, free packages
slots: ταυτόχρονα, μαζί, παράλληλα, την ίδια στιγμή, συγχρόνως, θέσεις, θέση
around: παιχνίδια, παιχνίδι, βάλε, βάλτε, όρισε, ορίστε, άλλαξε, άλλαξε σε, στα, σε, τρέξε, ξεκίνα, αριθμός
status: κατάσταση, τι τρέχει, τι τρέχει τώρα, τι παίζει τώρα, τι γίνεται, τι γίνεται τώρα, πώς πάει, πόση ώρα ακόμη, πόση ώρα ακόμα, πόση ώρα μένει, πόσος χρόνος μένει, πόσο μένει, πόσο ακόμη, πόσο ακόμα, τι κάνεις, τι κάνεις τώρα
reload: φόρτωσε ξανά τη βιβλιοθήκη, φόρτωσε πάλι τη βιβλιοθήκη, ανανέωσε τη βιβλιοθήκη, ανανέωση βιβλιοθήκης, νέα φόρτωση βιβλιοθήκης, ανανέωσε τα παιχνίδια, φόρτωσε ξανά τα παιχνίδια
fill: παρακαλώ, σε παρακαλώ, ευχαριστώ, τώρα, αμέσως, με, για, μου, μας, το, τον, τη, την, τα, τους, τις, του, της, των, ο, η, οι, στο, στον, στη, στην, παιχνίδι, παιχνίδια, μπορείς να, μπορείτε να, θα ήθελα να, θέλω να, υπολογιστής, υπολογιστή, γεια, γεια σου, εντάξει, οκ, ωραία, και, λοιπόν, ήδη, ότι, να, ένα, ένας, μια
not: μη, μην, δεν, ποτέ, όχι, μην ξεκινάς, μη σταματάς, μην ανοίγεις, μην ξεκλειδώνεις
numbers: ένα, δύο, τρία, τέσσερα, πέντε, έξι, επτά, οκτώ, εννέα, δέκα, έντεκα, δώδεκα
""",
    "bg": """
start: пусни, пуснете, пусни ми, пускане, пускаш, да пуснеш, стартирай, стартирайте, стартиране, започни, започнете, започваш, почни, включи, включете, включване, играй, играйте, продължи, продължете, продължи с, давай, старт, start
stop: спри, спрете, спиране, спираш, да спреш, стоп, прекрати, прекратете, приключи, приключете, затвори, затворете, изключи, изключете, изключване, пауза, паузирай, направи пауза, край на, stop
open: покажи, покажете, покажи ми, покажете ми, показване, отвори, отворете, отваряне, докъде е, докъде стигна, колко напред е, подробности, подробности за, подробностите за, виж
all: всичко, всички, всички игри, всички работещи, всяка игра, цялата работа
playtime: игрово време, игровото време, време за игра, часове, часовете, трупане, трупането, трупане на часове, трупането на часове, трупай часове, idle, idling
achievements: постижения, постиженията, постижение, постижението, режим постижения, режима постижения, отключването на постижения, отключване на постижения, трофеи, трофеите, ачийвмънти, achievement, achievements
unlock: отключи, отключете, отключване, отключвай, да отключиш
free: безплатни пакети, безплатните пакети, безплатни игри, безплатните игри, безплатни лицензи, безплатните лицензи, free packages
slots: едновременно, наведнъж, паралелно, в същото време, по едно и също време, заедно, места, местата
around: игри, игрите, игра, сложи, сложете, задай, задайте, промени, промени на, смени на, на, да работят, да вървят, пусни, броя
status: състояние, състоянието, статус, какво работи, какво работи сега, какво работи в момента, какво върви, какво върви сега, какво става, какво става сега, как върви, колко остава, още колко остава, колко още остава, още колко, колко време остава, още колко време, докъде стигна всичко, какво правиш, какво правиш сега
reload: презареди библиотеката, зареди библиотеката отново, зареди отново библиотеката, обнови библиотеката, опресни библиотеката, презареждане на библиотеката, опресни игрите, обнови игрите, презареди игрите
fill: моля, моля те, моля ви, благодаря, сега, веднага, бързо, на, с, със, за, в, във, от, ми, ни, го, я, ги, играта, игра, можеш ли да, може ли да, можете ли да, искам да, бих искал да, бих искала да, компютър, компютъра, компютърът, здравей, хей, добре, окей, ок, и, вече, че, да, един, една, едно
not: не, никога, недей, недей да, не пускай, не спирай, не отваряй, не отключвай
numbers: едно, две, три, четири, пет, шест, седем, осем, девет, десет, единайсет, дванайсет
""",
    "da": """
start: start, starter, starte, kør, køre, kører videre, sæt i gang, sæt gang i, igangsæt, tænd, tænd for, slå til, begynd, begynde, begynd med, spil, fortsæt, fortsæt med, genoptag, aktiver, aktivér, idl
stop: stop, stopper, stoppe, stands, standse, afslut, afslutte, afbryd, luk, luk ned, sluk, sluk for, slå fra, hold op med, pause, sæt på pause, hold pause med, deaktiver, deaktivér
open: vis, vis mig, åbn, åbne, hvor langt er, hvor langt har, detaljer, detaljer om, oplysninger om, se på, kig på
all: alt, det hele, alle, alle spil, alting, alle spillene, samtlige, samtlige spil, hvert spil
playtime: spilletid, spilletiden, timer, timerne, saml timer, timesamling, timesamlingen, idling, idlingen
achievements: præstationer, præstationerne, præstation, præstationen, præstationstilstand, præstationstilstanden, trofæer, trofæerne, oplåsning af præstationer, achievement, achievements
unlock: lås op, låse op, låser op, oplåsning
free: gratispakker, gratispakkerne, gratisspil, gratisspillene, gratislicenser, gratislicenserne, free packages, gratis pakker, gratis spil, gratis licenser
slots: på én gang, på en gang, på samme tid, samtidig, samtidigt, ad gangen, parallelt, pladser, pladserne
around: spil, spillene, indstil, indstil til, sæt, sæt til, skift, skift til, ændr, ændr til, på, til, kør, start, antal
status: status, tilstand, tilstanden, hvad kører, hvad kører nu, hvad kører der, hvad kører der nu, hvad kører lige nu, hvad er i gang, hvad er i gang nu, hvad sker der, hvordan går det, hvor længe endnu, hvor lang tid endnu, hvor lang tid er der tilbage, hvor meget mangler, hvor meget er der tilbage, hvad laver du, hvad laver du nu
reload: genindlæs biblioteket, genindlæs bibliotek, indlæs biblioteket igen, opdater biblioteket, opdatér biblioteket, genindlæs spillene, opdater spillene
fill: venligst, tak, nu, med det samme, straks, lige, i, med, for, mig, til mig, mine, min, mit, spillet, spil, kan du, kan i, kunne du, vil du, jeg vil, jeg vil gerne, på computeren, computeren, pc'en, hej, hallo, ok, okay, godt, og, så, allerede, at, en, et
not: ikke, aldrig, ej, start ikke, stop ikke, åbn ikke, lås ikke op
numbers: en, to, tre, fire, fem, seks, syv, otte, ni, ti, elleve, tolv
""",
    "fi": """
start: käynnistä, käynnistää, käynnistäkää, käynnistys, aloita, aloittaa, aloitetaan, aja, ajaa, pistä päälle, pane päälle, laita päälle, kytke päälle, laita käyntiin, pistä käyntiin, pelaa, pelaamaan, jatka, jatkaa, aktivoi, idlaa, idlata, ota käyttöön
stop: pysäytä, pysäyttää, pysäyttäkää, lopeta, lopettaa, keskeytä, keskeyttää, sulje, sulkea, sammuta, sammuttaa, laita pois päältä, kytke pois päältä, kytke pois, pidä tauko, tauko, tauota, seis, stop, poista käytöstä
open: näytä, näytä minulle, avaa, avata, kuinka pitkällä on, miten pitkällä on, tiedot, tiedot pelistä, katso, katsotaan
all: kaikki, kaiken, kaikkea, kaikki pelit, ihan kaikki, aivan kaikki, jokainen peli, jokaisen pelin, kaikkia pelejä
playtime: peliaika, peliajan, peliaikaa, tunnit, tunteja, kerää tunteja, tuntien keruu, tuntien kerääminen, idlaus, idlauksen, idlausta
achievements: saavutukset, saavutuksia, saavutuksien, saavutusten, saavutus, saavutuksen, saavutustila, saavutustilan, trofeet, pokaalit, saavutusten avaaminen, achievement, achievements
unlock: avaa, avata, avaaminen, avaa lukitus
free: ilmaispaketit, ilmaispaketteja, ilmaispakettien, ilmaispelit, ilmaispelejä, ilmaiset pelit, ilmaiset paketit, ilmaiset lisenssit, ilmaislisenssit, free packages
slots: yhtä aikaa, yhtäaikaa, samaan aikaan, samanaikaisesti, samalla kertaa, kerralla, rinnakkain, paikkaa, paikat
around: pelit, peliä, pelejä, aseta, säädä, muuta, vaihda, laita, pelien määrä, määrä, määräksi, aja, käynnistä
status: tila, tilanne, mitä on käynnissä, mitä nyt on käynnissä, mitä on nyt käynnissä, mikä on käynnissä, mikä nyt on käynnissä, mitä on meneillään, mitä tapahtuu, miten menee, miten sujuu, kuinka kauan vielä, miten kauan vielä, kauanko vielä, paljonko on jäljellä, kuinka paljon on jäljellä, mitä teet, mitä teet nyt
reload: lataa kirjasto uudelleen, päivitä kirjasto, lataa kirjasto uusiksi, päivitä pelit, lataa pelit uudelleen
fill: ole hyvä, ole kiltti, kiitos, nyt, heti, sitten, minun, minulle, mun, peli, pelin, peliä, voitko, voisitko, voisitteko, haluan, haluaisin, tietokoneella, tietokone, tietokoneen, hei, moi, ok, okei, hyvä, ja, niin, jo, että, yksi, on
not: ei, älä, älkää, en, älä käynnistä, älä pysäytä, älä avaa, ei koskaan
numbers: yksi, kaksi, kolme, neljä, viisi, kuusi, seitsemän, kahdeksan, yhdeksän, kymmenen, yksitoista, kaksitoista
""",
    "nb": """
start: start, starter, starte, kjør, kjøre, kjør videre, sett i gang, sett igang, igangsett, slå på, skru på, begynn, begynne, begynn med, spill, fortsett, fortsett med, gjenoppta, aktiver, idle
stop: stopp, stopper, stoppe, stans, stanse, avslutt, avslutte, avbryt, lukk, lukk ned, slå av, skru av, slutt med, pause, sett på pause, ta pause med, deaktiver, stop
open: vis, vis meg, åpne, hvor langt er, hvor langt har, detaljer, detaljer om, opplysninger om, se på, kikk på
all: alt, alt sammen, alle, alle spill, allting, alle spillene, samtlige, samtlige spill, hvert spill
playtime: spilletid, spilletiden, timer, timene, samle timer, timesamling, timesamlingen, idling, idlingen
achievements: prestasjoner, prestasjonene, prestasjon, prestasjonen, prestasjonsmodus, prestasjonsmodusen, trofeer, trofeene, opplåsing av prestasjoner, achievement, achievements
unlock: lås opp, låse opp, låser opp, opplåsing
free: gratispakker, gratispakkene, gratisspill, gratisspillene, gratislisenser, gratislisensene, free packages, gratis pakker, gratis spill, gratis lisenser
slots: på én gang, på en gang, på samme tid, samtidig, om gangen, parallelt, plasser, plassene
around: spill, spillene, still inn, still inn på, sett, sett til, bytt, bytt til, endre, endre til, på, til, kjør, start, antall
status: status, tilstand, tilstanden, hva kjører, hva kjører nå, hva kjører akkurat nå, hva er i gang, hva er i gang nå, hva skjer, hvordan går det, hvor lenge igjen, hvor lang tid igjen, hvor lang tid er det igjen, hvor mye mangler, hvor mye er igjen, hva gjør du, hva gjør du nå
reload: last inn biblioteket på nytt, last biblioteket på nytt, last inn biblioteket igjen, oppdater biblioteket, last inn spillene på nytt, oppdater spillene
fill: vær så snill, takk, nå, med en gang, straks, bare, i, med, for, meg, til meg, mine, min, mitt, spillet, spill, kan du, kan dere, kunne du, vil du, jeg vil, jeg vil gjerne, på datamaskinen, datamaskinen, på pc-en, pc-en, hei, hallo, ok, okei, bra, og, så, allerede, at, en, et
not: ikke, aldri, ei, ikke start, ikke stopp, ikke åpne, ikke lås opp
numbers: en, to, tre, fire, fem, seks, sju, åtte, ni, ti, elleve, tolv
""",
    "hr": """
start: pokreni, pokreni mi, pokrenuti, pokreće, pokretanje, startaj, startati, uključi, uključiti, započni, počni, počni s, igraj, igrati, nastavi, nastavi s, nastaviti, aktiviraj, idlaj, pusti, upali, start
stop: zaustavi, zaustaviti, zaustavljanje, stani, stani s, stopiraj, prekini, prekinuti, završi, završiti, zatvori, zatvoriti, isključi, isključiti, ugasi, ugasiti, pauziraj, pauza, prestani, prestani s, deaktiviraj, stop
open: prikaži, prikaži mi, pokaži, pokaži mi, otvori, otvori mi, dokle je, koliko je daleko, kako stoji, pojedinosti, pojedinosti o, detalji, detalji o, pogledaj
all: sve, svi, sve igre, svaku igru, baš sve, sve zajedno
playtime: vrijeme igranja, vremena igranja, sati, sate, skupljanje sati, skupljaj sate, idlanje, idlanja
achievements: postignuća, postignuće, postignućima, trofeje, trofeji, trofej, način postignuća, otključavanje postignuća, achievement, achievements
unlock: otključaj, otključati, otključava, otključavanje
free: besplatni paketi, besplatne pakete, besplatnih paketa, besplatne igre, besplatnih igara, besplatne licence, besplatnih licenci, free packages, besplatno
slots: istodobno, istovremeno, odjednom, u isto vrijeme, paralelno, usporedno, mjesta, mjesto
around: igara, igre, igra, igru, postavi, postavi na, stavi, stavi na, promijeni, promijeni na, prebaci na, na, neka radi, neka rade, pokreni, igraj, broj
status: stanje, status, što radi, što sada radi, što radi sada, što trenutačno radi, što je pokrenuto, što se događa, kako ide, kako stoji, koliko još, koliko još traje, koliko će još trajati, koliko je ostalo, koliko je još ostalo, što radiš, što radiš sada
reload: ponovno učitaj biblioteku, učitaj biblioteku ponovno, osvježi biblioteku, ažuriraj biblioteku, ponovno učitavanje biblioteke, osvježi igre, ponovno učitaj igre
fill: molim, molim te, molim vas, hvala, sada, sad, odmah, brzo, samo, u, na, s, sa, za, mi, meni, moje, moju, moj, igru, igra, igre, možeš li, možete li, bi li, hoćeš li, želim, htio bih, htjela bih, na računalu, računalo, hej, bok, ok, dobro, i, pa, već, da, skupljati, skupljaj
not: ne, nemoj, nemojte, nikad, nikada, ne pokreći, ne zaustavljaj, ne otvaraj, ne otključavaj
numbers: jedan|jedna|jednu, dva|dvije, tri, četiri, pet, šest, sedam, osam, devet, deset, jedanaest, dvanaest
""",
    "sk": """
start: spusti, spustite, spustiť, pusti, pustite, pustiť, zapni, zapnite, zapnúť, začni, začnite, začať, hraj, zahraj, hrať, rozbehni, štartuj, naštartuj, štart, pokračuj, idluj
stop: zastav, zastavte, zastaviť, vypni, vypnite, vypnúť, ukonči, ukončite, ukončiť, stop, prestaň, prestaňte, prestať, zavri, zavrieť, pozastav, pozastaviť, pauza, skonči
open: otvor, otvorte, otvoriť, ukáž, ukáž mi, ukážte, ukázať, zobraz, zobraziť, ako ďaleko je, podrobnosti, detaily
all: všetko, všetky, všetky hry, všetkých, všetkých hier, každú hru, úplne všetko
playtime: herný čas, hernú dobu, herná doba, hodiny, zbieranie hodín, nabiehanie hodín, idlovanie, idle
achievements: achievementy, achievementov, achievement, úspechy, úspechov, trofeje, odomykanie achievementov
unlock: odomkni, odomknite, odomknúť, odomykaj
free: bezplatné balíky, bezplatných balíkov, balíky zadarmo, hry zadarmo, bezplatné hry, bezplatné licencie, licencie zadarmo, free packages, zadarmo
slots: naraz, súčasne, zároveň, súbežne, miest, miesta, slotov, sloty
around: hier, hry, hra, hru, nastav, na, zmeň, použi, spusti, pusti, zapni, hraj, počet
status: stav, status, čo beží, čo práve beží, čo teraz beží, ako ďaleko si, ako to ide, koľko ešte zostáva, ako dlho ešte, ako dlho to ešte potrvá, čo robíš
reload: obnov knižnicu, načítaj knižnicu znova, znova načítaj knižnicu, aktualizuj knižnicu, obnov hry, načítaj hry znova, aktualizuj hry
fill: prosím, prosím ťa, teraz, hneď, hru, hra, hry, tú hru, v hre, moju, moje, môžeš, mohol by si, mi, pre mňa, a, na pc, na počítači, pc, hej, ahoj, ok, dobre, už, v, zbieranie
not: nie, nikdy, nespúšťaj, nezapínaj, nezastavuj, nevypínaj
numbers: jeden, dva, tri, štyri, päť, šesť, sedem, osem, deväť, desať, jedenásť, dvanásť
""",
    "lt": """
start: paleisk, paleiskite, paleisti, paleidžia, leisk, leiskite, leisti, įjunk, įjunkite, įjungti, pradėk, pradėkite, pradėti, startuok, žaisk, žaiskite, žaisti, tęsk, tęskite, tęsti, idlink, idlinkite, idlinti, startas
stop: sustabdyk, sustabdykite, sustabdyti, stabdyk, stabdykite, stabdyti, stok, sustok, išjunk, išjunkite, išjungti, baik, baikite, baigti, užbaik, užbaikite, užbaigti, uždaryk, uždarykite, uždaryti, nutrauk, nutraukite, nutraukti, pristabdyk, pristabdykite, pristabdyti, pauzė, stop
open: parodyk, parodykite, parodyk man, rodyk, rodyti, parodyti, atidaryk, atidarykite, atidaryti, atverk, atverkite, kaip toli, kiek pažengė, išsamiau, informacija, informacija apie
all: viską, viskas, visus, visi, visus žaidimus, visi žaidimai, visų žaidimų, kiekvieną žaidimą, visiškai viską, viską iš karto
playtime: žaidimo laikas, žaidimo laiką, žaidimo laiko, valandas, valandos, valandų, valandų rinkimas, valandų rinkimą, rinkti valandas, rink valandas, idlinimas, idlinimą, idlinimo
achievements: pasiekimai, pasiekimus, pasiekimų, pasiekimas, pasiekimą, trofėjai, trofėjus, trofėjų, pasiekimų režimas, pasiekimų režimą, pasiekimų atrakinimas, pasiekimų atrakinimą, achievements
unlock: atrakink, atrakinkite, atrakinti, atrakina, atrakinimas, atrakinimą
free: nemokami paketai, nemokamus paketus, nemokamų paketų, nemokami žaidimai, nemokamus žaidimus, nemokamų žaidimų, nemokamos licencijos, nemokamas licencijas, nemokamų licencijų, free packages, nemokamai
slots: vienu metu, tuo pačiu metu, iš karto, iškart, kartu, lygiagrečiai, vietų, vietos
around: žaidimų, žaidimai, žaidimus, žaidimas, žaidimą, nustatyk, nustatykite, nustatyti, pakeisk, pakeiskite, pakeisti, perjunk, į, iki, tegul veikia, paleisk, leisk, žaisk, skaičius, skaičių
status: būsena, būseną, statusas, kas veikia, kas dabar veikia, kas veikia dabar, kas šiuo metu veikia, kas vyksta, kas dabar vyksta, ką dabar daro, ką daro dabar, ką jis dabar daro, kaip sekasi, kaip einasi, kiek liko, kiek dar liko, kiek dar truks, ar dar ilgai, ką darai, ką dabar darai
reload: įkelk biblioteką iš naujo, iš naujo įkelk biblioteką, įkelti biblioteką iš naujo, iš naujo įkelti biblioteką, atnaujink biblioteką, atnaujinti biblioteką, bibliotekos įkėlimas iš naujo, atnaujink žaidimus, įkelk žaidimus iš naujo
fill: prašau, prašom, ačiū, dabar, tuoj, tuojau, greitai, tik, kompiuteryje, kompiuteris, kompiuteri, pc, man, mano, mūsų, žaidimą, žaidimas, žaidimus, ar gali, ar galite, gal gali, galėtum, galėtumėte, noriu, norėčiau, ir, o, dar, jau, labas, sveikas, ei, gerai, ok, na, su, rinkti, rink
not: ne, nereikia, niekada, nepaleisk, neleisk, nesustabdyk, nestabdyk, neišjunk, neatidaryk, neatrakink
numbers: vienas|vieną, du|dvi, trys|tris, keturi|keturis, penki|penkis, šeši|šešis, septyni|septynis, aštuoni|aštuonis, devyni|devynis, dešimt, vienuolika, dvylika
""",
    "sl": """
start: zaženi, zaženite, zagnati, zagon, poženi, požene, začni, začnite, začeti, vklopi, vklopite, vklopiti, prižgi, igraj, igrajte, igrati, nadaljuj, nadaljujte, aktiviraj, idlaj, idlajte, idlati, štartaj, start
stop: ustavi, ustavite, ustaviti, ustavitev, nehaj, nehajte, prenehaj, prekini, prekinite, prekiniti, končaj, končajte, končati, zapri, zaprite, zapreti, izklopi, izklopite, izklopiti, ugasni, ugasniti, pavza, premor, stop
open: pokaži, pokaži mi, pokažite, pokazati, prikaži, prikaži mi, odpri, odpri mi, odprite, odpreti, kako daleč je, podrobnosti, podrobnosti o, poglej
all: vse, vsi, vse igre, vsako igro, čisto vse, vse skupaj
playtime: čas igranja, časa igranja, ure, ur, zbiranje ur, zbiraj ure, zbirati ure, nabiranje ur, nabiraj ure, idlanje, idlanja
achievements: dosežki, dosežke, dosežkov, dosežek, trofeje, trofej, trofeja, način za dosežke, odklepanje dosežkov, achievements
unlock: odkleni, odklenite, odkleniti, odklepaj, odklepanje
free: brezplačni paketi, brezplačne pakete, brezplačnih paketov, brezplačne igre, brezplačnih iger, zastonj igre, brezplačne licence, brezplačnih licenc, free packages, brezplačno, zastonj
slots: hkrati, istočasno, naenkrat, sočasno, vzporedno, mest, mesta, mesto
around: iger, igre, igra, igro, igri, nastavi, nastavi na, daj, daj na, spremeni, spremeni na, preklopi na, na, naj teče, naj tečejo, zaženi, igraj, število
status: stanje, status, kaj teče, kaj zdaj teče, kaj teče zdaj, kaj trenutno teče, kaj se dogaja, kako gre, kako kaže, kako daleč si, koliko še, koliko časa še, koliko časa še traja, kako dolgo še, koliko je še ostalo, kaj delaš, kaj zdaj delaš
reload: znova naloži knjižnico, naloži knjižnico znova, osveži knjižnico, posodobi knjižnico, vnovično nalaganje knjižnice, osveži igre, znova naloži igre
fill: prosim, prosim te, prosim vas, hvala, zdaj, takoj, hitro, samo, v, na, s, z, za, mi, me, moje, mojo, moj, igro, igra, igre, ali lahko, lahko, bi lahko, želim, hočem, rad bi, rada bi, na računalniku, računalnik, pc, hej, živjo, ok, okej, dobro, in, pa, že, še, zbirati, zbiraj
not: ne, nikar, nikoli, ne zaženi, ne ustavi, ne ustavljaj, ne odpiraj, ne odklepaj, ne zaganjaj
numbers: ena|en|eno, dva|dve, tri|trije, štiri|štirje, pet, šest, sedem, osem, devet, deset, enajst, dvanajst
""",
    "lv": """
start: palaid, palaidiet, palaist, palaiž, sāc, sāciet, sākt, sākums, ieslēdz, ieslēdziet, ieslēgt, iedarbini, iedarbināt, startē, startēt, spēlē, spēlējiet, spēlēt, turpini, turpiniet, turpināt, idlo, idlojiet, idlot, starts
stop: apturi, apturiet, apturēt, aptur, apstādini, apstādiniet, apstādināt, pārtrauc, pārtrauciet, pārtraukt, beidz, beidziet, beigt, pabeidz, pabeigt, izslēdz, izslēdziet, izslēgt, aizver, aizveriet, aizvērt, pauze, stop
open: parādi, parādi man, parādiet, parādīt, rādi, rādīt, atver, atveriet, atvērt, cik tālu ir, sīkāk, sīkāk par, informācija, informācija par, apskati
all: visu, viss, visas, visi, visas spēles, visām spēlēm, katru spēli, pilnīgi visu, visu uzreiz
playtime: spēles laiks, spēles laiku, spēles laika, spēļu laiks, spēļu laiku, stundas, stundu, stundu krāšana, stundu krāšanu, krāt stundas, krāj stundas, idlošana, idlošanu, idlošanas
achievements: sasniegumi, sasniegumus, sasniegumu, sasniegums, trofejas, trofeju, trofeja, sasniegumu režīms, sasniegumu režīmu, sasniegumu atbloķēšana, sasniegumu atbloķēšanu, achievements
unlock: atbloķē, atbloķējiet, atbloķēt, atslēdz, atslēdziet, atslēgt, atbloķēšana, atbloķēšanu
free: bezmaksas pakotnes, bezmaksas pakotņu, bezmaksas pakotni, bezmaksas spēles, bezmaksas spēļu, bezmaksas licences, bezmaksas licenču, free packages, par brīvu, bez maksas
slots: vienlaikus, vienlaicīgi, reizē, kopā, paralēli, vietas, vietu
around: spēles, spēļu, spēle, spēli, spēlēm, iestati, iestatiet, iestatīt, uzstādi, uzstādīt, maini, mainiet, mainīt, pārslēdz, pārslēdz uz, uz, līdz, lai darbojas, palaid, spēlē, skaits, skaitu
status: statuss, statusu, stāvoklis, stāvokli, kas darbojas, kas tagad darbojas, kas darbojas tagad, kas pašlaik darbojas, kas šobrīd darbojas, kas notiek, kas tagad notiek, ko tas tagad dara, kā iet, kā sokas, cik palicis, cik vēl palicis, cik ilgi vēl, vai vēl ilgi, ko tu dari, ko tu tagad dari, cik vēl ilgi, cik vēl ilgi būs
reload: pārlādē bibliotēku, pārlādēt bibliotēku, ielādē bibliotēku no jauna, no jauna ielādē bibliotēku, ielādēt bibliotēku no jauna, atjaunini bibliotēku, atjaunināt bibliotēku, atsvaidzini bibliotēku, bibliotēkas pārlāde, atjaunini spēles, ielādē spēles no jauna
fill: lūdzu, paldies, tagad, tūlīt, uzreiz, ātri, tikai, datorā, dators, datoru, pc, man, manu, manas, mans, mūsu, spēli, spēle, spēles, vai vari, vai varat, vari, varētu, varētu lūdzu, gribu, vēlos, gribētu, es, un, bet, vēl, jau, sveiks, čau, ei, labi, ok, nu, ar, krāt, krāj
not: ne, nevajag, nekad, nepalaid, nesāc, neapturi, neapstādini, neizslēdz, neatver, neatbloķē
numbers: viens|viena|vienu, divi|divas|divus, trīs, četri|četras|četrus, pieci|piecas|piecus, seši|sešas|sešus, septiņi|septiņas|septiņus, astoņi|astoņas|astoņus, deviņi|deviņas|deviņus, desmit, vienpadsmit, divpadsmit
""",
    "et": """
start: käivita, käivitage, käivitada, käivitus, pane käima, pange käima, panna käima, pane tööle, pange tööle, lülita sisse, lülitage sisse, lülitada sisse, alusta, alustage, alustada, start, startida, mängi, mängige, mängida, jätka, jätkake, jätkata, idle, idlege, idleda
stop: peata, peatage, peatada, seiska, seisake, seisata, lõpeta, lõpetage, lõpetada, katkesta, katkestage, katkestada, lülita välja, lülitage välja, lülitada välja, pane kinni, pange kinni, sulge, sulgege, sulgeda, paus, stopp, stop
open: näita, näita mulle, näidake, näidata, ava, avage, avada, kui kaugel on, üksikasjad, täpsemalt, info, teave, vaata, vaadake
all: kõik, kõiki, kõike, kõik mängud, kõiki mänge, kõigile mängudele, iga mäng, täiesti kõik, kõik korraga
playtime: mänguaeg, mänguaega, mänguaja, mänguajad, tunnid, tunde, tundide, tundide kogumine, tundide kogumist, kogu tunde, idlemine, idlemist, idlemise
achievements: saavutused, saavutusi, saavutuste, saavutus, trofeed, trofeesid, trofee, saavutuste režiim, saavutuste režiimi, saavutuste avamine, saavutuste avamist, achievements
unlock: ava lukust, avage lukust, avada lukust, tee lahti, tehke lahti, teha lahti, lukust lahti, avamine, avamist
free: tasuta paketid, tasuta pakette, tasuta pakettide, tasuta pakett, tasuta mängud, tasuta mänge, tasuta mängude, tasuta litsentsid, tasuta litsentse, free packages, tasuta, ilma rahata
slots: korraga, samal ajal, üheaegselt, koos, kõrvuti, paralleelselt, kohta, kohad
around: mängu, mängud, mänge, mäng, mängule, määra, määrake, määrata, sea, seadke, seada, muuda, muutke, muuta, vaheta, peale, kuni, las käib, las käia, käima, arv, arvu, arvuks
status: olek, olekut, seis, seisu, mis käib, mis praegu käib, mis käib praegu, mis töötab, mis praegu töötab, mis toimub, mis praegu toimub, kuidas läheb, kui palju on jäänud, palju veel jäänud, palju jäänud, kui kaua veel, kui kaua läheb veel, kas läheb veel kaua, mida sa teed, mida sa praegu teed, mis teoksil
reload: laadi teek uuesti, laadige teek uuesti, laadida teek uuesti, teek uuesti laadida, lae teek uuesti, värskenda teeki, värskendage teeki, värskendada teeki, uuenda teeki, teegi uuesti laadimine, laadi mängud uuesti, värskenda mänge
fill: palun, aitäh, nüüd, praegu, kohe, kiiresti, ainult, arvutis, arvuti, arvutit, pc, mulle, minu, mu, meie, mängu, mäng, mängud, kas sa saad, kas sa saaksid, kas saaksid, saaksid, saad, tahan, tahaksin, sooviksin, ma, ja, aga, veel, juba, tere, hei, tsau, hästi, ok, noh
not: ei, ära, ärge, mitte, mitte kunagi, ära käivita, ära alusta, ära peata, ära ava, ära lülita
numbers: üks|ühe|üht, kaks|kahe|kaht, kolm|kolme, neli|nelja, viis|viie|viit, kuus|kuue|kuut, seitse|seitsme|seitset, kaheksa|kaheksat, üheksa|üheksat, kümme|kümne|kümmet, üksteist|üheteist, kaksteist|kaheteist
""",
    "ga": """
start: tosaigh, tosaígí, tosú, a thosú, cuir ar siúl, cuir ag rith, cuir tús le, cas air, castar air, rith, lean ar aghaidh le, lean ar aghaidh, atosaigh, seol, imir, start, idláil, oscail an cluiche
stop: stop, stopaigí, stopadh, a stopadh, stad, stadadh, críochnaigh, cuir deireadh le, múch, cuir as, cas as, dún, sos, cuir ar sos, cealaigh
open: taispeáin, taispeáin dom, oscail, a oscailt, cé chomh fada is atá, sonraí, tuilleadh faoi, eolas, eolas faoi, féach ar, féach
all: gach rud, gach ceann, iad uile, iad go léir, uile, gach cluiche, na cluichí go léir, na cluichí uile, gach aon rud, gach aon chluiche
playtime: am imeartha, an t-am imeartha, ama imeartha, t-am imeartha, amanna imeartha, uaireanta, na huaireanta, bailiú uaireanta, bailigh uaireanta, idláil uaireanta
achievements: éachtaí, na héachtaí, héachtaí, éacht, n-éachtaí, trófaithe, na trófaithe, trófaí, mód éachtaí, díghlasáil éachtaí, achievements
unlock: díghlasáil, díghlasáiltear, a dhíghlasáil, bain an glas de, bain an glas
free: pacáistí saor in aisce, na pacáistí saor in aisce, pacáiste saor in aisce, cluichí saor in aisce, na cluichí saor in aisce, ceadúnais saor in aisce, free packages, saor in aisce, in aisce
slots: ag an am céanna, san am céanna, in éineacht, le chéile, taobh le taobh, áit, áiteanna, sliotán, sliotáin
around: cluiche, cluichí, chluiche, gcluiche, socraigh, socrú, athraigh, athraigh go, go, chuig, le, suas le, lig do, rith, líon, uimhir
status: stádas, an stádas, cad atá ag rith, cad atá ag rith anois, cad atá ag rith faoi láthair, céard atá ag rith, céard atá ag rith anois, cad atá ar siúl, céard atá ar siúl, cad atá ag tarlú, cá fhad eile, cé mhéad ama eile, cé mhéad ama atá fágtha, cé mhéad atá fágtha, cad atá fágtha, am fágtha, conas atá ag éirí leis, cad atá á dhéanamh agat, conas atá cúrsaí
reload: athlódáil an leabharlann, athlódáil mo leabharlann, athlódáil leabharlann, an leabharlann a athlódáil, athnuaigh an leabharlann, athnuaigh mo leabharlann, an leabharlann a athnuachan, lódáil an leabharlann arís, nuashonraigh an leabharlann, athlódáil na cluichí, athnuaigh na cluichí
fill: le do thoil, más é do thoil é, go raibh maith agat, anois, faoi láthair, láithreach, go tapa, amháin, ar an ríomhaire, an ríomhaire, ríomhaire, pc, dom, mo, an, na, a, cluiche, an cluiche, cluichí, an féidir leat, an bhféadfá, ba mhaith liom, teastaíonn uaim, tá mé ag iarraidh, agus, ach, fós, dia duit, haigh, ceart go leor, ok, bhuel
not: ná, ní, níl, ná déan, gan, riamh, ná tosaigh, ná stop, ná hoscail, ná cas air, ná cuir ar siúl
numbers: aon|ceann|amháin, dó|dhá|dhó, trí, ceathair|ceithre|cheithre, cúig|chúig, sé|shé, seacht, ocht, naoi, deich, aon déag|aon cheann déag, dó dhéag|dhá cheann déag|dhá déag
""",
}


def _read(block: str) -> dict[str, tuple[str, ...]]:
    lines = (line.partition(":") for line in block.strip().split("\n"))
    return {name: tuple(p.strip() for p in phrases.split(",") if p.strip()) for name, _colon, phrases in lines}


WORDS = {lang: _read(block) for lang, block in _BLOCKS.items()}
LANGS = tuple(WORDS)
# where Portuguese is the one of Portugal
_PORTUGAL = frozenset("ao ch cv fr gq gw lu mo mz pt st tl".split())
# where Spanish is the one of Latin America
_LATIN = frozenset("419 ar bo br bz cl co cr cu do ec gt hn mx ni pa pe pr py sv us uy ve".split())


def language(code: str) -> str:
    """The table for what a phone calls its language: ``de-DE``, ``pt``, ``zh-Hant-HK``."""
    code = (code or "").replace("_", "-").lower()
    if code.startswith("zh"):
        return "zh-TW" if any(x in code.split("-") for x in ("tw", "hk", "mo", "hant")) else "zh-CN"
    short = code.split("-")[0]
    if short == "es":
        return "es-419" if _LATIN & set(code.split("-")) else "es"
    if short == "pt":
        return "pt-PT" if _PORTUGAL & set(code.split("-")[1:]) else "pt-BR"
    return short if short in WORDS else "en"
