"""
Validações explícitas — Entrega 01.
Contratos: docs/entrega_01_clusters/validacoes.md, especificacao_saida.md, especificacao_entrada.md

Ambiguidade §5 (vizinhança): o documento cita (cluster_antes_ruido → cluster) com cluster final.
Após a etapa 5 (cascata pós-ruído), o cluster final pode divergir do destino do ruído.
A validação de aresta de vizinhança aplica-se ao efeito direto do ruído:
(cluster_antes_ruido → cluster_imediatamente_após_ruído, antes da cascata 5).
"""

from __future__ import annotations

import unicodedata
from typing import Any, Dict, Set, Tuple

import pandas as pd

from . import output_schema


def _assert(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def validate_input_df(df: pd.DataFrame) -> None:
    """Pré-pipeline: especificação de entrada."""
    required = [
        "id_loja",
        "nome_loja",
        "cidade_loja",
        "uf_loja",
        "id_regional",
        "nome_regional",
    ]
    for c in required:
        _assert(c in df.columns, f"Entrada: coluna obrigatória ausente: {c}")
    _assert(len(df) > 0, "Entrada: zero linhas.")
    _assert(df["id_loja"].notna().all(), "Entrada: id_loja nulo.")
    _assert(df["id_loja"].duplicated().sum() == 0, "Entrada: id_loja duplicado.")
    for c in required:
        _assert(df[c].notna().all(), f"Entrada: coluna {c} com nulo.")


def validate_feasibility_limits(limits: Dict[str, int], n_lojas: int) -> None:
    """Blueprint: soma limite_max >= número de lojas."""
    s = sum(limits.values())
    _assert(s >= n_lojas, f"Inviável: soma limite_max ({s}) < n lojas ({n_lojas}).")


def validate_output_df(
    df: pd.DataFrame,
    df_input: pd.DataFrame,
    limits: Dict[str, int],
    allowed_clusters: Set[str],
    vizinhanca_pairs: Set[Tuple[str, str]],
    cluster_pos_ruido: pd.Series | None = None,
) -> None:
    """Pós-pipeline: schema, contagens, domínios, limites, vizinhança do ruído."""
    for c in output_schema.OUTPUT_COLUMNS:
        _assert(c in df.columns, f"Saída: coluna obrigatória ausente: {c}")

    _assert(len(df) == len(df_input), "Saída: contagem diferente da entrada.")
    _assert(df["cluster"].notna().all(), "Saída: cluster nulo.")

    # id_loja único
    _assert(df["id_loja"].duplicated().sum() == 0, "Saída: id_loja duplicado.")

    # Propagação regional 1:1
    inp = df_input.set_index("id_loja")
    out = df.set_index("id_loja")
    for iid in inp.index:
        _assert(
            inp.loc[iid, "id_regional"] == out.loc[iid, "id_regional"],
            f"Saída: id_regional divergente para id_loja={iid}.",
        )
        _assert(
            str(inp.loc[iid, "nome_regional"]) == str(out.loc[iid, "nome_regional"]),
            f"Saída: nome_regional divergente para id_loja={iid}.",
        )

    # Domínios
    for v in df["tipo_cidade"].unique():
        _assert(v in output_schema.TIPO_CIDADE_VALUES, f"tipo_cidade inválido: {v}")

    for col in ("cluster_inicial", "cluster_antes_ruido", "cluster"):
        for v in df[col].unique():
            _assert(v in allowed_clusters, f"{col} fora do domínio: {v}")

    # flag_ruido
    for v in df["flag_ruido"].unique():
        _assert(
            v in (True, False, 0, 1),
            f"flag_ruido inválido: {v}",
        )

    # Limites finais (limite_max)
    counts = df["cluster"].value_counts()
    for c, lim in limits.items():
        cnt = int(counts.get(c, 0))
        _assert(cnt <= lim, f"Limite violado no cluster {c}: {cnt} > {lim}.")

    # Vizinhança: transição do ruído (antes da cascata 5)
    if cluster_pos_ruido is not None:
        noisy = df["flag_ruido"].astype(bool)
        for idx in df.loc[noisy].index:
            a = df.at[idx, "cluster_antes_ruido"]
            b = cluster_pos_ruido.loc[idx]
            _assert(
                (a, b) in vizinhanca_pairs,
                f"Ruído: transição ({a} -> {b}) não permitida na vizinhança (id_loja={df.at[idx, 'id_loja']}).",
            )


def normalize_city(s: Any) -> str:
    """Normalização para comparar cidade (entrada x capitais)."""
    t = str(s).strip().lower()
    return "".join(
        ch for ch in unicodedata.normalize("NFD", t) if unicodedata.category(ch) != "Mn"
    )


def build_vizinhanca_set(df_viz: pd.DataFrame) -> Set[Tuple[str, str]]:
    pairs: Set[Tuple[str, str]] = set()
    for _, row in df_viz.iterrows():
        o = str(row["cluster_origem"]).strip()
        d = str(row["cluster_destino"]).strip()
        pairs.add((o, d))
    return pairs
