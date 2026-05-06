"""
Validações explícitas — Entrega 02.
Contratos: docs/entrega_02_enriquecimento/validacoes.md, especificacao_entrada.md, especificacao_saida.md
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, Set

import pandas as pd

from . import generator, output_schema


def _assert(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def _normalize_lider_cargo(v: Any) -> str:
    """
    Padronização exigida: SIM/NAO (sem acento), sem conversões adicionais.
    """
    return str(v).strip().upper()


def _prob_sum_1(p: pd.Series, ctx: str) -> None:
    s = float(p.astype(float).sum())
    _assert(abs(s - 1.0) <= 1e-9, f"{ctx}: soma das probabilidades != 1 (soma={s}).")


def _no_nulls(df: pd.DataFrame, cols: Iterable[str], ctx: str) -> None:
    for c in cols:
        _assert(c in df.columns, f"{ctx}: coluna ausente: {c}")
        _assert(df[c].notna().all(), f"{ctx}: coluna {c} contém nulos.")


def validate_d_lojas_workbook(root: Path | str) -> None:
    """
    Pré-condições do arquivo no caminho documentado (antes da leitura completa em memória).
    """
    p = generator.d_lojas_workbook_path(root)
    if not p.exists():
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {generator.D_LOJAS_INPUT_RELPATH}"
        )
    xl = pd.ExcelFile(p)
    _assert("d_lojas" in xl.sheet_names, "Entrada: aba 'd_lojas' ausente em d_lojas.xlsx.")
    hdr = pd.read_excel(p, sheet_name="d_lojas", nrows=0)
    required_lojas_cols = [
        "id_loja",
        "nome_loja",
        "cidade_loja",
        "uf_loja",
        "id_regional",
        "nome_regional",
        "porte_loja",
        "loja_gg",
    ]
    for c in required_lojas_cols:
        _assert(c in hdr.columns, f"Entrada: d_lojas.{c} ausente.")


def validate_input_df(
    d_colaboradores: pd.DataFrame, d_cargos: pd.DataFrame, d_lojas: pd.DataFrame
) -> None:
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

    # Campos gerados / intermediários não podem existir na entrada
    forbidden_input_cols = [
        "sexo_colaborador",
        "nome_colaborador",
        "dt_nascimento_colaborador",
        "dt_admissao_colaborador",
        "salario_base_colaborador",
        "salario_colaborador",
        "tempo_casa",
        "tempo_casa_meses",
        "faixa_tempo_casa",
        "perfil_tempo_casa",
        "idade_admissao",
        "tentativas_sorteio_admissao",
        "salario_min_cargo",
        "salario_valor_provavel_cargo",
        "salario_max_cargo",
        "salario_valor_provavel_lojas_gg",
        "salario_max_lojas_gg",
        "salario_mediana_log_calculada",
        "salario_sigma_log",
        "salario_pre_truncamento",
        "salario_pre_arredondamento",
        "salario_teto_gg_aplicado",
        "porte_loja",
        "loja_gg",
    ]

    for col in forbidden_input_cols:
        _assert(
            col not in d_colaboradores.columns,
            f"Entrada: não pode conter {col}.",
        )

    # Domínio local_colaborador
    _assert(d_colaboradores["local_colaborador"].notna().all(), "Entrada: local_colaborador nulo.")
    for v in d_colaboradores["local_colaborador"].unique():
        _assert(v in ("Administrativo", "Lojas"), f"Entrada: local_colaborador fora do domínio: {v}")

    # d_cargos
    _assert(len(d_cargos) > 0, "Entrada: d_cargos com zero linhas.")
    required_cargos = [
        "id_cargo",
        "nome_cargo",
        "grupo_cargo",
        "senioridade_cargo",
        "lider_cargo",
        "nivel_cargo",
    ]
    for c in required_cargos:
        _assert(c in d_cargos.columns, f"Entrada: d_cargos.{c} ausente.")
    _assert(d_cargos["nome_cargo"].notna().all(), "Entrada: d_cargos.nome_cargo nulo.")
    _assert(
        d_cargos["nome_cargo"].duplicated().sum() == 0,
        "Entrada: d_cargos.nome_cargo duplicado.",
    )
    _assert(d_cargos["lider_cargo"].notna().all(), "Entrada: d_cargos.lider_cargo nulo.")
    _assert(d_cargos["grupo_cargo"].notna().all(), "Entrada: d_cargos.grupo_cargo nulo.")
    _assert(d_cargos["id_cargo"].notna().all(), "Entrada: d_cargos.id_cargo nulo.")
    _assert(d_cargos["id_cargo"].duplicated().sum() == 0, "Entrada: d_cargos.id_cargo duplicado.")
    _assert(d_cargos["senioridade_cargo"].notna().all(), "Entrada: d_cargos.senioridade_cargo nulo.")
    _assert(d_cargos["nivel_cargo"].notna().all(), "Entrada: d_cargos.nivel_cargo nulo.")

    # Domínios de d_cargos (especificacao_entrada.md)
    allowed_grupo = {
        "Diretor",
        "Gerente",
        "Coordenador",
        "Supervisor",
        "Analista",
        "Especialista",
        "Atendente",
        "Vendedor",
        "Operador",
    }
    allowed_senior = {"-", "JR", "PL", "SR"}
    allowed_nivel = {
        "01.Diretores",
        "02.Gerentes",
        "03.Coord/Supv",
        "03.Consult/Espec",
        "04.Equipe Adm",
        "05.Operacional",
    }
    for v in d_cargos["grupo_cargo"].unique():
        _assert(str(v) in allowed_grupo, f"Entrada: d_cargos.grupo_cargo fora do domínio: {v}")
    for v in d_cargos["senioridade_cargo"].unique():
        _assert(str(v) in allowed_senior, f"Entrada: d_cargos.senioridade_cargo fora do domínio: {v}")
    for v in d_cargos["nivel_cargo"].unique():
        _assert(str(v) in allowed_nivel, f"Entrada: d_cargos.nivel_cargo fora do domínio: {v}")
    for v in d_cargos["lider_cargo"].unique():
        nv = _normalize_lider_cargo(v)
        _assert(nv in ("SIM", "NAO"), f"Entrada: d_cargos.lider_cargo inválido: {v}")

    # d_cargos não pode conter colunas salariais
    forbidden_cargos_cols = {
        "salario_min",
        "salario_max",
        "min_salario_cargo",
        "max_salario_cargo",
        "salario_valor_provavel",
        "salario_valor_provavel_lojas_gg",
        "salario_max_lojas_gg",
        "salario_base_colaborador",
    }
    present_forbidden_cargos = [c for c in d_cargos.columns if c in forbidden_cargos_cols]
    _assert(
        len(present_forbidden_cargos) == 0,
        f"Entrada: d_cargos contém colunas salariais proibidas: {present_forbidden_cargos}",
    )

    cargos_validos = set(str(x) for x in d_cargos["nome_cargo"].tolist())
    for v in d_colaboradores["cargo_colaborador"].tolist():
        _assert(
            str(v) in cargos_validos,
            f"Entrada: cargo_colaborador inexistente em d_cargos: {v}",
        )

    # d_lojas
    _assert(len(d_lojas) > 0, "Entrada: d_lojas com zero linhas.")
    required_lojas = [
        "id_loja",
        "nome_loja",
        "cidade_loja",
        "uf_loja",
        "id_regional",
        "nome_regional",
        "porte_loja",
        "loja_gg",
    ]
    for c in required_lojas:
        _assert(c in d_lojas.columns, f"Entrada: d_lojas.{c} ausente.")
    _assert(d_lojas["id_loja"].notna().all(), "Entrada: d_lojas.id_loja nulo.")
    _assert(d_lojas["nome_loja"].notna().all(), "Entrada: d_lojas.nome_loja nulo.")
    _assert(d_lojas["id_loja"].duplicated().sum() == 0, "Entrada: d_lojas.id_loja duplicado.")
    _assert(d_lojas["nome_loja"].duplicated().sum() == 0, "Entrada: d_lojas.nome_loja duplicado.")
    for n in d_lojas["nome_loja"].astype(str).tolist():
        _assert(n.strip() == n, "Entrada: d_lojas.nome_loja com espaços no início/fim.")
    allowed_porte = {"P", "M", "G", "GG"}
    for v in d_lojas["porte_loja"].astype(str).tolist():
        _assert(v in allowed_porte, f"Entrada: d_lojas.porte_loja fora do domínio: {v}")
    for v in d_lojas["loja_gg"].astype(str).str.strip().tolist():
        _assert(v in ("SIM", "NAO"), f"Entrada: d_lojas.loja_gg fora do domínio: {v}")
    # coerência porte x loja_gg
    for _, r in d_lojas.iterrows():
        gg = str(r["loja_gg"]).strip()
        porte = str(r["porte_loja"]).strip()
        if gg == "SIM":
            _assert(porte == "GG", "Entrada: d_lojas inconsistente (loja_gg=SIM mas porte_loja!=GG).")
        if gg == "NAO":
            _assert(porte != "GG", "Entrada: d_lojas inconsistente (loja_gg=NAO mas porte_loja=GG).")

    # para local_colaborador=Lojas, estrutura_n5 deve existir em d_lojas.nome_loja
    lojas_validas = set(d_lojas["nome_loja"].astype(str).tolist())
    mask_lojas = d_colaboradores["local_colaborador"].astype(str) == "Lojas"
    _assert(
        d_colaboradores.loc[mask_lojas, "estrutura_n5_colaborador"].notna().all(),
        "Entrada: estrutura_n5_colaborador deve ser preenchido para local_colaborador=Lojas.",
    )
    for v in d_colaboradores.loc[mask_lojas, "estrutura_n5_colaborador"].astype(str).tolist():
        _assert(v in lojas_validas, f"Entrada: estrutura_n5_colaborador inexistente em d_lojas.nome_loja: {v}")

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

def validate_params(params: Any, d_cargos: pd.DataFrame) -> None:
    """Pré-execução: validações de parâmetros (§12)."""
    # param_global.seed já é convertido para int no carregamento.
    _assert(0.0 <= float(params.idade_perfil_ruido) <= 1.0, "Parâmetros: idade_perfil_ruido fora de [0, 1].")
    _assert(
        str(params.idade_perfil_distribuicao).strip() == "Triangular",
        "Parâmetros: idade_perfil_distribuicao inválida (esperado: Triangular).",
    )
    _assert(pd.notna(params.data_referencia), "Parâmetros: data_referencia inválida.")
    _assert(pd.notna(params.dt_admissao_minima_global), "Parâmetros: dt_admissao_minima_global inválida.")
    _assert(
        pd.Timestamp(params.dt_admissao_minima_global).normalize()
        <= pd.Timestamp(params.data_referencia).normalize(),
        "Parâmetros: dt_admissao_minima_global deve ser <= data_referencia.",
    )
    _assert(int(params.idade_minima_admissao) > 0, "Parâmetros: idade_minima_admissao deve ser inteiro positivo.")
    _assert(
        int(params.max_tentativas_sorteio_admissao) > 0,
        "Parâmetros: max_tentativas_sorteio_admissao deve ser inteiro positivo.",
    )
    _assert(str(params.unidade_tempo_casa).strip().upper() in ("MESES",), "Parâmetros: unidade_tempo_casa inválida.")

    # Parâmetros salariais (validacoes.md + dicionario_params.md)
    _assert(str(params.salario_campo_saida).strip() == "salario_base_colaborador", "Parâmetros: salario_campo_saida inválido.")
    _assert(str(params.salario_tipo).strip() == "BASE_FIXO_BRUTO", "Parâmetros: salario_tipo inválido.")
    _assert(str(params.salario_moeda).strip() == "BRL", "Parâmetros: salario_moeda inválido.")
    _assert(str(params.salario_unidade).strip() == "MENSAL", "Parâmetros: salario_unidade inválido.")
    for k, v in {
        "salario_inclui_bonus": params.salario_inclui_bonus,
        "salario_inclui_beneficios": params.salario_inclui_beneficios,
        "salario_inclui_encargos": params.salario_inclui_encargos,
        "salario_permitir_centavos": params.salario_permitir_centavos,
        "salario_respeitar_limites_cargo": params.salario_respeitar_limites_cargo,
        "salario_usar_teto_loja_gg": params.salario_usar_teto_loja_gg,
    }.items():
        _assert(str(v).strip().upper() in ("SIM", "NAO"), f"Parâmetros: {k} fora do domínio.")
    _assert(str(params.salario_distribuicao).strip() == "Lognormal", "Parâmetros: salario_distribuicao inválido.")
    _assert(float(params.salario_desvio_log_padrao) > 0.0, "Parâmetros: salario_desvio_log_padrao deve ser positivo.")
    _assert(0.0 <= float(params.salario_fator_valor_provavel) <= 1.0, "Parâmetros: salario_fator_valor_provavel fora de [0,1].")
    _assert(int(params.salario_arredondamento) > 0, "Parâmetros: salario_arredondamento deve ser inteiro positivo.")
    _assert(
        str(params.salario_respeitar_limites_cargo).strip().upper() == "SIM",
        "Parâmetros: salario_respeitar_limites_cargo deve ser SIM nesta entrega (clipping obrigatório).",
    )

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

    # param_idade_perfil
    idade = params.param_idade_perfil
    _no_nulls(
        idade,
        ["lider_cargo", "grupo_cargo", "idade_min", "idade_moda", "idade_max"],
        "Parâmetros: param_idade_perfil",
    )
    idade2 = idade.copy()
    idade2["lider_cargo_norm"] = idade2["lider_cargo"].map(_normalize_lider_cargo)
    idade2["grupo_cargo"] = idade2["grupo_cargo"].astype(str)
    _assert(
        idade2.duplicated(subset=["lider_cargo_norm", "grupo_cargo"]).sum() == 0,
        "Parâmetros: param_idade_perfil com chave duplicada (lider_cargo, grupo_cargo).",
    )
    for _, r in idade2.iterrows():
        a = int(r["idade_min"])
        b = int(r["idade_moda"])
        c = int(r["idade_max"])
        _assert(a <= b <= c, "Parâmetros: param_idade_perfil deve respeitar idade_min <= idade_moda <= idade_max.")

    cargos = d_cargos.copy()
    cargos["lider_cargo_norm"] = cargos["lider_cargo"].map(_normalize_lider_cargo)
    cargos["grupo_cargo"] = cargos["grupo_cargo"].astype(str)
    combos_cargos = set(zip(cargos["lider_cargo_norm"], cargos["grupo_cargo"]))
    combos_param = set(zip(idade2["lider_cargo_norm"], idade2["grupo_cargo"]))
    _assert(
        combos_cargos == combos_param,
        "Parâmetros: param_idade_perfil deve conter exatamente as combinações de (lider_cargo, grupo_cargo) presentes em d_cargos.",
    )

    # param_tempo_casa_perfil
    tc_perfil = params.param_tempo_casa_perfil
    _no_nulls(
        tc_perfil,
        ["lider_cargo", "grupo_cargo", "perfil_tempo_casa"],
        "Parâmetros: param_tempo_casa_perfil",
    )
    tc_perfil2 = tc_perfil.copy()
    tc_perfil2["lider_cargo_norm"] = tc_perfil2["lider_cargo"].map(_normalize_lider_cargo)
    tc_perfil2["grupo_cargo"] = tc_perfil2["grupo_cargo"].astype(str)
    _assert(
        tc_perfil2.duplicated(subset=["lider_cargo_norm", "grupo_cargo"]).sum() == 0,
        "Parâmetros: param_tempo_casa_perfil com chave duplicada (lider_cargo, grupo_cargo).",
    )
    combos_tc = set(zip(tc_perfil2["lider_cargo_norm"], tc_perfil2["grupo_cargo"]))
    _assert(
        combos_tc == combos_cargos,
        "Parâmetros: param_tempo_casa_perfil deve conter exatamente as combinações de (lider_cargo, grupo_cargo) presentes em d_cargos.",
    )

    # param_tempo_casa_faixas
    faixas = params.param_tempo_casa_faixas
    _no_nulls(faixas, ["faixa_tempo_casa", "meses_min", "meses_max"], "Parâmetros: param_tempo_casa_faixas")
    _assert(
        faixas["faixa_tempo_casa"].duplicated().sum() == 0,
        "Parâmetros: param_tempo_casa_faixas.faixa_tempo_casa duplicada.",
    )
    f2 = faixas.copy()
    f2["meses_min"] = f2["meses_min"].astype(int)
    f2["meses_max"] = f2["meses_max"].astype(int)
    _assert((f2["meses_min"] <= f2["meses_max"]).all(), "Parâmetros: param_tempo_casa_faixas com meses_min > meses_max.")

    # validar não sobreposição e cobertura contínua (em meses)
    intervals = sorted([(int(a), int(b)) for a, b in zip(f2["meses_min"], f2["meses_max"])], key=lambda x: x[0])
    for j in range(1, len(intervals)):
        prev = intervals[j - 1]
        cur = intervals[j]
        _assert(cur[0] <= prev[1] + 1, "Parâmetros: param_tempo_casa_faixas contém lacunas entre faixas.")
        _assert(cur[0] > prev[1], "Parâmetros: param_tempo_casa_faixas contém sobreposição entre faixas.")

    # nenhuma faixa pode ultrapassar o limite máximo imposto por data_referencia e dt_admissao_minima_global
    ref = pd.Timestamp(params.data_referencia).normalize()
    dt_min = pd.Timestamp(params.dt_admissao_minima_global).normalize()
    max_months = (ref.year - dt_min.year) * 12 + (ref.month - dt_min.month)
    _assert(
        (f2["meses_max"] <= max_months).all(),
        "Parâmetros: param_tempo_casa_faixas contém meses_max acima do permitido por dt_admissao_minima_global/data_referencia.",
    )

    # param_tempo_casa_distribuicao
    dist = params.param_tempo_casa_distribuicao
    _no_nulls(
        dist,
        ["perfil_tempo_casa", "faixa_tempo_casa", "probabilidade"],
        "Parâmetros: param_tempo_casa_distribuicao",
    )
    _assert(
        dist.duplicated(subset=["perfil_tempo_casa", "faixa_tempo_casa"]).sum() == 0,
        "Parâmetros: param_tempo_casa_distribuicao com chave duplicada (perfil_tempo_casa, faixa_tempo_casa).",
    )
    _assert(
        ((dist["probabilidade"].astype(float) >= 0.0) & (dist["probabilidade"].astype(float) <= 1.0)).all(),
        "Parâmetros: param_tempo_casa_distribuicao com probabilidade fora de [0, 1].",
    )
    perfis_tc = set(str(x) for x in tc_perfil["perfil_tempo_casa"].astype(str).tolist())
    perfis_dist = set(str(x) for x in dist["perfil_tempo_casa"].astype(str).tolist())
    _assert(perfis_tc.issubset(perfis_dist), "Parâmetros: existem perfis em param_tempo_casa_perfil ausentes em param_tempo_casa_distribuicao.")
    faixas_set = set(str(x) for x in faixas["faixa_tempo_casa"].astype(str).tolist())
    for perfil, g in dist.groupby("perfil_tempo_casa", sort=False):
        _prob_sum_1(g["probabilidade"], f"Parâmetros: param_tempo_casa_distribuicao (perfil={perfil})")
        gfaixas = set(str(x) for x in g["faixa_tempo_casa"].astype(str).tolist())
        _assert(
            gfaixas == faixas_set,
            f"Parâmetros: param_tempo_casa_distribuicao deve conter todas as faixas para cada perfil (perfil={perfil}).",
        )

    # param_tempo_casa_sorteio
    sorteio = params.param_tempo_casa_sorteio
    _no_nulls(sorteio, ["parametro", "valor_sugerido"], "Parâmetros: param_tempo_casa_sorteio")
    _assert(
        sorteio["parametro"].duplicated().sum() == 0,
        "Parâmetros: param_tempo_casa_sorteio.parametro duplicado.",
    )
    sorteio_kv = dict(
        zip(
            sorteio["parametro"].astype(str).str.strip(),
            sorteio["valor_sugerido"].astype(str).str.strip(),
        )
    )
    _assert(
        sorteio_kv.get("metodo_sorteio_dentro_faixa") in ("UNIFORME",),
        "Parâmetros: metodo_sorteio_dentro_faixa inválido.",
    )
    _assert(
        sorteio_kv.get("granularidade_sorteio") in ("DIAS",),
        "Parâmetros: granularidade_sorteio inválida.",
    )
    _assert(
        sorteio_kv.get("permite_zero_meses") in ("SIM", "NAO"),
        "Parâmetros: permite_zero_meses inválido.",
    )

    # param_admissao_validacoes
    adm_val = params.param_admissao_validacoes
    _no_nulls(adm_val, ["validacao", "obrigatoria", "severidade"], "Parâmetros: param_admissao_validacoes")
    _assert(
        adm_val["validacao"].duplicated().sum() == 0,
        "Parâmetros: param_admissao_validacoes.validacao duplicada.",
    )
    for v in adm_val["obrigatoria"].astype(str).str.strip().tolist():
        _assert(v in ("SIM", "NAO"), "Parâmetros: param_admissao_validacoes.obrigatoria inválido.")
    for v in adm_val["severidade"].astype(str).str.strip().tolist():
        _assert(v in ("ERRO", "ALERTA"), "Parâmetros: param_admissao_validacoes.severidade inválido.")

    # param_saida_intermediarios
    saida_int = params.param_saida_intermediarios
    _no_nulls(
        saida_int,
        ["campo_intermediario", "materializar_saida"],
        "Parâmetros: param_saida_intermediarios",
    )
    _assert(
        saida_int["campo_intermediario"].duplicated().sum() == 0,
        "Parâmetros: param_saida_intermediarios.campo_intermediario duplicado.",
    )
    for v in saida_int["materializar_saida"].astype(str).str.strip().tolist():
        _assert(v in ("SIM", "NAO"), "Parâmetros: param_saida_intermediarios.materializar_saida inválido.")

    # garantir que intermediários de salário e demais do blueprint estejam contemplados e marcados como NAO
    required_intermediarios = {
        "idade_colaborador",
        "ruido_idade_aplicado",
        "perfil_tempo_casa",
        "faixa_tempo_casa",
        "tempo_casa",
        "tempo_casa_meses",
        "idade_admissao",
        "tentativas_sorteio_admissao",
        "salario_min_cargo",
        "salario_valor_provavel_cargo",
        "salario_max_cargo",
        "salario_valor_provavel_lojas_gg",
        "salario_max_lojas_gg",
        "salario_mediana_log_calculada",
        "salario_sigma_log",
        "salario_pre_truncamento",
        "salario_pre_arredondamento",
        "salario_teto_gg_aplicado",
    }
    saida_map = dict(
        zip(
            saida_int["campo_intermediario"].astype(str).str.strip(),
            saida_int["materializar_saida"].astype(str).str.strip(),
        )
    )
    missing = sorted([c for c in required_intermediarios if c not in saida_map])
    _assert(len(missing) == 0, f"Parâmetros: param_saida_intermediarios não contempla campos intermediários obrigatórios: {missing}")
    bad = sorted([c for c in required_intermediarios if str(saida_map.get(c)).strip() != "NAO"])
    _assert(len(bad) == 0, f"Parâmetros: campos intermediários devem estar marcados como NAO em param_saida_intermediarios: {bad}")

    # param_salario_cargo
    sal = params.param_salario_cargo
    sal_required = [
        "id_cargo",
        "cargo_colaborador",
        "grupo_cargo",
        "senioridade_cargo",
        "lider_cargo",
        "nivel_cargo",
        "salario_min",
        "salario_valor_provavel",
        "salario_max",
        "aplica_teto_loja_gg",
        "salario_valor_provavel_lojas_gg",
        "salario_max_lojas_gg",
    ]
    _no_nulls(sal, [c for c in sal_required if c not in ("salario_valor_provavel_lojas_gg", "salario_max_lojas_gg")], "Parâmetros: param_salario_cargo")
    _assert(
        sal["cargo_colaborador"].duplicated().sum() == 0,
        "Parâmetros: param_salario_cargo.cargo_colaborador duplicado.",
    )
    # cobertura 1:1 com d_cargos.nome_cargo
    cargos = set(str(x) for x in d_cargos["nome_cargo"].astype(str).tolist())
    cargos_param = set(str(x) for x in sal["cargo_colaborador"].astype(str).tolist())
    _assert(cargos == cargos_param, "Parâmetros: param_salario_cargo deve conter exatamente os cargos de d_cargos (sem faltas/sem extras).")

    # consistência de campos estruturais com d_cargos
    dc = d_cargos.copy()
    dc["nome_cargo"] = dc["nome_cargo"].astype(str)
    merged = sal.merge(
        dc[["id_cargo", "nome_cargo", "grupo_cargo", "senioridade_cargo", "lider_cargo", "nivel_cargo"]],
        left_on="cargo_colaborador",
        right_on="nome_cargo",
        how="left",
        suffixes=("", "_dc"),
    )
    _assert(merged["nome_cargo"].notna().all(), "Parâmetros: param_salario_cargo com cargo sem correspondência em d_cargos.")
    for c in ["id_cargo", "grupo_cargo", "senioridade_cargo", "lider_cargo", "nivel_cargo"]:
        _assert(
            (merged[c].astype(str) == merged[f"{c}_dc"].astype(str)).all(),
            f"Parâmetros: param_salario_cargo.{c} inconsistente com d_cargos.{c}.",
        )

    # restrições de faixa salarial e regra do valor provável + arredondamento comercial
    arred = int(params.salario_arredondamento)
    fator = float(params.salario_fator_valor_provavel)

    def _round_commercial(x: float) -> float:
        q = float(x) / float(arred)
        floor_q = float(int(q // 1))
        frac = q - floor_q
        rq = floor_q + (1.0 if frac >= 0.5 else 0.0)
        return rq * float(arred)

    for _, r in sal.iterrows():
        smin = float(r["salario_min"])
        sprov = float(r["salario_valor_provavel"])
        smax = float(r["salario_max"])
        _assert(smin > 0 and smax > 0 and sprov > 0, "Parâmetros: param_salario_cargo salários devem ser positivos.")
        _assert(smin <= sprov <= smax, "Parâmetros: param_salario_cargo deve respeitar salario_min <= salario_valor_provavel <= salario_max.")
        expected = _round_commercial(smin + fator * (smax - smin))
        _assert(abs(expected - sprov) <= 1e-9, "Parâmetros: salario_valor_provavel incoerente com regra e arredondamento.")

        aplica = str(r["aplica_teto_loja_gg"]).strip().upper()
        _assert(aplica in ("SIM", "NAO"), "Parâmetros: param_salario_cargo.aplica_teto_loja_gg fora do domínio.")
        if aplica == "SIM":
            _assert(pd.notna(r["salario_valor_provavel_lojas_gg"]), "Parâmetros: salario_valor_provavel_lojas_gg não pode ser nulo quando aplica_teto_loja_gg=SIM.")
            _assert(pd.notna(r["salario_max_lojas_gg"]), "Parâmetros: salario_max_lojas_gg não pode ser nulo quando aplica_teto_loja_gg=SIM.")
            sprov_gg = float(r["salario_valor_provavel_lojas_gg"])
            smax_gg = float(r["salario_max_lojas_gg"])
            _assert(smax_gg >= smax, "Parâmetros: salario_max_lojas_gg deve ser >= salario_max.")
            _assert(smin <= sprov_gg <= smax_gg, "Parâmetros: salario_valor_provavel_lojas_gg fora do intervalo.")
            expected_gg = _round_commercial(smin + fator * (smax_gg - smin))
            _assert(abs(expected_gg - sprov_gg) <= 1e-9, "Parâmetros: salario_valor_provavel_lojas_gg incoerente com regra e arredondamento.")
        else:
            _assert(pd.isna(r["salario_valor_provavel_lojas_gg"]), "Parâmetros: salario_valor_provavel_lojas_gg deve estar vazio quando aplica_teto_loja_gg=NAO.")
            _assert(pd.isna(r["salario_max_lojas_gg"]), "Parâmetros: salario_max_lojas_gg deve estar vazio quando aplica_teto_loja_gg=NAO.")

    # param_salario_validacoes
    sal_val = params.param_salario_validacoes
    _no_nulls(sal_val, ["validacao", "obrigatoria", "severidade"], "Parâmetros: param_salario_validacoes")
    _assert(
        sal_val["validacao"].duplicated().sum() == 0,
        "Parâmetros: param_salario_validacoes.validacao duplicada.",
    )
    for v in sal_val["obrigatoria"].astype(str).str.strip().tolist():
        _assert(v in ("SIM", "NAO"), "Parâmetros: param_salario_validacoes.obrigatoria inválido.")
    for v in sal_val["severidade"].astype(str).str.strip().tolist():
        _assert(v in ("ERRO", "ALERTA"), "Parâmetros: param_salario_validacoes.severidade inválido.")


def validate_output_df(
    df_out: pd.DataFrame,
    df_in: pd.DataFrame,
    d_lojas: pd.DataFrame,
    trace_df: pd.DataFrame,
    params: Any,
) -> None:
    """Pós-pipeline: schema, contagem, propagação, domínios, estrutura do nome e origem dos tokens."""
    # 1. Schema
    for c in output_schema.OUTPUT_COLUMNS:
        _assert(c in df_out.columns, f"Saída: coluna obrigatória ausente: {c}")
        _assert(df_out[c].notna().any(), f"Saída: coluna {c} totalmente nula.")

    # Variáveis intermediárias não podem existir na saída
    forbidden = {
        "idade_colaborador",
        "ruido_idade_aplicado",
        "tempo_casa",
        "tempo_casa_meses",
        "faixa_tempo_casa",
        "perfil_tempo_casa",
        "idade_admissao",
        "tentativas_sorteio_admissao",
        "salario_min_cargo",
        "salario_valor_provavel_cargo",
        "salario_max_cargo",
        "salario_valor_provavel_lojas_gg",
        "salario_max_lojas_gg",
        "salario_mediana_log_calculada",
        "salario_sigma_log",
        "salario_pre_truncamento",
        "salario_pre_arredondamento",
        "salario_teto_gg_aplicado",
    }
    present_forbidden = [c for c in df_out.columns if c in forbidden]
    _assert(len(present_forbidden) == 0, f"Saída: variáveis intermediárias presentes: {present_forbidden}")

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

    # 9-13. dt_nascimento_colaborador: não nulo, data válida, coerência com data_referencia e perfil etário
    ref = pd.Timestamp(params.data_referencia).normalize()
    _assert(df_out["dt_nascimento_colaborador"].notna().all(), "Saída: dt_nascimento_colaborador nulo.")

    dt = pd.to_datetime(df_out["dt_nascimento_colaborador"], errors="coerce").dt.normalize()
    _assert(dt.notna().all(), "Saída: dt_nascimento_colaborador com valores inválidos (não parseáveis).")

    # Idade implícita em anos completos (na data de referência)
    ref_m = int(ref.month)
    ref_d = int(ref.day)
    ages: list[int] = []
    for v in dt.tolist():
        vv = pd.Timestamp(v)
        age = int(ref.year - vv.year - ((ref_m, ref_d) < (vv.month, vv.day)))
        ages.append(age)
    age_s = pd.Series(ages, index=df_out.index, dtype=int)
    _assert((age_s >= 18).all() and (age_s <= 65).all(), "Saída: idade implícita fora do intervalo plausível [18, 65].")

    # Coerência com perfil base OU ruído
    _assert(
        all(c in trace_df.columns for c in ["idade_min_perfil", "idade_max_perfil", "ruido_idade_aplicado"]),
        "Saída: rastreabilidade insuficiente para validação de dt_nascimento_colaborador.",
    )
    min_base = trace_df["idade_min_perfil"].astype(int)
    max_base = trace_df["idade_max_perfil"].astype(int)
    outside_base = (age_s < min_base) | (age_s > max_base)

    # Validação do ruído: baseada no trace (não exige que todo ruído gere idade fora da faixa base).
    ruido_flags = trace_df["ruido_idade_aplicado"].astype(bool)
    prop_ruido = float(ruido_flags.mean())
    _assert(prop_ruido > 0.0, "Saída: ruído etário nunca foi acionado (0%).")
    _assert(prop_ruido < 1.0, "Saída: ruído etário foi acionado em 100% dos casos.")

    # Coerência: se a idade ficou fora da faixa base, o ruído precisa ter sido acionado.
    _assert(
        ((~ruido_flags) & outside_base).sum() == 0,
        "Saída: existem idades fora da faixa base com ruído não acionado.",
    )

    # 14-16. dt_admissao_colaborador: domínio, consistência temporal e idade mínima
    _assert(df_out["dt_admissao_colaborador"].notna().all(), "Saída: dt_admissao_colaborador nulo.")
    dt_adm = pd.to_datetime(df_out["dt_admissao_colaborador"], errors="coerce").dt.normalize()
    _assert(dt_adm.notna().all(), "Saída: dt_admissao_colaborador com valores inválidos (não parseáveis).")

    dt_min = pd.Timestamp(params.dt_admissao_minima_global).normalize()
    _assert((dt_adm <= ref).all(), "Saída: dt_admissao_colaborador maior que data_referencia.")
    _assert((dt_adm >= dt_min).all(), "Saída: dt_admissao_colaborador menor que dt_admissao_minima_global.")

    dt_nasc = pd.to_datetime(df_out["dt_nascimento_colaborador"], errors="coerce").dt.normalize()
    _assert(dt_nasc.notna().all(), "Saída: dt_nascimento_colaborador inválido ao comparar com admissão.")
    _assert((dt_adm > dt_nasc).all(), "Saída: dt_admissao_colaborador deve ser posterior a dt_nascimento_colaborador.")

    idade_min_adm = int(params.idade_minima_admissao)
    ages_adm: list[int] = []
    for a, n in zip(dt_adm.tolist(), dt_nasc.tolist(), strict=True):
        ages_adm.append(int(pd.Timestamp(a).year - pd.Timestamp(n).year - ((pd.Timestamp(a).month, pd.Timestamp(a).day) < (pd.Timestamp(n).month, pd.Timestamp(n).day))))

    _assert(
        (pd.Series(ages_adm, index=df_out.index, dtype=int) >= idade_min_adm).all(),
        "Saída: idade na admissão menor que idade_minima_admissao.",
    )
    
    # 21-23. salario_base_colaborador: domínio, rounding e limites por cargo (com regra GG)
    _assert(df_out["salario_base_colaborador"].notna().all(), "Saída: salario_base_colaborador nulo.")
    salario = pd.to_numeric(df_out["salario_base_colaborador"], errors="coerce")
    _assert(salario.notna().all(), "Saída: salario_base_colaborador não numérico.")
    _assert((salario > 0).all(), "Saída: salario_base_colaborador deve ser positivo.")

    arred = int(params.salario_arredondamento)
    _assert(
        ((salario / float(arred)) % 1 == 0).all(),
        "Saída: salario_base_colaborador não respeita salario_arredondamento.",
    )
    if str(params.salario_permitir_centavos).strip().upper() == "NAO":
        _assert(((salario - salario.astype(int)).abs() <= 1e-9).all(), "Saída: salario_base_colaborador possui centavos.")

    required_trace_sal_cols = [
        "salario_cargo_colaborador",
        "salario_teto_gg_aplicado",
        "salario_loja_gg",
        "salario_valor_provavel_aplicavel",
        "salario_teto_aplicavel",
        "salario_sigma_log",
        "salario_pre_truncamento",
        "salario_pre_arredondamento",
    ]
    for c in required_trace_sal_cols:
        _assert(c in trace_df.columns, f"Saída: rastreabilidade insuficiente do salário (trace sem {c}).")

    sal_tbl = params.param_salario_cargo.copy()
    sal_tbl["cargo_colaborador"] = sal_tbl["cargo_colaborador"].astype(str)
    sal_idx = sal_tbl.set_index("cargo_colaborador")

    lojas = d_lojas.copy()
    lojas["nome_loja"] = lojas["nome_loja"].astype(str)
    lojas["loja_gg"] = lojas["loja_gg"].astype(str).str.strip().str.upper()
    loja_gg_map = lojas.set_index("nome_loja")["loja_gg"].to_dict()

    usar_teto_gg_global = str(params.salario_usar_teto_loja_gg).strip().upper()

    for i in range(len(df_out)):
        cargo = str(df_out["cargo_colaborador"].iat[i])
        _assert(cargo in sal_idx.index, f"Saída: cargo_colaborador sem linha em param_salario_cargo: {cargo}")
        r = sal_idx.loc[cargo]
        smin = float(r["salario_min"])
        smax = float(r["salario_max"])
        aplica = str(r["aplica_teto_loja_gg"]).strip().upper()

        local = str(df_out["local_colaborador"].iat[i]).strip()
        loja_nome = str(df_out["estrutura_n5_colaborador"].iat[i]) if "estrutura_n5_colaborador" in df_out.columns else ""
        loja_nome = str(loja_nome) if loja_nome is not None else ""
        is_loja_gg = (local == "Lojas") and (loja_gg_map.get(str(loja_nome)) == "SIM")

        gg_applicable = (
            usar_teto_gg_global == "SIM"
            and aplica == "SIM"
            and local == "Lojas"
            and (str(loja_nome) in loja_gg_map)
            and is_loja_gg
        )

        teto_trace = str(trace_df["salario_teto_gg_aplicado"].iat[i]).strip().upper()
        _assert(teto_trace in ("SIM", "NAO"), "Saída: trace salario_teto_gg_aplicado fora do domínio.")
        _assert(
            (teto_trace == "SIM") == bool(gg_applicable),
            "Saída: regra GG aplicada de forma inconsistente com as condições documentadas.",
        )

        teto = float(r["salario_max_lojas_gg"]) if gg_applicable else float(smax)
        sval = float(df_out["salario_base_colaborador"].iat[i])
        _assert(sval >= smin - 1e-9, "Saída: salario_base_colaborador abaixo de salario_min.")
        _assert(sval <= teto + 1e-9, "Saída: salario_base_colaborador acima do teto aplicável.")

    # Rastreabilidade da admissão: faixa sorteada e tempo de casa devem ser coerentes
    required_trace_adm_cols = [
        "perfil_tempo_casa",
        "faixa_tempo_casa",
        "tempo_casa_meses",
        "tentativas_sorteio_admissao",
    ]

    for col in required_trace_adm_cols:
        _assert(
            col in trace_df.columns,
            f"Saída: rastreabilidade insuficiente para validação de admissão ({col} ausente).",
        )

    faixas = params.param_tempo_casa_faixas.copy()
    faixas["faixa_tempo_casa"] = faixas["faixa_tempo_casa"].astype(str)
    faixas["meses_min"] = faixas["meses_min"].astype(int)
    faixas["meses_max"] = faixas["meses_max"].astype(int)

    faixa_bounds = faixas.set_index("faixa_tempo_casa")[["meses_min", "meses_max"]]

    for i in range(len(trace_df)):
        faixa = str(trace_df["faixa_tempo_casa"].iat[i])
        tempo_casa_meses = int(trace_df["tempo_casa_meses"].iat[i])

        _assert(
            faixa in faixa_bounds.index,
            f"Saída: faixa_tempo_casa do trace não existe em param_tempo_casa_faixas: {faixa}",
        )

        meses_min = int(faixa_bounds.loc[faixa, "meses_min"])
        meses_max = int(faixa_bounds.loc[faixa, "meses_max"])

        _assert(
            meses_min <= tempo_casa_meses <= meses_max,
            (
                "Saída: tempo_casa_meses fora da faixa sorteada "
                f"(faixa={faixa}, tempo_casa_meses={tempo_casa_meses}, "
                f"meses_min={meses_min}, meses_max={meses_max})."
            ),
        )

