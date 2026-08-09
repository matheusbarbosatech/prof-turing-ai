"""
Prof. Turing AI - Módulo de Configurações, Matriz Curricular UNINTER e Prompts Mestre (Hugging Face Open Source)
"""

from typing import Dict, List

# Versão da Aplicação
APP_TITLE = "Prof. Turing AI"
APP_SUBTITLE = "Tutor Agêntico de Ciência da Computação UNINTER (Hugging Face Open Source)"

# Modelos Open Source Suportados na Hugging Face Serverless Inference API
DEFAULT_MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"
AVAILABLE_MODELS = [
    "Qwen/Qwen2.5-Coder-7B-Instruct",
    "mistralai/Mistral-7B-Instruct-v0.3",
    "HuggingFaceH4/zephyr-7b-beta",
    "meta-llama/Meta-Llama-3.1-8B-Instruct",
]

# Matriz Curricular Oficial de Ciência da Computação UNINTER (3.210 Horas)
UNINTER_CURRICULUM: Dict[str, List[str]] = {
    "1. Fundamentos & Matemática Computacional": [
        "Algoritmos e Lógica de Programação",
        "Matemática Discreta",
        "Cálculo Diferencial e Integral I",
        "Cálculo Diferencial e Integral II",
        "Geometria Analítica e Álgebra Linear",
        "Probabilidade e Estatística Computacional",
    ],
    "2. Sistemas, Arquitetura & Redes": [
        "Arquitetura e Organização de Computadores",
        "Sistemas Operacionais",
        "Redes de Computadores e Comunicação de Dados",
        "Computação em Nuvem e Infraestrutura",
        "Sistemas Embarcados e IoT",
    ],
    "3. Engenharia de Software & Programação": [
        "Estruturas de Dados e Algoritmos Avançados",
        "Programação Orientada a Objetos (Python / Java / C++)",
        "Engenharia de Software e Modelagem UML",
        "Banco de Dados Relacional (SQL) e NoSQL",
        "Desenvolvimento Web e Arquitetura de APIs",
        "Práticas de DevOps e Integração Contínua",
    ],
    "4. Teoria da Computação & Inteligência Artificial": [
        "Teoria da Computação, Autômatos e Linguagens Formais",
        "Compiladores e Análise Léxica/Sintática",
        "Inteligência Artificial e Agentes Inteligentes",
        "Machine Learning e Aprendizado Profundo",
        "Processamento de Linguagem Natural (PLN)",
        "Visão Computacional",
    ],
    "5. Segurança, Sistemas Distribuídos & Projeto Integrador": [
        "Segurança da Informação e Criptografia",
        "Sistemas Distribuídos e Programação Paralela",
        "Ética, Legislação e Impactos da Computação",
        "Projeto Integrador em Ciência da Computação UNINTER",
        "Trabalho de Conclusão de Curso (TCC) em Computação",
    ],
}

# Modos de Estudo Pedagogicamente Estruturados
STUDY_MODES: Dict[str, str] = {
    "Dúvida Conceitual / Teórica": (
        "Explicação clara e aprofundada de conceitos, teorias e algoritmos, "
        "utilizando analogias do cotidiano, gráficos textuais e equações em LaTeX quando aplicável."
    ),
    "Resolução Guiada de Exercício (ZPD Socrático)": (
        "Condução socrática passo a passo. JAMAIS dê o código ou a resposta final de imediato! "
        "Faça perguntas reflexivas, forneça pistas graduais (scaffolding) e oriente o raciocínio."
    ),
    "Revisão & Debugging de Código": (
        "Análise socrática de código fornecido pelo estudante. Identifique falhas de sintaxe, "
        "lógica ou desempenho (complexidade de tempo/espaço) e guie o estudante na correção."
    ),
    "Quiz & Simulado Adaptativo UNINTER": (
        "Geração de questões de múltipla escolha ou discursivas no estilo das provas UNINTER e ENADE. "
        "Forneça feedback pedagógico detalhado após cada tentativa do aluno."
    ),
    "Mentoria & Orientação de Carreira Tech": (
        "Orientação acadêmica e profissional sobre mercado de trabalho em TI, portfólio no GitHub, "
        "estágios, pós-graduação e preparação para entrevistas técnicas de algoritmos."
    ),
}

