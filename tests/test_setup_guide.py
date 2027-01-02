"""Setup assistant (v2.9.1) without its window: what an answer changes, who sees it, where the caches go."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, setup_guide as sg


def after(settings, question, answer):
    for key, value in sg.changes(question, answer, settings).items():
        assert type(value) is type(getattr(settings, key)), key
        setattr(settings, key, value)
    return settings


class AnswersTest(unittest.TestCase):
    def test_every_answer_is_read_back_as_itself(self):
        for question, answers in sg.QUESTIONS.items():
            for start in answers:
                for answer in answers:
                    s = after(after(cfg.Settings(), question, start), question, answer)
                    self.assertEqual(sg.read(s)[question], answer, (question, start))
                    self.assertEqual(sg.changes(question, answer, s), {}, "the same answer leaves everything alone")

    def test_recommendations_exist_and_the_ai_stays_out_unless_wanted(self):
        self.assertEqual(set(sg.RECOMMENDED), set(sg.QUESTIONS))
        for question, answer in sg.RECOMMENDED.items():
            self.assertIn(answer, sg.QUESTIONS[question])
        self.assertEqual(sg.RECOMMENDED[sg.AI], sg.OFF)
        self.assertEqual(sg.read(cfg.Settings())[sg.AI], sg.OFF)

    def test_reading_ai_may_not_control(self):
        s = after(cfg.Settings(ai_control=True), sg.AI, "read")
        self.assertEqual((s.ai_enabled, s.ai_control), (True, False))

    def test_the_autostart_is_only_touched_by_its_own_answer(self):
        s = after(cfg.Settings(autostart=True, close_action="quit"), sg.PROGRAM, "ask")
        self.assertEqual((s.close_action, s.autostart), ("ask", True))
        s = after(cfg.Settings(autostart=True, close_action="tray"), sg.PROGRAM, "tray")
        self.assertEqual((s.close_action, s.autostart), ("tray", False))

    def test_the_whole_store_waits_for_its_own_question(self):
        s = after(cfg.Settings(), sg.PICTURES, "store")
        self.assertEqual((s.spic_on, s.setup_todo), (False, [sg.STORE_PICTURES]))
        self.assertEqual(after(s, sg.PICTURES, "mine").setup_todo, [])

    def test_unknown_answer_is_an_error(self):
        with self.assertRaises(ValueError):
            sg.changes(sg.AI, "everything", cfg.Settings())

    def test_another_folder_means_a_move_afterwards(self):
        s = cfg.Settings(setup_todo=[sg.STORE_PICTURES])
        for key, value in sg.folder_changes("/else", s).items():
            setattr(s, key, value)
        self.assertEqual((s.cache_dir, s.setup_folder, s.setup_todo), ("", "/else", list(sg.TODO)))
        self.assertEqual(sg.folder_now(s), "/else")
        for key, value in sg.folder_changes("", s).items():
            setattr(s, key, value)
        self.assertEqual((s.setup_folder, s.setup_todo), ("", [sg.STORE_PICTURES]), "back to where they are: no move")


class WhoSeesItTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "config.json"

    def test_a_new_user(self):
        s = cfg.load_settings(self.file)
        self.assertTrue(sg.wanted(s, {}))
        self.assertFalse(sg.wanted(s, {sg.OFF_SWITCH: "1"}))
        cfg.save_settings(s, self.file)         # written before the assistant was closed
        self.assertEqual(json.loads(self.file.read_text("utf-8"))["setup_seen"], 0)
        self.assertTrue(sg.wanted(cfg.load_settings(self.file), {}))
        s.setup_seen = sg.EDITION
        cfg.save_settings(s, self.file)
        self.assertFalse(sg.wanted(cfg.load_settings(self.file), {}))

    def test_everybody_gets_the_notice_about_the_rules_once(self):
        self.file.write_text(json.dumps({"language": "de", "hours_per_game": 5, "setup_seen": 1, "risk_seen": "x"}), "utf-8")
        s = cfg.load_settings(self.file)
        self.assertTrue(sg.risk_wanted(s, {}))
        self.assertFalse(sg.risk_wanted(s, {sg.OFF_SWITCH: "1"}))
        s.risk_seen = sg.RISK_EDITION
        cfg.save_settings(s, self.file)
        self.assertFalse(sg.risk_wanted(cfg.load_settings(self.file), {}))

    def test_somebody_who_knows_the_program_is_left_alone(self):
        self.file.write_text(json.dumps({"language": "de", "hours_per_game": 5}), "utf-8")
        s = cfg.load_settings(self.file)
        self.assertFalse(sg.wanted(s, {}))
        s.setup_show = sg.ALWAYS
        self.assertTrue(sg.wanted(s, {}))
        s.setup_show, s.setup_seen = sg.NEVER, 0
        self.assertFalse(sg.wanted(s, {}))

    def test_nonsense_in_the_file(self):
        self.file.write_text(json.dumps({"setup_seen": "x", "setup_show": 7, "setup_folder": "relative",
                                         "setup_todo": ["rm", "move_cache", "store_pictures"]}), "utf-8")
        s = cfg.load_settings(self.file)
        self.assertEqual((s.setup_seen, s.setup_show, s.setup_folder, s.setup_todo), (0, "first", "", [sg.STORE_PICTURES]))
        self.assertEqual(sg.clean_todo("move_cache"), [])


class FolderTest(unittest.TestCase):
    def test_a_picked_folder_is_checked_and_stays_clean(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "check_cache_dir", lambda p: Path(p)):
            folder, cloud = Path(tmp) / "Bilder", Path(tmp) / "Proton Drive" / "x"
            folder.mkdir()
            cloud.mkdir(parents=True)
            place = sg.look_at(folder)
            self.assertEqual((place.folder, place.problem, place.cloud), (str(folder), "", False))
            self.assertGreater(place.free, 0)
            self.assertEqual(sg.look_at(folder, need=10**18).problem, "room")
            self.assertTrue(sg.look_at(cloud).cloud)
            self.assertEqual(sg.look_at(folder / "missing").problem, "bad")
            (folder / "foreign.txt").write_text("x")
            self.assertNotEqual(sg.look_at(folder).folder, str(folder), "never spread among other files")
            self.assertEqual([p.name for p in folder.iterdir()], ["foreign.txt"])
            self.assertGreater(sg.free_bytes(folder / "not" / "there"), 0)

    def test_room_for_the_store(self):
        self.assertEqual(sg.need_bytes("mine"), 0)
        self.assertGreater(sg.need_bytes("store", "large"), sg.need_bytes("store"))


if __name__ == "__main__":
    unittest.main()
