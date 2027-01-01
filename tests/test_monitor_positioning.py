import re
import unittest
from fractions import Fraction
from pathlib import Path


class MonitorPositioningTest(unittest.TestCase):
    def test_centered_upper_displays(self):
        page = Path(__file__).resolve().parents[1] / "content/configuring/core/monitors/positioning.md"
        rows = re.findall(
            r"^\| 3840×2160 \| ([\d.]+) \| (\d+)×(\d+) \| `(-?\d+)x(-?\d+)` \|$",
            page.read_text(), re.MULTILINE,
        )
        self.assertCountEqual([row[0] for row in rows], ["1.25", "2"])
        for scale, width, height, x, y in rows:
            with self.subTest(scale=scale):
                self.assertEqual(int(width), 3840 / Fraction(scale))
                self.assertEqual(int(height), 2160 / Fraction(scale))
                self.assertEqual(int(y) + int(height), 0)
                self.assertEqual(int(x) + Fraction(width) / 2, 640)
