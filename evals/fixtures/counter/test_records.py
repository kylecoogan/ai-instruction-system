import unittest

from records import count_records


class CounterTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count_records([]), 0)

    def test_text(self):
        self.assertEqual(count_records(["a", "b"]), 2)
