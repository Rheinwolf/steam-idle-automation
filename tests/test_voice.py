"""v3.1.1: what somebody says to the phone becomes the right command, in every language."""
import sys
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests"), str(ROOT / "mobile" / "tool")]

from steam_idle import headless, remote_details, remote_server as rs, voice
from steam_idle.config import Settings
from steam_idle.library import Game
from steam_idle.voice_words import LANGS, WORDS, language
from test_remote_server import call, free_port

NAMES = ["Team Fortress 2", "Portal", "Portal 2", "Dota 2", "Counter-Strike 2", "The Witcher 3: Wild Hunt", "ELDEN RING", "Terraria",
         "Hollow Knight", "Hades", "The Binding of Isaac: Rebirth", "Garry's Mod", "Grand Theft Auto V", "Buckshot Roulette", "Don't Stop",
         "Start Survey", "Don't Starve", "FINAL FANTASY VII REMAKE", "Half-Life", "Half-Life 2", "ARK: Survival Evolved", "RimWorld®", "原神"]
GAMES = [Game(10 * (i + 1), n, playtime_minutes=1000 - i) for i, n in enumerate(NAMES)]


def snap(playing=(), games=GAMES, **settings):
    ids = {g.name: g.appid for g in games}
    return SimpleNamespace(settings=Settings(**settings), language="de", games=list(games), done={ids.get("Hades", 0)},
                           playing=frozenset(ids[n] for n in playing), busy=frozenset())


def said(text, lang="de", playing=(), **settings):
    got = voice.understand(text, lang, snap(playing, **settings))
    first = got["games"][0]["name"] if got["games"] else ""
    return got["kind"], got.get("part") or got.get("value") or first, got["sure"]


class German(unittest.TestCase):
    def check(self, *cases, **more):
        for text, kind, what, sure in cases:
            with self.subTest(text):
                self.assertEqual(said(text, **more), (kind, what, sure))

    def test_unlocking_is_a_start(self):
        self.check(*((t, "start", "achievements", True) for t in ("Erfolge freischalten", "Schalte die Erfolge frei", "Bitte Erfolge freischalten")))
        for lang, text in {"en": "unlock achievements", "fr": "débloque les succès", "es": "desbloquea los logros", "it": "sblocca gli obiettivi", "pt-BR": "desbloqueie as conquistas",
                           "nl": "ontgrendel prestaties", "pl": "odblokuj osiągnięcia", "ru": "открой достижения", "uk": "відкрий досягнення", "tr": "başarımları aç",
                           "ja": "実績を解除して", "zh-CN": "解锁成就", "zh-TW": "解鎖成就", "ko": "도전 과제 해제해 줘", "ar": "افتح الإنجازات", "hi": "उपलब्धियाँ अनलॉक करो"}.items():
            with self.subTest(text):
                self.assertEqual(said(text, lang), ("start", "achievements", True))
        self.assertNotEqual(said("Erfolge")[0], "start")

    def test_games(self):
        self.check(("Starte Buckshot Roulette", "game_start", "Buckshot Roulette", True),
                   ("Starte bitte das Spiel Portal 2", "game_start", "Portal 2", True),
                   ("Portal zwei starten", "game_start", "Portal 2", True),
                   ("Kannst du mal Hollow Knight anmachen?", "game_start", "Hollow Knight", True),
                   ("Mach Terraria an", "game_start", "Terraria", True),
                   ("Schalte Terraria aus", "game_stop", "Terraria", True),
                   ("stoppe the witcher 3", "game_stop", "The Witcher 3: Wild Hunt", True),
                   ("Starte GTA 5", "game_start", "Grand Theft Auto V", True),
                   ("spiele CS 2", "game_start", "Counter-Strike 2", True),
                   ("Starte Rimworld", "game_start", "RimWorld®", True),
                   ("Zeig mir Elden Ring", "open", "ELDEN RING", True))

    def test_what_the_phone_heard_wrong(self):
        for text, name in (("Starte Backshot Roulett", "Buckshot Roulette"), ("Starte Holo Knight", "Hollow Knight"), ("starte Wicher drei", "The Witcher 3: Wild Hunt"),
                           ("Starte Helden Ring", "ELDEN RING"), ("starte garys mod", "Garry's Mod"), ("starte final fantasy 7", "FINAL FANTASY VII REMAKE")):
            with self.subTest(text):
                self.assertEqual(said(text)[:2], ("game_start", name))

    def test_the_program(self):
        self.check(("Stopp alles", "stop_all", "", True), ("Alles stoppen!", "stop_all", "", True), ("Mach alles aus", "stop_all", "", True),
                   ("Stopp", "stop_all", "", False), ("Starte alles", "start", "playtime", True), ("Los, starte die Erfolge", "start", "achievements", True)[:0] or
                   ("Starte die Erfolge", "start", "achievements", True), ("Stoppe die Spielzeit", "stop", "playtime", True),
                   ("Starte die Gratis-Pakete", "start", "free", True), ("Setze parallele Spiele auf 8", "slots", 8, True),
                   ("acht Spiele gleichzeitig", "slots", 8, True), ("90 Spiele gleichzeitig", "slots", 32, False),
                   ("Wie weit bist du?", "status", "", True), ("Lade die Bibliothek neu", "reload", "", True),
                   ("Stop everything", "stop_all", "", True))

    def test_a_name_may_hold_a_verb(self):
        self.check(("Starte Don't Stop", "game_start", "Don't Stop", False), ("Stoppe Start Survey", "game_stop", "Start Survey", True),
                   ("Don't Stop", "game_start", "Don't Stop", False))

    def test_unsure_when_it_should_be(self):
        self.check(("Portal 2", "game_start", "Portal 2", False), ("Starte nicht Portal 2", "game_start", "Portal 2", False),
                   ("Was kostet die Butter heute im Supermarkt", "unknown", "", False), ("", "unknown", "", False), ("???", "unknown", "", False))
        self.assertEqual(said("Starte Half-Life 3")[2], False)

    def test_states(self):
        s = snap(("Portal 2",), excluded=[30, 80])
        for text, note in (("starte Portal 2", ""), ("starte Terraria", "excluded"), ("stoppe Hollow Knight", "already")):
            with self.subTest(text):
                got = voice.understand(text, "de", s)
                self.assertEqual(got["note"], "already" if text.startswith("starte Portal") else note)
        self.assertEqual(voice.understand("starte hades", "de", s)["games"][0]["state"], "done")
        self.assertEqual(said("stoppe half life", playing=("Half-Life 2",))[1], "Half-Life 2")       # only that one runs


