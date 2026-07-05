import unittest
from main import get_ordinal

class MyTest(unittest.TestCase):
  def test_get_ordinal(self):
    self.assertEqual(get_ordinal(20), "20th")
    self.assertEqual(get_ordinal(21), "21st")
    self.assertEqual(get_ordinal(22), "22nd")
    self.assertEqual(get_ordinal(23), "23rd")
    self.assertEqual(get_ordinal(24), "24th")
    self.assertEqual(get_ordinal(25), "25th")
    self.assertEqual(get_ordinal(26), "26th")
    self.assertEqual(get_ordinal(27), "27th")
    self.assertEqual(get_ordinal(28), "28th")
    self.assertEqual(get_ordinal(29), "29th")

    self.assertEqual(get_ordinal(-21), "-21st")

    self.assertEqual(get_ordinal(11), "11th")
    self.assertEqual(get_ordinal(12), "12th")
    self.assertEqual(get_ordinal(13), "13th")
