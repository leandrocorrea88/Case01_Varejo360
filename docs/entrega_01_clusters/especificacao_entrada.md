# Especificação de Entrada — Entrega 01 — Clusterização de Lojas

## Artefato

- **Caminho:** `data/input/entrega_01_clusters/bd_lojas.xlsx`
- **Aba:** `bd_lojas`

## Propósito

Tabela de lojas **sem** colunas de cluster. A pipeline lê este arquivo, aplica a lógica do blueprint e produz a saída conforme `docs/entrega_01_clusters/especificacao_saida.md`.

## Colunas obrigatórias

| coluna | tipo esperado | regras |
|--------|----------------|--------|
| `id_loja` | inteiro ou texto estável | não nulo; **único** por linha (chave da loja) |
| `nome_loja` | texto | não nulo |
| `cidade_loja` | texto | não nulo; usada com `uf_loja` para `tipo_cidade` |
| `uf_loja` | texto | não nulo; **2 letras** (UF) |
| `id_regional` | inteiro | não nulo; identificador da regional |
| `nome_regional` | texto | não nulo; nome da regional |

## Proibições

- não deve existir coluna de cluster operacional (ex.: `cluster`, `cluster_inicial`) na entrada

## Integridade mínima (pré-pipeline)

- contagem de linhas \(> 0\)
- `id_loja` sem duplicados e sem nulos
- `uf_loja` compatível com o formato de UF usado em `data/params/shared/capitais_brasil.xlsx` para classificação Capital / Não Capital

## Propagação para a saída

Os campos `id_regional` e `nome_regional` são **copiados sem alteração** para a tabela de saída (ver `docs/entrega_01_clusters/especificacao_saida.md`).
