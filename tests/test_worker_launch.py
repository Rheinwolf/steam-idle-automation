"""Windows ARM64 build: workers run through the bundled x64 helper (v3.6.1)."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


from steam_idle import worker_launch  # noqa: E402
from steam_idle.scheduler import worker_command  # noqa: E402


class WorkerLaunchTests(unittest.TestCase):
    def test_source_run_uses_module(self):
        self.assertEqual(worker_launch.worker_prefix(False), [sys.executable, "-m", "steam_idle.worker"])

    def test_frozen_without_helper_starts_itself(self):
        with mock.patch.object(worker_launch, "bundled_x64_worker", return_value=None):
            self.assertEqual(worker_launch.worker_prefix(True), [sys.executable, "--worker"])

    def test_frozen_with_helper_uses_it(self):
        helper = Path("C:/x/steam_worker_x64.exe")
        with mock.patch.object(worker_launch, "bundled_x64_worker", return_value=helper):
            self.assertEqual(worker_launch.worker_prefix(True), [str(helper), "--worker"])
            cmd = worker_command(480, 60, False, None, None, frozen=True)
            self.assertEqual(cmd[:2], [str(helper), "--worker"])

    def test_helper_found_in_bundle_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / worker_launch.X64_WORKER_NAME).write_bytes(b"MZ")
            with mock.patch.object(sys, "platform", "win32"), \
                 mock.patch.object(sys, "frozen", True, create=True), \
                 mock.patch.object(sys, "_MEIPASS", tmp, create=True):
                self.assertEqual(worker_launch.bundled_x64_worker(), Path(tmp) / worker_launch.X64_WORKER_NAME)

    def test_no_helper_outside_frozen_windows(self):
        with mock.patch.object(sys, "platform", "linux"):
            self.assertIsNone(worker_launch.bundled_x64_worker())


if __name__ == "__main__":
    unittest.main()
