# 🎓 Prof. Turing AI - Tutor Agêntico de Ciência da Computação UNINTER (Hugging Face Open Source)

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io/)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Inference%20API-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/)
[![UNINTER CS](https://img.shields.io/badge/UNINTER-3.210h-FF6600.svg)](https://www.uninter.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Aplicação Web Interativa 100% em Python** desenvolvida para atuar como Tutor Agêntico e Professor Virtual Socrático de Ciência da Computação, alimentada por modelos LLM de código aberto (como `Qwen/Qwen2.5-Coder-7B-Instruct` e `meta-llama/Meta-Llama-3.1-8B-Instruct`) via **Hugging Face Inference API** e alinhada à matriz curricular de 3.210 horas da **UNINTER (2025/2026)**.

---

## 🎯 Objetivo do Projeto

O **Prof. Turing AI** é uma solução educacional open-source desenvolvida para apoiar estudantes de graduação em Ciência da Computação UNINTER. O sistema utiliza a API de Inferência do Hugging Face através do SDK oficial `huggingface_hub` e uma interface reativa em **Streamlit**.

### 🔒 Autenticação Exclusiva via `st.secrets`
Por motivos de segurança e conformidade para a nuvem, a autenticação é realizada **EXCLUSIVAMENTE** via o segredo `st.secrets["HUGGINGFACE_TOKEN"]` configurado no painel do Streamlit Cloud (ou no arquivo `.streamlit/secrets.toml` local), sem nenhum campo de inserção manual de chave na interface do usuário.

### 🧠 Metodologia Pedagógica Socrática (EMRA & Scaffolding ZPD)
Diferente de IAs convencionais que entregam códigos ou soluções prontas, o **Prof. Turing AI** é instruído por um **System Prompt Mestre Socrático** para:
- Aplicar o conceito de **Zona de Desenvolvimento Proximal (ZPD)** de Vygotsky.
- Seguir o modelo pedagógico **EMRA**: **E**ngajar, **M**ostrar, **R**aciocinar e **A**plicar.
- **NUNCA fornecer resoluções ou códigos inteiros de imediato** quando acionado para exercícios acadêmicos.
- Fazer perguntas norteadoras, indicar pistas conceituais, fornecer pseudocódigos com lacunas e orientar o aluno até a autodescoberta ("Insight Eureka").

---

## 📁 Estrutura do Projeto

```text
prof-turing-ai/
├── .streamlit/
│   ├── config.toml          # Tema escuro personalizado (#0f172a / #1e293b)
│   └── secrets.toml.example # Exemplo do arquivo de segredos (HUGGINGFACE_TOKEN)
├── src/
│   ├── __init__.py          # Inicialização do pacote Python
│   ├── config.py            # Modelos Open Source HF, Matriz UNINTER (3.210h) e Prompt Socrático
│   └── app.py               # Interface Web Streamlit + Conexão com Hugging Face Inference API
├── tests/
│   └── test_config.py       # Testes unitários com PyTest
├── .gitignore               # Proteção de credenciais, ambiente virtual e arquivos compilados
├── requirements.txt         # Dependências 100% Python
└── README.md                # Documentação técnica e guia de deploy
```

---

## 📚 Matriz Curricular UNINTER Mapeada (3.210 Horas)

O tutor cobre todo o ciclo de disciplinas da graduação em Ciência da Computação UNINTER:

1. **Fundamentos & Matemática Computacional**: Algoritmos, Lógica de Programação, Matemática Discreta, Cálculo I e II, Álgebra Linear e Estatística.
2. **Sistemas, Arquitetura & Redes**: Arquitetura de Computadores, Sistemas Operacionais, Redes de Computadores e Computação em Nuvem.
3. **Engenharia de Software & Programação**: Estruturas de Dados Avançadas, POO (Python/C++/Java), Modelagem UML, Banco de Dados Relacional e NoSQL.
4. **Teoria da Computação & Inteligência Artificial**: Autômatos e Linguagens Formais, Compiladores, IA, Machine Learning e PLN.
5. **Segurança, Sistemas Distribuídos & Projetos**: Criptografia, Segurança da Informação, Sistemas Distribuídos e Projeto Integrador UNINTER.

---

## ⚡ Modos de Estudo Disponíveis

1. 📖 **Dúvida Conceitual / Teórica**: Explicações com analogias do cotidiano e equações em LaTeX.
2. 🧩 **Resolução Guiada de Exercício (ZPD Socrático)**: Condução socrática sem respostas prontas.
3. 🐞 **Revisão & Debugging de Código**: Análise de erros e apontamento socrático da causa-raiz.
4. 📝 **Quiz & Simulado Adaptativo UNINTER**: Questões no estilo de provas universitárias e ENADE.
5. 💼 **Mentoria & Orientação de Carreira Tech**: Dicas de portfólio no GitHub, mercado e entrevistas.

---

## 🚀 Como Executar Localmente

### Pré-requisitos
- Python 3.10 ou superior instalado.
- Um token de leitura gratuito do Hugging Face (obtenha em [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)).

### Passo a Passo

1. **Clonar / Acessar a pasta do repositório**:
   ```bash
   cd prof-turing-ai
   ```

2. **Criar e ativar o ambiente virtual (venv)**:
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar o arquivo de Segredos Local**:
   Copie o modelo de exemplo para `.streamlit/secrets.toml`:
   ```bash
   cp .streamlit/secrets.toml.example .streamlit/secrets.toml
   ```
   Edite `.streamlit/secrets.toml` e insira seu token:
   ```toml
   HUGGINGFACE_TOKEN = "hf_seu_token_aqui"
   ```

5. **Executar os testes automatizados com PyTest**:
   ```bash
   pytest
   ```

6. **Iniciar a aplicação Streamlit**:
   ```bash
   streamlit run src/app.py
   ```
   A aplicação abrirá no endereço: `http://localhost:8501`.

---

## ☁️ Guia de Deploy Gratuito no Streamlit Community Cloud

Esta aplicação está pronta para ser hospedada **100% gratuitamente** na nuvem.

### Passo 1: Publicar o Repositório no GitHub
1. Commit inicial:
   ```bash
   git add .
   git commit -m "feat: migração para Hugging Face Inference API e autenticação via st.secrets"
   ```
2. Envie as alterações para o seu repositório remoto no GitHub:
   ```bash
   git push -u origin main
   ```

### Passo 2: Conectar ao Streamlit Community Cloud
1. Acesse **[share.streamlit.io](https://share.streamlit.io/)** e faça login com sua conta do GitHub.
2. Clique no botão **"New app"**.
3. Selecione o repositório `SEU_USUARIO/prof-turing-ai` e a branch `main`.
4. Em **Main file path**, informe: `src/app.py`.
5. Clique em **"Advanced settings..."** e na aba **Secrets**, insira:
   ```toml
   HUGGINGFACE_TOKEN = "hf_seu_token_do_hugging_face"
   ```
6. Clique em **"Deploy!"**. Em instantes, seu Tutor Agêntico Open Source estará online!

---

## 🛠️ Tecnologias Utilizadas

- **[Python 3.11](https://www.python.org/)** - Linguagem base.
- **[Streamlit](https://streamlit.io/)** - Framework open-source para UIs reativas.
- **[Hugging Face Hub SDK](https://huggingface.co/docs/huggingface_hub/)** - SDK oficial da Hugging Face (`InferenceClient`).
- **[Qwen2.5-Coder / Llama-3.1](https://huggingface.co/models)** - Modelos LLM de código aberto de alta performance.
- **[PyTest](https://docs.pytest.org/)** - Framework de testes unitários.

---

## 📄 Licença

Este projeto é desenvolvido sob a licença **MIT** - livre para uso, modificação e distribuição para fins acadêmicos e educacionais.
