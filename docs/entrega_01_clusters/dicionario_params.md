# Dicionário de Parâmetros — Entrega 01 — Clusterização de Lojas

Este documento define o **contrato** dos parâmetros consumidos pela Entrega 01 (`entrega_01_clusters`), incluindo:

- arquivos e localização esperada
- abas/colunas e seus significados
- domínios e restrições
- validações mínimas obrigatórias
- pendências do blueprint (para evitar hardcode)

Fonte de verdade:
- regras gerais do projeto: `docs/projeto/regras_do_projeto.md`
- pipeline desta entrega: `docs/entrega_01_clusters/blueprint.md`

---

## 1. Estrutura de arquivos (onde ficam)

### 1.1 Parâmetros específicos da entrega

Diretório: `data/params/entrega_01_clusters/`

- `param_clusters.xlsx`
- `param_ruido.xlsx`

### 1.2 Parâmetros compartilhados

Diretório: `data/params/shared/`

- `capitais_brasil.xlsx`

---

## 2. `param_clusters.xlsx`

Local: `data/params/entrega_01_clusters/param_clusters.xlsx`

### 2.1 Aba `probabilidades`

**Objetivo:** parametrizar o sorteio do `cluster_inicial` por `tipo_cidade` (etapa 2 do blueprint).

#### Colunas (contrato)

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `tipo_cidade` | texto | sim | categoria da loja para sorteio do cluster |
| `GG` | número | sim | probabilidade do cluster `GG` |
| `G` | número | sim | probabilidade do cluster `G` |
| `M` | número | sim | probabilidade do cluster `M` |
| `P` | número | sim | probabilidade do cluster `P` |

#### Domínio observado (referência)

- `tipo_cidade`: `Capital`, `Não Capital`
- clusters: `GG`, `G`, `M`, `P`

#### Restrições e validações mínimas

- para cada linha, \(GG + G + M + P = 1\) (tolerância pequena definida no validador)
- probabilidades em \([0, 1]\)
- `tipo_cidade` sem nulos e sem duplicidade de chave (1 linha por categoria)

---

### 2.2 Aba `limites`

**Objetivo:** definir limites estruturais por cluster para as etapas de correção (etapas 3 e 5) e a validação final (etapa 6).

#### Colunas (contrato)

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `cluster` | texto | sim | rótulo do cluster |
| `limite_max` | inteiro | sim | limite máximo absoluto de lojas no cluster |
| `limite%_max` | número | sim | limite máximo proporcional (fração do total de lojas) |

#### Restrições e validações mínimas

- `cluster` sem nulos e único
- `limite_max` inteiro \(\ge 0\)
- `limite%_max` em \([0, 1]\)

#### Regra de “limites exatamente”

O blueprint exige: **“validar que a distribuição final respeita exatamente os limites”**.

Este arquivo fornece **dois** campos de limite (`limite_max` e `limite%_max`).

A regra formal de “exatamente” foi fixada em:
- `docs/entrega_01_clusters/especificacao_saida.md` (seção “limites”)

Sem esta regra explícita, o código não pode “escolher” silenciosamente.

---

### 2.3 Aba `vizinhanca`

**Objetivo:** materializar a **vizinhança** entre clusters para restringir o ruído (etapa 4 do blueprint: “ruído uniforme restrito por vizinhança”).

#### Colunas (contrato)

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `cluster_origem` | texto | sim | cluster atual antes do ruído |
| `cluster_destino` | texto | sim | cluster permitido como destino ao aplicar ruído |

#### Semântica

- Cada linha representa uma transição **permitida**: `cluster_origem` → `cluster_destino`.
- Para cada loja selecionada para ruído (`percentual_ruido`), o novo cluster deve ser sorteado **uniformemente** entre os `cluster_destino` disponíveis para o seu `cluster_origem`.

#### Restrições e validações mínimas

- `cluster_origem` e `cluster_destino` sem nulos
- domínio: ambos devem pertencer ao conjunto de clusters definidos na própria entrega (abas `limites.cluster` e/ou colunas de cluster em `probabilidades`)
- não permitir pares duplicados (`cluster_origem`, `cluster_destino`)
- por padrão, não permitir auto-transição (`cluster_origem` = `cluster_destino`)
- cobertura: todo cluster deve aparecer ao menos uma vez como `cluster_origem` (não pode existir cluster sem vizinhos)
- simetria (quando aplicável): se a vizinhança for definida como **não-direcionada**, então para cada `A → B` deve existir `B → A`

---

## 3. `param_ruido.xlsx`

Local: `data/params/entrega_01_clusters/param_ruido.xlsx`

### 3.1 Aba `parametros`

**Objetivo:** parametrizar o ruído uniforme (etapa 4 do blueprint) e sua reprodutibilidade.

#### Estrutura chave-valor

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `parametro` | texto | sim | nome do parâmetro |
| `valor` | número | sim | valor do parâmetro |

#### Chaves esperadas (contrato mínimo)

| parametro | tipo esperado | descrição |
|---|---:|---|
| `percentual_ruido` | número | fração de lojas que terão ruído aplicado |
| `seed` | inteiro | seed para RNG (mínimo: garantir determinismo do ruído) |

#### Restrições e validações mínimas

- `percentual_ruido` em \([0, 1]\)
- `seed` inteiro (mesmo que armazenado como numérico no Excel)
- não permitir chaves duplicadas em `parametro`

---

## 4. `capitais_brasil.xlsx` (shared)

Local: `data/params/shared/capitais_brasil.xlsx`

### 4.1 Aba `capitais`

**Objetivo:** classificar `tipo_cidade` (etapa 1 do blueprint) com base em `uf_loja` + `cidade_loja`.

#### Colunas (contrato)

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `uf` | texto | sim | UF |
| `cidade_capital` | texto | sim | nome da cidade capital correspondente |

#### Restrições e validações mínimas

- 1 linha por UF (UF único)
- sem nulos
- a etapa de classificação deve especificar/implementar normalização consistente de texto (acentos/caixa/espaços) para evitar falsos “Não Capital”

---

## 5. Pendências do blueprint (evitar hardcode)

O blueprint define: **“Aplicar ruído uniforme restrito por vizinhança”**.

Status: **resolvido** via aba `vizinhanca` em `param_clusters.xlsx` (ver §2.3).

