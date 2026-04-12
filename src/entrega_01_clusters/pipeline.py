"""
Pipeline — Entrega 01: entrada → geração → validações → staging.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from . import generator, output_schema, validations


def run(
    root: Path | None = None,
    output_csv: Path | None = None,
) -> Path:
    """
    Carrega entrada e parâmetros, executa o blueprint, valida e grava CSV em data/staging.

    Ambiguidade documentada em validations.validate_output_df (§5 vizinhança vs cluster final).
    """
    root = root or generator.repo_root()

    df_in = generator.load_input_stores(root)
    validations.validate_input_df(df_in)

    limites, _, viz = generator.load_param_clusters(root)
    limits = generator.limits_dict(limites)
    validations.validate_feasibility_limits(limits, len(df_in))

    out, cluster_pos_ruido = generator.run_entrega(df_in.copy(), root)

    viz_pairs = validations.build_vizinhanca_set(viz)
    allowed = set(output_schema.CANONICAL_CLUSTERS)
    validations.validate_output_df(
        out,
        df_in,
        limits,
        allowed,
        viz_pairs,
        cluster_pos_ruido,
    )

    out_dir = root / "data" / "staging" / "entrega_01_clusters"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_csv or (out_dir / f"{output_schema.TABLE_NAME}.csv")
    out[output_schema.OUTPUT_COLUMNS].to_csv(out_path, index=False)
    return out_path


def main() -> None:
    p = run()
    print(f"OK: saída gravada em {p}")


if __name__ == "__main__":
    main()
