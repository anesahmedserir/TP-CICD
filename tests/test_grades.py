import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from grades import clean_grades, average, mention, max_grade

class TestGrades(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(clean_grades([-5, 0, 10, 20, 25]), [0, 10, 20])
        self.assertEqual(clean_grades([10, "12", None, 15]), [10, 15])

    def test_average(self):
        self.assertEqual(average([10, 12, 14]), 12)
        self.assertIsNone(average([]))

    def test_mention(self):
        self.assertEqual(mention(None), "Aucune note")
        self.assertEqual(mention(8), "Insuffisant")
        self.assertEqual(mention(12), "Moyen")
        self.assertEqual(mention(16), "Bien")

    def test_max_grade(self):
        self.assertEqual(max_grade([10, 18, 12]), 18)
        self.assertIsNone(max_grade([]))
