"""
Schema da tabela de saída — Entrega 01.
Contrato: docs/entrega_01_clusters/especificacao_saida.md
"""

# Ordem canônica dos clusters (blueprint: desempate em cascata).
CANONICAL_CLUSTERS = ("GG", "G", "M", "P")

# Nome lógico da tabela de saída.
TABLE_NAME = "entrega_01_lojas_clusterizadas"

# Colunas obrigatórias na ordem de escrita.
OUTPUT_COLUMNS = [
    "id_loja",
    "nome_loja",
    "cidade_loja",
    "uf_loja",
    "id_regional",
    "nome_regional",
    "tipo_cidade",
    "cluster_inicial",
    "cluster_antes_ruido",
    "flag_ruido",
    "cluster",
]

TIPO_CIDADE_VALUES = ("Capital", "Não Capital")
