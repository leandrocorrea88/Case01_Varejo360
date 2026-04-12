# Validações — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

Este documento define o contrato de validação da Entrega 02.

Fonte de verdade:
- pipeline: `docs/entrega_02_enriquecimento/blueprint.md`
- especificação da entrada: `docs/entrega_02_enriquecimento/especificacao_entrada.md`
- especificação da saída: `docs/entrega_02_enriquecimento/especificacao_saida.md`
- parâmetros: `docs/entrega_02_enriquecimento/dicionario_params.md`

Se qualquer validação falhar:
→ a execução deve parar e reportar erro explícito (sem correção silenciosa).

---

## 1. Validações estruturais (schema)

- a tabela final deve conter todas as colunas obrigatórias definidas na especificação de saída
- não pode existir ausência de:
  - `sexo_colaborador`
  - `nome_colaborador`
- nenhuma coluna obrigatória pode estar totalmente nula

---

## 2. Validações de contagem e integridade

- contagem total de registros deve ser igual à contagem da entrada (`d_colaboradores`)
- nenhum registro pode ser criado ou removido
- `id_colaborador`:
  - deve ser não nulo
  - deve ser único
- deve existir correspondência 1:1 entre entrada e saída

---

## 3. Validações de propagação (estrutura preservada)

Para cada `id_colaborador`, as seguintes colunas devem ser idênticas entre entrada e saída:

- `id_gestor_colaborador`
- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n1_colaborador`
- `estrutura_n2_colaborador`
- `estrutura_n3_colaborador`
- `estrutura_n4_colaborador`
- `estrutura_n5_colaborador`

Não é permitido:
- alteração de valores
- substituição de valores
- reordenação estrutural

---

## 4. Validações de domínio — `sexo_colaborador`

- todos os valores devem pertencer ao domínio `{M, F}`
- não pode haver valores nulos
- não pode haver valores fora do domínio
- a geração deve estar coerente com a tabela `param_sexo_colaborador`

---

## 5. Validações de domínio — `nome_colaborador`

Para cada registro:

- `nome_colaborador` não pode ser nulo
- deve conter pelo menos 2 partes (separadas por espaço)
- não pode conter apenas espaços ou strings vazias

---

## 6. Validação de estrutura do nome

Para cada `nome_colaborador`:

- a quantidade de partes deve ser:
  - 2, 3 ou 4
- a separação deve ser feita por espaço simples
- não pode haver espaços duplicados
- não pode haver espaço no início ou no fim

---

## 7. Validação de consistência com `param_estrutura_nome`

Para cada nome gerado:

- o padrão de montagem utilizado deve existir em `param_estrutura_nome`
- a quantidade de partes deve ser compatível com `qtd_partes_nome`
- a ordem dos tokens deve ser respeitada

---

## 8. Validação de origem dos tokens

Cada parte do nome deve ser validada contra as tabelas de origem:

### Primeiro nome (PN)
- deve existir em:
  - `param_primeiro_nome_m` se `sexo_colaborador = M`
  - `param_primeiro_nome_f` se `sexo_colaborador = F`

### Nome intermediário (NI)
- deve existir em:
  - `param_nome_intermediario_m` se `sexo_colaborador = M`
  - `param_nome_intermediario_f` se `sexo_colaborador = F`

### Sobrenome (SB)
- deve existir em:
  - `param_sobrenome`

---

## 9. Validação de não repetição interna

Para cada nome:

- não pode existir repetição exata entre partes do mesmo nome

Exemplos inválidos:
- João João Silva
- Maria Clara Clara Souza
- Pedro Silva Silva

---

## 10. Validação de reprodutibilidade

- para a mesma:
  - entrada
  - parametrização
  - seed

o resultado deve ser idêntico

---

## 11. Validações do pipeline (etapas obrigatórias)

Conforme blueprint, a entrega deve executar e deixar rastreável:

- leitura da base de colaboradores
- validação de entrada
- carregamento de parâmetros
- aplicação de seed
- geração de `sexo_colaborador`
- geração de `nome_colaborador`
- validação final da saída

---

## 12. Validação de parâmetros (pré-execução)

Antes da execução:

### `param_sexo_colaborador`
- exatamente 2 linhas
- soma das probabilidades = 1
- domínio válido (`M`, `F`)

### `param_estrutura_nome`
- soma das probabilidades = 1
- padrões válidos
- `qtd_partes_nome` coerente com padrão

### tabelas de nomes
- sem nulos
- sem duplicidade
- soma das probabilidades = 1

### `param_sobrenome`
- sem nulos
- sem duplicidade
- soma das probabilidades = 1

---

## 13. Regra de falha obrigatória

Se qualquer validação falhar:

- o pipeline deve parar imediatamente
- deve ser gerado erro explícito
- não é permitido:
  - ajuste automático
  - correção silenciosa
  - fallback não documentado