# Blueprint — Entrega 01 — Clusterização de Lojas

## Objetivo
Consumir uma lista inicial de lojas e alocar cada loja em um cluster operacional.

## Entrada
Tabela de lojas sem cluster prévio (contrato: `docs/entrega_01_clusters/especificacao_entrada.md`).

## Lógica
1. Classificar cada loja como Capital ou Não Capital com base em UF + cidade.
2. Sortear cluster inicial usando as probabilidades da tabela de parâmetros.
3. Corrigir excesso de clusters em cascata para respeitar a tabela mestre de limites.
4. Aplicar ruído uniforme restrito por vizinhança.
5. Reaplicar correção estrutural após ruído.
6. Validar que a distribuição final respeita exatamente os limites.

## Saída esperada
Tabela de lojas com:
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

Detalhes: `docs/entrega_01_clusters/especificacao_saida.md`.