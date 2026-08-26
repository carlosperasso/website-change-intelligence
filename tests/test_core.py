import unittest
from website_change_intelligence.core import compare_snapshots, visible_text


class ChangeTests(unittest.TestCase):
    def test_ignores_script_content(self):
        self.assertNotIn("hidden", visible_text("<p>Visible</p><script>hidden</script>"))

    def test_price_change(self):
        report = compare_snapshots("<p>Price: $10</p>", "<p>Price: $12</p>")
        self.assertEqual(report.classification, "PRICE_CHANGED")

    def test_critical_section_removed(self):
        report = compare_snapshots("<h2>Pricing</h2><p>$10</p>", "<h2>Contact</h2>", ("Pricing",))
        self.assertEqual(report.classification, "CRITICAL_SECTION_REMOVED")


if __name__ == "__main__":
    unittest.main()
