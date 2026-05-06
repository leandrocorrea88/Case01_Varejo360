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

# Caminho documentado (relativo à raiz do repositório), sem alternativas.
D_LOJAS_INPUT_RELPATH = "data/input/entrega_01_clusters/d_lojas.xlsx"


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def d_lojas_workbook_path(root: Path | str) -> Path:
    """Resolve d_lojas.xlsx a partir da raiz do projeto (independente do cwd)."""
    return Path(root).resolve() / "data" / "input" / "entrega_01_clusters" / "d_lojas.xlsx"


def load_input_colaboradores(root: Path) -> Tuple[pd.DataFrame, pd.DataFrame]:
    p = root / "data" / "input" / "entrega_02_enriquecimento" / "d_colaboradores.xlsx"
    if not p.exists():
        raise FileNotFoundError(f"Arquivo de entrada não encontrado: {p}")
    d_colaboradores = pd.read_excel(p, sheet_name="d_colaboradores")
    d_cargos = pd.read_excel(p, sheet_name="d_cargos")
    return d_colaboradores, d_cargos


def load_input_lojas(root: Path | str) -> pd.DataFrame:
    p = d_lojas_workbook_path(root)
    if not p.exists():
        raise FileNotFoundError(f"Arquivo de entrada não encontrado: {D_LOJAS_INPUT_RELPATH}")
    xl = pd.ExcelFile(p)
    if "d_lojas" not in xl.sheet_names:
        raise ValueError("Entrada: aba 'd_lojas' ausente em d_lojas.xlsx.")
    return pd.read_excel(p, sheet_name="d_lojas")


def _resolve_param_workbook_path(root: Path) -> Path:
    p = root / "data" / "params" / "entrega_02_enriquecimento" / "param_entrega_02.xlsx"
    if not p.exists():
        raise FileNotFoundError(f"Arquivo de parâmetros não encontrado: {p}")
    return p


