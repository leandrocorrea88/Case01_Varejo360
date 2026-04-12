"""
Geração do dataset — Entrega 02.
Implementa o blueprint (etapas 1, 3–6) usando parâmetros em data/params.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Mapping, Tuple

import numpy as np
import pandas as pd

from . import output_schema


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_input_colaboradores(root: Path) -> Tuple[pd.DataFrame, pd.DataFrame]:
    p = root / "data" / "input" / "entrega_02_enriquecimento" / "d_colaboradores.xlsx"
    d_colaboradores = pd.read_excel(p, sheet_name="d_colaboradores")
    d_cargos = pd.read_excel(p, sheet_name="d_cargos")
    return d_colaboradores, d_cargos


def _resolve_param_workbook_path(root: Path) -> Path:
    p = root / "data" / "params" / "entrega_02_enriquecimento" / "param_entrega_02.xlsx"
    if not p.exists():
        raise FileNotFoundError(f"Arquivo de parâmetros não encontrado: {p}")
    return p


@dataclass(frozen=True)
class Params:
    seed: int
    param_sexo_colaborador: pd.DataFrame
    param_estrutura_nome: pd.DataFrame
    param_primeiro_nome_m: pd.DataFrame
    param_primeiro_nome_f: pd.DataFrame
    param_nome_intermediario_m: pd.DataFrame
    param_nome_intermediario_f: pd.DataFrame
    param_sobrenome: pd.DataFrame


def load_params(root: Path) -> Params:
    p = _resolve_param_workbook_path(root)

    global_kv = pd.read_excel(p, sheet_name="param_global")
    kv: Dict[str, Any] = {}
    for _, row in global_kv.iterrows():
        k = str(row["parametro"]).strip()
        kv[k] = row["valor"]
    seed = int(kv["seed"])

    return Params(
        seed=seed,
        param_sexo_colaborador=pd.read_excel(p, sheet_name="param_sexo_colaborador"),
        param_estrutura_nome=pd.read_excel(p, sheet_name="param_estrutura_nome"),
        param_primeiro_nome_m=pd.read_excel(p, sheet_name="param_primeiro_nome_m"),
        param_primeiro_nome_f=pd.read_excel(p, sheet_name="param_primeiro_nome_f"),
        param_nome_intermediario_m=pd.read_excel(
            p, sheet_name="param_nome_intermediario_m"
        ),
        param_nome_intermediario_f=pd.read_excel(
            p, sheet_name="param_nome_intermediario_f"
        ),
        param_sobrenome=pd.read_excel(p, sheet_name="param_sobrenome"),
    )


def _sample_weighted_value(
    df: pd.DataFrame, value_col: str, prob_col: str, rng: np.random.Generator
) -> Any:
    values = df[value_col].tolist()
    probs = np.array([float(x) for x in df[prob_col].tolist()], dtype=float)
    return rng.choice(values, p=probs)


def generate_sexo_colaborador(
    n: int, param_sexo_colaborador: pd.DataFrame, rng: np.random.Generator
) -> pd.Series:
    values = param_sexo_colaborador["valor_sexo"].tolist()
    probs = np.array(
        [float(x) for x in param_sexo_colaborador["probabilidade"].tolist()],
        dtype=float,
    )
    out = rng.choice(values, size=n, p=probs)
    return pd.Series(out, dtype=object)


def _split_padrao(padrao_montagem: Any) -> list[str]:
    return [p.strip() for p in str(padrao_montagem).split("+")]


def _token_source_tables(params: Params, sexo: str) -> Mapping[str, pd.DataFrame]:
    if sexo == "M":
        return {
            "PN": params.param_primeiro_nome_m,
            "NI": params.param_nome_intermediario_m,
            "SB": params.param_sobrenome,
        }
    return {
        "PN": params.param_primeiro_nome_f,
        "NI": params.param_nome_intermediario_f,
        "SB": params.param_sobrenome,
    }


def _token_value_column(token: str) -> str:
    if token in ("PN", "NI"):
        return "nome"
    if token == "SB":
        return "sobrenome"
    raise ValueError(f"Token inválido: {token}")


def generate_nome_colaborador(
    sexo: pd.Series, params: Params, rng: np.random.Generator
) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Gera nome completo conforme blueprint.
    Retorna (nome_colaborador, trace_df) para rastreabilidade mínima do pipeline.
    """
    struct_df = params.param_estrutura_nome
    struct_probs = np.array([float(x) for x in struct_df["probabilidade"]], dtype=float)

    nomes: list[str] = []
    trace_rows: list[dict[str, Any]] = []

    for i in range(len(sexo)):
        sx = str(sexo.iat[i]).strip()
        struct_idx = int(rng.choice(np.arange(len(struct_df)), p=struct_probs))
        row = struct_df.iloc[struct_idx]
        padrao = row["padrao_montagem"]
        tokens = _split_padrao(padrao)

        parts: list[str] = []
        used: set[str] = set()
        sources = _token_source_tables(params, sx)

        for token in tokens:
            tbl = sources.get(token)
            if tbl is None:
                raise ValueError(f"Token inválido em padrao_montagem: {token}")
            value_col = _token_value_column(token)

            picked = None
            for _ in range(10):
                cand = _sample_weighted_value(tbl, value_col, "probabilidade", rng)
                cand_str = str(cand).strip()
                if cand_str not in used:
                    picked = cand_str
                    break
            if picked is None:
                raise ValueError(
                    f"Nome: repetição interna não resolvida após 10 tentativas (token={token})."
                )
            parts.append(picked)
            used.add(picked)

        nome = " ".join(parts)
        nomes.append(nome)
        trace_rows.append(
            {
                "id_estrutura_nome": int(row["id_estrutura_nome"]),
                "qtd_partes_nome": int(row["qtd_partes_nome"]),
                "padrao_montagem": str(row["padrao_montagem"]),
            }
        )

    trace_df = pd.DataFrame(trace_rows, index=sexo.index)
    return pd.Series(nomes, index=sexo.index, dtype=object), trace_df


def run_entrega(
    df_colaboradores: pd.DataFrame | None = None,
    root: Path | None = None,
) -> Tuple[pd.DataFrame, pd.DataFrame, Params]:
    """
    Executa etapas de geração.
    Retorna (df_saida, trace_df, params).
    """
    root = root or repo_root()
    params = load_params(root)
    rng = np.random.default_rng(params.seed)

    if df_colaboradores is None:
        df_colaboradores, _ = load_input_colaboradores(root)

    df = df_colaboradores.copy()
    df["sexo_colaborador"] = generate_sexo_colaborador(
        len(df), params.param_sexo_colaborador, rng
    ).values
    df["nome_colaborador"], trace_df = generate_nome_colaborador(
        df["sexo_colaborador"], params, rng
    )

    out = df[output_schema.OUTPUT_COLUMNS].copy()
    return out, trace_df, params

