"""
Geração do dataset — Entrega 01.
Implementa o blueprint (etapas 1–5) usando parâmetros em data/params.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple

import numpy as np
import pandas as pd

from . import output_schema
from .validations import normalize_city


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_capitals(root: Path) -> pd.DataFrame:
    p = root / "data" / "params" / "shared" / "capitais_brasil.xlsx"
    return pd.read_excel(p, sheet_name="capitais")


def load_param_clusters(root: Path) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    p = root / "data" / "params" / "entrega_01_clusters" / "param_clusters.xlsx"
    limites = pd.read_excel(p, sheet_name="limites")
    probs = pd.read_excel(p, sheet_name="probabilidades")
    viz = pd.read_excel(p, sheet_name="vizinhanca")
    return limites, probs, viz


def load_param_ruido(root: Path) -> Dict[str, float]:
    p = root / "data" / "params" / "entrega_01_clusters" / "param_ruido.xlsx"
    kv = pd.read_excel(p, sheet_name="parametros")
    d = {}
    for _, row in kv.iterrows():
        key = str(row["parametro"]).strip()
        d[key] = float(row["valor"])
    return d


def load_input_stores(root: Path) -> pd.DataFrame:
    p = root / "data" / "input" / "entrega_01_clusters" / "bd_lojas.xlsx"
    return pd.read_excel(p, sheet_name="bd_lojas")


def limits_dict(limites: pd.DataFrame) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for _, row in limites.iterrows():
        out[str(row["cluster"]).strip()] = int(row["limite_max"])
    return out


def neighbors_dict(viz: pd.DataFrame) -> Dict[str, List[str]]:
    g: Dict[str, List[str]] = {}
    for _, row in viz.iterrows():
        o = str(row["cluster_origem"]).strip()
        d = str(row["cluster_destino"]).strip()
        g.setdefault(o, []).append(d)
    for k in g:
        g[k] = sorted(set(g[k]), key=lambda x: output_schema.CANONICAL_CLUSTERS.index(x) if x in output_schema.CANONICAL_CLUSTERS else 99)
    return g


def classify_tipo_cidade(df: pd.DataFrame, capitals: pd.DataFrame) -> pd.Series:
    cap_map: Dict[str, str] = {}
    for _, row in capitals.iterrows():
        uf = str(row["uf"]).strip()
        cap_map[uf] = normalize_city(row["cidade_capital"])

    out = []
    for _, row in df.iterrows():
        uf = str(row["uf_loja"]).strip()
        city = normalize_city(row["cidade_loja"])
        cap = cap_map.get(uf)
        if cap is None:
            raise ValueError(f"UF sem capital em capitais_brasil: {uf}")
        out.append("Capital" if city == cap else "Não Capital")
    return pd.Series(out, index=df.index, dtype=object)


def _sort_key_id(v: Any) -> Tuple[int, Any]:
    if isinstance(v, (int, np.integer)) and not isinstance(v, bool):
        return (0, int(v))
    if isinstance(v, (float, np.floating)) and float(v).is_integer():
        return (0, int(v))
    return (1, str(v))


def sample_cluster_inicial(
    tipo: pd.Series, prob_df: pd.DataFrame, rng: np.random.Generator
) -> pd.Series:
    clusters = list(output_schema.CANONICAL_CLUSTERS)
    rows = []
    prob_map: Dict[str, np.ndarray] = {}
    for _, r in prob_df.iterrows():
        k = str(r["tipo_cidade"]).strip()
        prob_map[k] = np.array([float(r[c]) for c in clusters], dtype=float)

    out = []
    for t in tipo:
        p = prob_map[str(t).strip()]
        if abs(p.sum() - 1.0) > 1e-9:
            raise ValueError(f"Probabilidades não somam 1 para tipo_cidade={t}: {p.sum()}")
        choice = rng.choice(clusters, p=p)
        out.append(choice)
    return pd.Series(out, index=tipo.index, dtype=object)


def cascade_series(
    cluster: pd.Series,
    id_loja: pd.Series,
    limits: Dict[str, int],
) -> pd.Series:
    """Correção em cascata (blueprint)."""
    c = cluster.copy()
    canonical = list(output_schema.CANONICAL_CLUSTERS)

    while True:
        counts = c.value_counts()
        donors: List[Tuple[int, str]] = []
        for cl in canonical:
            if cl not in limits:
                continue
            cnt = int(counts.get(cl, 0))
            ex = cnt - limits[cl]
            if ex > 0:
                donors.append((ex, cl))
        if not donors:
            break

        max_ex = max(d[0] for d in donors)
        cand_d = [cl for ex, cl in donors if ex == max_ex]
        d = min(cand_d, key=lambda x: canonical.index(x))

        slacks: List[Tuple[int, str]] = []
        for cl in canonical:
            if cl not in limits:
                continue
            cnt = int(counts.get(cl, 0))
            sl = limits[cl] - cnt
            if sl > 0:
                slacks.append((sl, cl))
        if not slacks:
            raise ValueError("Correção em cascata: nenhum receptor com folga.")

        max_sl = max(s[0] for s in slacks)
        cand_r = [cl for s, cl in slacks if s == max_sl]
        r = min(cand_r, key=lambda x: canonical.index(x))

        mask = c == d
        idxs = c.index[mask]
        if len(idxs) == 0:
            raise ValueError("Cascade: doador sem linhas.")
        move_idx = min(idxs, key=lambda i: _sort_key_id(id_loja.loc[i]))
        c.loc[move_idx] = r

    return c


def apply_noise(
    cluster_antes: pd.Series,
    id_loja: pd.Series,
    percentual: float,
    neighbors: Mapping[str, List[str]],
    rng: np.random.Generator,
) -> pd.Series:
    """Ruído uniforme: escolhe lojas e destino uniforme entre vizinhos (aba vizinhanca)."""
    n = len(cluster_antes)
    k = min(n, max(0, int(round(float(percentual) * n))))
    if k == 0:
        return cluster_antes.copy()

    positions = np.arange(n)
    sel_pos = rng.choice(positions, size=k, replace=False)
    idxs = cluster_antes.index[sel_pos]
    # ordem determinística por id_loja
    sorted_idx = sorted(list(idxs), key=lambda i: _sort_key_id(id_loja.loc[i]))

    out = cluster_antes.copy()
    for idx in sorted_idx:
        orig = str(out.loc[idx]).strip()
        nbrs = neighbors.get(orig, [])
        if not nbrs:
            raise ValueError(f"Ruído: cluster {orig} sem vizinhos definidos.")
        dest = rng.choice(nbrs)
        out.loc[idx] = dest
    return out


def run_entrega(
    df: pd.DataFrame | None = None,
    root: Path | None = None,
) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Executa etapas 1–5. Retorna (df_saida, cluster_pos_ruido para validação §5).
    Se df for None, lê bd_lojas.xlsx.
    """
    root = root or repo_root()
    if df is None:
        df = load_input_stores(root)
    capitals = load_capitals(root)
    limites, probs, viz = load_param_clusters(root)
    ruido_params = load_param_ruido(root)

    limits = limits_dict(limites)
    neighbors = neighbors_dict(viz)

    seed = int(ruido_params["seed"])
    pct = float(ruido_params["percentual_ruido"])
    rng = np.random.default_rng(seed)

    df = df.copy()
    df["tipo_cidade"] = classify_tipo_cidade(df, capitals)
    df["cluster_inicial"] = sample_cluster_inicial(df["tipo_cidade"], probs, rng)

    df["cluster_antes_ruido"] = cascade_series(
        df["cluster_inicial"], df["id_loja"], limits
    )

    cluster_pos_ruido = apply_noise(
        df["cluster_antes_ruido"],
        df["id_loja"],
        pct,
        neighbors,
        rng,
    )

    df["flag_ruido"] = cluster_pos_ruido != df["cluster_antes_ruido"]
    df["cluster"] = cascade_series(cluster_pos_ruido, df["id_loja"], limits)

    out = df[output_schema.OUTPUT_COLUMNS].copy()
    out["flag_ruido"] = out["flag_ruido"].astype(bool)
    return out, cluster_pos_ruido
