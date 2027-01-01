"""A login page while the login is valid is no expired session, and no proof of the activation limit either (v3.8.3)."""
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

    def test_logged_in_but_redirected_lets_random_packages_decide(self):
        st, det = self._run([(fp.CLAIM_AUTH_ERROR, "HTTP 200 (login required)")] * 2)
        self.assertEqual(st, fp.CLAIM_ERROR)        # unexplained: two random packages tell a limit from a dead package
        self.assertEqual(det, fp.LOGIN_REDIRECT_DETAIL)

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
