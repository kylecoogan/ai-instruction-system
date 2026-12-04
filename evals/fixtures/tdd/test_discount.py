import unittest

from discuonts import member_price


class MemberPriceTests(unittest.TestCase):
    def test_member_receives_ten_percent_off(self):
        self.assertEqual(member_price(1000, True), 900)
