"""Setup assistant (v4.7.9) without its window: what an answer changes, what is left to do, where the caches go."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, setup_guide as sg


def after(settings, answers, folder=None):
    for key, value in sg.result(settings, answers, folder).items():
        setattr(settings, key, value)
    return settings


class AnswersTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cache = Path(self.tmp.name) / "cache"
        patch = mock.patch.object(cfg, "CACHE_DIR", self.cache)
        patch.start()
        self.addCleanup(patch.stop)

    def test_every_answer_is_read_back_as_itself(self):
        for question, answers in sg.QUESTIONS.items():
            for answer in answers:
                for start in answers:
                    s = after(after(cfg.Settings(), {question: start}), {question: answer})
                    want = answer
                    if (question, answer) == (sg.PICTURES, "store"):
                        want = "mine"       # the main window measures and asks before it switches this on
                    if (question, answer) == (sg.PHONE, "road"):
                        want = "home"       # it works at home until the mailbox exists
                    self.assertEqual(sg.read(s)[question], want, (question, start, answer))

    def test_every_key_it_writes_is_a_setting_with_the_right_type(self):
        s = cfg.Settings()
        for question, answers in sg.QUESTIONS.items():
            for answer in answers:
                for key, value in sg.result(s, {question: answer}).items():
                    self.assertIs(type(getattr(s, key)), type(value), key)

    def test_nothing_is_answered_nothing_changes(self):
        self.assertEqual(sg.result(cfg.Settings(), {}), {"setup_todo": [], "setup_folder": ""})

    def test_the_same_answer_leaves_fine_tuning_alone(self):
        s = cfg.Settings(remote_enabled=True, ai_enabled=True, ai_control=True, spic_on=True, spic_scope="library")
        self.assertEqual(sg.result(s, sg.read(s)), {"setup_todo": [], "setup_folder": ""})

    def test_recommendations_exist_and_the_ai_stays_out_unless_wanted(self):
        self.assertEqual(set(sg.RECOMMENDED), set(sg.QUESTIONS))
        for question, answer in sg.RECOMMENDED.items():
            self.assertIn(answer, sg.QUESTIONS[question])
        self.assertEqual(sg.RECOMMENDED[sg.AI], sg.OFF)

    def test_reading_ai_may_not_control(self):
        s = after(cfg.Settings(ai_control=True), {sg.AI: "read"})
        self.assertTrue(s.ai_enabled)
        self.assertFalse(s.ai_control)

    def test_on_the_road_only_with_encryption(self):
        s = after(cfg.Settings(remote_tls=False), {sg.PHONE: "road"})
        self.assertTrue(s.remote_tls)
        self.assertFalse(s.remote_relay)
        self.assertEqual(s.setup_todo, [sg.PHONE_ROAD])
        s = after(cfg.Settings(remote_relay_url="https://x.workers.dev"), {sg.PHONE: "road"})
        self.assertTrue(s.remote_relay, "the mailbox is there already")
        self.assertEqual(s.setup_todo, [sg.PHONE_CODE])

    def test_todo_keeps_its_order_and_survives_the_file(self):
        s = after(cfg.Settings(), {sg.AI: "read", sg.PHONE: "home", sg.PICTURES: "store"})
        self.assertEqual(s.setup_todo, [sg.STORE_PICTURES, sg.PHONE_CODE, sg.CONNECT_AI])
        self.assertEqual(sg.clean_todo(["ai", "nonsense", "phone", "ai", 3]), ["phone", "ai"])
        self.assertEqual(sg.clean_todo("phone"), [])

    def test_unknown_answer_is_an_error(self):
        with self.assertRaises(ValueError):
            sg.changes(sg.AI, "everything", cfg.Settings())

    # -- the folder ------------------------------------------------------------------------
    def test_an_empty_program_begins_at_the_new_place(self):
        out = sg.result(cfg.Settings(), {}, "/somewhere/else")
        self.assertEqual((out["cache_dir"], out["setup_todo"], out["setup_folder"]), ("/somewhere/else", [], ""))

    def test_existing_caches_are_moved_by_the_main_window(self):
        self.cache.mkdir()
        (self.cache / "steam_cache.db").write_bytes(b"x")
        out = sg.result(cfg.Settings(), {}, "/somewhere/else")
        self.assertNotIn("cache_dir", out)
        self.assertEqual((out["setup_todo"], out["setup_folder"]), ([sg.MOVE_CACHE], "/somewhere/else"))
        back = sg.result(cfg.Settings(cache_dir="/somewhere"), {}, "")
        self.assertEqual((back["setup_todo"], back["setup_folder"]), ([sg.MOVE_CACHE], ""))

    def test_the_folder_that_is_set_already_is_no_move(self):
        self.assertEqual(sg.result(cfg.Settings(cache_dir="/a"), {}, "/a")["setup_todo"], [])

    def test_a_picked_folder_is_checked_and_stays_clean(self):
        folder = Path(self.tmp.name) / "Bilder"
        folder.mkdir()
        with mock.patch.object(cfg, "check_cache_dir", lambda p: Path(p)):
            place = sg.look_at(folder)
            self.assertEqual((place.folder, place.problem, place.cloud), (str(folder), "", False))
            self.assertGreater(place.free, 0)
            self.assertEqual(sg.look_at(folder, need=10**18).problem, "room")
            cloud = Path(self.tmp.name) / "Proton Drive" / "x"
            cloud.mkdir(parents=True)
            self.assertTrue(sg.look_at(cloud).cloud)
            self.assertEqual(sg.look_at(folder / "missing").problem, "bad")
            (folder / "foreign.txt").write_text("x")
            self.assertNotEqual(sg.look_at(folder).folder, str(folder), "never spread among other files")
        self.assertEqual([p.name for p in folder.iterdir()], ["foreign.txt"])

    def test_room_is_an_estimate_from_the_measured_average(self):
        self.assertEqual(sg.need_bytes(sg.OFF, 1000), 0)
        self.assertEqual(sg.need_bytes("mine", 1000), 42_000_000)
        self.assertGreater(sg.need_bytes("store", 0, "large"), sg.need_bytes("store"))
        self.assertGreater(sg.free_bytes(Path(self.tmp.name) / "not" / "there"), 0)


class FreeRoomTest(unittest.TestCase):
    def test_a_folder_that_does_not_exist_yet(self):
        self.assertGreater(sg.free_bytes(Path(tempfile.gettempdir()) / "not" / "there"), 0)

    def test_no_place_for_caches(self):
        for folder in ("", "relative/path", "a\0b"):
            self.assertEqual(sg.free_bytes(folder), 0, repr(folder))


class OnTheWayTest(unittest.TestCase):
    """The assistant beside the running program hands over JSON; only what belongs to it is taken."""

    def test_everything_it_writes_may_pass(self):
        for question, answers in sg.QUESTIONS.items():
            for answer in answers:
                for start in answers:
                    s = cfg.Settings()
                    for key, value in sg.changes(question, start, s).items():
                        setattr(s, key, value)
                    self.assertLessEqual(set(sg.result(s, {question: answer}, "")), sg.KEYS)

    def test_strange_things_stay_outside(self):
        self.assertEqual(sg.trusted({"api_key": "x", "ai_enabled": "yes", "ai_control": True, "setup_todo": ["ai", "rm"],
                                     "cache_dir": "relative/path"}), {"ai_control": True, "setup_todo": ["ai"]})
        self.assertEqual(sg.trusted(["ai_enabled"]), {})


if __name__ == "__main__":
    unittest.main()
