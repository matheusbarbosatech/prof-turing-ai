"""
Testes unitários automatizados para as configurações, prompts e matriz curricular do Prof. Turing AI (Hugging Face)
"""

import sys
import os
import pytest

# Adiciona a raiz do projeto ao PATH de busca de módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.config import (
    UNINTER_CURRICULUM,
    STUDY_MODES,
    MASTER_SYSTEM_PROMPT,
    get_formatted_system_prompt,
    DEFAULT_MODEL,
    AVAILABLE_MODELS,
)


def test_uninter_curriculum_structure():
    """Valida a estrutura da Matriz Curricular UNINTER."""
    assert isinstance(UNINTER_CURRICULUM, dict)
    assert len(UNINTER_CURRICULUM) >= 5

    # Verifica disciplinas fundamentais da Ciência da Computação
    all_disciplines = [disc for list_disc in UNINTER_CURRICULUM.values() for disc in list_disc]

    assert "Algoritmos e Lógica de Programação" in all_disciplines
    assert "Estruturas de Dados e Algoritmos Avançados" in all_disciplines
    assert "Arquitetura e Organização de Computadores" in all_disciplines
    assert "Sistemas Operacionais" in all_disciplines
    assert "Inteligência Artificial e Agentes Inteligentes" in all_disciplines
    assert "Segurança da Informação e Criptografia" in all_disciplines


def test_study_modes():
    """Valida a presença e integridade dos modos de estudo."""
    assert isinstance(STUDY_MODES, dict)
    assert "Resolução Guiada de Exercício (ZPD Socrático)" in STUDY_MODES
    assert "Revisão & Debugging de Código" in STUDY_MODES

    for mode_name, description in STUDY_MODES.items():
        assert isinstance(mode_name, str) and len(mode_name) > 0
        assert isinstance(description, str) and len(description) > 10


def test_master_system_prompt_rules():
    """Garante que o Prompt Mestre possui as regras socráticas rígidas."""
    prompt = MASTER_SYSTEM_PROMPT.lower()

    # Validações pedagógicas
    assert "socrática" in prompt or "socrático" in prompt
    assert "vygotsky" in prompt or "zpd" in prompt
    assert "emra" in prompt
    assert "nunca entregue o código completo" in prompt
    assert "latex" in prompt


def test_formatted_system_prompt_interpolation():
    """Testa a geração dinâmica do System Prompt formatado sem erros de chaves LaTeX."""
    discipline = "Estruturas de Dados e Algoritmos Avançados"
    study_mode = "Resolução Guiada de Exercício (ZPD Socrático)"

    formatted_prompt = get_formatted_system_prompt(discipline, study_mode)

    assert discipline in formatted_prompt
    assert study_mode in formatted_prompt
    assert "Resolução Guiada de Exercício" in formatted_prompt


def test_hf_models_config():
    """Valida a configuração dos modelos Open Source do Hugging Face."""
    assert DEFAULT_MODEL in AVAILABLE_MODELS
    assert "Qwen/Qwen2.5-Coder-7B-Instruct" in AVAILABLE_MODELS
    assert "meta-llama/Meta-Llama-3.1-8B-Instruct" in AVAILABLE_MODELS
    assert len(AVAILABLE_MODELS) >= 2
