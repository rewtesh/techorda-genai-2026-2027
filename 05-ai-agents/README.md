# Module 5: Weather and news agents

A Python 3.11+ Streamlit app with a deterministic orchestrator and two local MCP stdio tool servers. It answers weather questions, news questions, combined questions, and simple follow-ups.

## Run

```bash
python3.11 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Network access is required. No API keys are used. Try:

- `What's the weather in Astana?`
- `Will it rain tomorrow there?`
- `Latest news about AI`
- `Weather in London and news about climate`

## Architecture

`agents/orchestrator.py` classifies the query, remembers the last city and topic, negotiates the MCP protocol over stdio, calls `get_weather` or `get_news`, and formats responses. The weather server uses Open-Meteo geocoding and forecast APIs. The news server uses the public Google News RSS feed. The Streamlit chat retains conversational context during the session. If one source fails, the other can still return results with an error message for the failed source.

The MCP servers implement `initialize`, `notifications/initialized`, `tools/list` and `tools/call` with JSON-RPC 2.0 over newline-delimited stdio. No LLM is used to fabricate current facts. The orchestrator is rule based and can miss unusual phrasing or city names.

## Source choice and limitations

The assignment names TheNews API, GNews.io and NewsAPI as possible no-key sources. Their documented APIs require credentials, so this implementation uses public Google News RSS for keyless headlines. This is a disclosed deviation from the suggested providers. RSS supplies headline, publisher, date and link; it does not guarantee a trustworthy article summary or exhaustive coverage. Weather is a forecast, not a ground observation, and can differ from local conditions. Source timestamps are displayed in the answer.

The app does not claim that a recorded screencast exists. Add a public demonstration URL to `video_link.txt` before packaging and submitting. The screencast should show the app starting, a weather question, a news question, a combined question, a follow-up, and the source links.

## Verification

From this directory, run:

```bash
python -m unittest discover -s tests -v
python -c 'from agents.orchestrator import answer; print(answer("Weather in Astana and news about AI", {}))'
```

The live query requires network access. The tests use fixtures and do not depend on external services.

References: [Open-Meteo forecast](https://open-meteo.com/en/docs), [Open-Meteo geocoding](https://open-meteo.com/en/docs/geocoding-api), [MCP protocol](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports).
