# Especificação de Entrada — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

## Artefato

- **Caminho:** `data/input/entrega_02_enriquecimento/d_colaboradores.xlsx`
- **Abas:**
  - `d_colaboradores`
  - `d_cargos`

---

## Propósito

Tabela de colaboradores **já estruturada**, sem os campos de enriquecimento probabilístico.

A pipeline desta entrega consome este arquivo, aplica a lógica definida no blueprint e gera uma nova base enriquecida conforme `docs/entrega_02_enriquecimento/especificacao_saida.md`.

---

## Aba `d_colaboradores`

### Objetivo

Representar a estrutura organizacional completa de colaboradores, incluindo:
- hierarquia (N1 a N5)
- relação gestor → subordinado
- vínculo com cargos

---

### Colunas obrigatórias

| coluna | tipo esperado | regras |
|--------|----------------|--------|
| `id_colaborador` | inteiro ou texto estável | não nulo; **único** por linha (chave do colaborador) |
| `id_gestor_colaborador` | inteiro ou texto | pode ser nulo apenas para o topo (CEO); deve referenciar um `id_colaborador` válido |
| `cargo_colaborador` | texto | não nulo; deve existir em `d_cargos.nome_cargo` |
| `local_colaborador` | texto | não nulo; identifica se é administrativo ou loja |
| `estrutura_n1_colaborador` | texto | não nulo |
| `estrutura_n2_colaborador` | texto | não nulo |
| `estrutura_n3_colaborador` | texto | não nulo |
| `estrutura_n4_colaborador` | texto | pode ser nulo dependendo do nível |
| `estrutura_n5_colaborador` | texto | pode ser nulo dependendo do nível |

---

### Regras de integridade mínima

- contagem de linhas \(> 0\)
- `id_colaborador`:
  - sem nulos
  - sem duplicidade
- `id_gestor_colaborador`:
  - deve existir em `id_colaborador` (exceto topo da hierarquia)
- deve existir **exatamente 1 colaborador sem gestor** (CEO)
- `cargo_colaborador`:
  - deve existir na tabela `d_cargos`
- estrutura hierárquica:
  - não pode haver “salto de nível” (ex: N3 preenchido sem N2)
- consistência de herança:
  - a estrutura N1–N5 deve respeitar a hierarquia do gestor (regra definida no blueprint)

---

## Aba `d_cargos`

### Objetivo

Tabela mestre de cargos utilizada para:
- classificação organizacional
- definição de liderança
- base para futuras parametrizações (ex: faixa salarial)

---

### Colunas obrigatórias

| coluna | tipo esperado | regras |
|--------|----------------|--------|
| `nome_cargo` | texto | não nulo; **único** |
| `lider_cargo` | texto | não nulo; domínio `{SIM, NÃO}` |

---

### Regras de integridade mínima

- contagem de linhas \(> 0\)
- `nome_cargo`:
  - sem nulos
  - sem duplicidade
- `lider_cargo`:
  - não nulo
  - valores permitidos: `SIM` ou `NÃO`
- todo `cargo_colaborador` da aba `d_colaboradores` deve existir em `nome_cargo`

---

## Proibições

- não deve existir na entrada nenhum dos seguintes campos:
  - `sexo_colaborador`
  - `nome_colaborador`
  - qualquer outro campo de enriquecimento da Entrega 02

---

## Integração entre abas

- relacionamento:
  - `d_colaboradores.cargo_colaborador` → `d_cargos.nome_cargo`
- cardinalidade esperada:
  - muitos colaboradores → 1 cargo

---

## Propagação para a saída

- todas as colunas de `d_colaboradores` devem ser mantidas **sem alteração**
- nenhuma linha pode ser removida ou criada
- os campos de enriquecimento serão **acrescentados**, não substituídos

---

## Observação importante

Esta entrega **não altera a estrutura organizacional**.

Ela apenas:
- consome a estrutura existente
- adiciona novos atributos probabilísticos

Qualquer inconsistência estrutural na entrada deve:
→ interromper a execução com erro explícito
→ nunca ser corrigida silenciosamente pelo pipeline