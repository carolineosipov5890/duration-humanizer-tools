import math
import unittest

from duration_humanizer_tools import humanize_duration


class HumanizeDurationTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(humanize_duration(0), "0s")
        self.assertEqual(humanize_duration(0.0), "0s")

    def test_seconds_only(self):
        self.assertEqual(humanize_duration(45), "45s")
        self.assertEqual(humanize_duration(1), "1s")

    def test_minutes_and_seconds(self):
        self.assertEqual(humanize_duration(125), "2m5s")

    def test_hours_minutes_seconds(self):
        self.assertEqual(humanize_duration(11645), "3h14m5s")

    def test_omits_zero_units(self):
        # 3 hours exactly: no minutes or seconds suffix.
        self.assertEqual(humanize_duration(10800), "3h")
        # 1 hour and 30 seconds: minutes are zero and skipped.
        self.assertEqual(humanize_duration(3630), "1h30s")

    def test_days(self):
        self.assertEqual(humanize_duration(86400), "1d")
        self.assertEqual(humanize_duration(90061), "1d1h1m1s")

    def test_fractional_seconds_are_truncated(self):
        self.assertEqual(humanize_duration(0.9), "0s")
        self.assertEqual(humanize_duration(59.999), "59s")
        self.assertEqual(humanize_duration(60.5), "1m")

    def test_large_values(self):
        self.assertEqual(humanize_duration(1_000_000), "11d13h46m40s")

    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            humanize_duration(-1)

    def test_rejects_non_finite(self):
        with self.assertRaises(ValueError):
            humanize_duration(math.inf)
        with self.assertRaises(ValueError):
            humanize_duration(-math.inf)
        with self.assertRaises(ValueError):
            humanize_duration(math.nan)

    def test_rejects_bool(self):
        with self.assertRaises(TypeError):
            humanize_duration(True)

    def test_rejects_non_numeric(self):
        with self.assertRaises(TypeError):
            humanize_duration("10")
        with self.assertRaises(TypeError):
            humanize_duration(None)


if __name__ == "__main__":
    unittest.main()
