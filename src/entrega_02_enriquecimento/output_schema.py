"""
Schema da tabela de saída — Entrega 02.
Contrato: docs/entrega_02_enriquecimento/especificacao_saida.md
"""

# Nome lógico da tabela de saída.
TABLE_NAME = "entrega_02_colaboradores_enriquecidos"

# Colunas obrigatórias na ordem de escrita (propagadas + geradas).
OUTPUT_COLUMNS = [
    "id_colaborador",
    "id_gestor_colaborador",
    "cargo_colaborador",
    "local_colaborador",
    "estrutura_n1_colaborador",
    "estrutura_n2_colaborador",
    "estrutura_n3_colaborador",
    "estrutura_n4_colaborador",
    "estrutura_n5_colaborador",
    "sexo_colaborador",
    "nome_colaborador",
    "dt_nascimento_colaborador",
    "dt_admissao_colaborador",
    "salario_base_colaborador",
]

SEXO_VALUES = ("M", "F")

NOME_MIN_PARTES = 2
NOME_MAX_PARTES = 4

