# Especificação de Saída — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

## Tabela
entrega_02_colaboradores_enriquecidos

## Chave primária

- `id_colaborador`

## Colunas obrigatórias

### Colunas propagadas da entrada (`d_colaboradores`)
- id_colaborador
- id_gestor_colaborador
- cargo_colaborador
- local_colaborador
- estrutura_n1_colaborador
- estrutura_n2_colaborador
- estrutura_n3_colaborador
- estrutura_n4_colaborador
- estrutura_n5_colaborador

### Colunas geradas nesta entrega
- sexo_colaborador
- nome_colaborador

---

## Domínios e tipos (contrato mínimo)

### Colunas propagadas da entrada

- `id_colaborador`: inteiro ou texto estável; igual ao da entrada; propagado sem alteração
- `id_gestor_colaborador`: inteiro ou texto; igual ao da entrada; propagado sem alteração
- `cargo_colaborador`: texto; igual ao da entrada; propagado sem alteração
- `local_colaborador`: texto; igual ao da entrada; propagado sem alteração
- `estrutura_n1_colaborador`: texto; igual ao da entrada; propagado sem alteração
- `estrutura_n2_colaborador`: texto; igual ao da entrada; propagado sem alteração
- `estrutura_n3_colaborador`: texto; igual ao da entrada; propagado sem alteração
- `estrutura_n4_colaborador`: texto; igual ao da entrada; propagado sem alteração
- `estrutura_n5_colaborador`: texto; igual ao da entrada; propagado sem alteração

### Colunas geradas

#### `sexo_colaborador`
- tipo: texto
- domínio permitido: `M`, `F`

#### `nome_colaborador`
- tipo: texto
- domínio: nome completo gerado probabilisticamente
- formado por 2, 3 ou 4 partes, conforme `param_estrutura_nome`
- cada parte deve ser compatível com o padrão de montagem sorteado

---

## Regra de propagação 1:1

A Entrega 02 é um enriquecimento.

Logo:
- não cria colaboradores
- não remove colaboradores
- não altera a estrutura organizacional existente

Formalmente:
- a contagem de linhas da saída deve ser exatamente igual à contagem de linhas da entrada
- cada `id_colaborador` da entrada deve aparecer exatamente uma vez na saída

---

## Regra de consistência — colunas estruturais

As colunas estruturais da entrada devem ser propagadas **sem alteração**:

- `id_gestor_colaborador`
- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n1_colaborador`
- `estrutura_n2_colaborador`
- `estrutura_n3_colaborador`
- `estrutura_n4_colaborador`
- `estrutura_n5_colaborador`

A Entrega 02 não pode:
- reordenar lógica estrutural
- corrigir inconsistências de entrada
- alterar hierarquia
- alterar cargos
- alterar local

Qualquer inconsistência estrutural detectada na entrada deve fazer a execução falhar explicitamente.

---

## Regra de consistência — `sexo_colaborador`

A coluna `sexo_colaborador` deve respeitar o contrato definido no blueprint e nos parâmetros:

- todos os registros devem possuir valor não nulo
- o domínio permitido é exclusivamente `{M, F}`
- o valor deve ser gerado com base em `param_sexo_colaborador`

---

## Regra de consistência — `nome_colaborador`

A coluna `nome_colaborador` deve respeitar o contrato definido no blueprint e nos parâmetros:

- todos os registros devem possuir valor não nulo
- o nome completo deve seguir exatamente um dos padrões definidos em `param_estrutura_nome`
- os tokens do nome devem ser obtidos das tabelas paramétricas corretas:
  - `PN` → `param_primeiro_nome_m` ou `param_primeiro_nome_f`, conforme `sexo_colaborador`
  - `NI` → `param_nome_intermediario_m` ou `param_nome_intermediario_f`, conforme `sexo_colaborador`
  - `SB` → `param_sobrenome`
- não é permitida repetição interna exata dentro do mesmo nome
- é permitida repetição de nomes entre colaboradores diferentes

---

## Regra de consistência — padrão de montagem

Para cada linha da saída:

- o `nome_colaborador` deve possuir quantidade de partes igual ao `qtd_partes_nome` da estrutura sorteada
- a ordem das partes deve respeitar exatamente o `padrao_montagem` sorteado
- a concatenação deve usar espaço simples entre as partes
- não deve haver espaços duplicados no início, meio ou fim do nome

---

## Regra de rastreabilidade mínima

Mesmo que a saída final contenha apenas `sexo_colaborador` e `nome_colaborador`, a geração deve ser rastreável no pipeline.

Isso significa que o processo precisa permitir auditoria lógica sobre:
- qual distribuição de sexo foi aplicada
- quais tabelas paramétricas foram usadas para montagem do nome
- qual padrão de estrutura de nome foi consumido

A necessidade de materializar colunas auxiliares na saída final será decidida apenas se explicitamente documentada em versões futuras do blueprint.

Nesta versão da entrega:
- não é obrigatório expor colunas auxiliares de sorteio na tabela final

---

## Regra de reprodutibilidade

Com mesma:
- entrada
- parametrização
- seed

a saída deve ser exatamente a mesma.

Com seed diferente:
- os valores sorteados podem mudar
- a estrutura da tabela e os domínios válidos devem permanecer consistentes

---

## Regra de qualidade mínima da saída

O validador desta entrega deve comprovar que:

1. todas as colunas obrigatórias existem;
2. nenhuma coluna obrigatória contém nulos indevidos;
3. `id_colaborador` permanece único;
4. a contagem total de linhas é preservada;
5. `sexo_colaborador` pertence ao domínio permitido;
6. `nome_colaborador` respeita as regras de montagem;
7. nenhuma coluna estrutural foi alterada indevidamente.

Se qualquer uma dessas regras falhar:
→ a execução deve parar e reportar erro explícito.

---

## Observação sobre distribuição observada

Como os campos novos são probabilísticos:

- a distribuição observada de `sexo_colaborador` não precisa fechar exatamente 55% / 45%
- a frequência observada de nomes não precisa reproduzir exatamente as probabilidades das tabelas

As probabilidades devem ser tratadas como distribuição-alvo, não como fechamento determinístico.

---

## Observação sobre escopo

A Entrega 02 não contempla, nesta versão parcial:
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_colaborador`

Esses campos serão especificados em futuras ampliações do blueprint, da especificação de saída, do dicionário de parâmetros e das validações.