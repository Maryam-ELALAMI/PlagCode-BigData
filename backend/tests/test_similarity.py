import unittest
import sys
from pathlib import Path

# Support discovery from either the repository or backend directory.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.similarity import normalize_code, tokenize, jaccard_percent

class SimilarityTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize_code("\n  x = 1  \n\n"), "  x = 1")
    def test_tokenize(self):
        self.assertEqual(tokenize("x = 42"), ["x", "=", "42"])
    def test_jaccard(self):
        self.assertAlmostEqual(jaccard_percent(["a", "b"], ["b", "c"]), 100 / 3)
        self.assertEqual(jaccard_percent(["a"], ["a", "a"]), 100)
        self.assertEqual(jaccard_percent(["a"], ["b"]), 0)
    def test_empty(self):
        self.assertEqual(jaccard_percent([], []), 100)
        self.assertEqual(jaccard_percent([], ["x"]), 0)

if __name__ == "__main__":
    unittest.main()
