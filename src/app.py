"""
Prof. Turing AI - Aplicação Web Interativa Streamlit + SDK google-genai
Tutor Agêntico de Ciência da Computação UNINTER
"""

import os
import sys
import streamlit as st

# Adiciona o diretório raiz ao sys.path para importações locais
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import (
    APP_TITLE,
    APP_SUBTITLE,
    DEFAULT_MODEL,
    AVAILABLE_MODELS,
    UNINTER_CURRICULUM,
    STUDY_MODES,
    get_formatted_system_prompt,
)

# Tenta importar o SDK oficial google-genai
try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False


def init_page_config():
    """Configurações de página do Streamlit."""
    st.set_page_config(
        page_title=f"{APP_TITLE} | UNINTER",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def get_api_key() -> str:
    """
    Recupera a chave de API do Gemini em ordem de prioridade:
    1. Streamlit Secrets (st.secrets["GEMINI_API_KEY"])
    2. Variável de Ambiente (GEMINI_API_KEY)
    3. Input do usuário na barra lateral
    """
    # 1. Tenta secrets do Streamlit
    if "GEMINI_API_KEY" in st.secrets:
        return st.secrets["GEMINI_API_KEY"]
    
    # 2. Tenta variável de ambiente
    env_key = os.environ.get("GEMINI_API_KEY")
    if env_key:
        return env_key

    # 3. Retorna chave armazenada na sessão se houver
    return st.session_state.get("user_api_key", "")


def render_sidebar():
    """Renderiza a barra lateral com seletores e informações da UNINTER."""
    with st.sidebar:
        st.image(
            "https://img.icons8.com/color/96/artificial-intelligence.png",
            width=70,
        )
        st.title("🎓 Prof. Turing AI")
        st.caption("Tutor Socrático de Computação UNINTER")
        st.markdown("---")

        # Configuração de API Key se não estiver definida
        current_key = get_api_key()
        if not current_key:
            st.warning("🔑 Chave API do Gemini não detectada.")
            user_key = st.text_input(
                "Insira sua API Key do Google Gemini:",
                type="password",
                help="Obtenha sua chave gratuita em Google AI Studio (aistudio.google.com)",
            )
            if user_key:
                st.session_state["user_api_key"] = user_key
                st.rerun()
        else:
            st.success("✅ Gemini API Conectada", icon="⚡")

        st.markdown("### 📚 Configurações de Aprendizado")

        # Seleção de Disciplina UNINTER
        category_options = list(UNINTER_CURRICULUM.keys())
        selected_category = st.selectbox(
            "Módulo Curricular UNINTER:",
            options=category_options,
            index=0,
        )

        disciplines_in_cat = UNINTER_CURRICULUM[selected_category]
        selected_discipline = st.selectbox(
            "Disciplina Específica:",
            options=disciplines_in_cat,
            index=0,
        )

        # Seleção de Modo de Estudo Socrático
        selected_study_mode = st.selectbox(
            "Modo de Estudo Pedagogicamente Ativo:",
            options=list(STUDY_MODES.keys()),
            index=1,  # Padrão: Resolução Guiada ZPD
        )

        # Exibe descrição curta do modo selecionado
        st.info(f"💡 **Modo Ativo:** {STUDY_MODES[selected_study_mode]}")

        # Configurações Avançadas do Modelo
        with st.expander("⚙️ Configurações do Modelo AI"):
            selected_model = st.selectbox(
                "Modelo Gemini:",
                options=AVAILABLE_MODELS,
                index=AVAILABLE_MODELS.index(DEFAULT_MODEL) if DEFAULT_MODEL in AVAILABLE_MODELS else 0,
            )
            temperature = st.slider("Criatividade / Temperatura:", 0.0, 1.0, 0.7, 0.1)

        st.markdown("---")
        if st.button("🗑️ Limpar Conversa", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.markdown("---")
        st.markdown(
            """
            ** Matriz UNINTER (3.210 Horas)**
            -  5 Módulos Temáticos
            -  25+ Disciplinas Mapeadas
            - 🤖 Metodologia Socrática EMRA/ZPD
            -  Deploy Gratuito Streamlit Cloud
            """
        )

        return selected_discipline, selected_study_mode, selected_model, temperature


def stream_gemini_response(api_key: str, model_name: str, system_prompt: str, messages: list, temperature: float):
    """
    Realiza a chamada streaming com o SDK oficial google-genai.
    """
    if not GENAI_AVAILABLE:
        yield "❌ Erro: O pacote `google-genai` não está instalado no ambiente. Verifique `requirements.txt`."
        return

    try:
        # Inicializa o cliente oficial google-genai
        client = genai.Client(api_key=api_key)

        # Prepara o histórico no formato aceito pelo Gemini SDK ("user" e "model")
        contents = []
        for msg in messages:
            role = "user" if msg["role"] == "user" else "model"
            contents.append({
                "role": role,
                "parts": [{"text": msg["content"]}]
            })

        # Configura a chamada com System Instruction
        config = types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=temperature,
        )

        # Chamada streaming
        response_stream = client.models.generate_content_stream(
            model=model_name,
            contents=contents,
            config=config,
        )

        for chunk in response_stream:
            if chunk.text:
                yield chunk.text

    except Exception as e:
        yield f"\n\n⚠️ **Erro durante a comunicação com a API Gemini:**\n`{str(e)}`"


def main():
    init_page_config()

    # Inicializa o histórico de mensagens na sessão se necessário
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Olá, estudante da **UNINTER**! 🎓 Eu sou o **Prof. Turing AI**, seu Tutor Agêntico "
                    "de Ciência da Computação.\n\n"
                    "Minha missão é te guiar no aprendizado de forma **Socrática**: não vou te dar respostas "
                    "ou códigos prontos de primeira, mas vou raciocinar com você passo a passo para que "
                    "você domine os conceitos da nossa matriz curricular de 3.210h.\n\n"
                    "Selecione sua disciplina e modo de estudo na barra lateral e me diga: **qual conceito ou exercício vamos explorar juntos hoje?**"
                ),
            }
        ]

    # Renderiza a sidebar e captura configurações
    selected_discipline, selected_study_mode, selected_model, temperature = render_sidebar()

    # Cabeçalho Principal da Aplicação
    st.title(f"🎓 {APP_TITLE}")
    st.caption(f"{APP_SUBTITLE} | Disciplina Ativa: **{selected_discipline}**")

    # Exibe histórico de mensagens do chat
    for message in st.session_state.messages:
        avatar = "🎓" if message["role"] == "assistant" else "👤"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    # Input do Usuário
    if prompt := st.chat_input("Digite sua dúvida, código ou exercício da UNINTER..."):
        # Registra e exibe mensagem do usuário
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        # Gera o System Prompt dinâmico baseado na disciplina e modo selecionados
        system_prompt = get_formatted_system_prompt(selected_discipline, selected_study_mode)
        api_key = get_api_key()

        # Resposta do Assistente com Streaming
        with st.chat_message("assistant", avatar="🎓"):
            if not api_key:
                st.error("🔑 Por favor, insira sua Gemini API Key na barra lateral para conversar com o Prof. Turing AI.")
            else:
                response_generator = stream_gemini_response(
                    api_key=api_key,
                    model_name=selected_model,
                    system_prompt=system_prompt,
                    messages=st.session_state.messages,
                    temperature=temperature,
                )
                full_response = st.write_stream(response_generator)
                
                # Guarda a resposta completa no histórico
                if full_response:
                    st.session_state.messages.append({"role": "assistant", "content": full_response})


if __name__ == "__main__":
    main()
