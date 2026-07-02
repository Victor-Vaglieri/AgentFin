import os
import streamlit as st
import google.generativeai as genai
from agent import FinAgent
from config import GEMINI_API_KEY

st.set_page_config(page_title="AgentFin | Consultor Financeiro", layout="centered")

st.title("AgentFin")
st.subheader("Wealth Management & Gestão de Portfólio")

chave_input = st.sidebar.text_input("Chave API Google Gemini:", value=GEMINI_API_KEY, type="password")

if not chave_input:
    st.warning("Insira a chave de autenticação da API na barra lateral para inicializar o motor de inferência.")
    st.stop()

os.environ["GOOGLE_API_KEY"] = chave_input
genai.configure(api_key=chave_input)

if "agente" not in st.session_state or st.session_state.get("chave_ativa") != chave_input:
    try:
        st.session_state.agente = FinAgent(api_key=chave_input)
        st.session_state.chave_ativa = chave_input
        st.session_state.mensagens = []
        
        info_gatilho = st.session_state.agente.gatilho
        if "Entrada ociosa detectada" in info_gatilho:
            abertura_proativa = st.session_state.agente.interagir("Inicie a conversa abordando proativamente o crédito ocioso identificado na conta.")
            st.session_state.mensagens.append({"role": "assistant", "content": abertura_proativa})
    except Exception as erro:
        st.error(f"Falha na instanciação do agente: {erro}")
        st.stop()

for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Insira sua diretriz de alocação ou dúvida técnica..."):
    st.session_state.mensagens.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Inspecionando travas de suitability..."):
            try:
                retorno = st.session_state.agente.interagir(prompt)
                st.markdown(retorno)
                st.session_state.mensagens.append({"role": "assistant", "content": retorno})
            except Exception as erro:
                st.error(f"Erro de processamento no LLM: {erro}")