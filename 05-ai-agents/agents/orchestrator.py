"""Deterministic two-agent router with conversational context and MCP clients."""
import json
import re
import subprocess
import sys


CITIES = {"astana": "Astana", "almaty": "Almaty", "london": "London", "new york": "New York",
          "paris": "Paris", "tokyo": "Tokyo", "berlin": "Berlin", "астан": "Astana", "алмат": "Almaty"}
WEATHER_WORDS = ("weather", "temperature", "rain", "forecast", "wind", "погод", "температур", "дожд", "ветер")
NEWS_WORDS = ("news", "headline", "article", "latest", "новост", "заголов", "стать")


def call_mcp(module, tool, arguments):
    """Launch one stdio MCP server, negotiate, and call one tool."""
    process = subprocess.Popen([sys.executable, "-m", module], stdin=subprocess.PIPE,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1)
    try:
        def request(request_id, method, params=None):
            payload = {"jsonrpc": "2.0", "id": request_id, "method": method}
            if params is not None:
                payload["params"] = params
            process.stdin.write(json.dumps(payload) + "\n")
            process.stdin.flush()
            line = process.stdout.readline()
            if not line:
                raise RuntimeError("MCP server exited before responding")
            response = json.loads(line)
            if "error" in response:
                raise RuntimeError(response["error"]["message"])
            return response["result"]
        request(1, "initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                   "clientInfo": {"name": "weather-news-app", "version": "1.0.0"}})
        process.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
        process.stdin.flush()
        tools = request(2, "tools/list")["tools"]
        if tool not in {item["name"] for item in tools}:
            raise RuntimeError("Required MCP tool is unavailable")
        result = request(3, "tools/call", {"name": tool, "arguments": arguments})
        return json.loads(result["content"][0]["text"])
    finally:
        process.terminate()
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            process.kill()


def classify(message, previous_intent=None):
    text = message.lower()
    weather = any(word in text for word in WEATHER_WORDS)
    news = any(word in text for word in NEWS_WORDS)
    if weather and news:
        return "both"
    if weather:
        return "weather"
    if news:
        return "news"
    if any(word in text for word in ("there", "tomorrow", "it", "там", "завтра", "об этом")):
        return previous_intent or "unknown"
    return "unknown"


def extract_city(message, previous_city=None):
    text = message.lower()
    for term, city in CITIES.items():
        if term in text:
            return city
    match = re.search(r"(?:in|for|в|для)\s+([\w-]+(?:\s+[\w-]+)?)", message, re.IGNORECASE)
    if match:
        candidate = match.group(1).strip(" ?.,!")
        if not any(word in candidate.lower().split() for word in ("the", "tomorrow", "there", "weather", "news")):
            return candidate
    return previous_city


def extract_topic(message, previous_topic=None):
    match = re.search(r"(?:about|on|о|про)\s+(.+?)(?:[?.!]$|$)", message, re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return previous_topic or "top stories"


def answer(message, context):
    intent = classify(message, context.get("intent"))
    if intent == "unknown":
        return {"text": "Ask about weather in a city, latest news on a topic, or both.", "context": context, "sources": []}
    city = extract_city(message, context.get("city"))
    topic = extract_topic(message, context.get("topic"))
    parts, sources = [], []
    if intent in ("weather", "both"):
        if not city:
            parts.append("Please name a city for the weather request.")
        else:
            try:
                day = "tomorrow" if "tomorrow" in message.lower() or "завтра" in message.lower() else "today"
                data = call_mcp("mcp_config.weather_server", "get_weather", {"city": city, "day": day})
                forecast = data["forecast"]
                parts.append(f"Weather for {data['place']}, {data['country']} on {data['day']}: "
                             f"{forecast['temperature_2m_min']}–{forecast['temperature_2m_max']} °C; "
                             f"maximum precipitation probability {forecast['precipitation_probability_max']}%. "
                             f"Current temperature: {data['current'].get('temperature_2m')} °C "
                             f"(observed {data['current'].get('time')}).")
                sources.append(data["url"])
            except Exception as exc:
                parts.append(f"Weather service unavailable: {exc}. Try another city or retry later.")
    if intent in ("news", "both"):
        try:
            data = call_mcp("mcp_config.news_server", "get_news", {"topic": topic})
            parts.append("Latest headlines about " + data["topic"] + ":")
            for article in data["articles"][:5]:
                parts.append(f"- {article['title']} ({article['source']}, {article['published']})\n"
                             f"  {article.get('summary', '')}\n  {article['url']}")
            sources.append(data["feed_url"])
        except Exception as exc:
            parts.append(f"News service unavailable: {exc}. Try another topic or retry later.")
    return {"text": "\n\n".join(parts), "context": {"intent": intent, "city": city, "topic": topic}, "sources": sources}
