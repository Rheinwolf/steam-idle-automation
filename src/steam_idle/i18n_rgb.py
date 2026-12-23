"""Texts of the PC lighting (v4.5.2), merged into :data:`i18n.TEXTS` at import (all 17 languages).

One line per text, in the order of :data:`KEYS`. Styles and colours share their names with the running light.
"""
from __future__ import annotations

KEYS = (
    "rgb_title rgb_hint rgb_sync rgb_source rgb_source_hint rgb_source_auto rgb_source_openrgb rgb_source_windows "
    "rgb_effect rgb_colors rgb_like_window rgb_spread rgb_spread_device rgb_spread_chain rgb_spread_same "
    "rgb_when rgb_when_always rgb_when_window rgb_when_games rgb_brightness rgb_seconds rgb_reverse rgb_fps "
    "rgb_restore rgb_host rgb_port rgb_devices rgb_search rgb_state_off rgb_state_searching rgb_state_nothing "
    "rgb_state_on rgb_state_waiting rgb_refused rgb_experimental rgb_report"
).split()

_LINES = {
    "en": """PC lighting (RGB)
Keyboard, mouse, fans and memory show the same moving colours as the running light of this window. When you switch it off or close the program, the old lighting comes back. Nothing gets installed.
Sync the PC lighting with the app
Connection
OpenRGB reaches the most devices; start “SDK Server” in it. Windows Dynamic Lighting (Windows 11) needs no extra program, but only works while this window is in front.
Automatic: OpenRGB, otherwise Windows (recommended)
Only OpenRGB
Only Windows Dynamic Lighting
Effect
Colours
Like in the window
How the light is spread
Every device shows a full lap
One light runs through all devices
All lamps in the same colour
When the PC lights up
Always
Only while this window is in front
Only while games are running
Brightness (percent)
Seconds per lap (0 = like in the window)
Run the other way round
Pictures per second (30 recommended)
Put the old lighting back afterwards
Address of the OpenRGB server
Port of the OpenRGB server
Devices that take part
Search again
The PC lighting is not being changed.
Looking for lighting …
No controllable lighting found. Start OpenRGB and click “Start Server” on its “SDK Server” page, or switch on Dynamic Lighting in the Windows settings under Personalisation. The app keeps looking.
Connected through {source}. Devices: {devices}, lamps: {leds}
Resting, the old lighting is on. Connected through {source}, devices: {devices}, lamps: {leds}
Left alone, because they have no direct mode: {names}
Experimental: not tested with real RGB devices yet. Whether it works for you or not, please tell us in a GitHub issue.
Report on GitHub""",
    "de": """PC-Beleuchtung (RGB)
Tastatur, Maus, Lüfter und Arbeitsspeicher zeigen dieselben wandernden Farben wie der farbige Umlauf dieses Fensters. Beim Ausschalten oder Beenden kommt die alte Beleuchtung zurück. Es wird nichts installiert.
PC-Beleuchtung mit der App synchronisieren
Verbindung
OpenRGB erreicht die meisten Geräte; dort den „SDK Server“ starten. Windows Dynamic Lighting (Windows 11) braucht kein Zusatzprogramm, wirkt aber nur, solange dieses Fenster vorne ist.
Automatisch: OpenRGB, sonst Windows (empfohlen)
Nur OpenRGB
Nur Windows Dynamic Lighting
Effekt
Farben
Wie im Fenster
Wie sich das Licht verteilt
Jedes Gerät zeigt eine ganze Runde
Ein Licht läuft durch alle Geräte
Alle Lampen in derselben Farbe
Wann der PC leuchtet
Immer
Nur solange dieses Fenster vorne ist
Nur solange Spiele laufen
Helligkeit (Prozent)
Sekunden pro Runde (0 = wie im Fenster)
Andersherum laufen
Bilder pro Sekunde (30 empfohlen)
Danach die alte Beleuchtung zurückholen
Adresse des OpenRGB-Servers
Port des OpenRGB-Servers
Geräte, die mitmachen
Neu suchen
Die PC-Beleuchtung wird nicht verändert.
Suche nach Beleuchtung …
Keine steuerbare Beleuchtung gefunden. Starte OpenRGB und klicke dort auf der Seite „SDK Server“ auf „Start Server“, oder schalte in den Windows-Einstellungen unter Personalisierung die dynamische Beleuchtung ein. Die App sucht weiter.
Verbunden über {source}. Geräte: {devices}, Lampen: {leds}
Pause, die alte Beleuchtung ist an. Verbunden über {source}, Geräte: {devices}, Lampen: {leds}
Bleiben unberührt, weil sie keinen Direktmodus haben: {names}
Experimentell: noch nicht mit echten RGB-Geräten getestet. Ob es bei dir klappt oder nicht, schreib uns bitte ein GitHub-Issue.
Auf GitHub melden""",
    "fr": """Éclairage du PC (RGB)
Clavier, souris, ventilateurs et mémoire affichent les mêmes couleurs en mouvement que la lumière tournante de cette fenêtre. À l'arrêt de l'option ou du programme, l'ancien éclairage revient. Rien n'est installé.
Synchroniser l'éclairage du PC avec l'application
Connexion
OpenRGB atteint le plus d'appareils ; démarrez-y « SDK Server ». L'éclairage dynamique de Windows 11 ne demande aucun autre programme, mais n'agit que lorsque cette fenêtre est au premier plan.
Automatique : OpenRGB, sinon Windows (recommandé)
Seulement OpenRGB
Seulement l'éclairage dynamique de Windows
Effet
Couleurs
Comme dans la fenêtre
Répartition de la lumière
Chaque appareil affiche un tour complet
Une seule lumière traverse tous les appareils
Toutes les lampes de la même couleur
Quand le PC s'illumine
Toujours
Seulement quand cette fenêtre est au premier plan
Seulement quand des jeux tournent
Luminosité (pour cent)
Secondes par tour (0 = comme dans la fenêtre)
Tourner dans l'autre sens
Images par seconde (30 recommandé)
Rétablir ensuite l'ancien éclairage
Adresse du serveur OpenRGB
Port du serveur OpenRGB
Appareils qui participent
Chercher à nouveau
L'éclairage du PC n'est pas modifié.
Recherche d'éclairage …
Aucun éclairage pilotable trouvé. Démarrez OpenRGB et cliquez sur « Start Server » dans sa page « SDK Server », ou activez l'éclairage dynamique dans les paramètres Windows, sous Personnalisation. L'application continue de chercher.
Connecté via {source}. Appareils : {devices}, lampes : {leds}
En pause, l'ancien éclairage est actif. Connecté via {source}, appareils : {devices}, lampes : {leds}
Laissés tels quels, car sans mode direct : {names}
Expérimental : pas encore testé avec de vrais appareils RGB. Que cela fonctionne ou non chez vous, dites-le-nous dans une issue GitHub.
Signaler sur GitHub""",
    "es": """Iluminación del PC (RGB)
Teclado, ratón, ventiladores y memoria muestran los mismos colores en movimiento que la luz giratoria de esta ventana. Al desactivarlo o cerrar el programa vuelve la iluminación anterior. No se instala nada.
Sincronizar la iluminación del PC con la aplicación
Conexión
OpenRGB llega a más dispositivos; inicia allí «SDK Server». La iluminación dinámica de Windows 11 no necesita otro programa, pero solo funciona mientras esta ventana está delante.
Automático: OpenRGB y, si no, Windows (recomendado)
Solo OpenRGB
Solo la iluminación dinámica de Windows
Efecto
Colores
Como en la ventana
Cómo se reparte la luz
Cada dispositivo muestra una vuelta completa
Una luz recorre todos los dispositivos
Todas las lámparas del mismo color
Cuándo se ilumina el PC
Siempre
Solo mientras esta ventana está delante
Solo mientras hay juegos en marcha
Brillo (por ciento)
Segundos por vuelta (0 = como en la ventana)
Girar al revés
Imágenes por segundo (30 recomendado)
Restaurar después la iluminación anterior
Dirección del servidor OpenRGB
Puerto del servidor OpenRGB
Dispositivos que participan
Buscar de nuevo
La iluminación del PC no se modifica.
Buscando iluminación …
No se encontró iluminación controlable. Inicia OpenRGB y pulsa «Start Server» en su página «SDK Server», o activa la iluminación dinámica en la configuración de Windows, en Personalización. La aplicación sigue buscando.
Conectado mediante {source}. Dispositivos: {devices}, lámparas: {leds}
En pausa, con la iluminación anterior. Conectado mediante {source}, dispositivos: {devices}, lámparas: {leds}
No se tocan porque no tienen modo directo: {names}
Experimental: aún no se ha probado con dispositivos RGB reales. Te funcione o no, cuéntanoslo en una incidencia de GitHub.
Informar en GitHub""",
    "it": """Illuminazione del PC (RGB)
Tastiera, mouse, ventole e memoria mostrano gli stessi colori in movimento della luce rotante di questa finestra. Quando la disattivi o chiudi il programma, torna l'illuminazione precedente. Non viene installato nulla.
Sincronizza l'illuminazione del PC con l'app
Connessione
OpenRGB raggiunge più dispositivi; avvia lì «SDK Server». L'illuminazione dinamica di Windows 11 non richiede altri programmi, ma funziona solo quando questa finestra è in primo piano.
Automatico: OpenRGB, altrimenti Windows (consigliato)
Solo OpenRGB
Solo l'illuminazione dinamica di Windows
Effetto
Colori
Come nella finestra
Come si distribuisce la luce
Ogni dispositivo mostra un giro completo
Una luce attraversa tutti i dispositivi
Tutte le lampade dello stesso colore
Quando il PC si illumina
Sempre
Solo quando questa finestra è in primo piano
Solo mentre sono in corso dei giochi
Luminosità (percento)
Secondi per giro (0 = come nella finestra)
Gira al contrario
Immagini al secondo (30 consigliato)
Ripristina poi l'illuminazione precedente
Indirizzo del server OpenRGB
Porta del server OpenRGB
Dispositivi che partecipano
Cerca di nuovo
L'illuminazione del PC non viene modificata.
Ricerca dell'illuminazione …
Nessuna illuminazione controllabile trovata. Avvia OpenRGB e fai clic su «Start Server» nella pagina «SDK Server», oppure attiva l'illuminazione dinamica nelle impostazioni di Windows, in Personalizzazione. L'app continua a cercare.
Connesso tramite {source}. Dispositivi: {devices}, lampade: {leds}
In pausa, con l'illuminazione precedente. Connesso tramite {source}, dispositivi: {devices}, lampade: {leds}
Non toccati perché senza modalità diretta: {names}
Sperimentale: non ancora provato con veri dispositivi RGB. Che funzioni o no, faccelo sapere con una issue su GitHub.
Segnala su GitHub""",
    "pt-BR": """Iluminação do PC (RGB)
Teclado, mouse, ventoinhas e memória mostram as mesmas cores em movimento da luz giratória desta janela. Ao desligar a opção ou fechar o programa, a iluminação antiga volta. Nada é instalado.
Sincronizar a iluminação do PC com o app
Conexão
O OpenRGB alcança mais dispositivos; inicie nele o “SDK Server”. A iluminação dinâmica do Windows 11 não precisa de outro programa, mas só funciona enquanto esta janela está na frente.
Automático: OpenRGB, senão Windows (recomendado)
Só OpenRGB
Só a iluminação dinâmica do Windows
Efeito
Cores
Como na janela
Como a luz se distribui
Cada dispositivo mostra uma volta completa
Uma luz percorre todos os dispositivos
Todas as lâmpadas na mesma cor
Quando o PC se ilumina
Sempre
Só enquanto esta janela está na frente
Só enquanto há jogos rodando
Brilho (por cento)
Segundos por volta (0 = como na janela)
Girar ao contrário
Imagens por segundo (30 recomendado)
Restaurar depois a iluminação antiga
Endereço do servidor OpenRGB
Porta do servidor OpenRGB
Dispositivos que participam
Procurar de novo
A iluminação do PC não é alterada.
Procurando iluminação …
Nenhuma iluminação controlável encontrada. Inicie o OpenRGB e clique em “Start Server” na página “SDK Server”, ou ative a iluminação dinâmica nas configurações do Windows, em Personalização. O app continua procurando.
Conectado via {source}. Dispositivos: {devices}, lâmpadas: {leds}
Em pausa, com a iluminação antiga. Conectado via {source}, dispositivos: {devices}, lâmpadas: {leds}
Não são alterados porque não têm modo direto: {names}
Experimental: ainda não testado com dispositivos RGB reais. Funcionando ou não, conte para nós em uma issue no GitHub.
Relatar no GitHub""",
    "nl": """Pc-verlichting (RGB)
Toetsenbord, muis, ventilatoren en geheugen tonen dezelfde bewegende kleuren als het rondlopende licht van dit venster. Bij uitschakelen of afsluiten komt de oude verlichting terug. Er wordt niets geïnstalleerd.
Pc-verlichting met de app synchroniseren
Verbinding
OpenRGB bereikt de meeste apparaten; start daar ‘SDK Server’. Dynamische verlichting van Windows 11 heeft geen extra programma nodig, maar werkt alleen zolang dit venster vooraan staat.
Automatisch: OpenRGB, anders Windows (aanbevolen)
Alleen OpenRGB
Alleen dynamische verlichting van Windows
Effect
Kleuren
Zoals in het venster
Hoe het licht verdeeld wordt
Elk apparaat toont een hele ronde
Eén licht loopt door alle apparaten
Alle lampjes in dezelfde kleur
Wanneer de pc oplicht
Altijd
Alleen zolang dit venster vooraan staat
Alleen zolang er games draaien
Helderheid (procent)
Seconden per ronde (0 = zoals in het venster)
Andersom lopen
Beelden per seconde (30 aanbevolen)
Daarna de oude verlichting terugzetten
Adres van de OpenRGB-server
Poort van de OpenRGB-server
Apparaten die meedoen
Opnieuw zoeken
De pc-verlichting wordt niet gewijzigd.
Verlichting zoeken …
Geen bestuurbare verlichting gevonden. Start OpenRGB en klik op de pagina ‘SDK Server’ op ‘Start Server’, of zet dynamische verlichting aan in de Windows-instellingen onder Persoonlijke instellingen. De app blijft zoeken.
Verbonden via {source}. Apparaten: {devices}, lampjes: {leds}
Pauze, de oude verlichting is aan. Verbonden via {source}, apparaten: {devices}, lampjes: {leds}
Blijven ongemoeid omdat ze geen directe modus hebben: {names}
Experimenteel: nog niet getest met echte RGB-apparaten. Of het bij jou werkt of niet, laat het ons weten in een GitHub-issue.
Melden op GitHub""",
    "pl": """Podświetlenie komputera (RGB)
Klawiatura, mysz, wentylatory i pamięć pokazują te same ruchome kolory co krążące światło tego okna. Po wyłączeniu opcji lub zamknięciu programu wraca poprzednie podświetlenie. Nic nie jest instalowane.
Synchronizuj podświetlenie komputera z aplikacją
Połączenie
OpenRGB obsługuje najwięcej urządzeń; uruchom w nim „SDK Server”. Dynamiczne oświetlenie Windows 11 nie wymaga dodatkowego programu, ale działa tylko, gdy to okno jest na wierzchu.
Automatycznie: OpenRGB, w przeciwnym razie Windows (zalecane)
Tylko OpenRGB
Tylko dynamiczne oświetlenie Windows
Efekt
Kolory
Jak w oknie
Jak rozkłada się światło
Każde urządzenie pokazuje całe okrążenie
Jedno światło biegnie przez wszystkie urządzenia
Wszystkie diody w tym samym kolorze
Kiedy komputer świeci
Zawsze
Tylko gdy to okno jest na wierzchu
Tylko gdy działają gry
Jasność (procent)
Sekundy na okrążenie (0 = jak w oknie)
W przeciwnym kierunku
Obrazy na sekundę (zalecane 30)
Potem przywróć poprzednie podświetlenie
Adres serwera OpenRGB
Port serwera OpenRGB
Urządzenia, które biorą udział
Szukaj ponownie
Podświetlenie komputera nie jest zmieniane.
Szukanie podświetlenia …
Nie znaleziono podświetlenia, którym można sterować. Uruchom OpenRGB i kliknij „Start Server” na stronie „SDK Server” albo włącz dynamiczne oświetlenie w ustawieniach Windows w sekcji Personalizacja. Aplikacja szuka dalej.
Połączono przez {source}. Urządzenia: {devices}, diody: {leds}
Przerwa, działa poprzednie podświetlenie. Połączono przez {source}, urządzenia: {devices}, diody: {leds}
Pozostają bez zmian, bo nie mają trybu bezpośredniego: {names}
Eksperymentalne: jeszcze nie testowano z prawdziwymi urządzeniami RGB. Niezależnie od tego, czy u ciebie działa, napisz nam o tym w zgłoszeniu na GitHubie.
Zgłoś na GitHubie""",
    "ru": """Подсветка ПК (RGB)
Клавиатура, мышь, вентиляторы и память показывают те же движущиеся цвета, что и бегущий свет этого окна. При выключении или закрытии программы возвращается прежняя подсветка. Ничего не устанавливается.
Синхронизировать подсветку ПК с программой
Подключение
OpenRGB поддерживает больше всего устройств; запустите в нём «SDK Server». Динамическое освещение Windows 11 не требует другой программы, но работает, только пока это окно впереди.
Автоматически: OpenRGB, иначе Windows (рекомендуется)
Только OpenRGB
Только динамическое освещение Windows
Эффект
Цвета
Как в окне
Как распределяется свет
Каждое устройство показывает полный круг
Один огонёк бежит через все устройства
Все лампы одного цвета
Когда ПК светится
Всегда
Только пока это окно впереди
Только пока запущены игры
Яркость (проценты)
Секунд на круг (0 = как в окне)
В обратную сторону
Кадров в секунду (рекомендуется 30)
Потом вернуть прежнюю подсветку
Адрес сервера OpenRGB
Порт сервера OpenRGB
Участвующие устройства
Искать снова
Подсветка ПК не изменяется.
Поиск подсветки …
Управляемая подсветка не найдена. Запустите OpenRGB и нажмите «Start Server» на странице «SDK Server» или включите динамическое освещение в параметрах Windows в разделе «Персонализация». Программа продолжает искать.
Подключено через {source}. Устройств: {devices}, ламп: {leds}
Пауза, горит прежняя подсветка. Подключено через {source}, устройств: {devices}, ламп: {leds}
Не затрагиваются, так как у них нет прямого режима: {names}
Экспериментально: ещё не проверено на настоящих RGB-устройствах. Работает у вас или нет, сообщите нам, создав issue на GitHub.
Сообщить на GitHub""",
    "uk": """Підсвічування ПК (RGB)
Клавіатура, миша, вентилятори й пам'ять показують ті самі рухомі кольори, що й біжуче світло цього вікна. Після вимкнення або закриття програми повертається попереднє підсвічування. Нічого не встановлюється.
Синхронізувати підсвічування ПК з програмою
Підключення
OpenRGB підтримує найбільше пристроїв; запустіть у ньому «SDK Server». Динамічне освітлення Windows 11 не потребує іншої програми, але працює, лише поки це вікно попереду.
Автоматично: OpenRGB, інакше Windows (рекомендовано)
Лише OpenRGB
Лише динамічне освітлення Windows
Ефект
Кольори
Як у вікні
Як розподіляється світло
Кожен пристрій показує повне коло
Один вогник біжить через усі пристрої
Усі лампи одного кольору
Коли ПК світиться
Завжди
Лише поки це вікно попереду
Лише поки запущені ігри
Яскравість (відсотки)
Секунд на коло (0 = як у вікні)
У зворотному напрямку
Кадрів за секунду (рекомендовано 30)
Потім повернути попереднє підсвічування
Адреса сервера OpenRGB
Порт сервера OpenRGB
Пристрої, які беруть участь
Шукати знову
Підсвічування ПК не змінюється.
Пошук підсвічування …
Кероване підсвічування не знайдено. Запустіть OpenRGB і натисніть «Start Server» на сторінці «SDK Server» або увімкніть динамічне освітлення в параметрах Windows у розділі «Персоналізація». Програма шукає далі.
Підключено через {source}. Пристроїв: {devices}, ламп: {leds}
Пауза, світить попереднє підсвічування. Підключено через {source}, пристроїв: {devices}, ламп: {leds}
Не змінюються, бо не мають прямого режиму: {names}
Експериментально: ще не перевірено на справжніх RGB-пристроях. Працює у вас чи ні, повідомте нас, створивши issue на GitHub.
Повідомити на GitHub""",
    "tr": """PC aydınlatması (RGB)
Klavye, fare, fanlar ve bellek bu pencerenin dönen ışığıyla aynı hareketli renkleri gösterir. Kapattığında veya programdan çıktığında eski aydınlatma geri gelir. Hiçbir şey kurulmaz.
PC aydınlatmasını uygulamayla eşitle
Bağlantı
En çok cihaza OpenRGB ulaşır; orada “SDK Server”ı başlat. Windows 11 dinamik aydınlatması ek program gerektirmez, ama yalnızca bu pencere öndeyken çalışır.
Otomatik: OpenRGB, yoksa Windows (önerilir)
Yalnızca OpenRGB
Yalnızca Windows dinamik aydınlatması
Efekt
Renkler
Penceredeki gibi
Işığın dağılımı
Her cihaz tam bir tur gösterir
Tek bir ışık tüm cihazlardan geçer
Tüm lambalar aynı renkte
PC ne zaman ışıldasın
Her zaman
Yalnızca bu pencere öndeyken
Yalnızca oyunlar çalışırken
Parlaklık (yüzde)
Tur başına saniye (0 = penceredeki gibi)
Ters yönde dönsün
Saniyedeki görüntü (30 önerilir)
Sonra eski aydınlatmayı geri getir
OpenRGB sunucusunun adresi
OpenRGB sunucusunun bağlantı noktası
Katılan cihazlar
Yeniden ara
PC aydınlatması değiştirilmiyor.
Aydınlatma aranıyor …
Denetlenebilir aydınlatma bulunamadı. OpenRGB'yi başlatıp “SDK Server” sayfasında “Start Server”a tıkla ya da Windows ayarlarında Kişiselleştirme altında dinamik aydınlatmayı aç. Uygulama aramayı sürdürüyor.
{source} ile bağlı. Cihaz: {devices}, lamba: {leds}
Ara verildi, eski aydınlatma açık. {source} ile bağlı, cihaz: {devices}, lamba: {leds}
Doğrudan modu olmadığı için dokunulmuyor: {names}
Deneysel: henüz gerçek RGB cihazlarla denenmedi. Sende çalışsa da çalışmasa da lütfen bir GitHub issue ile bize yaz.
GitHub'da bildir""",
    "ja": """PCの照明（RGB）
キーボード、マウス、ファン、メモリが、このウィンドウの周回ライトと同じ動く色で光ります。オフにするかプログラムを終了すると、元の照明に戻ります。何もインストールされません。
PCの照明をアプリと同期する
接続
OpenRGBが最も多くの機器に対応します。OpenRGBで「SDK Server」を開始してください。Windows 11の動的ライティングは追加のプログラムが不要ですが、このウィンドウが手前にある間だけ働きます。
自動：OpenRGB、なければWindows（推奨）
OpenRGBのみ
Windowsの動的ライティングのみ
効果
色
ウィンドウと同じ
光の広がり方
各機器が1周分を表示
1つの光がすべての機器を通り抜ける
すべてのランプを同じ色に
PCが光るとき
常に
このウィンドウが手前にある間だけ
ゲームの実行中だけ
明るさ（パーセント）
1周の秒数（0 = ウィンドウと同じ）
逆向きに回る
1秒あたりの画像数（推奨 30）
終わったら元の照明に戻す
OpenRGBサーバーのアドレス
OpenRGBサーバーのポート
参加する機器
もう一度探す
PCの照明は変更していません。
照明を探しています …
制御できる照明が見つかりません。OpenRGBを起動して「SDK Server」ページの「Start Server」をクリックするか、Windowsの設定の「個人用設定」で動的ライティングをオンにしてください。アプリは探し続けます。
{source}で接続中。機器：{devices}、ランプ：{leds}
休止中、元の照明が点いています。{source}で接続中、機器：{devices}、ランプ：{leds}
ダイレクトモードがないため変更しません：{names}
試験的な機能：実際のRGB機器ではまだテストされていません。動いた場合も動かない場合も、GitHubのIssueでお知らせください。
GitHubで報告""",
    "zh-CN": """电脑灯光（RGB）
键盘、鼠标、风扇和内存会显示与此窗口环绕灯光相同的流动颜色。关闭此选项或退出程序后，会恢复原来的灯光。不会安装任何东西。
让电脑灯光与应用同步
连接方式
OpenRGB 支持的设备最多；请在其中启动“SDK Server”。Windows 11 动态照明不需要其他程序，但只在此窗口位于最前面时有效。
自动：OpenRGB，否则 Windows（推荐）
仅 OpenRGB
仅 Windows 动态照明
效果
颜色
与窗口相同
灯光如何分布
每个设备显示完整一圈
一道光穿过所有设备
所有灯珠颜色相同
电脑何时亮起
始终
仅当此窗口位于最前面时
仅当有游戏运行时
亮度（百分比）
每圈秒数（0 = 与窗口相同）
反方向运行
每秒画面数（推荐 30）
之后恢复原来的灯光
OpenRGB 服务器地址
OpenRGB 服务器端口
参与的设备
重新搜索
未更改电脑灯光。
正在搜索灯光 …
未找到可控制的灯光。请启动 OpenRGB 并在“SDK Server”页面点击“Start Server”，或在 Windows 设置的“个性化”中打开动态照明。应用会继续搜索。
已通过 {source} 连接。设备：{devices}，灯珠：{leds}
暂停中，显示原来的灯光。已通过 {source} 连接，设备：{devices}，灯珠：{leds}
没有直接模式，因此保持不变：{names}
实验性功能：尚未用真实的 RGB 设备测试。无论是否能用，请通过 GitHub Issue 告诉我们。
在 GitHub 上反馈""",
    "zh-TW": """電腦燈光（RGB）
鍵盤、滑鼠、風扇和記憶體會顯示與此視窗環繞燈光相同的流動顏色。關閉此選項或結束程式後，會恢復原來的燈光。不會安裝任何東西。
讓電腦燈光與應用程式同步
連線方式
OpenRGB 支援的裝置最多；請在其中啟動「SDK Server」。Windows 11 動態照明不需要其他程式，但只在此視窗位於最前面時有效。
自動：OpenRGB，否則 Windows（建議）
僅 OpenRGB
僅 Windows 動態照明
效果
顏色
與視窗相同
燈光如何分布
每個裝置顯示完整一圈
一道光穿過所有裝置
所有燈珠顏色相同
電腦何時亮起
永遠
僅當此視窗位於最前面時
僅當有遊戲執行時
亮度（百分比）
每圈秒數（0 = 與視窗相同）
反方向運行
每秒畫面數（建議 30）
之後恢復原來的燈光
OpenRGB 伺服器位址
OpenRGB 伺服器連接埠
參與的裝置
重新搜尋
未變更電腦燈光。
正在搜尋燈光 …
找不到可控制的燈光。請啟動 OpenRGB 並在「SDK Server」頁面點選「Start Server」，或在 Windows 設定的「個人化」中開啟動態照明。應用程式會繼續搜尋。
已透過 {source} 連線。裝置：{devices}，燈珠：{leds}
暫停中，顯示原來的燈光。已透過 {source} 連線，裝置：{devices}，燈珠：{leds}
沒有直接模式，因此保持不變：{names}
實驗性功能：尚未用真實的 RGB 裝置測試。無論是否能用，請透過 GitHub Issue 告訴我們。
在 GitHub 上回報""",
    "ko": """PC 조명(RGB)
키보드, 마우스, 팬, 메모리가 이 창의 회전 조명과 같은 움직이는 색을 보여 줍니다. 끄거나 프로그램을 닫으면 이전 조명으로 돌아갑니다. 아무것도 설치하지 않습니다.
PC 조명을 앱과 동기화
연결
OpenRGB가 가장 많은 기기를 지원합니다. OpenRGB에서 ‘SDK Server’를 시작하세요. Windows 11 동적 조명은 추가 프로그램이 필요 없지만 이 창이 맨 앞에 있을 때만 작동합니다.
자동: OpenRGB, 없으면 Windows(권장)
OpenRGB만
Windows 동적 조명만
효과
색상
창과 같게
빛이 퍼지는 방식
기기마다 한 바퀴 전체 표시
빛 하나가 모든 기기를 지나감
모든 램프를 같은 색으로
PC가 빛나는 때
항상
이 창이 맨 앞에 있을 때만
게임이 실행 중일 때만
밝기(퍼센트)
한 바퀴 시간(초, 0 = 창과 같게)
반대 방향으로 돌기
초당 화면 수(30 권장)
끝나면 이전 조명으로 되돌리기
OpenRGB 서버 주소
OpenRGB 서버 포트
참여하는 기기
다시 찾기
PC 조명을 바꾸지 않고 있습니다.
조명을 찾는 중 …
제어할 수 있는 조명을 찾지 못했습니다. OpenRGB를 시작하고 ‘SDK Server’ 페이지에서 ‘Start Server’를 누르거나, Windows 설정의 개인 설정에서 동적 조명을 켜세요. 앱이 계속 찾습니다.
{source}(으)로 연결됨. 기기: {devices}, 램프: {leds}
쉬는 중, 이전 조명이 켜져 있습니다. {source}(으)로 연결됨, 기기: {devices}, 램프: {leds}
다이렉트 모드가 없어 그대로 둠: {names}
실험 기능: 아직 실제 RGB 기기로 테스트하지 않았습니다. 작동하든 안 하든 GitHub 이슈로 알려 주세요.
GitHub에 알리기""",
    "ar": """إضاءة الحاسوب (RGB)
تعرض لوحة المفاتيح والفأرة والمراوح والذاكرة الألوان المتحركة نفسها للضوء الدائر في هذه النافذة. عند الإيقاف أو إغلاق البرنامج تعود الإضاءة السابقة. لا يُثبَّت أي شيء.
مزامنة إضاءة الحاسوب مع التطبيق
الاتصال
يصل OpenRGB إلى أكبر عدد من الأجهزة؛ شغّل فيه «SDK Server». الإضاءة الديناميكية في Windows 11 لا تحتاج إلى برنامج آخر، لكنها تعمل فقط ما دامت هذه النافذة في المقدمة.
تلقائي: OpenRGB وإلا Windows (موصى به)
OpenRGB فقط
الإضاءة الديناميكية في Windows فقط
التأثير
الألوان
كما في النافذة
كيف يتوزع الضوء
كل جهاز يعرض دورة كاملة
ضوء واحد يمر عبر كل الأجهزة
كل المصابيح باللون نفسه
متى يضيء الحاسوب
دائمًا
فقط ما دامت هذه النافذة في المقدمة
فقط أثناء تشغيل الألعاب
السطوع (بالمئة)
الثواني لكل دورة (0 = كما في النافذة)
الدوران بالعكس
الصور في الثانية (يوصى بـ 30)
استعادة الإضاءة السابقة بعد ذلك
عنوان خادم OpenRGB
منفذ خادم OpenRGB
الأجهزة المشاركة
البحث مجددًا
لا يجري تغيير إضاءة الحاسوب.
جارٍ البحث عن إضاءة …
لم يُعثر على إضاءة يمكن التحكم بها. شغّل OpenRGB وانقر «Start Server» في صفحة «SDK Server»، أو فعّل الإضاءة الديناميكية في إعدادات Windows ضمن «التخصيص». يواصل التطبيق البحث.
متصل عبر {source}. الأجهزة: {devices}، المصابيح: {leds}
استراحة، الإضاءة السابقة تعمل. متصل عبر {source}، الأجهزة: {devices}، المصابيح: {leds}
تبقى كما هي لعدم وجود وضع مباشر فيها: {names}
تجريبي: لم يُختبر بعد مع أجهزة RGB حقيقية. سواء عمل لديك أم لا، أخبرنا من فضلك عبر Issue على GitHub.
الإبلاغ على GitHub""",
    "hi": """पीसी की रोशनी (RGB)
कीबोर्ड, माउस, पंखे और मेमोरी वही चलते रंग दिखाते हैं जो इस विंडो की घूमती रोशनी में हैं। बंद करने या प्रोग्राम से बाहर निकलने पर पुरानी रोशनी लौट आती है। कुछ भी इंस्टॉल नहीं होता।
पीसी की रोशनी को ऐप के साथ मिलाएँ
कनेक्शन
OpenRGB सबसे ज़्यादा डिवाइस तक पहुँचता है; उसमें “SDK Server” चालू करें। Windows 11 की डायनामिक लाइटिंग को दूसरा प्रोग्राम नहीं चाहिए, पर वह तभी काम करती है जब यह विंडो सबसे आगे हो।
अपने आप: OpenRGB, नहीं तो Windows (अनुशंसित)
केवल OpenRGB
केवल Windows डायनामिक लाइटिंग
प्रभाव
रंग
विंडो जैसा
रोशनी कैसे फैले
हर डिवाइस पूरा चक्कर दिखाए
एक रोशनी सभी डिवाइस से गुज़रे
सभी लैंप एक ही रंग में
पीसी कब चमके
हमेशा
केवल जब यह विंडो सबसे आगे हो
केवल जब गेम चल रहे हों
चमक (प्रतिशत)
प्रति चक्कर सेकंड (0 = विंडो जैसा)
उल्टी दिशा में घूमे
प्रति सेकंड चित्र (30 अनुशंसित)
बाद में पुरानी रोशनी लौटाएँ
OpenRGB सर्वर का पता
OpenRGB सर्वर का पोर्ट
शामिल डिवाइस
फिर खोजें
पीसी की रोशनी नहीं बदली जा रही है।
रोशनी खोजी जा रही है …
नियंत्रित होने वाली कोई रोशनी नहीं मिली। OpenRGB चालू करें और उसके “SDK Server” पेज पर “Start Server” पर क्लिक करें, या Windows सेटिंग्स में वैयक्तिकरण के अंतर्गत डायनामिक लाइटिंग चालू करें। ऐप खोजता रहेगा।
{source} से जुड़ा है। डिवाइस: {devices}, लैंप: {leds}
विराम, पुरानी रोशनी चालू है। {source} से जुड़ा है, डिवाइस: {devices}, लैंप: {leds}
डायरेक्ट मोड न होने से इन्हें नहीं छेड़ा जाता: {names}
प्रायोगिक: असली RGB डिवाइस के साथ अभी जाँचा नहीं गया। आपके यहाँ चले या न चले, कृपया GitHub issue में हमें बताएँ।
GitHub पर बताएँ""",
}

TEXTS = {lang: dict(zip(KEYS, text.split("\n"), strict=True)) for lang, text in _LINES.items()}
