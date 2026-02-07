import unittest
from unittest.mock import patch, MagicMock

from retrieval.platform_router import fetch_products
from retrieval.reviews_scraper import scrape_reviews

class TestPlatformRouter(unittest.TestCase):
    @patch("retrieval.platform_router.scrape_amazon")
    @patch("retrieval.platform_router.scrape_daraz")
    def test_fetch_products(self, mock_daraz, mock_amazon):
        parsed_intent = {"category": "headphones", "features": ["wireless", "gym"], "price_max": 100}
        
        mock_daraz.return_value = [
            {"title": "Daraz Wireless Gym Headphones", "price": "5000", "link": "daraz_link", "platform": "daraz"}
        ]
        mock_amazon.return_value = [
            {"title": "Amazon Wireless Gym Headphones", "price": "49.99", "link": "amazon_link", "platform": "amazon"}
        ]

        products = fetch_products(parsed_intent)

        self.assertEqual(len(products), 2)
        self.assertTrue(any(p["platform"] == "daraz" for p in products))
        self.assertTrue(any(p["platform"] == "amazon" for p in products))

    @patch("retrieval.platform_router.scrape_amazon")
    def test_fetch_products_amazon_only(self, mock_amazon):
        parsed_intent = {"category": "laptop", "features": ["gaming"], "price_max": 2000}
        mock_amazon.return_value = [
            {"title": "Gaming Laptop", "price": "1999", "link": "amazon_link", "platform": "amazon"}
        ]

        products = fetch_products(parsed_intent, platforms=["amazon"])
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0]["platform"], "amazon")

class TestReviewsScraper(unittest.TestCase):
    @patch("retrieval.reviews_scraper.init_driver")
    def test_scrape_reviews_amazon(self, mock_driver_init):
        mock_driver = MagicMock()
        mock_driver_init.return_value = mock_driver

        with patch("retrieval.reviews_scraper.scrape_amazon_reviews", return_value=["Good sound", "Comfortable"]) as mock_amz:
            reviews = scrape_reviews("fake_amazon_url", "amazon")
            self.assertEqual(reviews, ["Good sound", "Comfortable"])
            mock_amz.assert_called_once_with(mock_driver, "fake_amazon_url")
    
    @patch("retrieval.reviews_scraper.init_driver")
    def test_scrape_reviews_daraz(self, mock_driver_init):
        mock_driver = MagicMock()
        mock_driver_init.return_value = mock_driver

        with patch("retrieval.reviews_scraper.scrape_daraz_reviews", return_value=["Excellent", "Nice bass"]) as mock_daraz:
            reviews = scrape_reviews("fake_daraz_url", "daraz")
            self.assertEqual(reviews, ["Excellent", "Nice bass"])
            mock_daraz.assert_called_once_with(mock_driver, "fake_daraz_url")
    
    @patch("retrieval.reviews_scraper.init_driver")
    def test_scrape_reviews_unknown_platform(self, mock_driver_init):
        mock_driver = MagicMock()
        mock_driver_init.return_value = mock_driver

        reviews = scrape_reviews("fake_url", "unknown")
        self.assertEqual(reviews, [])

if __name__ == "__main__":
    unittest.main()
