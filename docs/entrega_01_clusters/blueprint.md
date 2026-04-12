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

### Regra explícita — correção em cascata (etapas 3 e 5)

Objetivo: eliminar excesso sobre `limite_max` (aba `limites` de `param_clusters.xlsx`), **sem** usar a aba `vizinhanca` (a vizinhança vale apenas para o ruído na etapa 4).

**Pré-condição de viabilidade:** a soma dos `limite_max` de todos os clusters deve ser **maior ou igual** ao número de lojas. Se não for, não existe alocação que satisfaça os tetos — a execução deve **falhar explicitamente**.

**Ordem canônica dos clusters** (desempate e percorrimento): `GG` → `G` → `M` → `P`.

**Notação:** \(n_c\) = quantidade de lojas no cluster \(c\) após o passo atual.

**Algoritmo determinístico (um movimento por iteração):**

Enquanto existir algum cluster \(c\) com \(n_c > \text{limite\_max}(c)\):

1. **Doador \(d\):** entre os clusters com excesso \(n_c - \text{limite\_max}(c) > 0\), escolher o que tiver **maior excesso**. Em empate, escolher o que aparecer **primeiro** na ordem canônica (`GG`, `G`, `M`, `P`).
2. **Receptor \(r\):** entre os clusters com folga \(\text{limite\_max}(c) - n_c > 0\), escolher o que tiver **maior folga**. Em empate, escolher o que aparecer **primeiro** na ordem canônica.
3. **Loja a mover:** entre as lojas cujo cluster atual é \(d\), selecionar a de **menor `id_loja`** (se `id_loja` for texto, usar ordem lexicográfica).
4. Atribuir essa loja ao cluster \(r\), recalcular os \(n_c\) e voltar ao passo “Enquanto”.

As etapas **3** (pré-ruído) e **5** (pós-ruído) usam **exatamente** esta mesma regra; apenas o estado inicial das contagens difere (após sorteio inicial no 3; após ruído no 5).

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