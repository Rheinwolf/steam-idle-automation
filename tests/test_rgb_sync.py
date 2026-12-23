"""The lighting of the PC follows the running light (v4.5.2). A small OpenRGB server stands in for the real one."""
from __future__ import annotations

import json
import socket
import struct
import threading
import time
import unittest
from unittest import mock

from steam_idle import config as cfg, rgb_openrgb as orgb, rgb_sync
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator
from steam_idle.i18n_rgb import KEYS
from steam_idle.rgb_sync import NOTHING, OFF, ON, WAITING, Painter, RgbSync, options_from
from steam_idle.rgb_ui import label_key
from test_morning_windows import Base, HAVE_TK


def text(value: str) -> bytes:
    raw = value.encode() + b"\0"
    return struct.pack("<H", len(raw)) + raw


def mode(name: str, color_mode: int = 1, colors: int = 0) -> bytes:
    return text(name) + struct.pack("<11I", *range(11)) + struct.pack("<IH", color_mode, colors) + b"\1\2\3\0" * colors


class Box:
    """One device as the server sees it."""

    def __init__(self, name: str, leds: int, modes=("Direct", "Rainbow"), active: int = 1) -> None:
        self.name, self.leds, self.modes, self.active = name, leds, list(modes), active
        self.colors = b"\x0a\x0b\x0c\0" * leds
        self.raw = b""

    def block(self) -> bytes:
        out = struct.pack("<i", 5) + text(self.name) + text("Maker") + text("") + text("1.0") + text("SN") + text("usb")
        out += struct.pack("<Hi", len(self.modes), self.active) + b"".join(mode(m) for m in self.modes)
        out += struct.pack("<H", 1) + text("Zone") + struct.pack("<iIII", 1, self.leds, self.leds, self.leds)
        out += struct.pack("<HII", 8, 1, 1)                                   # a small matrix
        out += struct.pack("<H", self.leds) + b"".join(text(f"L{i}") + bytes(4) for i in range(self.leds))
        out += struct.pack("<H", self.leds) + self.colors
        return struct.pack("<I", len(out) + 4) + out


class Server:
    """Speaks protocol 3 of OpenRGB on a free port."""

    def __init__(self, *boxes: Box) -> None:
        self.boxes, self.frames, self.modes = list(boxes), [], []
        self.sock = socket.create_server(("127.0.0.1", 0))
        self.port = self.sock.getsockname()[1]
        self.clients: list[socket.socket] = []
        threading.Thread(target=self._accept, daemon=True).start()

    def close(self) -> None:
        for s in (self.sock, *self.clients):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            s.close()

    def replace(self, *boxes: Box) -> None:
        self.boxes = list(boxes)
        for c in self.clients:
            c.sendall(struct.pack("<4sIII", b"ORGB", 0, orgb.LIST_CHANGED, 0))

    def _accept(self) -> None:
        while True:
            try:
                client, _addr = self.sock.accept()
            except OSError:
                return
            self.clients.append(client)
            threading.Thread(target=self._serve, args=(client,), daemon=True).start()

    def _serve(self, client: socket.socket) -> None:
        stream = client.makefile("rb")
        try:
            while head := stream.read(16):
                _magic, index, kind, size = struct.unpack("<4sIII", head)
                data = stream.read(size)
                answer = None
                if kind == orgb.VERSION:
                    answer = struct.pack("<I", 4)
                elif kind == orgb.COUNT:
                    answer = struct.pack("<I", len(self.boxes))
                elif kind == orgb.DATA:
                    answer = self.boxes[index].block()
                elif kind == orgb.UPDATE_LEDS:
                    size_inside, count = struct.unpack("<IH", data[:6])
                    assert size_inside == len(data) and len(data) == 6 + 4 * count
                    self.boxes[index].colors = data[6:]
                    self.frames.append((index, data[6:]))
                elif kind == orgb.UPDATE_MODE:
                    size_inside, number = struct.unpack("<Ii", data[:8])
                    assert size_inside == len(data)
                    self.boxes[index].active, self.boxes[index].raw = number, data[8:]
                    self.modes.append((index, number))
                if answer is not None:
                    client.sendall(struct.pack("<4sIII", b"ORGB", index, kind, len(answer)) + answer)
        except (OSError, ValueError, struct.error):
            pass


