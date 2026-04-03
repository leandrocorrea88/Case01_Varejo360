# Setup do Ambiente

## Ambiente Python
- Conda env: `people-analytics`
- Interpreter e conda path são configurados no workspace em `.vscode/settings.json`.

## Observações
- A extensão `Python Envs` do Cursor deve permanecer desabilitada neste workspace.
- As extensões `Python` e `Jupyter` devem permanecer ativas.
- A execução de scripts `.py` e células `# %%` funciona com essa configuração.

## Reprodutibilidade do ambiente (mínimo)

- Se o caminho do interpretador diferir na sua máquina, ajuste **apenas** `.vscode/settings.json` para apontar para o Python do env `people-analytics`.
- O projeto deve manter um mecanismo de dependências reprodutível (ex.: `environment.yml` para conda ou `requirements.txt` para pip). Se ainda não existir, a criação desse arquivo deve ser tratada como uma entrega de infra do projeto (para evitar “funciona só na minha máquina”).