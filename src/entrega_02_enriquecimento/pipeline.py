"""
Pipeline — Entrega 02: entrada → validações → parâmetros → geração → validações → staging.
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
    Executa o blueprint na ordem:
    1) leitura da base de entrada
    2) validação da entrada
    3) carregamento de parâmetros
    4) inicialização do gerador com seed
    5) geração de sexo_colaborador
    6) geração de nome_colaborador
    7) validação final
    8) geração da saída
    """
    root = root or generator.repo_root()

    d_colaboradores, d_cargos = generator.load_input_colaboradores(root)
    validations.validate_input_df(d_colaboradores, d_cargos)

    params = generator.load_params(root)
    validations.validate_params(params)

    out, trace_df, params_used = generator.run_entrega(d_colaboradores.copy(), root)
    validations.validate_output_df(out, d_colaboradores, trace_df, params_used)

    out_dir = root / "data" / "staging" / "entrega_02_enriquecimento"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_csv or (out_dir / f"{output_schema.TABLE_NAME}.csv")
    out[output_schema.OUTPUT_COLUMNS].to_csv(out_path, index=False)
    return out_path


def main() -> None:
    p = run()
    print(f"OK: saída gravada em {p}")


if __name__ == "__main__":
    main()

