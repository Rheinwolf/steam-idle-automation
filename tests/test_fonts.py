"""The fonts of the program without a window (v3.6.1): reading files, the lists, loading one, and what lies in ``fonts``."""
import hashlib
import http.client
import io
import json
import shutil
import sys
import tempfile
import unittest
import urllib.error
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg, font_files as ff, font_store as fs  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "fonts"


def file_of(family: str) -> Path:
    return fs.files_in(FONTS / fs.folder_name(family))[0]


class Web:
    """Answers instead of Google. ``pages``: address -> bytes or an error number."""
    def __init__(self, pages):
        self.pages, self.asked = pages, []

    def __call__(self, request, timeout):
        self.asked.append(request.full_url)
        got = self.pages.get(request.full_url, 404)
        if isinstance(got, int):
            raise urllib.error.HTTPError(request.full_url, got, "no", {}, io.BytesIO())
        if isinstance(got, Exception):
            raise got
        return io.BytesIO(got)


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)


class ReadFontTest(unittest.TestCase):
    def test_family_weight_and_letters(self):
        info = ff.read_font(file_of("JetBrains Mono"))
        self.assertEqual((info.family, info.mono), ("JetBrains Mono", True))
        self.assertTrue(ff.covers(info.scripts, "de") and ff.covers(info.scripts, "ru"))
        self.assertFalse(ff.covers(info.scripts, "ja") or ff.covers(info.scripts, "ar"))

    def test_gap_fonts_write_their_script(self):
        for script, family in (("arabic", "Noto Sans Arabic"), ("devanagari", "Noto Sans Devanagari"), ("thai", "Noto Sans Thai"),
                               ("bengali", "Noto Sans Bengali"), ("urdu", "Noto Nastaliq Urdu")):
            self.assertIn(script, ff.read_font(file_of(family)).scripts)

    def test_rubbish_is_not_a_font(self):
        whole = file_of("Inter").read_bytes()
        for data in (b"", b"nope" * 40, whole[:40], whole[:3000], b"\0\1\0\0\xff\xff" + b"\xff" * 200):
            with self.assertRaises(ff.NotAFont):
                ff.read_font(io.BytesIO(data))
        with mock.patch("builtins.open", side_effect=AssertionError("opened")):
            for path in ("fonts/Inter.ttf", "../Inter.ttf", Path("Inter.ttf"), "", "/tmp/a\0.ttf"):
                with self.assertRaises(ff.NotAFont):
                    ff.read_font(path)

    def test_every_language_of_the_program_names_what_it_needs(self):
        for language in LANGUAGE_NAMES:
            self.assertTrue(ff.needs(language), language)
            for script in ff.needs(language):
                self.assertIn(script, ff.PROBES)


