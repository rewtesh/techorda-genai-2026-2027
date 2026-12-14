"""Streamlit chat UI for the TechOrda weather and news agent project."""
import streamlit as st
from agents.orchestrator import answer

st.set_page_config(page_title="Weather & News Agents", page_icon="🌤️", layout="centered")
st.title("🌤️ Weather & News Agents")
st.caption("Ask for current weather, tomorrow's forecast, headlines, or both. Data comes from public services through local MCP tools.")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "context" not in st.session_state:
    st.session_state.context = {}

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

prompt = st.chat_input("Weather in Astana and latest AI news")
if prompt:
    st.session_state.messages.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    result = answer(prompt, st.session_state.context)
    st.session_state.context = result["context"]
    st.session_state.messages.append({"role": "assistant", "text": result["text"]})
    with st.chat_message("assistant"):
        st.markdown(result["text"])

with st.sidebar:
    st.subheader("Try these")
    st.code("What's the weather in Astana?\nWill it rain tomorrow there?\nLatest news about AI\nWeather in London and news about climate")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.session_state.context = {}
        st.rerun()
