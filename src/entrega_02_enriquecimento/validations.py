"""
Validações explícitas — Entrega 02.
Contratos: docs/entrega_02_enriquecimento/validacoes.md, especificacao_entrada.md, especificacao_saida.md
"""

from __future__ import annotations

from typing import Any, Iterable, Mapping, Set

import pandas as pd

from . import output_schema


def _assert(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def _normalize_lider_cargo(v: Any) -> str:
    """
    Regra de ambiguidade (domínio x arquivo real):
    - contrato exige domínio {SIM, NÃO}
    - arquivo de entrada pode trazer NAO sem acento
    Solução mais simples: normalizar NAO -> NÃO e validar.
    """
    s = str(v).strip().upper()
    if s == "NAO":
        return "NÃO"
    return s


def _prob_sum_1(p: pd.Series, ctx: str) -> None:
    s = float(p.astype(float).sum())
    _assert(abs(s - 1.0) <= 1e-9, f"{ctx}: soma das probabilidades != 1 (soma={s}).")


def _no_nulls(df: pd.DataFrame, cols: Iterable[str], ctx: str) -> None:
    for c in cols:
        _assert(c in df.columns, f"{ctx}: coluna ausente: {c}")
        _assert(df[c].notna().all(), f"{ctx}: coluna {c} contém nulos.")


def validate_input_df(d_colaboradores: pd.DataFrame, d_cargos: pd.DataFrame) -> None:
    """Pré-pipeline: especificação de entrada."""
    required = [
        "id_colaborador",
        "id_gestor_colaborador",
        "cargo_colaborador",
        "local_colaborador",
        "estrutura_n1_colaborador",
        "estrutura_n2_colaborador",
        "estrutura_n3_colaborador",
        "estrutura_n4_colaborador",
        "estrutura_n5_colaborador",
    ]
    for c in required:
        _assert(c in d_colaboradores.columns, f"Entrada: coluna obrigatória ausente: {c}")

    _assert(len(d_colaboradores) > 0, "Entrada: d_colaboradores com zero linhas.")
    _assert(d_colaboradores["id_colaborador"].notna().all(), "Entrada: id_colaborador nulo.")
    _assert(
        d_colaboradores["id_colaborador"].duplicated().sum() == 0,
        "Entrada: id_colaborador duplicado.",
    )

    _assert(
        "sexo_colaborador" not in d_colaboradores.columns,
        "Entrada: não pode conter sexo_colaborador.",
    )
    _assert(
        "nome_colaborador" not in d_colaboradores.columns,
        "Entrada: não pode conter nome_colaborador.",
    )

    # d_cargos
    _assert(len(d_cargos) > 0, "Entrada: d_cargos com zero linhas.")
    _assert("nome_cargo" in d_cargos.columns, "Entrada: d_cargos.nome_cargo ausente.")
    _assert("lider_cargo" in d_cargos.columns, "Entrada: d_cargos.lider_cargo ausente.")
    _assert(d_cargos["nome_cargo"].notna().all(), "Entrada: d_cargos.nome_cargo nulo.")
    _assert(
        d_cargos["nome_cargo"].duplicated().sum() == 0,
        "Entrada: d_cargos.nome_cargo duplicado.",
    )
    _assert(d_cargos["lider_cargo"].notna().all(), "Entrada: d_cargos.lider_cargo nulo.")
    for v in d_cargos["lider_cargo"].unique():
        nv = _normalize_lider_cargo(v)
        _assert(nv in ("SIM", "NÃO"), f"Entrada: d_cargos.lider_cargo inválido: {v}")

    cargos_validos = set(str(x) for x in d_cargos["nome_cargo"].tolist())
    for v in d_colaboradores["cargo_colaborador"].tolist():
        _assert(
            str(v) in cargos_validos,
            f"Entrada: cargo_colaborador inexistente em d_cargos: {v}",
        )

    # Gestor: exatamente 1 colaborador sem gestor
    gestor = d_colaboradores["id_gestor_colaborador"]
    _assert(
        int(gestor.isna().sum()) == 1,
        f"Entrada: deve existir exatamente 1 colaborador sem gestor (encontrado={int(gestor.isna().sum())}).",
    )
    ids = set(d_colaboradores["id_colaborador"].tolist())
    for g in gestor.dropna().tolist():
        gv = g
        if isinstance(gv, float) and float(gv).is_integer():
            gv = int(gv)
        _assert(gv in ids, f"Entrada: id_gestor_colaborador inválido: {g}")

    # Salto de nível: N3 não pode existir sem N2; N4 sem N3; N5 sem N4
    n2 = d_colaboradores["estrutura_n2_colaborador"].notna()
    n3 = d_colaboradores["estrutura_n3_colaborador"].notna()
    n4 = d_colaboradores["estrutura_n4_colaborador"].notna()
    n5 = d_colaboradores["estrutura_n5_colaborador"].notna()
    _assert(((~n2) & n3).sum() == 0, "Entrada: salto de nível (N3 preenchido sem N2).")
    _assert(((~n3) & n4).sum() == 0, "Entrada: salto de nível (N4 preenchido sem N3).")
    _assert(((~n4) & n5).sum() == 0, "Entrada: salto de nível (N5 preenchido sem N4).")

def validate_params(params: Any) -> None:
    """Pré-execução: validações de parâmetros (§12)."""
    # param_global.seed já é convertido para int no carregamento.

    sexo = params.param_sexo_colaborador
    _assert(len(sexo) == 2, "Parâmetros: param_sexo_colaborador deve ter exatamente 2 linhas.")
    _no_nulls(sexo, ["valor_sexo", "probabilidade"], "Parâmetros: param_sexo_colaborador")
    _assert(
        sexo["valor_sexo"].duplicated().sum() == 0,
        "Parâmetros: param_sexo_colaborador.valor_sexo duplicado.",
    )
    for v in sexo["valor_sexo"].unique():
        _assert(v in output_schema.SEXO_VALUES, f"Parâmetros: valor_sexo inválido: {v}")
    _prob_sum_1(sexo["probabilidade"], "Parâmetros: param_sexo_colaborador")

    estrutura = params.param_estrutura_nome
    _no_nulls(
        estrutura,
        ["id_estrutura_nome", "qtd_partes_nome", "padrao_montagem", "probabilidade"],
        "Parâmetros: param_estrutura_nome",
    )
    _assert(
        estrutura["id_estrutura_nome"].duplicated().sum() == 0,
        "Parâmetros: param_estrutura_nome.id_estrutura_nome duplicado.",
    )
    allowed_tokens = {"PN", "NI", "SB"}
    for _, row in estrutura.iterrows():
        tokens = [t.strip() for t in str(row["padrao_montagem"]).split("+")]
        _assert(all(t in allowed_tokens for t in tokens), "Parâmetros: padrao_montagem com token inválido.")
        _assert(
            len(tokens) == int(row["qtd_partes_nome"]),
            "Parâmetros: qtd_partes_nome incoerente com padrao_montagem.",
        )
    _prob_sum_1(estrutura["probabilidade"], "Parâmetros: param_estrutura_nome")

    def _validate_name_table(df: pd.DataFrame, value_col: str, ctx: str) -> None:
        _no_nulls(df, [value_col, "probabilidade"], ctx)
        _assert(df[value_col].duplicated().sum() == 0, f"{ctx}: duplicidade em {value_col}.")
        _prob_sum_1(df["probabilidade"], ctx)

    _validate_name_table(params.param_primeiro_nome_m, "nome", "Parâmetros: param_primeiro_nome_m")
    _validate_name_table(params.param_primeiro_nome_f, "nome", "Parâmetros: param_primeiro_nome_f")
    _validate_name_table(
        params.param_nome_intermediario_m,
        "nome",
        "Parâmetros: param_nome_intermediario_m",
    )
    _validate_name_table(
        params.param_nome_intermediario_f,
        "nome",
        "Parâmetros: param_nome_intermediario_f",
    )
    _validate_name_table(params.param_sobrenome, "sobrenome", "Parâmetros: param_sobrenome")


def validate_output_df(
    df_out: pd.DataFrame,
    df_in: pd.DataFrame,
    trace_df: pd.DataFrame,
    params: Any,
) -> None:
    """Pós-pipeline: schema, contagem, propagação, domínios, estrutura do nome e origem dos tokens."""
    # 1. Schema
    for c in output_schema.OUTPUT_COLUMNS:
        _assert(c in df_out.columns, f"Saída: coluna obrigatória ausente: {c}")
        _assert(df_out[c].notna().any(), f"Saída: coluna {c} totalmente nula.")

    # 2. Contagem e integridade
    _assert(len(df_out) == len(df_in), "Saída: contagem diferente da entrada.")
    _assert(df_out["id_colaborador"].notna().all(), "Saída: id_colaborador nulo.")
    _assert(
        df_out["id_colaborador"].duplicated().sum() == 0,
        "Saída: id_colaborador duplicado.",
    )

    # 3. Propagação 1:1 (por id_colaborador)
    idx_in = df_in.set_index("id_colaborador")
    idx_out = df_out.set_index("id_colaborador")
    _assert(set(idx_in.index) == set(idx_out.index), "Saída: não há correspondência 1:1 por id_colaborador.")

    structural_cols = [
        "id_gestor_colaborador",
        "cargo_colaborador",
        "local_colaborador",
        "estrutura_n1_colaborador",
        "estrutura_n2_colaborador",
        "estrutura_n3_colaborador",
        "estrutura_n4_colaborador",
        "estrutura_n5_colaborador",
    ]
    for iid in idx_in.index:
        for c in structural_cols:
            a = idx_in.at[iid, c]
            b = idx_out.at[iid, c]
            if pd.isna(a) and pd.isna(b):
                continue
            _assert(str(a) == str(b), f"Saída: coluna estrutural alterada ({c}) para id_colaborador={iid}.")

    # 4. Domínio sexo
    _assert(df_out["sexo_colaborador"].notna().all(), "Saída: sexo_colaborador nulo.")
    for v in df_out["sexo_colaborador"].unique():
        _assert(v in output_schema.SEXO_VALUES, f"Saída: sexo_colaborador fora do domínio: {v}")

    # 5-6. Nome: não nulo, formato, espaços, partes 2-4
    _assert(df_out["nome_colaborador"].notna().all(), "Saída: nome_colaborador nulo.")
    for v in df_out["nome_colaborador"].tolist():
        s = str(v)
        _assert(s.strip() == s, "Saída: nome_colaborador com espaço no início/fim.")
        _assert("  " not in s, "Saída: nome_colaborador com espaços duplicados.")
        _assert(len(s) > 0, "Saída: nome_colaborador vazio.")
        parts = s.split(" ")
        _assert(
            output_schema.NOME_MIN_PARTES <= len(parts) <= output_schema.NOME_MAX_PARTES,
            "Saída: nome_colaborador com quantidade de partes inválida.",
        )
        _assert(len(set(parts)) == len(parts), "Saída: nome_colaborador com repetição interna.")

    # 7-8. Consistência com param_estrutura_nome + origem dos tokens
    estrutura_valid = params.param_estrutura_nome.set_index("id_estrutura_nome")
    allowed_padrao: Set[str] = set(str(x) for x in params.param_estrutura_nome["padrao_montagem"].tolist())

    set_pn_m = set(str(x).strip() for x in params.param_primeiro_nome_m["nome"].tolist())
    set_pn_f = set(str(x).strip() for x in params.param_primeiro_nome_f["nome"].tolist())
    set_ni_m = set(str(x).strip() for x in params.param_nome_intermediario_m["nome"].tolist())
    set_ni_f = set(str(x).strip() for x in params.param_nome_intermediario_f["nome"].tolist())
    set_sb = set(str(x).strip() for x in params.param_sobrenome["sobrenome"].tolist())

    for i in range(len(df_out)):
        nome = str(df_out["nome_colaborador"].iat[i]).strip()
        parts = nome.split(" ")
        sx = str(df_out["sexo_colaborador"].iat[i]).strip()

        sid = int(trace_df["id_estrutura_nome"].iat[i])
        padrao = str(trace_df["padrao_montagem"].iat[i])
        qtd = int(trace_df["qtd_partes_nome"].iat[i])

        _assert(padrao in allowed_padrao, "Saída: padrao_montagem inexistente em param_estrutura_nome.")
        _assert(len(parts) == qtd, "Saída: qtd_partes_nome incompatível com nome gerado.")

        # regra estrutural do blueprint
        expected_tokens = [t.strip() for t in padrao.split("+")]
        _assert(len(expected_tokens) == qtd, "Saída: padrao_montagem incoerente com qtd_partes_nome.")

        # origem dos tokens
        for token, part in zip(expected_tokens, parts, strict=True):
            if token == "PN":
                _assert(
                    part in (set_pn_m if sx == "M" else set_pn_f),
                    "Saída: PN fora da tabela paramétrica do sexo.",
                )
            elif token == "NI":
                _assert(
                    part in (set_ni_m if sx == "M" else set_ni_f),
                    "Saída: NI fora da tabela paramétrica do sexo.",
                )
            elif token == "SB":
                _assert(part in set_sb, "Saída: SB fora da tabela param_sobrenome.")
            else:
                raise ValueError("Saída: token inválido em padrao_montagem.")

        # consistência id_estrutura_nome -> padrao/qtd
        if sid in estrutura_valid.index:
            exp = estrutura_valid.loc[sid]
            _assert(str(exp["padrao_montagem"]) == padrao, "Saída: trace padrao_montagem divergente do parâmetro.")
            _assert(int(exp["qtd_partes_nome"]) == qtd, "Saída: trace qtd_partes_nome divergente do parâmetro.")