class ShippedTest(unittest.TestCase):
    """What gen_fonts.py made has to be complete: a font without its licence must not be passed on."""

    def test_families_licences_and_size(self):
        listed = {f.family: f for f in fs.catalogue(FONTS)}
        self.assertGreater(len(listed), 1800)
        for family in (*fs.SHIPPED_FONTS, *fs.GAP_FONTS):
            with self.subTest(family):
                font = listed[family]
                self.assertEqual(font.source, fs.BUNDLED)
                self.assertTrue(font.files)
                self.assertTrue(ff.read_font(font.files[0]).family.startswith(family))        # "Inter 18pt"
                self.assertEqual((FONTS / fs.folder_name(family) / fs.LICENCE_FILE).read_text(encoding="utf-8"),
                                 fs.licence_text(font.licence, font.copyright, FONTS / "licences"))
        folders = {p.name for p in FONTS.iterdir() if p.is_dir()} - {"licences", fs.PREVIEWS}
        self.assertEqual(folders, {fs.folder_name(n) for n in (*fs.SHIPPED_FONTS, *fs.GAP_FONTS)})
        self.assertLess(sum(p.stat().st_size for p in FONTS.rglob("*") if p.is_file()), 30_000_000)

    def test_catalogue(self):
        rows = json.loads((FONTS / fs.CATALOGUE).read_text(encoding="utf-8"))["families"]
        names = [fs.folder_name(r["family"]).casefold() for r in rows]
        self.assertEqual(len(names), len(set(names)))
        for r in rows:
            self.assertIn(r["licence"], fs.STANDARD)
            self.assertIn(r["kind"], fs.KINDS)
            self.assertTrue(r["copyright"], r["family"])
            for name, path, size, checksum in r["files"]:
                self.assertRegex(name, r"^[\w\-\[\], ]+\.(ttf|otf)$")
                self.assertRegex(path, r"^[\w./\-]+$")
                self.assertNotIn("..", path)
                self.assertTrue(0 < size <= fs.MOST_BYTES)
                self.assertRegex(checksum, r"^[0-9a-f]{64}$")
        self.assertEqual(len(list((FONTS / fs.PREVIEWS).glob("*.png"))), -(-len(rows) // fs.PREVIEW_ROWS))

    def test_the_built_program_has_them(self):
        build = (ROOT / "packaging" / "build.py").read_text(encoding="utf-8")
        self.assertIn('f"{FONTS}{os.pathsep}fonts"', build)
        with tempfile.TemporaryDirectory() as tmp:
            for where in ("exe", "exe/_internal"):
                (Path(tmp) / where).mkdir(exist_ok=True)
            with mock.patch.object(fs.sys, "frozen", True, create=True), mock.patch.object(fs.sys, "executable", str(Path(tmp) / "exe" / "x.exe")), \
                    mock.patch.object(fs.sys, "_MEIPASS", str(Path(tmp) / "exe" / "_internal"), create=True):
                for place in ("exe/_internal", "exe"):
                    (Path(tmp) / place / "fonts").mkdir()
                    (Path(tmp) / place / "fonts" / fs.CATALOGUE).write_text("{}")
                    self.assertEqual(fs.shipped(), Path(tmp).resolve() / place / "fonts" if place == "exe" else Path(tmp) / place / "fonts")


class ListTest(Folder):
    def setUp(self):
        super().setUp()
        self.mine = self.root / "collection"
        for kind, family in (("mono", "VT323"), ("hand", "Caveat"), ("sans", "Lato")):
            (self.mine / kind).mkdir(parents=True)
            shutil.copy(file_of(family), self.mine / kind)
        (self.mine / "mono" / "broken.ttf").write_bytes(b"nope" * 40)
        (self.mine / "readme.txt").write_text("x")
        self.cache = self.root / "index.json"

    def test_scan_reads_once_and_changes_nothing(self):
        before = {p: p.stat().st_mtime_ns for p in self.mine.rglob("*")}
        found, broken = fs.scan([self.mine], self.cache)
        self.assertEqual(([(f.family, f.kind, f.source) for f in found], broken),
                         ([("Caveat", "hand", "own"), ("Lato", "sans", "own"), ("VT323", "mono", "own")], 1))
        with mock.patch.object(ff, "read_font", side_effect=AssertionError("read again")):
            self.assertEqual(fs.scan([self.mine, self.mine / "mono"], self.cache), (found, broken))
        self.assertEqual({p: p.stat().st_mtime_ns for p in self.mine.rglob("*")}, before)

    def test_scan_survives_a_gone_folder_and_a_broken_index(self):
        self.cache.write_text('{"v": 1, "files": {"x": 3}}')
        self.assertEqual(len(fs.scan([self.root / "gone", self.mine], self.cache)[0]), 3)
        self.cache.write_text("[")
        self.assertEqual(len(fs.scan([self.mine], self.cache)[0]), 3)

    def test_the_index_is_only_written_when_something_changed(self):
        index = self.root / "index.json"
        mine = self.root / "own"
        mine.mkdir()
        shutil.copy(file_of("Bangers"), mine)
        fs.scan([mine], index)
        with mock.patch.object(fs.safe_store, "atomic_write_json") as write:
            fs.scan([mine], index)
            write.assert_not_called()
        index.unlink()
        with mock.patch.object(fs.safe_store, "atomic_write_json", side_effect=OSError("full")):
            self.assertEqual([f.family for f in fs.scan([mine], index)[0]], ["Bangers"])

    def test_a_name_with_an_apostrophe_is_found_again(self):
        info = replace(ff.read_font(file_of("Bangers")), family="Baby's Font")
        with mock.patch.object(ff, "read_font", return_value=info):
            self.assertEqual(fs.files_of(fs.clean_family("Baby's Font"), ["/x/baby.ttf"]), (Path("/x/baby.ttf"),))

    def test_stop_keeps_the_old_index(self):
        self.assertEqual(fs.scan([self.mine], self.cache, stop=lambda: True), ([], 0))
        self.assertFalse(self.cache.exists())

    def test_merge_has_one_line_for_each_family(self):
        own, _ = fs.scan([self.mine], self.cache)
        web = [fs.Font("Caveat", fs.WEB, "hand"), fs.Font("Abel", fs.WEB, "sans"), fs.Font("Lato", fs.BUNDLED, "sans")]
        got = {f.family: f.source for f in fs.merge(web, own, {"Abel": ("latin",), "Arial": ()})}
        self.assertEqual(got, {"Abel": "installed", "Arial": "installed", "Caveat": "own", "Lato": "bundled", "VT323": "own"})

    def test_filters(self):
        font = fs.Font("Fira Code", fs.BUNDLED, "mono", ("latin", "greek"))
        self.assertTrue(fs.fits(font, ["code", "fir"], "mono", "bundled", "greek"))
        for other in ((["fira", "sans"],), ([], "sans"), ([], "", "web"), ([], "", "", "arabic")):
            self.assertFalse(fs.fits(font, *other))

    def test_files_of_a_chosen_font(self):
        path = str(self.mine / "mono" / file_of("VT323").name)
        self.assertEqual(fs.files_of("Inter")[0], file_of("Inter"))
        self.assertEqual(fs.files_of("No such font", [path, str(self.root / "gone.ttf")]), ())
        with mock.patch.object(fs, "roots", lambda: []):
            self.assertEqual(fs.files_of("VT323", [path]), (Path(path),))


class OnlyTheFoldersTest(Folder):
    """v3.6.5: what is in the folders is what there is to choose, with or without a catalogue, and nothing complains."""

    def setUp(self):
        super().setUp()
        self.fonts, self.own = self.root / "fonts", self.root / "own_fonts"
        self.fonts.mkdir()
        for name, value in (("_places", lambda: [self.fonts]), ("loaded_dir", lambda: self.own)):
            patch = mock.patch.object(fs, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        fs.changed()
        self.addCleanup(fs.changed)

    def put(self, family, where):
        where.mkdir(parents=True, exist_ok=True)
        fs.changed()
        return Path(shutil.copy(file_of(family), where))

    def test_a_file_more_is_a_font_more(self):
        self.assertEqual((fs.families(), fs.catalogue(), fs.files_of("Lora"), fs.present()), ([], [], (), []))
        loose = self.put("Lora", self.fonts)
        named = self.put("Caveat", self.fonts / "whatever I like" / "deeper")
        shipped = self.put("Inter", self.fonts / "Inter")
        loaded = self.put("VT323", self.own / "VT323")
        self.put("Noto Sans Thai", self.fonts)                          # only fills gaps, nobody chooses it
        self.assertEqual(fs.families(), ["Caveat", "Inter", "Lora", "VT323"])
        for family, path in (("Lora", loose), ("Caveat", named), ("Inter", shipped), ("VT323", loaded)):
            self.assertEqual(fs.files_of(family), (path,), family)
        self.assertEqual({f.family for f in fs.present(cache=self.root / "index.json")}, {"Caveat", "Inter", "Lora", "VT323", "Noto Sans Thai"})
        loose.unlink()
        fs.changed()
        self.assertEqual((fs.families(), fs.files_of("Lora")), (["Caveat", "Inter", "VT323"], ()))

    def test_a_broken_one_is_as_good_as_none(self):
        whole = self.put("Lato", self.fonts / "Lato")
        half = self.put("Lora", self.fonts / "Lora")
        half.write_bytes(half.read_bytes()[:-5000])
        (self.fonts / "Lato" / "Lato-Aaa.ttf").write_bytes(b"nope" * 99)
        (self.fonts / "Empty.otf").write_bytes(b"")
        shutil.copy(FONTS / fs.CATALOGUE, self.fonts)
        fs.changed()
        self.assertEqual((fs.families(), fs.files_of("Lato"), fs.files_of("Lora")), (["Lato"], (whole,), ()))
        rows = {f.family: f for f in fs.catalogue()}
        self.assertEqual([rows[n].source for n in ("Lato", "Lora", "Inter")], [fs.BUNDLED, fs.WEB, fs.WEB])       # offered again

    def test_a_broken_catalogue_takes_no_font_away(self):
        self.put("Lato", self.fonts / "Lato")
        (self.fonts / fs.CATALOGUE).write_text('{"families": [', encoding="utf-8")
        self.assertEqual((fs.families(), fs.catalogue()), (["Lato"], []))

    def test_what_a_new_language_needs(self):
        about = {"xa": ("thai",), "xb": ("nonsense",), "xc": ()}
        catalog = {code: SimpleNamespace(scripts=scripts, name={"xc": "Ελληνικά"}.get(code, code)) for code, scripts in about.items()}
        with mock.patch("steam_idle.language_files.catalog", lambda: catalog):
            self.assertIn("thai", ff.needs("xa"))
            self.assertIn("greek", ff.needs("xc"))
            for code in (*about, "no such language", ""):
                self.assertTrue(set(ff.needs(code)) <= set(ff.PROBES), code)


class LoadTest(Folder):
    def setUp(self):
        super().setUp()
        self.data = file_of("VT323").read_bytes()
        self.font = fs.Font("VT323", fs.WEB, "mono", ("latin",), (), len(self.data), "OFL", "Copyright 2011 Somebody",
                            (("VT323-Regular.ttf", "vt323/v1/a.ttf", len(self.data), hashlib.sha256(self.data).hexdigest()),))
        self.url = fs.FILES_AT + "vt323/v1/a.ttf"
        self.folder = fs.loaded_dir() / "VT323"

    def fails(self, key, pages, font=None):
        with self.assertRaises(fs.Failed) as caught:
            fs.load(font or self.font, Web(pages))
        self.assertEqual(str(caught.exception), key)
        self.assertFalse(self.folder.exists())

    def test_load_and_remove(self):
        web = Web({self.url: self.data})
        got = fs.load(self.font, web)
        self.assertEqual((web.asked, got.source, [p.name for p in got.files]), ([self.url], fs.LOADED, ["VT323-Regular.ttf"]))
        licence = (self.folder / fs.LICENCE_FILE).read_text(encoding="utf-8")
        self.assertTrue(licence.startswith("Copyright 2011 Somebody\n") and "SIL OPEN FONT LICENSE" in licence.upper())
        (self.folder / "mine.txt").write_text("keep")
        self.assertEqual(fs.remove(got).source, fs.WEB)
        self.assertEqual([p.name for p in self.folder.iterdir()], ["mine.txt"])
        fs.load(self.font, web)
        (self.folder / "mine.txt").unlink()
        fs.remove(got)
        self.assertFalse(self.folder.exists())

    def test_wrong_file_leaves_nothing_behind(self):
        self.fails("fonts_wrong", {self.url: self.data + b"x"})
        self.fails("fonts_no_net", {self.url: OSError("cable")})
        self.fails("fonts_no_net", {self.url: 500})
        evil = replace(self.font, web=(("../evil.ttf", *self.font.web[0][1:]),))
        self.fails("fonts_wrong", {self.url: self.data}, evil)

    def test_a_new_version_at_google(self):
        def pages(url, data):
            return {fs.LIST_URL + "VT323": (")]}'\n" + json.dumps({"manifest": {"fileRefs": [{"filename": "static/VT323-Regular.ttf", "url": url}]}})).encode(), url: data}
        self.fails("fonts_gone", {})
        self.fails("fonts_gone", pages("https://elsewhere.example/a.ttf", self.data))
        self.fails("fonts_wrong", pages(fs.FILES_AT + "vt323/v2/b.ttf", b"nope" * 40))
        self.fails("fonts_wrong", pages(fs.FILES_AT + "vt323/v2/b.ttf", file_of("Inter").read_bytes()))
        self.assertEqual(fs.load(self.font, Web(pages(fs.FILES_AT + "vt323/v2/b.ttf", self.data))).source, fs.LOADED)

    def test_the_folder_moves_with_the_data(self):
        from steam_idle import folder_move
        self.assertIn(fs.OWN_FOLDER, folder_move._DATA_DIRS)
        self.assertIn(fs.INDEX_FILE, folder_move._CACHE_NAMES)


class SettingsTest(Folder):
    def test_checked(self):
        here = str(self.root)
        got = fs.options_from({"qt_font": 'Inter"; } QWidget {', "qt_font_mono": 3, "font_folders": [here, here, "relative", 4], "font_web": "x"})
        self.assertEqual((got["qt_font"], got["qt_font_mono"], got["font_folders"], got["font_web"]), ("Inter  QWidget", "", [here], True))

    def test_from_the_file(self):
        path = self.root / "config.json"
        path.write_text(json.dumps({"qt_font": "Lora", "font_folders": "C:/x", "qt_font_files": None, "font_web": False}))
        s = cfg.load_settings(path)
        self.assertEqual((s.qt_font, s.font_folders, s.qt_font_files, s.font_web), ("Lora", [], [], False))
        self.assertEqual(fs.options_from(Settings()), {**{r: "" for r in fs.ROLES}, "qt_font_files": [], "font_folders": [], "font_web": True})

    def test_chain(self):
        self.assertEqual(fs.chain("Lora", "ar", {"Noto Sans Arabic", "Segoe UI", "Meiryo"}.__contains__), ["Lora", "Segoe UI", "Noto Sans Arabic", "Meiryo"])
        self.assertEqual(fs.chain("", "ja", {"Meiryo", "Segoe UI"}.__contains__), ["Meiryo", "Segoe UI"])
        for scripts in map(ff.needs, LANGUAGE_NAMES):       # each script has a font to fall back on
            for script in set(scripts) - {"basic", "latin", "latin_ext", "cyrillic", "greek", "vietnamese", "cyrillic_ext"}:
                self.assertIn(script, fs.FOR_SCRIPT)

    def test_phone(self):
        """The phone offers the fonts that come with the program and still shows another one chosen on the PC."""
        from steam_idle import remote_settings as rs
        from steam_idle.qt_ui import settings_fields as sf
        field = next(f for g in (*sf.GROUPS, sf.LOOK) for _s, f in g.items() if getattr(f, "key", "") == "qt_font")
        self.assertEqual([v for v, _k in field.choices], ["", *sorted(fs.SHIPPED_FONTS, key=str.casefold)])
        for value, more in (("Lora", 0), ("My own", 1)):
            desk = rs.Desk(Settings(language="en", qt_font=value), "en", store=lambda *_a: None, playing=lambda: False, log=lambda _t: None)
            row = next(i for s in desk.page("fonts", rs.Asker("admin"))["sections"] for i in s["items"] if i.get("key") == "qt_font")
            self.assertEqual((row["value"], len(row["choices"])), (value, 1 + len(fs.SHIPPED_FONTS) + more))
            self.assertIn({"v": value, "text": value}, row["choices"])


if __name__ == "__main__":
    unittest.main()
