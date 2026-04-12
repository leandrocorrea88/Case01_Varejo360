# Dicionário de Parâmetros — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

Este documento define o **contrato** dos parâmetros consumidos pela Entrega 02 (`entrega_02_enriquecimento`), incluindo:

- arquivos e localização esperada
- abas/colunas e seus significados
- domínios e restrições
- validações mínimas obrigatórias
- regras explícitas para evitar hardcode

Fonte de verdade:
- regras gerais do projeto: `docs/projeto/regras_do_projeto.md`
- pipeline desta entrega: `docs/entrega_02_enriquecimento/blueprint.md`

---

## 1. Estrutura de arquivos (onde ficam)

### 1.1 Parâmetros específicos da entrega

Diretório: `data/params/entrega_02_enriquecimento/`

- `param_entrega_02.xlsx`

---

## 2. `param_entrega_02.xlsx`

Local: `data/params/entrega_02_enriquecimento/param_entrega_02.xlsx`

---

## 2.1 Aba `param_global`

**Objetivo:** parametrizar variáveis globais da execução da entrega, incluindo reprodutibilidade e regras de geração etária.

### Estrutura chave-valor

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `parametro` | texto | sim | nome do parâmetro |
| `valor` | número ou texto | sim | valor do parâmetro |

### Chaves esperadas

| parametro | tipo esperado | descrição |
|---|---:|---|
| `seed` | inteiro | seed global para geração probabilística |
| `idade_perfil_ruido` | número | fração de colaboradores que podem fugir da regra-base etária |
| `idade_perfil_distribuicao` | texto | distribuição usada para sorteio da idade-base |
| `data_referencia` | data ISO `YYYY-MM-DD` | data base para cálculo da idade |

### Restrições e validações mínimas

- não permitir chaves duplicadas
- `seed` deve ser inteiro
- `idade_perfil_ruido` deve estar em \([0, 1]\)
- `idade_perfil_distribuicao` deve pertencer ao domínio permitido do blueprint
- `data_referencia` deve ser válida

### Conteúdo normativo atual

- `idade_perfil_ruido` = `0.06`
- `idade_perfil_distribuicao` = `Triangular`
- `data_referencia` = `2024-01-01`

---

## 2.2 Aba `param_sexo_colaborador`

**Objetivo:** parametrizar a distribuição de sexo dos colaboradores.

### Colunas

| coluna | tipo | obrigatório |
|---|---:|:---:|
| `valor_sexo` | texto | sim |
| `probabilidade` | número | sim |

### Domínio

- `M`, `F`

### Restrições

- exatamente 2 linhas
- soma das probabilidades = 1
- sem nulos
- sem duplicidade

---

## 2.3 Aba `param_estrutura_nome`

**Objetivo:** definir a estrutura do nome completo.

### Colunas

| coluna | tipo | obrigatório |
|---|---:|:---:|
| `id_estrutura_nome` | inteiro | sim |
| `qtd_partes_nome` | inteiro | sim |
| `padrao_montagem` | texto | sim |
| `descricao_padrao` | texto | sim |
| `probabilidade` | número | sim |

### Tokens permitidos

- `PN`, `NI`, `SB`

### Restrições

- soma das probabilidades = 1
- coerência entre `qtd_partes_nome` e padrão
- sem nulos
- sem duplicidade

---

## 2.4 a 2.8 — Tabelas de nomes

Incluem:

- `param_primeiro_nome_m`
- `param_primeiro_nome_f`
- `param_nome_intermediario_m`
- `param_nome_intermediario_f`
- `param_sobrenome`

### Estrutura comum

| coluna | tipo |
|---|---|
| nome/sobrenome | texto |
| probabilidade | número |

### Restrições

- soma das probabilidades = 1
- sem duplicidade
- sem nulos

---

## 2.9 Aba `param_idade_perfil`

**Objetivo:** parametrizar a distribuição etária base dos colaboradores.

### Colunas

| coluna | tipo | obrigatório |
|---|---:|:---:|
| `lider_cargo` | texto | sim |
| `grupo_cargo` | texto | sim |
| `idade_min` | inteiro | sim |
| `idade_moda` | inteiro | sim |
| `idade_max` | inteiro | sim |

---

### Chave do parâmetro

Chave natural composta por:

- `lider_cargo`
- `grupo_cargo`

---

### Domínio esperado

Combinações válidas:

- SIM | Diretor
- SIM | Gerente
- SIM | Coordenador
- SIM | Supervisor
- NAO | Analista
- NAO | Especialista
- NAO | Atendente
- NAO | Vendedor
- NAO | Operador

---

### Restrições

- não permitir duplicidade da chave
- não permitir nulos
- todas as combinações de `d_cargos` devem existir aqui
- não permitir combinações extras
- `idade_min <= idade_moda <= idade_max`

---

## 3. Regras de uso dos parâmetros

### 3.1 Proibição de hardcode

- nenhuma regra deve ser implementada diretamente no código
- toda lógica deve ser parametrizada

---

### 3.2 Reprodutibilidade

- todos os sorteios devem usar `seed`

---

### 3.3 Regra de uso — nomes

- usar exclusivamente tabelas paramétricas
- respeitar tokens PN / NI / SB

---

### 3.4 Regra de uso — idade

A geração de idade deve consumir exclusivamente:

- `param_global`
- `param_idade_perfil`

---

### 3.5 Chave de perfil etário

A idade deve ser determinada pela combinação:

- `lider_cargo`
- `grupo_cargo`

obtida de `d_cargos`

---

### 3.6 Regra de ruído etário

- fração definida em `param_global.idade_perfil_ruido`
- permite exceções à regra base do perfil

---

## 4. Estado atual de parametrização

Nesta etapa:

- sexo está parametrizado
- nomes estão parametrizados
- idade base está parametrizada por perfil
- ruído está parametrizado

---

## 5. Regras futuras

Qualquer evolução deve:

- evitar hardcode
- manter separação entre input e parâmetros
- ser adicionada via novas tabelas paramétricas