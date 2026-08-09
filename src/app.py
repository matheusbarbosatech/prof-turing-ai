"""
Prof. Turing AI - Aplicação Web Interativa Streamlit + Hugging Face Inference API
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

# Tenta importar o SDK oficial da Hugging Face Hub
try:
    from huggingface_hub import InferenceClient
    HF_AVAILABLE = True
except ImportError:
    HF_AVAILABLE = False


def init_page_config():
    """Configurações de página do Streamlit."""
    st.set_page_config(
        page_title=f"{APP_TITLE} | UNINTER",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def get_hf_token() -> str:
    """
    Recupera o token do Hugging Face EXCLUSIVAMENTE via:
    1. Streamlit Secrets (st.secrets["HUGGINGFACE_TOKEN"])
    2. Variável de Ambiente (HUGGINGFACE_TOKEN)

    Sem campos de entrada manual na interface, conforme especificação de segurança.
    """
    # 1. Tenta secrets do Streamlit (.streamlit/secrets.toml ou Streamlit Cloud Secrets)
    if "HUGGINGFACE_TOKEN" in st.secrets:
        return st.secrets["HUGGINGFACE_TOKEN"]

    # 2. Tenta variável de ambiente do sistema
    env_token = os.environ.get("HUGGINGFACE_TOKEN")
    if env_token:
        return env_token

    return ""


def render_sidebar():
    """Renderiza a barra lateral com seletores de disciplina, modo de estudo e modelo open source."""
    with st.sidebar:
        st.image(
            "https://img.icons8.com/color/96/artificial-intelligence.png",
            width=70,
        )
        st.title("🎓 Prof. Turing AI")
        st.caption("Tutor Socrático Open Source UNINTER")
        st.markdown("---")

        # Status de Autenticação Automática via Secrets
        hf_token = get_hf_token()
        if hf_token:
            st.success("🔒 Hugging Face Secrets Conectado", icon="⚡")
        else:
            st.error("🔑 Segredo `HUGGINGFACE_TOKEN` Ausente", icon="🚨")
            st.caption(
                "Para ativar o tutor, configure a secret `HUGGINGFACE_TOKEN` "
                "no painel **Secrets** do Streamlit Cloud ou no arquivo `.streamlit/secrets.toml`."
            )

        st.markdown("### 📚 Configurações de Aprendizado")

        # Seleção de Módulo e Disciplina UNINTER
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

        # Configurações do Modelo Open Source no Hugging Face
        with st.expander("⚙️ Modelo Open Source (Hugging Face)"):
            selected_model = st.selectbox(
                "Modelo LLM Open Source:",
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
            - 🤖 Modelos Open Source (Qwen / Llama / Mistral)
            - 🔒 Autenticação via `st.secrets`
            - ☁️ Deploy Gratuito Streamlit Cloud
            """
        )

        return selected_discipline, selected_study_mode, selected_model, temperature, hf_token


def stream_hf_response(token: str, model_name: str, system_prompt: str, messages: list, temperature: float):
    """
    Realiza a chamada streaming com a Hugging Face Inference API via huggingface_hub.InferenceClient.
    """
    if not HF_AVAILABLE:
        yield "❌ Erro: O pacote `huggingface_hub` não está instalado no ambiente. Verifique o `requirements.txt`."
        return

    try:
        # Inicializa o cliente oficial da Hugging Face Inference API
        client = InferenceClient(model=model_name, token=token)

        # Prepara as mensagens incluindo a System Instruction no formato padrão OpenAI/HF
        formatted_messages = [{"role": "system", "content": system_prompt}]
        for msg in messages:
            formatted_messages.append({"role": msg["role"], "content": msg["content"]})

        # Chamada streaming de Chat Completion
        response_stream = client.chat_completion(
            messages=formatted_messages,
            max_tokens=2048,
            stream=True,
            temperature=temperature,
        )

        for chunk in response_stream:
            if chunk.choices and len(chunk.choices) > 0:
                delta = chunk.choices[0].delta
                if hasattr(delta, "content") and delta.content:
                    yield delta.content

    except Exception as e:
        error_msg = str(e)
        if "403" in error_msg or "permissions" in error_msg.lower() or "forbidden" in error_msg.lower():
            yield (
                f"\n\n🚨 **Erro de Permissão do Token Hugging Face (403 Forbidden):**\n"
                f"O token configurado em `st.secrets[\"HUGGINGFACE_TOKEN\"]` não tem permissão ativada para chamar Inference Providers.\n\n"
                f"**Como Corrigir em 1 Minuto:**\n"
                f"1. Acesse [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens).\n"
                f"2. Se estiver usando um **Fine-grained token**, marque a permissão:\n"
                f"   👉 **User permissions** ➔ **Inference** ➔ **Make calls to Inference Providers**.\n"
                f"3. Ou crie um novo token do tipo **Read** (tokens de leitura clássicos possuem acesso à Inference API por padrão).\n"
                f"4. Atualize a Secret no Streamlit Cloud e reinicie o aplicativo."
            )
        else:
            yield (
                f"\n\n⚠️ **Erro na comunicação com a Hugging Face Inference API:**\n"
                f"`{error_msg}`\n\n"
                f"💡 **Dica:** Tente selecionar o modelo `{DEFAULT_MODEL}` na barra lateral (Menu '⚙️ Modelo Open Source')."
            )


def main():
    init_page_config()

    # Inicializa o histórico de mensagens na sessão se necessário
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Olá, estudante da **UNINTER**! 🎓 Eu sou o **Prof. Turing AI**, seu Tutor Agêntico Open Source "
                    "de Ciência da Computação alimentado por modelos de código aberto da Hugging Face.\n\n"
                    "Minha missão é te guiar no aprendizado de forma **Socrática**: não vou te dar respostas "
                    "ou códigos prontos de primeira, mas vou raciocinar com você passo a passo para que "
                    "você domine os conceitos da nossa matriz curricular de 3.210h.\n\n"
                    "Selecione sua disciplina e modo de estudo na barra lateral e me diga: **qual conceito ou exercício vamos explorar juntos hoje?**"
                ),
            }
        ]

    # Renderiza a sidebar e captura configurações e o token do segredo
    selected_discipline, selected_study_mode, selected_model, temperature, hf_token = render_sidebar()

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

        # Resposta do Assistente com Streaming
        with st.chat_message("assistant", avatar="🎓"):
            if not hf_token:
                st.error(
                    "🔑 **Autenticação Necessária:**\n\n"
                    "O segredo `HUGGINGFACE_TOKEN` não foi encontrado em `st.secrets`.\n\n"
                    "**Como resolver no Streamlit Community Cloud:**\n"
                    "1. Acesse o painel da sua aplicação em [share.streamlit.io](https://share.streamlit.io).\n"
                    "2. Clique nos 3 pontinhos -> **Settings** -> **Secrets**.\n"
                    "3. Adicione a linha: `HUGGINGFACE_TOKEN = \"hf_seu_token_aqui\"`.\n"
                    "4. Salve e reinicie o aplicativo."
                )
            else:
                response_generator = stream_hf_response(
                    token=hf_token,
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
