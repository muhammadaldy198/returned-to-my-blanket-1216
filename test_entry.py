import unittest

from main import LINE


class TestLine(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE) <= 280)
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.strip())

    def test_bed_voice_first(self):
        self.assertTrue(LINE.startswith("I'm your bed:"))

    def test_receipt_chain(self):
        for token in ("6:58", "adoption", "floor", "cold feet",
                      "blanket", "within a minute"):
            self.assertIn(token, LINE)

    def test_no_links_or_lists(self):
        self.assertNotIn("http", LINE)
        self.assertNotIn("  ", LINE)

    def test_punch_last(self):
        self.assertTrue(LINE.endswith("you're mine until 9:00."))


if __name__ == "__main__":
    unittest.main()
