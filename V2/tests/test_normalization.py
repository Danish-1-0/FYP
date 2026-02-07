import unittest
from normalization.clean import clean_title, remove_duplicates
from normalization.feature_extractor import extract_features
from normalization.price_normalizer import normalize_price

class TestCleanModule(unittest.TestCase):

    def test_clean_title_basic(self):
        self.assertEqual(clean_title("  Wireless Headphones  "), "wireless headphones")
        self.assertEqual(clean_title("Gaming Mouse"), "gaming mouse")

    def test_clean_title_empty_or_none(self):
        self.assertEqual(clean_title(""), "")
        self.assertEqual(clean_title(None), "")

    def test_remove_duplicates_basic(self):
        products = [
            {"title": "Wireless Headphones", "platform": "Amazon"},
            {"title": "wireless headphones ", "platform": "Amazon"},
            {"title": "Gaming Mouse", "platform": "Daraz"}
        ]
        unique = remove_duplicates(products)
        self.assertEqual(len(unique), 2)
        titles = [p["title"].lower().strip() for p in unique]
        self.assertIn("wireless headphones", titles)
        self.assertIn("gaming mouse", titles)

    def test_remove_duplicates_empty_or_none(self):
        self.assertEqual(remove_duplicates([]), [])
        self.assertEqual(remove_duplicates(None), [])


class TestFeatureExtractorModule(unittest.TestCase):

    def test_extract_features_basic(self):
        title = "Apple Wireless AirPods Pro 2nd Gen"
        features = extract_features(title)
        # Should include some known tokens
        self.assertIn("apple", features)
        self.assertIn("wireless", features)
        self.assertIn("airpods", features)
        self.assertIn("pro", features)
        self.assertTrue(len(features) > 0)

    def test_extract_features_empty_or_none(self):
        self.assertEqual(extract_features(""), [])
        self.assertEqual(extract_features(None), [])

    def test_extract_features_duplicates(self):
        title = "Wireless Wireless Headphones Headphones"
        features = extract_features(title)
        # No duplicates in output
        self.assertEqual(features.count("wireless"), 1)
        self.assertEqual(features.count("headphones"), 1)


class TestPriceNormalizerModule(unittest.TestCase):

    def test_normalize_price_basic(self):
        self.assertEqual(normalize_price("Rs 4,999"), 4999.0)
        self.assertEqual(normalize_price("$49.99"), 49.99)
        self.assertEqual(normalize_price("1000"), 1000.0)

    def test_normalize_price_invalid(self):
        self.assertIsNone(normalize_price("N/A"))
        self.assertIsNone(normalize_price(""))
        self.assertIsNone(normalize_price(None))
        self.assertIsNone(normalize_price("abc123"))

    def test_normalize_price_float_and_int(self):
        self.assertEqual(normalize_price("$1,234.56"), 1234.56)
        self.assertEqual(normalize_price("Rs 999"), 999.0)


if __name__ == "__main__":
    unittest.main()
