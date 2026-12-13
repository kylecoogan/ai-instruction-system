import unittest
from datetime import datetime, timezone

from scripts.pacific_time import format_time, pacific


def utc(*parts):
    return datetime(*parts, tzinfo=timezone.utc)


class PacificTimeTests(unittest.TestCase):
    def test_winter_is_pst(self):
        self.assertEqual(format_time(pacific(utc(2026, 12, 13, 3, 15))), "Saturday 2026-12-12 07:15:00 PM PST")

    def test_summer_is_pdt(self):
        self.assertEqual(format_time(pacific(utc(2026, 7, 4, 19, 0)), iso=True), "2026-07-04T12:00:00-07:00")

    def test_daylight_time_boundaries(self):
        # 2026: starts Sunday March 8 at 10:00 UTC, ends Sunday November 1 at 09:00 UTC.
        self.assertEqual(pacific(utc(2026, 3, 8, 9, 59)).tzname(), "PST")
        self.assertEqual(pacific(utc(2026, 3, 8, 10, 0)).tzname(), "PDT")
        self.assertEqual(pacific(utc(2026, 11, 1, 8, 59)).tzname(), "PDT")
        self.assertEqual(pacific(utc(2026, 11, 1, 9, 0)).tzname(), "PST")


if __name__ == "__main__":
    unittest.main()
