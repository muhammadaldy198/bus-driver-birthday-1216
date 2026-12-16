import subprocess
import sys
import unittest

from main import LINE


class HolidayTest(unittest.TestCase):
    def test_gate_limits(self):
        self.assertEqual(len(LINE), 117)
        self.assertTrue(1 <= len(LINE) <= 140)
        self.assertEqual(LINE, LINE.strip())
        LINE.encode("utf-8")

    def test_name_and_celebration_first(self):
        name, _, ritual = LINE.partition(": ")
        self.assertIn("Birthday", name)
        self.assertIn("sing", ritual)

    def test_receipt_chain(self):
        self.assertIn("$2 fare", LINE)
        self.assertIn("6:06", LINE)
        self.assertTrue(LINE.endswith("rename your stop."))

    def test_grader_simulation(self):
        subprocess.run(
            [sys.executable, "-P", "-s", "main.py"],
            check=True, timeout=60)
        with open("/output/entry.txt", encoding="utf-8") as fh:
            self.assertEqual(fh.read(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
