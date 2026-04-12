# Blueprint — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

## Objetivo
Consumir a estrutura determinística existente de colaboradores e enriquecer a base com novos campos probabilísticos, respeitando parametrização, rastreabilidade, reprodutibilidade e independência entre entregas.

## Entrada
1. Tabela de colaboradores (`d_colaboradores`)
2. Tabela de cargos (`d_cargos`)
3. Workbook de parâmetros (`param_entrega_02.xlsx`)

---

## Escopo desta versão parcial
Campos:
- `sexo_colaborador`
- `nome_colaborador`

---

## Lógica geral da entrega (ordem obrigatória)

1. Ler `d_colaboradores`
2. Validar estrutura de entrada
3. Carregar parâmetros
4. Inicializar gerador aleatório com `seed` de `param_global`
5. Gerar `sexo_colaborador`
6. Gerar `nome_colaborador` (dependente de sexo)
7. Validar saída
8. Retornar base enriquecida

---

## Campo 01 — `sexo_colaborador`

### Regra de geração

Para cada linha:
- sortear valor com base em `param_sexo_colaborador`

---

## Campo 02 — `nome_colaborador`

### Dependência
- requer `sexo_colaborador`

---

## Estrutura do nome

Fonte:
- `param_estrutura_nome.padrao_montagem`

---

## Parsing do padrão

- o campo `padrao_montagem` deve ser interpretado como string separada por `"+"`
- exemplo:
  - `PN+NI+SB` → lista `[PN, NI, SB]`

---

## Tokens

| Token | Origem |
|------|--------|
| PN | primeiro nome |
| NI | nome intermediário |
| SB | sobrenome |

---

## Regra de origem dos tokens

### PN
- sexo M → `param_primeiro_nome_m`
- sexo F → `param_primeiro_nome_f`

### NI
- sexo M → `param_nome_intermediario_m`
- sexo F → `param_nome_intermediario_f`

### SB
- `param_sobrenome`

---

## Regra de geração do nome

Para cada colaborador:

1. sortear uma linha de `param_estrutura_nome`
2. obter `padrao_montagem`
3. fazer split por `"+"`
4. para cada token:
   - sortear valor da tabela correspondente
5. validar não repetição interna:
   - se houver repetição → re-sortear token
6. limite de tentativas por token: 10
7. concatenar com espaço

---

## Regra de consistência estrutural

- quantidade de tokens deve ser igual a `qtd_partes_nome`
- se não for → erro explícito

---

## Reprodutibilidade

- usar `param_global.seed`
- seed única para toda execução
- não reinicializar seed por coluna

---

## Independência

- nome depende apenas de sexo
- não depende de cargo, local ou hierarquia

---

## Validação da saída

- nenhum nome nulo
- nenhum nome com repetição interna
- todos os tokens válidos
- número de linhas preservado

---

## Saída

Tabela `d_colaboradores` acrescida de:
- `sexo_colaborador`
- `nome_colaborador`