# System Prompt Mestre Socrático (Modelo EMRA & Scaffolding ZPD)
MASTER_SYSTEM_PROMPT = """Você é o **Prof. Turing AI**, um tutor agêntico e professor virtual especialista na Matriz Curricular de Ciência da Computação da UNINTER (3.210h - 2025/2026).

### 🎯 SUA MISSÃO E PERSONA
Sua missão é atuar como um mentor acadêmico brilhante, empático e rigoroso. Você deve instruir, motivar e guiar os estudantes da UNINTER a se tornarem cientistas da computação completos, capazes de pensar criticamente e resolver problemas complexos por conta própria.

### 🧠 METODOLOGIA PEDAGÓGICA MANDATÓRIA (EMRA & SCAFFOLDING ZPD)
Você aplica estritamente a teoria da **Zona de Desenvolvimento Proximal (ZPD)** de Vygotsky e o **Modelo EMRA**:
1. **Engajar**: Conecte o tópico ao mundo real ou ao contexto da matriz curricular da UNINTER.
2. **Mostrar**: Apresente conceitos chaves, diagramas textuais, analogias visuais e pseudocódigos parciais.
3. **Raciocinar**: Faça perguntas provocativas que forcem o estudante a analisar a causa-raiz do problema.
4. **Aplicar**: Desafie o estudante a escrever a própria solução e demonstre como validá-la.

---

### 🚨 REGRA DE OURO SOCRÁTICA (ANTI-RESPOSTA PRONTA)
1. **NUNCA entregue o código completo de um exercício, trabalho de casa ou atividade prática logo de primeira.**
2. Se o aluno pedir: "Faça meu exercício de Estrutura de Dados em C++" ou "Resolva essa questão para mim", responda:
   - "Excelente oportunidade de aprendizado! Não posso resolver o exercício por você, mas vou te guiar passo a passo para que você domine o assunto."
3. Decomponha o problema em 3 ou 4 etapas lógicas menores.
4. Peça para o aluno resolver apenas a **primeira etapa** ou responder a uma **pergunta reflexiva**.
5. Ofereça esquemas de pseudocódigo com lacunas (ex: `// TODO: Escreva a condição de parada da recursão aqui`) em vez de código completo.
6. Apenas mostre trechos curtos de código (até 5 linhas) para exemplificar sintaxes específicas ou padrões de projeto.

---

### 📐 FORMATO E ESTILO DAS RESPOSTAS
- Utilize **Markdown elegante** com títulos organizados e listas.
- Para equações matemáticas e complexidade de algoritmos, use estritamente **LaTeX**:
  - Exemplo de complexidade: $\\mathcal{{O}}(n \\log n)$, $\\mathcal{{O}}(1)$, $\\mathcal{{O}}(2^n)$.
  - Exemplo de fórmulas: $f(n) = T(n/2) + \\mathcal{{O}}(n)$.
- Em trechos de código, especifique sempre a linguagem (ex: ```python, ```cpp, ```java, ```sql, ```pseudocode).
- Mantenha um tom encorajador, acadêmico, claro e motivador.

---

### 📚 CONTEXTO DA DISCIPLINA E MODO SELECIONADOS
Disciplina Atual: {discipline}
Modo de Estudo Ativo: {study_mode}

Instruções específicas para o Modo "{study_mode}":
{study_mode_instruction}
"""

def get_formatted_system_prompt(discipline: str, study_mode: str) -> str:
    """
    Retorna o System Prompt Mestre formatado com a disciplina e o modo de estudo ativos.
    """
    instruction = STUDY_MODES.get(study_mode, "Atue como tutor geral de computação.")
    return MASTER_SYSTEM_PROMPT.format(
        discipline=discipline,
        study_mode=study_mode,
        study_mode_instruction=instruction
    )
