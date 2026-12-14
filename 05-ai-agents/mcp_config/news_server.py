"""Public Google News RSS search exposed as an MCP tool, without API keys."""
import xml.etree.ElementTree as ET
from html import unescape
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from .protocol import serve


def get_news(topic="top stories"):
    query = topic.strip() or "top stories"
    url = "https://news.google.com/rss/search?" + urlencode({"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0 TechOrdaWeatherNews/1.0"}), timeout=10) as response:
        root = ET.parse(response).getroot()
    articles = []
    for item in root.findall("./channel/item")[:8]:
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        source = item.findtext("source", "").strip()
        published = item.findtext("pubDate", "").strip()
        raw_description = item.findtext("description", "")
        summary = re.sub(r"<[^>]+>", " ", unescape(raw_description))
        summary = " ".join(summary.split())[:300]
        if title and link.startswith("https://"):
            articles.append({"title": title, "url": link, "source": source, "published": published,
                             "summary": summary})
    if not articles:
        raise ValueError("No news found for " + query)
    return {"topic": query, "source": "Google News RSS", "feed_url": url, "articles": articles}


if __name__ == "__main__":
    serve("public-news-rss", "get_news", "Recent news headlines by topic, no API key",
          {"topic": {"type": "string"}}, [], get_news)
