import unittest
from query.intent import extract_intent
from query.parser import parse_query
from query.preprocess import preprocess

class TestIntentModule(unittest.TestCase):
    def test_extract_intent_basic(self):
        query = "Wireless headphones under 5000"
        intent = extract_intent(query)
        features_lower = [f.lower() for f in intent["features"]]
        self.assertIn("wireless", features_lower)
        self.assertEqual(intent["category"].lower(), "headphones")
        self.assertEqual(intent["price_max"], 5000)

    def test_extract_intent_no_price(self):
        query = "Gaming mechanical keyboard"
        intent = extract_intent(query)
        features_lower = [f.lower() for f in intent["features"]]
        self.assertIn("mechanical", features_lower)
        #self.assertIn("gaming", features_lower)
        self.assertEqual(intent["price_max"], None)

class TestParserModule(unittest.TestCase):
    def test_parse_query_basic(self):
        query = "Apple AirPods Pro"
        result = parse_query(query)
        features_lower = [f.lower() for f in result["features"]]
        brands_lower = [b.lower() for b in result["brands"]]
        self.assertTrue(len(features_lower) > 0)
        self.assertTrue(len(brands_lower) > 0)
        self.assertTrue(result["category"].lower() in ["apple", "airpods", "pro"])

    def test_parse_query_no_price(self):
        query = "Samsung smartphone"
        result = parse_query(query)
        features_lower = [f.lower() for f in result["features"]]
        self.assertTrue(len(features_lower) > 0)
        self.assertEqual(result["price_max"], None)

    def test_parse_query_with_price(self):
        query = "iPhone 14 Pro max under 150000"
        result = parse_query(query)
        self.assertEqual(result["price_max"], 150000)
        self.assertTrue(result["category"].lower() in ["iphone", "14", "pro", "max"])

class TestPreprocessModule(unittest.TestCase):
    def test_preprocess_basic(self):
        query = "Buy this phone"
        normalized = preprocess(query)
        self.assertEqual(normalized, "buy this phone")

    def test_preprocess_special_chars_and_spaces(self):
        query = "!!!Buy--this  phone  now??"
        normalized = preprocess(query)
        self.assertEqual(normalized, "buy this phone now")

class TestCombinedBehavior(unittest.TestCase):
    def test_preprocess_then_parse(self):
        query = "Wireless headphones under 150000"
        normalized = preprocess(query)
        result = parse_query(normalized)
        features_lower = [f.lower() for f in result["features"]]
        self.assertIn("wireless", features_lower)
        self.assertEqual(result["price_max"], 150000)

if __name__ == "__main__":
    unittest.main()