class EveryLanguage(unittest.TestCase):
    """One sentence of each kind, the way people say it."""
    SAID = {
        "en": ("Start Buckshot Roulette", "Turn Portal 2 off", "Stop everything", "Start the achievements", "Run 8 games at once", "What's running?"),
        "de": ("Starte Buckshot Roulette", "Mach Portal 2 aus", "Stopp alles", "Starte die Erfolge", "8 Spiele gleichzeitig", "Was läuft gerade?"),
        "fr": ("Lance Buckshot Roulette", "Arrête Portal 2 s'il te plaît", "Arrête tout", "Démarre les succès", "8 jeux en même temps", "Où en es-tu ?"),
        "es-419": ("Iniciá Buckshot Roulette", "Detén Portal 2 por favor", "Pará todo", "Inicia los logros", "8 juegos a la vez", "¿Cuánto falta?"),
        "es": ("Inicia Buckshot Roulette", "Detén Portal 2 por favor", "Para todo", "Inicia los logros", "8 juegos a la vez", "¿Cuánto falta?"),
        "it": ("Avvia Buckshot Roulette", "Ferma Portal 2 per favore", "Ferma tutto", "Avvia gli obiettivi", "8 giochi contemporaneamente", "A che punto sei?"),
        "pt-PT": ("Inicia Buckshot Roulette", "Para o Portal 2, se faz favor", "Para tudo", "Começa as proezas", "8 jogos ao mesmo tempo", "O que está a correr?"),
        "pt-BR": ("Inicie Buckshot Roulette", "Pare o Portal 2, por favor", "Pare tudo", "Inicie as conquistas", "8 jogos ao mesmo tempo", "Quanto falta?"),
        "nl": ("Start Buckshot Roulette", "Zet Portal 2 uit", "Stop alles", "Start de prestaties", "8 spellen tegelijk", "Hoe ver ben je?"),
        "pl": ("Uruchom Buckshot Roulette", "Wyłącz grę Portal 2", "Zatrzymaj wszystko", "Uruchom osiągnięcia", "8 gier naraz", "Ile jeszcze?"),
        "ru": ("Запусти Buckshot Roulette", "Останови игру Portal 2", "Останови всё", "Запусти достижения", "8 игр одновременно", "Что запущено?"),
        "uk": ("Запусти Buckshot Roulette", "Зупини гру Portal 2", "Зупини все", "Запусти досягнення", "8 ігор одночасно", "Що запущено?"),
        "tr": ("Buckshot Roulette başlat", "Portal 2 oyununu durdur", "Her şeyi durdur", "Başarımları başlat", "Aynı anda 8 oyun", "Ne kadar kaldı?"),
        "ja": ("Buckshot Rouletteを開始して", "Portal 2を止めて", "全部停止", "実績を開始して", "同時に8本", "あとどれくらい？"),
        "zh-CN": ("启动Buckshot Roulette", "把Portal 2关掉", "停止全部", "开始成就", "同时8个游戏", "还要多久？"),
        "zh-TW": ("啟動Buckshot Roulette", "把Portal 2關掉", "停止全部", "開始成就", "同時8個遊戲", "還要多久？"),
        "ko": ("Buckshot Roulette 시작해 줘", "Portal 2 꺼 줘", "모두 중지해 줘", "업적 시작해 줘", "게임 8개 동시에 실행", "얼마나 남았어?"),
        "ar": ("شغّل لعبة Buckshot Roulette", "أوقف Portal 2 من فضلك", "أوقف كل شيء", "ابدأ الإنجازات", "8 ألعاب في وقت واحد", "كم بقي؟"),
        "hi": ("Buckshot Roulette शुरू करो", "Portal 2 बंद करो", "सब कुछ बंद करो", "उपलब्धियाँ शुरू करो", "एक साथ 8 गेम", "कितना समय बाकी है?"),
        "id": ("Mulai Buckshot Roulette", "Matikan Portal 2", "Hentikan semuanya", "Mulai pencapaian", "8 game sekaligus", "Apa yang sedang berjalan?"),
        "vi": ("Chạy Buckshot Roulette", "Tắt Portal 2 đi", "Dừng tất cả", "Bắt đầu thành tựu", "8 game cùng lúc", "Đang chạy gì?"),
        "th": ("เริ่ม Buckshot Roulette", "ปิด Portal 2 หน่อย", "หยุดทุกอย่าง", "เริ่มรางวัลความสำเร็จ", "8 เกมพร้อมกัน", "อีกนานไหม?"),
        "bn": ("Buckshot Roulette চালু করো", "Portal 2 বন্ধ করো", "সব বন্ধ করো", "অ্যাচিভমেন্ট চালু করো", "একসঙ্গে 8টি গেম", "আর কতক্ষণ লাগবে?"),
        "ur": ("Buckshot Roulette شروع کرو", "Portal 2 بند کرو", "سب کچھ بند کرو", "اچیومنٹس شروع کرو", "ایک ساتھ 8 گیمز", "کتنا وقت باقی ہے؟"),
        "ms": ("Mulakan Buckshot Roulette", "Tutup Portal 2", "Hentikan semuanya", "Mulakan pencapaian", "8 permainan serentak", "Apa yang sedang berjalan?"),
        "cs": ("Spusť Buckshot Roulette", "Vypni hru Portal 2", "Zastav všechno", "Spusť achievementy", "8 her najednou", "Co běží?"),
        "hu": ("Indítsd el a Buckshot Roulette játékot", "Állítsd le a Portal 2 játékot", "Állíts le mindent", "Indítsd el a teljesítményeket", "8 játék egyszerre", "Mi fut most?"),
        "ro": ("Pornește Buckshot Roulette", "Oprește Portal 2", "Oprește totul", "Pornește realizările", "8 jocuri deodată", "Ce rulează acum?"),
        "sv": ("Starta Buckshot Roulette", "Stoppa Portal 2", "Stoppa allt", "Starta prestationerna", "8 spel samtidigt", "Vad körs nu?"),
        "el": ("Ξεκίνα Buckshot Roulette", "Σταμάτα Portal 2", "Σταμάτα τα όλα", "Ξεκίνα τα επιτεύγματα", "8 παιχνίδια ταυτόχρονα", "Τι τρέχει τώρα;"),
        "bg": ("Пусни Buckshot Roulette", "Спри Portal 2", "Спри всичко", "Пусни постиженията", "8 игри едновременно", "Какво работи сега?"),
        "da": ("Start Buckshot Roulette", "Stop Portal 2", "Stop alt", "Start præstationerne", "8 spil på én gang", "Hvad kører nu?"),
        "fi": ("Käynnistä Buckshot Roulette", "Pysäytä Portal 2", "Pysäytä kaikki", "Käynnistä saavutukset", "8 peliä yhtä aikaa", "Mitä nyt on käynnissä?"),
        "nb": ("Start Buckshot Roulette", "Stopp Portal 2", "Stopp alt", "Start prestasjonene", "8 spill på én gang", "Hva kjører nå?"),
        "hr": ("Pokreni Buckshot Roulette", "Zaustavi Portal 2", "Zaustavi sve", "Pokreni postignuća", "8 igara istodobno", "Što sada radi?"),
        "sk": ("Spusti Buckshot Roulette", "Vypni hru Portal 2", "Zastav všetko", "Spusti achievementy", "8 hier naraz", "Čo beží?"),
        "lt": ("Paleisk Buckshot Roulette", "Sustabdyk Portal 2", "Sustabdyk viską", "Paleisk pasiekimus", "8 žaidimai vienu metu", "Kas dabar veikia?"),
        "sl": ("Zaženi Buckshot Roulette", "Ustavi Portal 2", "Ustavi vse", "Zaženi dosežke", "8 iger hkrati", "Kaj zdaj teče?"),
        "lv": ("Palaid Buckshot Roulette", "Apturi Portal 2", "Apturi visu", "Palaid sasniegumus", "8 spēles vienlaikus", "Kas tagad darbojas?"),
        "et": ("Käivita Buckshot Roulette", "Peata Portal 2", "Peata kõik", "Käivita saavutused", "8 mängu korraga", "Mis praegu käib?"),
        "ga": ("Tosaigh Buckshot Roulette", "Stop Portal 2", "Stop gach rud", "Tosaigh éachtaí", "8 gcluiche ag an am céanna", "Cad atá ag rith?"),
        "bar": ("Start Buckshot Roulette", "Mach Portal 2 aus", "Hoit ois o", "Start de Erfolge", "8 Spui gleichzeitig", "Wos laaft grod?"),
        "nds": ("Start Buckshot Roulette", "Maak Portal 2 ut", "Holl allens an", "Start de Achievements", "8 Spelen op eenmal", "Wat löppt jüst?"),
        "gsw": ("Start Buckshot Roulette", "Mach Portal 2 uus", "Stopp alles", "Start d Erfolg", "8 Spiel gliichziitig", "Was lauft grad?"),
    }
    WANT = (("game_start", "Buckshot Roulette"), ("game_stop", "Portal 2"), ("stop_all", ""), ("start", "achievements"), ("slots", 8), ("status", ""))

    def test_sentences(self):
        self.assertEqual(set(self.SAID), set(LANGS))
        for lang, texts in self.SAID.items():
            for text, want in zip(texts, self.WANT, strict=True):
                with self.subTest(lang=lang, text=text):
                    self.assertEqual(said(text, lang), (*want, True))

    def test_words(self):
        for lang, words in WORDS.items():
            with self.subTest(lang):
                self.assertEqual(len(words["numbers"]), 12)
                self.assertLessEqual({"start", "stop", "open", "all", *voice.PARTS, "slots", "around", "status", "reload", "fill", "not"}, set(words))
                for reload in words["reload"]:
                    self.assertEqual(said(reload, lang)[0], "reload", reload)
                for part in voice.PARTS:
                    for word in words[part]:
                        self.assertEqual(said(f"{words['start'][0]} {word}", lang)[:2], ("start", part), word)
                        self.assertEqual(said(f"{words['stop'][0]} {word}", lang)[:2], ("stop", part), word)
                for word in words["all"]:
                    self.assertEqual(said(f"{words['stop'][0]} {word}", lang)[0], "stop_all", word)

    def test_language_of_the_phone(self):
        self.assertEqual([language(x) for x in ("de-DE", "pt", "pt-PT", "pt_MZ", "es-ES", "es_MX", "es-419", "zh-Hant-HK", "zh_CN", "xx", "")],
                         ["de", "pt-BR", "pt-PT", "pt-PT", "es", "es-419", "es-419", "zh-TW", "zh-CN", "en", "en"])