@dataclass(frozen=True)
class Params:
    seed: int
    idade_perfil_ruido: float
    idade_perfil_distribuicao: str
    data_referencia: pd.Timestamp
    dt_admissao_minima_global: pd.Timestamp
    idade_minima_admissao: int
    max_tentativas_sorteio_admissao: int
    unidade_tempo_casa: str
    salario_campo_saida: str
    salario_tipo: str
    salario_moeda: str
    salario_unidade: str
    salario_inclui_bonus: str
    salario_inclui_beneficios: str
    salario_inclui_encargos: str
    salario_distribuicao: str
    salario_desvio_log_padrao: float
    salario_fator_valor_provavel: float
    salario_arredondamento: int
    salario_permitir_centavos: str
    salario_respeitar_limites_cargo: str
    salario_usar_teto_loja_gg: str
    param_idade_perfil: pd.DataFrame
    param_tempo_casa_perfil: pd.DataFrame
    param_tempo_casa_faixas: pd.DataFrame
    param_tempo_casa_distribuicao: pd.DataFrame
    param_tempo_casa_sorteio: pd.DataFrame
    param_admissao_validacoes: pd.DataFrame
    param_saida_intermediarios: pd.DataFrame
    param_salario_cargo: pd.DataFrame
    param_salario_validacoes: pd.DataFrame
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
        if k in kv:
            raise ValueError(f"Parâmetros: chave duplicada em param_global: {k}")
        kv[k] = row["valor"]
    seed = int(kv["seed"])
    idade_perfil_ruido = float(kv["idade_perfil_ruido"])
    idade_perfil_distribuicao = str(kv["idade_perfil_distribuicao"]).strip()
    # Excel pode fornecer datetime (ex.: "2024-01-01 00:00:00") ou Timestamp.
    data_referencia = pd.to_datetime(kv["data_referencia"])
    dt_admissao_minima_global = pd.to_datetime(kv["dt_admissao_minima_global"])
    idade_minima_admissao = int(kv["idade_minima_admissao"])
    max_tentativas_sorteio_admissao = int(kv["max_tentativas_sorteio_admissao"])
    unidade_tempo_casa = str(kv["unidade_tempo_casa"]).strip().upper()

    salario_campo_saida = str(kv["salario_campo_saida"]).strip()
    salario_tipo = str(kv["salario_tipo"]).strip()
    salario_moeda = str(kv["salario_moeda"]).strip()
    salario_unidade = str(kv["salario_unidade"]).strip()
    salario_inclui_bonus = str(kv["salario_inclui_bonus"]).strip().upper()
    salario_inclui_beneficios = str(kv["salario_inclui_beneficios"]).strip().upper()
    salario_inclui_encargos = str(kv["salario_inclui_encargos"]).strip().upper()
    salario_distribuicao = str(kv["salario_distribuicao"]).strip()
    salario_desvio_log_padrao = float(kv["salario_desvio_log_padrao"])
    salario_fator_valor_provavel = float(kv["salario_fator_valor_provavel"])
    salario_arredondamento = int(kv["salario_arredondamento"])
    salario_permitir_centavos = str(kv["salario_permitir_centavos"]).strip().upper()
    salario_respeitar_limites_cargo = str(kv["salario_respeitar_limites_cargo"]).strip().upper()
    salario_usar_teto_loja_gg = str(kv["salario_usar_teto_loja_gg"]).strip().upper()

    return Params(
        seed=seed,
        idade_perfil_ruido=idade_perfil_ruido,
        idade_perfil_distribuicao=idade_perfil_distribuicao,
        data_referencia=pd.Timestamp(data_referencia).normalize(),
        dt_admissao_minima_global=pd.Timestamp(dt_admissao_minima_global).normalize(),
        idade_minima_admissao=idade_minima_admissao,
        max_tentativas_sorteio_admissao=max_tentativas_sorteio_admissao,
        unidade_tempo_casa=unidade_tempo_casa,
        salario_campo_saida=salario_campo_saida,
        salario_tipo=salario_tipo,
        salario_moeda=salario_moeda,
        salario_unidade=salario_unidade,
        salario_inclui_bonus=salario_inclui_bonus,
        salario_inclui_beneficios=salario_inclui_beneficios,
        salario_inclui_encargos=salario_inclui_encargos,
        salario_distribuicao=salario_distribuicao,
        salario_desvio_log_padrao=salario_desvio_log_padrao,
        salario_fator_valor_provavel=salario_fator_valor_provavel,
        salario_arredondamento=salario_arredondamento,
        salario_permitir_centavos=salario_permitir_centavos,
        salario_respeitar_limites_cargo=salario_respeitar_limites_cargo,
        salario_usar_teto_loja_gg=salario_usar_teto_loja_gg,
        param_idade_perfil=pd.read_excel(p, sheet_name="param_idade_perfil"),
        param_tempo_casa_perfil=pd.read_excel(p, sheet_name="param_tempo_casa_perfil"),
        param_tempo_casa_faixas=pd.read_excel(p, sheet_name="param_tempo_casa_faixas"),
        param_tempo_casa_distribuicao=pd.read_excel(
            p, sheet_name="param_tempo_casa_distribuicao"
        ),
        param_tempo_casa_sorteio=pd.read_excel(p, sheet_name="param_tempo_casa_sorteio"),
        param_admissao_validacoes=pd.read_excel(p, sheet_name="param_admissao_validacoes"),
        param_saida_intermediarios=pd.read_excel(p, sheet_name="param_saida_intermediarios"),
        param_salario_cargo=pd.read_excel(p, sheet_name="param_salario_cargo"),
        param_salario_validacoes=pd.read_excel(p, sheet_name="param_salario_validacoes"),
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


def _normalize_lider_cargo(v: Any) -> str:
    # Padronização exigida: SIM/NAO (sem acento), sem conversões adicionais.
    return str(v).strip().upper()


def _triangular_int(
    left: int, mode: int, right: int, rng: np.random.Generator
) -> int:
    x = float(rng.triangular(left, mode, right))
    out = int(round(x))
    if out < left:
        return left
    if out > right:
        return right
    return out


def _round_commercial_to_multiple(x: float, multiple: int) -> float:
    if multiple <= 0:
        raise ValueError(f"salario_arredondamento inválido: {multiple}")
    q = float(x) / float(multiple)
    floor_q = float(np.floor(q))
    frac = q - floor_q
    rounded_q = floor_q + (1.0 if frac >= 0.5 else 0.0)
    return rounded_q * float(multiple)


def generate_dt_nascimento_colaborador(
    df_colaboradores: pd.DataFrame,
    d_cargos: pd.DataFrame,
    params: Params,
    rng: np.random.Generator,
) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Implementa blueprint do campo dt_nascimento_colaborador:
    - perfil via (lider_cargo + grupo_cargo) obtidos de d_cargos a partir de cargo_colaborador
    - sorteio triangular por perfil
    - aplicação de ruído conforme param_global.idade_perfil_ruido
    - conversão idade -> data via param_global.data_referencia
    Retorna (dt_nascimento_colaborador, trace_df).
    """
    cargos = d_cargos.copy()
    cargos["nome_cargo"] = cargos["nome_cargo"].astype(str)
    cargos["lider_cargo_norm"] = cargos["lider_cargo"].map(_normalize_lider_cargo)
    cargos["grupo_cargo"] = cargos["grupo_cargo"].astype(str)

    perfil = params.param_idade_perfil.copy()
    perfil["lider_cargo_norm"] = perfil["lider_cargo"].map(_normalize_lider_cargo)
    perfil["grupo_cargo"] = perfil["grupo_cargo"].astype(str)

    cargo_to_key = cargos.set_index("nome_cargo")[["lider_cargo_norm", "grupo_cargo"]]
    perfil_idx = perfil.set_index(["lider_cargo_norm", "grupo_cargo"])[
        ["idade_min", "idade_moda", "idade_max"]
    ]

    ref = params.data_referencia
    ruido_p = float(params.idade_perfil_ruido)

    # Ruído etário (blueprint): triangular global 18/30/65
    ruido_left, ruido_mode, ruido_right = 18, 30, 65

    dt_values: list[pd.Timestamp] = []
    trace_rows: list[dict[str, Any]] = []

    for i in range(len(df_colaboradores)):
        cargo = str(df_colaboradores["cargo_colaborador"].iat[i])
        key = cargo_to_key.loc[cargo]
        lider = str(key["lider_cargo_norm"])
        grupo = str(key["grupo_cargo"])

        perfil_row = perfil_idx.loc[(lider, grupo)]
        idade_min = int(perfil_row["idade_min"])
        idade_moda = int(perfil_row["idade_moda"])
        idade_max = int(perfil_row["idade_max"])

        u = float(rng.random())
        ruido_aplicado = u <= ruido_p
        if ruido_aplicado:
            idade = _triangular_int(ruido_left, ruido_mode, ruido_right, rng)
            sorteio_min, sorteio_max = ruido_left, ruido_right
            sorteio_moda = ruido_mode
        else:
            idade = _triangular_int(idade_min, idade_moda, idade_max, rng)
            sorteio_min, sorteio_max = idade_min, idade_max
            sorteio_moda = idade_moda

        data_inicio = ref - pd.DateOffset(years=idade + 1) + pd.Timedelta(days=1)
        data_fim = ref - pd.DateOffset(years=idade)
        delta_days = int((data_fim - data_inicio).days)
        if delta_days < 0:
            raise ValueError(
                f"Intervalo inválido para dt_nascimento_colaborador: inicio={data_inicio.date()} fim={data_fim.date()} (idade={idade})."
            )
        offset = int(rng.integers(0, delta_days + 1))
        dt_nasc = (data_inicio + pd.Timedelta(days=offset)).normalize()

        dt_values.append(dt_nasc)
        trace_rows.append(
            {
                "lider_cargo": lider,
                "grupo_cargo": grupo,
                "idade_min_perfil": idade_min,
                "idade_moda_perfil": idade_moda,
                "idade_max_perfil": idade_max,
                "ruido_idade_aplicado": bool(ruido_aplicado),
                "idade_colaborador": int(idade),
                "idade_min_sorteio": int(sorteio_min),
                "idade_moda_sorteio": int(sorteio_moda),
                "idade_max_sorteio": int(sorteio_max),
            }
        )

    trace_df = pd.DataFrame(trace_rows, index=df_colaboradores.index)
    return pd.Series(dt_values, index=df_colaboradores.index, dtype="datetime64[ns]"), trace_df


def _idade_em_anos(ref: pd.Timestamp, dt: pd.Timestamp) -> int:
    ref = pd.Timestamp(ref).normalize()
    dt = pd.Timestamp(dt).normalize()
    return int(ref.year - dt.year - ((ref.month, ref.day) < (dt.month, dt.day)))


def generate_dt_admissao_colaborador(
    df_colaboradores: pd.DataFrame,
    d_cargos: pd.DataFrame,
    params: Params,
    rng: np.random.Generator,
) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Implementa blueprint do campo dt_admissao_colaborador:
    - sorteia tempo de casa (meses) por perfil e faixa; deriva a data (não sorteia data diretamente)
    - converte meses em intervalo de dias e sorteia deslocamento interno (granularidade DIAS)
    - aplica loop de rejeição respeitando max_tentativas_sorteio_admissao
    Retorna (dt_admissao_colaborador, trace_df).
    """
    if "dt_nascimento_colaborador" not in df_colaboradores.columns:
        raise ValueError("Pré-requisito: dt_nascimento_colaborador ausente para gerar dt_admissao_colaborador.")

    if str(params.unidade_tempo_casa).upper() != "MESES":
        raise ValueError(f"Parâmetros: unidade_tempo_casa inválida: {params.unidade_tempo_casa}")

    sorteio = params.param_tempo_casa_sorteio
    if not all(c in sorteio.columns for c in ["parametro", "valor_sugerido"]):
        raise ValueError("Parâmetros: param_tempo_casa_sorteio deve conter colunas parametro e valor_sugerido.")
    sorteio_kv = dict(
        zip(
            sorteio["parametro"].astype(str).str.strip(),
            sorteio["valor_sugerido"].astype(str).str.strip(),
        )
    )
    metodo = sorteio_kv.get("metodo_sorteio_dentro_faixa")
    granularidade = sorteio_kv.get("granularidade_sorteio")
    permite_zero = sorteio_kv.get("permite_zero_meses")

    if metodo != "UNIFORME":
        raise ValueError(f"Parâmetros: metodo_sorteio_dentro_faixa inválido: {metodo}")
    if granularidade != "DIAS":
        raise ValueError(f"Parâmetros: granularidade_sorteio inválida: {granularidade}")
    if permite_zero not in ("SIM", "NAO"):
        raise ValueError(f"Parâmetros: permite_zero_meses inválido: {permite_zero}")

    # Mapear cargo -> (lider_cargo, grupo_cargo) -> perfil_tempo_casa
    cargos = d_cargos.copy()
    cargos["nome_cargo"] = cargos["nome_cargo"].astype(str)
    cargos["lider_cargo_norm"] = cargos["lider_cargo"].map(_normalize_lider_cargo)
    cargos["grupo_cargo"] = cargos["grupo_cargo"].astype(str)
    cargo_to_key = cargos.set_index("nome_cargo")[["lider_cargo_norm", "grupo_cargo"]]

    perfil_map = params.param_tempo_casa_perfil.copy()
    perfil_map["lider_cargo_norm"] = perfil_map["lider_cargo"].map(_normalize_lider_cargo)
    perfil_map["grupo_cargo"] = perfil_map["grupo_cargo"].astype(str)
    perfil_idx = perfil_map.set_index(["lider_cargo_norm", "grupo_cargo"])["perfil_tempo_casa"]

    # Faixas
    faixas = params.param_tempo_casa_faixas.copy()
    faixas["faixa_tempo_casa"] = faixas["faixa_tempo_casa"].astype(str)
    faixas_idx = faixas.set_index("faixa_tempo_casa")[["meses_min", "meses_max"]]

    # Distribuição por perfil
    dist = params.param_tempo_casa_distribuicao.copy()
    dist["perfil_tempo_casa"] = dist["perfil_tempo_casa"].astype(str)
    dist["faixa_tempo_casa"] = dist["faixa_tempo_casa"].astype(str)

    ref = pd.Timestamp(params.data_referencia).normalize()
    dt_min = pd.Timestamp(params.dt_admissao_minima_global).normalize()
    idade_min = int(params.idade_minima_admissao)
    max_tent = int(params.max_tentativas_sorteio_admissao)

    # Pré-calcular faixas por perfil para sorteio
    dist_by_profile: dict[str, pd.DataFrame] = {
        k: v.reset_index(drop=True) for k, v in dist.groupby("perfil_tempo_casa", sort=False)
    }

    out_vals: list[pd.Timestamp] = []
    trace_rows: list[dict[str, Any]] = []

    for i in range(len(df_colaboradores)):
        cargo = str(df_colaboradores["cargo_colaborador"].iat[i])
        key = cargo_to_key.loc[cargo]
        lider = str(key["lider_cargo_norm"])
        grupo = str(key["grupo_cargo"])
        perfil = str(perfil_idx.loc[(lider, grupo)])

        if perfil not in dist_by_profile:
            raise ValueError(f"Parâmetros: perfil_tempo_casa sem distribuição: {perfil}")
        dist_p = dist_by_profile[perfil]
        probs = np.array([float(x) for x in dist_p["probabilidade"].tolist()], dtype=float)
        faixas_vals = dist_p["faixa_tempo_casa"].tolist()

        dt_nasc = pd.Timestamp(df_colaboradores["dt_nascimento_colaborador"].iat[i]).normalize()

        tentativas = 0
        dt_adm = None
        faixa_sorteada = None
        meses_sorteado = None

        while tentativas < max_tent:
            tentativas += 1

            faixa = str(rng.choice(faixas_vals, p=probs))
            if faixa not in faixas_idx.index:
                raise ValueError(f"Parâmetros: faixa_tempo_casa inexistente em param_tempo_casa_faixas: {faixa}")

            meses_min = int(faixas_idx.loc[faixa, "meses_min"])
            meses_max = int(faixas_idx.loc[faixa, "meses_max"])

            if permite_zero == "NAO" and meses_min == 0:
                meses_min = 1
            if meses_min > meses_max:
                raise ValueError(f"Parâmetros: faixa_tempo_casa inválida (meses_min>meses_max): {faixa}")

            m = int(rng.integers(meses_min, meses_max + 1))
            # Converter meses -> intervalo de dias dentro do mês sorteado (granularidade DIAS),
            # limitando ao data_referencia quando m == 0 (não pode sortear data futura).
            anchor = ref - pd.DateOffset(months=m)
            month_start = pd.Timestamp(anchor.year, anchor.month, 1)
            month_end = (month_start + pd.DateOffset(months=1)) - pd.Timedelta(days=1)
            if m == 0 and month_end > ref:
                month_end = ref
            delta_days = int((month_end - month_start).days)
            if delta_days < 0:
                raise ValueError(
                    f"Intervalo inválido para admissão (inicio={month_start.date()} fim={month_end.date()} meses={m})."
                )
            offset = int(rng.integers(0, delta_days + 1))
            cand = (month_start + pd.Timedelta(days=offset)).normalize()

            # Validações obrigatórias (loop com rejeição)
            if cand > ref:
                continue
            if cand < dt_min:
                continue
            if cand <= dt_nasc:
                continue
            idade_adm = _idade_em_anos(cand, dt_nasc)
            if idade_adm < idade_min:
                continue

            dt_adm = cand
            faixa_sorteada = faixa
            meses_sorteado = m
            break

        if dt_adm is None:
            raise ValueError(
                f"Admissão: excedeu max_tentativas_sorteio_admissao={max_tent} para id_colaborador={df_colaboradores['id_colaborador'].iat[i]}."
            )

        out_vals.append(dt_adm)
        trace_rows.append(
            {
                "perfil_tempo_casa": perfil,
                "faixa_tempo_casa": faixa_sorteada,
                "tempo_casa_meses": int(meses_sorteado),
                "tentativas_sorteio_admissao": int(tentativas),
            }
        )

    trace_df = pd.DataFrame(trace_rows, index=df_colaboradores.index)
    return pd.Series(out_vals, index=df_colaboradores.index, dtype="datetime64[ns]"), trace_df


def generate_salario_base_colaborador(
    df_colaboradores: pd.DataFrame,
    d_cargos: pd.DataFrame,
    d_lojas: pd.DataFrame,
    params: Params,
    rng: np.random.Generator,
) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Implementa Campo 05 — salario_base_colaborador (blueprint):
    - localizar faixa salarial por cargo em param_salario_cargo
    - aplicar regra de teto para lojas GG apenas quando todas condições forem verdadeiras
    - sortear por Lognormal(mu=ln(valor_provavel_aplicavel), sigma=salario_desvio_log_padrao)
    - aplicar clipping [salario_min, salario_max_aplicavel]
    - arredondar por múltiplo (regra comercial)
    """
    if "cargo_colaborador" not in df_colaboradores.columns:
        raise ValueError("Pré-requisito: cargo_colaborador ausente para gerar salario_base_colaborador.")

    salario_tbl = params.param_salario_cargo.copy()
    salario_tbl["cargo_colaborador"] = salario_tbl["cargo_colaborador"].astype(str)
    salario_idx = salario_tbl.set_index("cargo_colaborador")

    lojas = d_lojas.copy()
    lojas["nome_loja"] = lojas["nome_loja"].astype(str)
    lojas["loja_gg"] = lojas["loja_gg"].astype(str).str.strip().str.upper()
    loja_gg_map = lojas.set_index("nome_loja")["loja_gg"].to_dict()

    sigma = float(params.salario_desvio_log_padrao)
    arred = int(params.salario_arredondamento)
    permitir_centavos = str(params.salario_permitir_centavos).strip().upper()
    usar_teto_gg_global = str(params.salario_usar_teto_loja_gg).strip().upper()

    out_vals: list[float] = []
    trace_rows: list[dict[str, Any]] = []

    for i in range(len(df_colaboradores)):
        cargo = str(df_colaboradores["cargo_colaborador"].iat[i])
        if cargo not in salario_idx.index:
            raise ValueError(f"Salário: cargo_colaborador não encontrado em param_salario_cargo: {cargo}")
        row = salario_idx.loc[cargo]

        salario_min = float(row["salario_min"])
        salario_valor_provavel = float(row["salario_valor_provavel"])
        salario_max = float(row["salario_max"])
        aplica_teto_loja_gg = str(row["aplica_teto_loja_gg"]).strip().upper()

        local = str(df_colaboradores["local_colaborador"].iat[i]).strip()
        loja_nome = str(df_colaboradores["estrutura_n5_colaborador"].iat[i]) if "estrutura_n5_colaborador" in df_colaboradores.columns else ""
        loja_nome = str(loja_nome) if loja_nome is not None else ""

        is_loja_gg = False
        if local == "Lojas":
            gg_flag = loja_gg_map.get(str(loja_nome))
            is_loja_gg = gg_flag == "SIM"

        teto_gg_aplicado = (
            usar_teto_gg_global == "SIM"
            and aplica_teto_loja_gg == "SIM"
            and local == "Lojas"
            and (str(loja_nome) in loja_gg_map)
            and is_loja_gg
        )

        if teto_gg_aplicado:
            salario_valor_provavel_aplicavel = float(row["salario_valor_provavel_lojas_gg"])
            salario_max_aplicavel = float(row["salario_max_lojas_gg"])
        else:
            salario_valor_provavel_aplicavel = salario_valor_provavel
            salario_max_aplicavel = salario_max

        mu = float(np.log(salario_valor_provavel_aplicavel))
        salario_pre_trunc = float(rng.lognormal(mean=mu, sigma=sigma))

        if salario_pre_trunc < salario_min:
            salario_pre_arr = float(salario_min)
        elif salario_pre_trunc > salario_max_aplicavel:
            salario_pre_arr = float(salario_max_aplicavel)
        else:
            salario_pre_arr = salario_pre_trunc

        salario_final = float(_round_commercial_to_multiple(salario_pre_arr, arred))
        if permitir_centavos == "NAO" and abs(salario_final - float(int(salario_final))) > 1e-9:
            raise ValueError("Salário: salario_permitir_centavos=NAO, mas salário final contém centavos.")

        out_vals.append(salario_final)
        trace_rows.append(
            {
                "salario_cargo_colaborador": cargo,
                "salario_min_cargo": salario_min,
                "salario_valor_provavel_cargo": salario_valor_provavel,
                "salario_max_cargo": salario_max,
                "salario_valor_provavel_lojas_gg": row.get("salario_valor_provavel_lojas_gg"),
                "salario_max_lojas_gg": row.get("salario_max_lojas_gg"),
                "salario_sigma_log": sigma,
                "salario_mediana_log_calculada": salario_valor_provavel_aplicavel,
                "salario_pre_truncamento": salario_pre_trunc,
                "salario_pre_arredondamento": salario_pre_arr,
                "salario_teto_gg_aplicado": "SIM" if teto_gg_aplicado else "NAO",
                "salario_teto_aplicavel": salario_max_aplicavel,
                "salario_valor_provavel_aplicavel": salario_valor_provavel_aplicavel,
                "salario_loja_gg": "SIM" if is_loja_gg else "NAO",
            }
        )

    trace_df = pd.DataFrame(trace_rows, index=df_colaboradores.index)
    return pd.Series(out_vals, index=df_colaboradores.index, dtype=float), trace_df


def run_entrega(
    df_colaboradores: pd.DataFrame | None = None,
    d_cargos: pd.DataFrame | None = None,
    d_lojas: pd.DataFrame | None = None,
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
        df_colaboradores, d_cargos = load_input_colaboradores(root)
        d_lojas = load_input_lojas(root)
    if d_cargos is None:
        _, d_cargos = load_input_colaboradores(root)
    if d_lojas is None:
        d_lojas = load_input_lojas(root)

    df = df_colaboradores.copy()
    df["sexo_colaborador"] = generate_sexo_colaborador(
        len(df), params.param_sexo_colaborador, rng
    ).values
    df["nome_colaborador"], trace_nome = generate_nome_colaborador(
        df["sexo_colaborador"], params, rng
    )
    df["dt_nascimento_colaborador"], trace_idade = generate_dt_nascimento_colaborador(
        df, d_cargos, params, rng
    )
    df["dt_admissao_colaborador"], trace_adm = generate_dt_admissao_colaborador(
        df, d_cargos, params, rng
    )
    df["salario_base_colaborador"], trace_sal = generate_salario_base_colaborador(
        df, d_cargos, d_lojas, params, rng
    )

    out = df[output_schema.OUTPUT_COLUMNS].copy()
    trace_df = pd.concat(
        [
            trace_nome.reset_index(drop=True),
            trace_idade.reset_index(drop=True),
            trace_adm.reset_index(drop=True),
            trace_sal.reset_index(drop=True),
        ],
        axis=1,
    )
    return out, trace_df, params

