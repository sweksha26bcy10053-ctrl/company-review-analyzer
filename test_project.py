
import unittest
from review_analysis import analyze_review


class TestReview(unittest.TestCase):

    # Test positive review
    def test_positive(self):
        r = analyze_review("good fast helpful service")
        self.assertEqual(r[0], "Positive")

    # Test negative review
    def test_negative(self):
        r = analyze_review("bad slow service")
        self.assertEqual(r[0], "Negative")

    # Test mixed review
    def test_mixed(self):
        r = analyze_review("good but slow delivery")
        self.assertEqual(r[0], "Mixed")

    # Test neutral review
    def test_neutral(self):
        r = analyze_review("hello welcome")
        self.assertEqual(r[0], "Neutral")

    # Test empty review
    def test_empty(self):
        r = analyze_review("")
        self.assertEqual(r[0], "Neutral")

    # Test spaces only
    def test_spaces(self):
        r = analyze_review("     ")
        self.assertEqual(r[0], "Neutral")

    # Test punctuation
    def test_punctuation(self):
        r = analyze_review("GREAT!!!")
        self.assertEqual(r[0], "Positive")

    # Test repeated positive words
    def test_repeated_positive(self):
        r = analyze_review("good good good bad")
        self.assertEqual(r[0], "Positive")

    # Test repeated negative words
    def test_repeated_negative(self):
        r = analyze_review("bad bad bad good")
        self.assertEqual(r[0], "Negative")

    # Test word display has no duplicates
    def test_no_duplicate_display(self):
        r = analyze_review("good good excellent")
        self.assertEqual(r[1], ["good", "excellent"])


if __name__ == "__main__":
    unittest.main()
