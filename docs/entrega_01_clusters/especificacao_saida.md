# Especificação de Saída — Entrega 01 — Clusterização de Lojas

## Tabela
entrega_01_lojas_clusterizadas

## Chave primária

- `id_loja`

## Colunas obrigatórias

- id_loja
- nome_loja
- cidade_loja
- uf_loja
- id_regional
- nome_regional
- tipo_cidade
- cluster_inicial
- cluster_antes_ruido
- flag_ruido
- cluster

## Domínios e tipos (contrato mínimo)

- `uf_loja`: UF em formato texto (2 letras)
- `id_regional`, `nome_regional`: iguais aos da entrada (`data/input/entrega_01_clusters/bd_lojas.xlsx`); propagados sem alteração
- `tipo_cidade`: `Capital` ou `Não Capital`
- `cluster_inicial`, `cluster_antes_ruido`, `cluster`: rótulo de cluster conforme `data/params/entrega_01_clusters/param_clusters.xlsx`
- `flag_ruido`: booleano (ou 0/1) indicando se houve alteração por ruído

## Regra de consistência — limites (“exatamente”)

A coluna `cluster` deve respeitar **exatamente** os limites definidos na aba `limites` de `data/params/entrega_01_clusters/param_clusters.xlsx`.

Critério adotado:
- **o limite normativo é `limite_max`** (contagem absoluta por cluster)
- `limite%_max` é informativo e pode ser usado apenas como checagem adicional (não normativa), se desejado

Formalmente, para cada cluster \(c\):
- \(\text{count}(\text{cluster}=c) \le \text{limite\_max}(c)\)

O validador desta entrega deve comprovar esta regra e falhar de forma explícita quando violada (ver `docs/entrega_01_clusters/validacoes.md`).