def until(check, seconds: float = 5.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if check():
            return True
        time.sleep(0.01)
    return False


class SyncTest(Base):
    def start(self, *boxes: Box, **options):
        self.server = Server(*boxes)
        self.addCleanup(self.server.close)
        self.settings = Settings(rgb_sync=True, rgb_source="openrgb", rgb_port=self.server.port, language="en", **options)
        return self.again()

    def again(self, **kw) -> RgbSync:
        self.log = []
        rgb = RgbSync(lambda: self.settings, lambda: Translator("en"), log=self.log.append, **kw)
        self.addCleanup(rgb.close)
        return rgb

    @property
    def note(self):
        return self.box / rgb_sync.STATE_FILE

    def test_off_by_default(self):
        self.start(Box("Keyboard", 4))
        self.settings.rgb_sync = Settings().rgb_sync
        rgb = self.again()
        rgb.options_changed()
        self.assertIsNone(rgb._thread)
        self.assertEqual(rgb.lines(), [TEXTS["en"]["rgb_state_off"]])
        self.assertEqual(self.server.clients, [])

    def test_lights_up_and_puts_the_old_light_back(self):
        keyboard, fan = Box("Keyboard", 8), Box("Fan", 3, active=0)
        rgb = self.start(keyboard, fan)
        rgb.options_changed()
        self.assertTrue(until(lambda: len(self.server.frames) > 6))
        self.assertEqual((rgb.status.state, keyboard.active, fan.active), (ON, 0, 0))
        self.assertIn("Devices: 2, lamps: 11", rgb.lines()[0])
        self.assertEqual(len(json.loads(self.note.read_text("utf-8"))), 2)
        self.assertGreater(len({c for i, c in self.server.frames if i == 0}), 2)          # it moves
        rgb.close()
        self.assertEqual((keyboard.active, fan.active), (1, 0))
        self.assertEqual(keyboard.raw, mode("Rainbow"))
        self.assertEqual((keyboard.colors, fan.colors), (b"\x0a\x0b\x0c\0" * 8, b"\x0a\x0b\x0c\0" * 3))
        self.assertFalse(self.note.exists())

    def test_switched_off_while_running(self):
        keyboard = Box("Keyboard", 4)
        rgb = self.start(keyboard)
        rgb.options_changed()
        self.assertTrue(until(lambda: self.server.frames))
        self.settings.rgb_sync = False
        rgb.options_changed()
        self.assertTrue(until(lambda: rgb._thread is None))
        self.assertEqual((keyboard.active, rgb.status.state), (1, OFF))
        self.settings.rgb_sync = True                        # and on again
        rgb.options_changed()
        self.assertTrue(until(lambda: keyboard.active == 0 and rgb.status.state == ON))

    def test_after_a_crash_the_note_counts(self):
        keyboard = Box("Keyboard", 4)
        rgb = self.start(keyboard)
        rgb.options_changed()
        self.assertTrue(until(lambda: self.server.frames))
        old = self.note.read_text("utf-8")
        rgb.close()
        keyboard.active, keyboard.colors = 0, b"\xff\0\0\0" * 4          # what a crash would have left
        self.note.write_text(old, "utf-8")
        self.settings.rgb_sync = False
        rgb = self.again()
        rgb.options_changed()
        self.assertTrue(until(lambda: rgb._thread is None))
        self.assertEqual((keyboard.active, keyboard.colors), (1, b"\x0a\x0b\x0c\0" * 4))
        self.assertFalse(self.note.exists())

    def test_keep_our_light_when_asked_to(self):
        keyboard = Box("Keyboard", 4)
        rgb = self.start(keyboard, rgb_restore=False)
        rgb.options_changed()
        self.assertTrue(until(lambda: self.server.frames))
        rgb.close()
        self.assertEqual(keyboard.active, 0)
        self.assertFalse(self.note.exists())

    def test_devices_without_direct_mode_are_left_alone(self):
        rgb = self.start(Box("Old mouse", 2, modes=("Static", "Rainbow")))
        rgb.options_changed()
        self.assertTrue(until(lambda: rgb.status.state == NOTHING))
        self.assertEqual((self.server.frames, self.server.modes), ([], []))
        self.assertIn("Old mouse", rgb.lines()[1])

    def test_skipped_device(self):
        keyboard, fan = Box("Keyboard", 4), Box("Fan", 3)
        rgb = self.start(keyboard, fan)
        rgb.options_changed()
        self.assertTrue(until(lambda: fan.active == 0 and self.server.frames))
        self.settings.rgb_skip = ["Fan"]
        rgb.options_changed()
        self.assertTrue(until(lambda: fan.active == 1))
        self.assertEqual(keyboard.active, 0)
        self.assertTrue(until(lambda: [d[3] for d in rgb.status.devices] == [True, False]))

    def test_rests_without_games_and_while_the_window_is_behind(self):
        for when in ("games", "window"):
            with self.subTest(when):
                keyboard, busy = Box("Keyboard", 4), [False]
                self.start(keyboard, rgb_when=when)
                rgb = self.again(games=lambda: busy[0])
                rgb.front = False
                rgb.options_changed()
                self.assertTrue(until(lambda: rgb.status.state == WAITING))
                self.assertEqual((keyboard.active, self.server.frames), (1, []))
                busy[0] = rgb.front = True
                self.assertTrue(until(lambda: self.server.frames and rgb.status.state == ON))
                busy[0] = rgb.front = False
                self.assertTrue(until(lambda: keyboard.active == 1 and rgb.status.state == WAITING))
                rgb.close()

    def test_a_device_is_plugged_in(self):
        keyboard, mouse = Box("Keyboard", 4), Box("Mouse", 2)
        rgb = self.start(keyboard)
        rgb.options_changed()
        self.assertTrue(until(lambda: self.server.frames))
        self.server.replace(mouse, keyboard)                 # the keyboard has another number now
        self.assertTrue(until(lambda: mouse.active == 0 and len(rgb.status.devices) == 2))
        rgb.close()
        self.assertEqual((keyboard.active, mouse.active), (1, 1))
        self.assertEqual((len(keyboard.colors), len(mouse.colors)), (16, 8))

    def test_nobody_answers(self):
        self.start()
        self.server.close()
        rgb = self.again()
        rgb.options_changed()
        self.assertTrue(until(lambda: rgb.status.state == NOTHING))
        started = time.monotonic()
        rgb.close()
        self.assertLess(time.monotonic() - started, 2.0)

    def test_foreign_server(self):
        listener = socket.create_server(("127.0.0.1", 0))
        self.addCleanup(listener.close)

        def rude():
            client, _addr = listener.accept()
            client.recv(100)
            client.sendall(b"HTTP/1.1 400 Bad Request\r\n\r\n")
            client.close()
        threading.Thread(target=rude, daemon=True).start()
        with self.assertRaises(orgb.RgbError):
            orgb.OpenRgb("127.0.0.1", listener.getsockname()[1]).open()

    def test_windows_is_the_second_choice(self):
        lamps = mock.Mock(remembers=False, devices=[orgb.Device("k", "Lamps", 5, "keyboard")])
        lamps.name = "Windows"
        lamps.usable.return_value = lamps.devices
        self.start()
        self.settings.rgb_source = "auto"
        rgb = self.again(make=lambda source, opts: lamps if source == "windows" else RgbSync._make(source, opts))
        rgb.options_changed()
        self.assertTrue(until(lambda: lamps.paint.call_count > 2))
        self.assertEqual(rgb.status.source, "Windows")
        rgb.close()
        lamps.close.assert_called()
        self.assertFalse(self.note.exists())


class PaintTest(unittest.TestCase):
    def paint(self, phase=0.0, leds=(10,), **options):
        s = Settings(**{"qt_glow_style": "comet", "qt_glow_tail": 30, "rgb_colors": "accent", **options})
        return Painter(s, options_from(s)).frame(list(leds), phase)

    def test_a_slow_comet_glides(self):
        """Between two moments no lamp may jump: the light has to move over from one to the next."""
        before = self.paint(0.0)[0]
        for i in range(1, 401):
            now = self.paint(i / 400)[0]
            self.assertLess(max(abs(a - b) for a, b in zip(before, now)), 26)
            before = now

    def test_spread(self):
        a, b = self.paint(0.3, (6, 6))
        self.assertEqual(a, b)
        a, b = self.paint(0.3, (6, 6), rgb_spread="chain")
        self.assertNotEqual(a, b)
        self.assertEqual(a + b, self.paint(0.3, (12,))[0])
        one = self.paint(0.3, (6,), rgb_spread="same")[0]
        self.assertEqual(one, one[:4] * 6)

    def test_brightness_and_direction(self):
        full, half = self.paint(0.3)[0], self.paint(0.3, rgb_brightness=50)[0]
        self.assertAlmostEqual(max(half) / max(full), 0.5, delta=0.02)
        turned = self.paint(0.3, rgb_reverse=True)[0]
        self.assertEqual([turned[i:i + 4] for i in range(36, -1, -4)], [full[i:i + 4] for i in range(0, 40, 4)])

    def test_every_style_and_colour(self):
        for effect in rgb_sync.EFFECTS:
            for colors in rgb_sync.COLORS:
                frame = self.paint(0.4, (1, 7), rgb_effect=effect, rgb_colors=colors)
                self.assertEqual([len(f) for f in frame], [4, 28])

    def test_follows_the_window_without_a_jump(self):
        s, at = Settings(qt_glow_seconds=6), [0.5]
        rgb = RgbSync(lambda: s, lambda: Translator("en"), phase=lambda: at[0])
        opts, last = options_from(s), 0.0
        for i in range(200):
            at[0] = (0.5 + i / 180) % 1.0
            now = rgb._moment(s, opts, 100 + i / 30)
            self.assertLess(abs((now - last + 0.5) % 1.0 - 0.5), 0.1)
            last = now
        self.assertAlmostEqual((last - at[0] + 0.5) % 1.0, 0.5, delta=0.02)


class SettingsTest(Base):
    def test_values_are_checked(self):
        got = options_from({"rgb_sync": "yes", "rgb_source": "x", "rgb_brightness": 900, "rgb_fps": "abc", "rgb_port": 0,
                            "rgb_host": " ", "rgb_skip": ["b", "", "a", "b"]})
        self.assertEqual([got[k] for k in ("rgb_sync", "rgb_source", "rgb_brightness", "rgb_fps", "rgb_port", "rgb_host",
                                           "rgb_skip")], [False, "auto", 100, 30, 1, "127.0.0.1", ["a", "b"]])
        self.assertEqual(options_from(Settings()), options_from({}))

    def test_saved_and_loaded(self):
        cfg.save_settings(Settings(rgb_sync=True, rgb_spread="chain", rgb_skip=["Fan"]))
        s = cfg.load_settings()
        self.assertEqual((s.rgb_sync, s.rgb_spread, s.rgb_skip), (True, "chain", ["Fan"]))

    def test_every_choice_has_a_text(self):
        for lang, texts in TEXTS.items():
            for key, values in rgb_sync.CHOICES.items():
                names = [texts[label_key(key, v)] for v in values]
                self.assertEqual(len(set(names)), len(names), (lang, key))
            self.assertTrue(set(KEYS) <= set(texts), lang)


@unittest.skipUnless(HAVE_TK, "no Tk or no screen")
class ClassicWindowTest(Base):
    def test_group(self):
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        server = Server(Box("Keyboard", 4), Box("Fan", 3))
        self.addCleanup(server.close)
        cfg.save_settings(Settings(language="en", rgb_port=server.port, rgb_source="openrgb", check_updates=False))
        try:
            root = tk.Tk()
        except tk.TclError as exc:                    # a computer without a screen, like the other window tests
            self.skipTest(f"no screen: {exc}")
        root.withdraw()
        self.addCleanup(root.destroy)
        apply_theme(root)
        with mock.patch.object(App, "refresh_games", create=True):
            app = App(root)
        self.assertEqual(app._rgb.status.state, OFF)
        app.vars["rgb_sync"].set(True)
        app.vars["rgb_spread"].set(app.t("rgb_spread_chain"))
        app._rgb_save()
        self.assertTrue(until(lambda: server.frames))
        app._rgb_tick()
        self.assertEqual(list(app._rgb_boxes), ["Keyboard", "Fan"])
        self.assertIn("Devices: 2", app._rgb_state.get())
        app._rgb_boxes["Fan"].set(False)
        app._rgb_save()
        saved = cfg.load_settings()
        self.assertEqual((saved.rgb_sync, saved.rgb_spread, saved.rgb_skip), (True, "chain", ["Fan"]))
        self.assertTrue(until(lambda: server.boxes[1].active == 1))
        app._rgb.close()
        self.assertEqual(server.boxes[0].active, 1)


if __name__ == "__main__":
    unittest.main()
