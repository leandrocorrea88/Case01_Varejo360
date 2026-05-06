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
    1) leitura de d_colaboradores
    2) leitura de d_cargos
    3) leitura de d_lojas
    4) validação da entrada
    5) carregamento de parâmetros
    6) inicialização do gerador com seed
    7) geração de sexo_colaborador
    8) geração de nome_colaborador
    9) geração de dt_nascimento_colaborador
    10) geração de dt_admissao_colaborador
    11) geração de salario_base_colaborador
    12) validação final
    13) geração da saída
    """
    root = generator.repo_root() if root is None else Path(root).resolve()

    d_colaboradores, d_cargos = generator.load_input_colaboradores(root)
    validations.validate_d_lojas_workbook(root)
    d_lojas = generator.load_input_lojas(root)
    validations.validate_input_df(d_colaboradores, d_cargos, d_lojas)

    params = generator.load_params(root)
    validations.validate_params(params, d_cargos)

    out, trace_df, params_used = generator.run_entrega(
        d_colaboradores.copy(), d_cargos.copy(), d_lojas.copy(), root
    )
    validations.validate_output_df(out, d_colaboradores, d_lojas, trace_df, params_used)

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

