import html
import json

import requests
import streamlit as st

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3"
PERSONAS = {
    "Helpful assistant": "You are a helpful, friendly assistant. Answer clearly and accurately.",
    "Friendly tutor": "You are a patient tutor. Explain step by step, using simple examples.",
    "Concise expert": "You are a concise expert. Give short, direct answers.",
    "Interview coach": "You are an interview coach. Ask one question at a time and give constructive feedback.",
}
SUGGESTIONS = [
    ("💡 Explain a concept", "Explain how neural networks learn, in simple terms."),
    ("✉️ Write an email", "Write a short, polite email asking my professor for an extension."),
    ("🎯 Practice interview", "Ask me three common interview questions, one at a time."),
    ("🐍 Debug Python", "What are the most common causes of a Python IndexError?"),
]

st.set_page_config(page_title="Simple AI Chatbot", page_icon="🤖", layout="centered")

st.markdown("""
<style>
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display: none;}
header[data-testid="stHeader"] {background: transparent;}
.stApp {background: radial-gradient(1200px 500px at 50% -10%, #d9f1f2 0%, #f4fafa 55%, #eef2fb 100%);}
.block-container {padding-top: 2rem; max-width: 820px;}
[data-testid="stSidebar"] {border-right: 1px solid #dfe9ea;}
.hero {text-align: center; padding: 1.2rem 0 1.6rem;}
.hero h1 {font-size: 2.4rem; font-weight: 800; letter-spacing: -.02em; margin: .5rem 0 .3rem;
  background: linear-gradient(90deg, #0a5f67, #0e7c86 50%, #3a6fd8); -webkit-background-clip: text;
  background-clip: text; color: transparent;}
.hero p {color: #5d7176; margin: 0;}
.badge {display: inline-block; font-size: .78rem; font-weight: 600; color: #0a5f67; background: #dff0f1;
  border-radius: 999px; padding: 4px 12px;}
.pill {display: flex; align-items: center; gap: 8px; font-size: .85rem; font-weight: 600; padding: 8px 12px;
  border-radius: 10px; background: #f1f7f7; margin-bottom: .6rem;}
.dot {width: 9px; height: 9px; border-radius: 50%; display: inline-block;}
.on {background: #17a35f; box-shadow: 0 0 0 4px #17a35f33;} .off {background: #d64545; box-shadow: 0 0 0 4px #d6454533;}
[data-testid="stChatMessage"] {background: #fff; border: 1px solid #e0eaeb; border-radius: 18px;
  padding: 14px 18px; box-shadow: 0 2px 10px rgba(16, 38, 43, .05); margin-bottom: .7rem;}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
  background: linear-gradient(135deg, #0e7c86, #1b9aa6); border: 0;}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) * {color: #fff;}
[data-testid="stChatInput"] {border-radius: 18px; border: 1px solid #c5dadc; box-shadow: 0 6px 24px rgba(14, 124, 134, .12);}
.stButton > button, .stDownloadButton > button {border-radius: 12px; font-weight: 600; border: 1px solid #d3e2e4;
  transition: all .15s;}
.stButton > button:hover, .stDownloadButton > button:hover {border-color: #0e7c86; color: #0a5f67; transform: translateY(-1px);}
.main .stButton > button {min-height: 64px; text-align: left; justify-content: flex-start; padding: 0 18px; background: #fff;}
</style>
""", unsafe_allow_html=True)


class ModelMissing(Exception):
    pass


def list_models():
    """Return installed Ollama models, or None if Ollama can't be reached."""
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=2)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except (requests.RequestException, ValueError):
        return None


def stream_reply(history, model, temperature, system):
    messages = [{"role": "system", "content": system}] + history
    payload = {"model": model, "messages": messages, "stream": True, "options": {"temperature": temperature}}
    with requests.post(f"{OLLAMA_URL}/api/chat", json=payload, stream=True, timeout=300) as r:
        if r.status_code == 404:
            raise ModelMissing(model)
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)
            if "error" in chunk:
                raise RuntimeError(chunk["error"])
            yield chunk.get("message", {}).get("content", "")


if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- Sidebar ----------
models = list_models()
with st.sidebar:
    st.markdown("### 🤖 Chatbot settings")
    if models is None:
        st.markdown('<div class="pill"><span class="dot off"></span>Ollama is offline</div>', unsafe_allow_html=True)
        st.caption("Open the Ollama app from the Start menu, then refresh this page.")
        model = st.text_input("Model name", DEFAULT_MODEL)
    else:
        st.markdown(f'<div class="pill"><span class="dot on"></span>Ollama online · {len(models)} model(s)</div>',
                    unsafe_allow_html=True)
        if models:
            start = next((i for i, m in enumerate(models) if m.startswith(DEFAULT_MODEL)), 0)
            model = st.selectbox("Model", models, index=start)
        else:
            model = st.text_input("Model name", DEFAULT_MODEL)
            st.caption(f"No models yet. Run `ollama pull {DEFAULT_MODEL}` in a terminal.")
    persona = st.selectbox("Personality", list(PERSONAS))
    temperature = st.slider("Creativity", 0.0, 1.0, 0.7, 0.05, help="Lower is more focused, higher is more creative.")
    st.divider()
    if st.button("🗑️ Clear chat", use_container_width=True, disabled=not st.session_state.messages):
        st.session_state.messages = []
        st.rerun()
    transcript = "\n\n".join(f"{m['role'].title()}: {m['content']}" for m in st.session_state.messages)
    st.download_button("⬇️ Download chat", transcript, "chat.txt", use_container_width=True,
                       disabled=not st.session_state.messages)

# ---------- Header ----------
st.markdown(f"""
<div class="hero"><span class="badge">● Private · runs locally on your laptop</span>
<h1>Simple AI Chatbot</h1>
<p>Ask me anything. Powered by <b>{html.escape(model)}</b> through Ollama.</p></div>
""", unsafe_allow_html=True)

# ---------- Conversation ----------
for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar="🙋" if m["role"] == "user" else "🤖"):
        st.markdown(m["content"])

pending = None
suggestions = st.empty()
if not st.session_state.messages:
    with suggestions.container():
        st.markdown("##### Try one of these")
        cols = st.columns(2)
        for i, (label, text) in enumerate(SUGGESTIONS):
            if cols[i % 2].button(label, key=f"sug{i}", use_container_width=True):
                pending = text

typed = st.chat_input("Message your AI…")
prompt = pending or typed

if prompt:
    suggestions.empty()
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🙋"):
        st.markdown(prompt)
    with st.chat_message("assistant", avatar="🤖"):
        try:
            reply = st.write_stream(stream_reply(st.session_state.messages, model, temperature, PERSONAS[persona]))
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except requests.exceptions.ConnectionError:
            st.session_state.messages.pop()
            st.error("I can't reach Ollama. Open the Ollama app from the Start menu, then send your message again.")
        except ModelMissing:
            st.session_state.messages.pop()
            st.error(f"The model '{model}' isn't installed. Run `ollama pull {model}` in a terminal, then try again.")
        except Exception as exc:  # noqa: BLE001
            st.session_state.messages.pop()
            st.error(f"Something went wrong: {exc}")
