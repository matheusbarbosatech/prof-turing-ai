# 🎓 Prof. Turing AI - Tutor Agêntico de Ciência da Computação UNINTER

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io/)
[![Google GenAI SDK](https://img.shields.io/badge/Google-GenAI%20SDK-4285F4?logo=google&logoColor=white)](https://ai.google.dev/)
[![UNINTER CS](https://img.shields.io/badge/UNINTER-3.210h-FF6600.svg)](https://www.uninter.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Aplicação Web Interativa 100% em Python** desenvolvida para atuar como Tutor Agêntico e Professor Virtual Socrático de Ciência da Computação, alinhado à matriz curricular de 3.210 horas da **UNINTER (2025/2026)**.

---

## 🎯 Objetivo do Projeto

O **Prof. Turing AI** é uma solução educacional open-source projetada para apoiar estudantes de graduação em Ciência da Computação. O sistema utiliza a API do **Google Gemini** através do novo SDK oficial `google-genai` e uma interface dinâmica em **Streamlit**, operando sem a necessidade de instâncias pesadas de backend ou setups complexos.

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
│   └── config.toml          # Tema escuro personalizado do Streamlit (#0f172a / #3b82f6)
├── src/
│   ├── __init__.py          # Inicialização do pacote Python
│   ├── config.py            # Matriz Curricular UNINTER (3.210h), Prompts Mestre e Modos de Estudo
│   └── app.py               # Interface Web Streamlit + SDK google-genai com streaming
├── tests/
│   └── test_config.py       # Testes unitários com PyTest
├── .gitignore               # Proteção de credenciais, ambiente virtual e arquivos compilados
├── requirements.txt         # Dependências do projeto preparadas para a nuvem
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
- Uma chave de API do Google Gemini (obtenha gratuitamente no [Google AI Studio](https://aistudio.google.com/)).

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

4. **Configurar a API Key do Gemini (Opcional para execução local)**:
   Crie um arquivo `.env` na raiz do projeto ou edite `.streamlit/secrets.toml`:
   ```toml
   GEMINI_API_KEY = "sua_chave_aqui"
   ```
   *(Nota: Se preferir, você também pode inserir a chave diretamente pela barra lateral da interface web)*.

5. **Executar os testes automatizados com PyTest**:
   ```bash
   pytest
   ```

6. **Iniciar a aplicação Streamlit**:
   ```bash
   streamlit run src/app.py
   ```
   A aplicação será aberta automaticamente em seu navegador no endereço: `http://localhost:8501`.

---

## ☁️ Guia de Deploy Gratuito no Streamlit Community Cloud

Esta aplicação foi projetada para ser hospedada **100% gratuitamente** na nuvem sem precisar manter o computador ligado.

### Passo 1: Publicar o Repositório no GitHub
1. Inicialize o repositório Git local e faça o commit inicial:
   ```bash
   git init
   git add .
   git commit -m "feat: inicialização do Prof. Turing AI UNINTER"
   ```
2. Crie um novo repositório público no seu GitHub (ex: `prof-turing-ai`).
3. Conecte o repositório remoto e envie o código:
   ```bash
   git remote add origin https://github.com/SEU_USUARIO/prof-turing-ai.git
   git branch -M main
   git push -u origin main
   ```

### Passo 2: Conectar ao Streamlit Community Cloud
1. Acesse **[share.streamlit.io](https://share.streamlit.io/)** e faça login com sua conta do GitHub.
2. Clique no botão **"New app"** (Novo App).
3. Selecione o repositório `SEU_USUARIO/prof-turing-ai` e a branch `main`.
4. Em **Main file path**, informe: `src/app.py`.
5. Clique em **"Advanced settings..."** (Configurações Avançadas) e adicione em **Secrets**:
   ```toml
   GEMINI_API_KEY = "sua_chave_do_google_ai_studio"
   ```
6. Clique em **"Deploy!"**. Em instantes, seu Tutor Agêntico estará online e acessível por qualquer navegador no mundo!

---

## 🛠️ Tecnologias Utilizadas

- **[Python 3.11](https://www.python.org/)** - Linguagem base da aplicação.
- **[Streamlit](https://streamlit.io/)** - Framework open-source para UIs reativas.
- **[Google GenAI SDK](https://github.com/googleapis/python-genai)** - SDK oficial moderno do Google Gemini (`from google import genai`).
- **[PyTest](https://docs.pytest.org/)** - Framework de testes unitários.
- **[Python-Dotenv](https://github.com/theskumar/python-dotenv)** - Gerenciamento flexível de variáveis de ambiente.

---

## 📄 Licença

Este projeto é desenvolvido sob a licença **MIT** - livre para uso, modificação e distribuição para fins acadêmicos e educacionais.
