# Validações — Entrega 01 — Clusterização de Lojas

Este documento define o contrato de validação da Entrega 01.

Fonte de verdade:
- pipeline: `docs/entrega_01_clusters/blueprint.md`
- especificação da entrada: `docs/entrega_01_clusters/especificacao_entrada.md`
- especificação da saída: `docs/entrega_01_clusters/especificacao_saida.md`
- parâmetros: `docs/entrega_01_clusters/dicionario_params.md`

Se qualquer validação falhar:
→ a execução deve parar e reportar erro explícito (sem correção silenciosa).

---

## 1. Validações estruturais (schema)

- a tabela final deve conter todas as colunas obrigatórias definidas na especificação de saída
- não pode conter coluna `cluster` ausente ou nula

---

## 2. Validações de contagem e integridade

- contagem total de registros deve ser igual à contagem de lojas de entrada (entrega não cria nem remove lojas)
- `id_loja` deve ser não nulo e único
- `id_regional` e `nome_regional` na saída devem coincidir com os da entrada para o mesmo `id_loja` (propagação 1:1, sem alteração)

---

## 3. Validações de domínio (valores permitidos)

- `tipo_cidade` deve pertencer ao domínio definido em `docs/entrega_01_clusters/especificacao_saida.md`
- `cluster_inicial`, `cluster_antes_ruido` e `cluster` devem pertencer ao domínio de clusters definido pelos parâmetros (`param_clusters.xlsx`)
- `flag_ruido` deve ser booleano (ou 0/1) conforme definido na especificação

---

## 4. Validações do pipeline (etapas obrigatórias)

Conforme blueprint, a entrega deve executar e deixar rastreável:

- classificação `tipo_cidade`
- sorteio de `cluster_inicial`
- correção estrutural pré-ruído → materializar `cluster_antes_ruido`
- aplicação de ruído (restrito por vizinhança) → materializar `flag_ruido`
- re-correção estrutural pós-ruído → materializar `cluster`

---

## 5. Validação de ruído (consistência com vizinhança)

Para todo registro onde `flag_ruido` indique que houve ruído, deve ser verdade que:

- `(cluster_antes_ruido → cluster)` é uma transição permitida pela aba `vizinhanca` de `param_clusters.xlsx`

---

## 6. Validação de limites (regra “exatamente”)

Ver regra formal em `docs/entrega_01_clusters/especificacao_saida.md`.

O validador deve comprovar que:

- a distribuição final de `cluster` respeita **exatamente** o critério de limite definido (com tolerância explícita apenas quando aplicável a floats).

