import unittest
from unittest.mock import patch

from agents.orchestrator import answer, classify, extract_city


class RoutingTests(unittest.TestCase):
    def test_routes_combined_question(self):
        self.assertEqual(classify("Weather in Astana and latest news about AI"), "both")

    def test_follow_up_uses_context(self):
        self.assertEqual(classify("Will it rain tomorrow there?", "weather"), "weather")
        self.assertEqual(extract_city("Will it rain tomorrow there?", "Astana"), "Astana")

    @patch("agents.orchestrator.call_mcp")
    def test_weather_failure_does_not_hide_news(self, call):
        def fake(module, tool, arguments):
            if tool == "get_weather":
                raise RuntimeError("offline")
            return {"topic": "AI", "feed_url": "https://example.com/feed", "articles": [
                {"title": "Example", "source": "Publisher", "published": "today", "url": "https://example.com/story"}]}
        call.side_effect = fake
        result = answer("Weather in Astana and news about AI", {})
        self.assertIn("Weather service unavailable", result["text"])
        self.assertIn("Example", result["text"])


if __name__ == "__main__":
    unittest.main()
