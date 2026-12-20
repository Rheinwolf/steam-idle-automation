"""Since 3.4.8 Free Packages only claims: the old pipeline steps are switched off for good."""
import json
import tempfile
import unittest
from pathlib import Path

from steam_idle.config import Settings, load_settings
from steam_idle.eta import free_learned_rates


class ClaimOnlyTests(unittest.TestCase):
    def test_defaults_claim_only(self):
        s = Settings()
        self.assertTrue(s.pipeline_claim)
        self.assertFalse(s.pipeline_reload or s.pipeline_achievements or s.pipeline_playtime)

    def test_old_config_with_pipeline_steps_is_forced_to_claim_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"pipeline_claim": False, "pipeline_reload": True,
                                        "pipeline_achievements": True, "pipeline_playtime": True,
                                        "pipeline_loop": False}), encoding="utf-8")
            s = load_settings(path)
        self.assertTrue(s.pipeline_claim)
        self.assertFalse(s.pipeline_reload)
        self.assertFalse(s.pipeline_achievements)
        self.assertFalse(s.pipeline_playtime)
        self.assertFalse(s.pipeline_loop)  # the endless loop stays a free choice

    def test_eta_prior_ignores_old_playtime_step(self):
        a = free_learned_rates(Settings(pipeline_playtime=False), None, 0.0)
        b = free_learned_rates(Settings(pipeline_playtime=True), None, 0.0)
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
