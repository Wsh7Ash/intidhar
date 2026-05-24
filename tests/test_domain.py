import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_rule_threshold_classifies_flash_flood_as_severe(self):
        self.assertEqual(core.classify_hazard({"type": "rainfall", "value_mm_h": 60}), "severe")

    def test_non_drill_alerts_are_rejected(self):
        with self.assertRaises(ValueError):
            core.approve_for_drill({"id": "unsafe", "mode": "LIVE"})

    def test_arabic_template_is_marked_as_exercise(self):
        self.assertIn("تمرين", core.render_alert_template("ar", "flood", "Wadi Al-Nur"))

if __name__ == "__main__":
    unittest.main()