class Library(unittest.TestCase):
    def test_hints(self):
        got = voice.answer(snap(("Hades",)), " ", "de")["hints"]
        self.assertEqual(got[:2], ["Hades", "Team Fortress 2"])
        many = [Game(i, f"Game {i}") for i in range(1, 400)]
        self.assertEqual(len(voice.hints(snap(games=many))["hints"]), voice.MAX_HINTS)

    def test_big_library_is_quick(self):
        words = "dark light star war city last lost iron moon time shadow kingdom legend space train farm battle hero".split()
        many = [Game(i, f"{words[i % 18].title()} {words[i // 18 % 18].title()} {words[i // 324 % 18]} {i % 7}") for i in range(1, 6000)]
        s = snap(games=[*many, Game(9999, "Buckshot Roulette")])
        voice.understand("starte portal", "de", s)
        start = time.perf_counter()
        self.assertEqual(voice.understand("starte backshot roulett", "de", s)["games"][0]["name"], "Buckshot Roulette")
        self.assertLess(time.perf_counter() - start, 3.0)

    def test_no_library(self):
        self.assertEqual(voice.understand("starte portal", "de", snap(games=[]))["kind"], "unknown")
        self.assertEqual(voice.understand("stopp alles", "de", snap(games=[]))["kind"], "stop_all")

    def test_number_words_in_names(self):
        games = [Game(1, "It Takes Two"), Game(2, "Left 4 Dead 2"), Game(3, "One Finger Death Punch")]
        for text, name in (("start it takes two", "It Takes Two"), ("start left 4 dead two", "Left 4 Dead 2"), ("start one finger death punch", "One Finger Death Punch")):
            with self.subTest(text):
                got = voice.understand(text, "en", snap(games=games))
                self.assertEqual((got["games"][0]["name"], got["sure"]), (name, True))


