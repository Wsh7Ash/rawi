import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_rss_contains_show_and_episode_metadata(self):
        rss = core.generate_rss(core.SEED["shows"][0], core.SEED["episodes"])
        self.assertIn("<rss version=\"2.0\">", rss)
        self.assertIn("Majlis Tech", rss)

    def test_upload_validation_rejects_paths(self):
        with self.assertRaises(ValueError):
            core.validate_upload("../secret.wav", 100, "audio/wav")

    def test_governance_vote_passes_by_majority(self):
        self.assertTrue(core.vote_result(core.SEED["votes"], "prop-1")["passed"])

if __name__ == "__main__":
    unittest.main()
