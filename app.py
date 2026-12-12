"""Interface Streamlit de l'assistant conversationnel (Partie 4)."""
import streamlit as st

import config
import llm
from utils.history import ConversationHistory

st.set_page_config(page_title="Assistant IA local", page_icon="🤖")
st.title("🤖 Assistant conversationnel (Ollama)")

if "history" not in st.session_state:
    st.session_state.history = ConversationHistory(config.DEFAULT_SYSTEM_PROMPT)
history: ConversationHistory = st.session_state.history

# ---------- Barre latérale ----------
with st.sidebar:
    st.header("Paramètres")
    try:
        models = llm.list_models()
    except llm.OllamaError as e:
        models = []
        st.error(str(e))
    if models:
        idx = models.index(config.DEFAULT_MODEL) if config.DEFAULT_MODEL in models else 0
        model = st.selectbox("Modèle LLM", models, index=idx)
    else:
        model = st.text_input("Modèle LLM", config.DEFAULT_MODEL)
        st.caption("Aucun modèle détecté : `ollama pull llama3.2`")

    temperature = st.slider("Température", 0.0, 2.0, config.DEFAULT_TEMPERATURE, 0.1)
    system_prompt = st.text_area("Prompt système", history.system_prompt, height=140)
    if system_prompt != history.system_prompt:
        history.system_prompt = system_prompt

    if st.button("🗑️ Nouvelle conversation", use_container_width=True):
        history.reset()
        st.rerun()

    if len(history):
        st.download_button(
            "💾 Exporter (TXT)",
            history.to_text(),
            file_name="conversation.txt",
            use_container_width=True,
        )
        st.caption(f"{len(history)} messages dans l'historique")

# ---------- Conversation ----------
for m in history.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Posez votre question..."):
    history.add("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(llm.chat_stream(model, history.for_api(), temperature))
            history.add("assistant", answer)
        except llm.OllamaError as e:
            history.pop_last()
            st.error(str(e))