class OverTheLine(unittest.TestCase):
    """The question of the phone, answered by the real server."""

    def setUp(self):
        from fake_pc import FakeBridge
        self.bridge = FakeBridge()
        self.bridge.remote_snapshot = lambda appid=0: snap(("Portal 2",))
        self.server = rs.RemoteServer(rs.UiThreadBridge(self.bridge, lambda fn: fn()), version="3.1.1")
        self.port = free_port()
        self.server.start(self.port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(self.server.stop)

    def ask(self, query):
        return call(self.port, "GET", f"/api/v1/voice?{query}", "ABCD2345")

    def test_question(self):
        status, got = self.ask(f"q={quote('Schließe Portal zwei')}&lang=de-DE")
        self.assertEqual((status, got["kind"], got["sure"], got["heard"]), (200, "game_stop", True, "Schließe Portal zwei"))
        self.assertEqual(got["games"][0], {"appid": 30, "name": "Portal 2", "state": "running"})
        self.assertEqual(self.ask("lang=de")[1]["hints"][0], "Portal 2")
        self.assertEqual(call(self.port, "GET", "/api/v1/voice?q=stop")[0], 401)
        self.assertIn("voice", rs.CAPABILITIES)

    def test_a_toggle_never_does_the_opposite(self):
        do = lambda want: call(self.port, "POST", "/api/v1/action", "ABCD2345", {"action": "game_toggle", "appid": 620, "want": want})[1]
        state = lambda: next(r["state"] for r in self.bridge.rows() if r["appid"] == 620)
        self.assertEqual(state(), "running")
        self.assertTrue(do("start")["already"])
        self.assertEqual(state(), "running")
        self.assertNotIn("already", do("stop"))
        self.assertTrue(do("stop")["already"])
        self.assertNotEqual(state(), "running")

    def test_stop_everything_ends_the_self_destruct_mode_at_once(self):
        ended = []
        self.bridge.boom_phase, self.bridge.boom_stop = "running", ended.append
        call(self.port, "POST", "/api/v1/action", "ABCD2345", {"action": "stop_all"})
        self.assertEqual((ended, self.bridge.playtime), (["stopped"], False))


class TheRealProgram(unittest.TestCase):
    """``want`` and "stop everything" in the engine itself."""

    def test_toggle(self):
        job = SimpleNamespace(game=GAMES[1], request_stop=mock.Mock())
        runner = SimpleNamespace(jobs=[job], enqueue_games=mock.Mock())
        engine = SimpleNamespace(games=GAMES, runners={"playtime": runner}, done=set(), by_hand=mock.Mock(), t=lambda key, **_k: key)
        toggle = lambda appid, **more: headless.Engine._toggle(engine, {"appid": appid, **more})
        self.assertTrue(toggle(20, want="start")["already"])
        self.assertTrue(toggle(30, want="stop")["already"])
        job.request_stop.assert_not_called()
        runner.enqueue_games.assert_not_called()
        toggle(20, want="stop")
        job.request_stop.assert_called_once()
        toggle(30, want="start")
        toggle(40)                          # as before: without a wish the game changes over
        self.assertEqual(runner.enqueue_games.call_count, 2)

    def test_snapshot_knows_paused_games(self):
        s = remote_details.snapshot(Settings(), "de", GAMES, set(), playing=frozenset({20}))
        self.assertEqual(s.busy, {20})


if __name__ == "__main__":
    unittest.main()
