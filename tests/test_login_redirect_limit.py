"""3.4.8: a login redirect while the login is valid is Steam's activation limit, not an expired session."""
import unittest
from unittest import mock

from steam_idle import freepackages as fp


class _Sess:
    is_configured = True


class LoginRedirectLimitTests(unittest.TestCase):
    def _run(self, answers, verify_ok=True):
        it = iter(answers)
        with mock.patch.object(fp, "_claim_free_license_once", side_effect=lambda *a, **k: next(it)), \
                mock.patch.object(fp, "verify_session", return_value=(verify_ok, "x")):
            return fp.claim_free_license(123, _Sess())

    def test_logged_in_but_redirected_is_rate_limit(self):
        st, det = self._run([(fp.CLAIM_AUTH_ERROR, "HTTP 200 (login required)")] * 2)
        self.assertEqual(st, fp.CLAIM_RATE_LIMITED)
        self.assertIn("activation limit", det)

    def test_really_logged_out_stays_auth_error(self):
        st, _ = self._run([(fp.CLAIM_AUTH_ERROR, "HTTP 200 (login required)")], verify_ok=False)
        self.assertEqual(st, fp.CLAIM_AUTH_ERROR)

    def test_retry_succeeds(self):
        st, _ = self._run([(fp.CLAIM_AUTH_ERROR, "HTTP 200 (login required)"), (fp.CLAIM_OK, "added")])
        self.assertEqual(st, fp.CLAIM_OK)

    def test_403_still_skipped(self):
        st, _ = self._run([(fp.CLAIM_AUTH_ERROR, "HTTP 403 (login required?)")])
        self.assertEqual(st, fp.CLAIM_SKIPPED)


if __name__ == "__main__":
    unittest.main()
