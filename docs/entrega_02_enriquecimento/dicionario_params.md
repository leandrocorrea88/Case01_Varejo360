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
- especificação de entrada: `docs/entrega_02_enriquecimento/especificacao_entrada.md`

---

## 1. Estrutura de arquivos (onde ficam)

### 1.1 Parâmetros específicos da entrega

Diretório: `data/params/entrega_02_enriquecimento/`

- `param_entrega_02.xlsx`

---

### 1.2 Entradas auxiliares usadas pelas parametrizações

As entradas auxiliares abaixo **não são parâmetros**, mas são usadas para validação de cobertura e relacionamento com tabelas paramétricas:

- `data/input/entrega_02_enriquecimento/d_colaboradores.xlsx`
  - aba `d_colaboradores`
  - aba `d_cargos`
- `data/input/entrega_01_clusters/d_lojas.xlsx`
  - aba `d_lojas`

A especificação formal dessas entradas está definida em:

- `docs/entrega_02_enriquecimento/especificacao_entrada.md`

---

## 2. `param_entrega_02.xlsx`

Local: `data/params/entrega_02_enriquecimento/param_entrega_02.xlsx`

---

## 2.1 Aba `param_global`

**Objetivo:** parametrizar variáveis globais da execução da entrega.

### Estrutura chave-valor

| coluna | tipo | obrigatório | descrição |
|---|---:|:---:|---|
| `parametro` | texto | sim | nome do parâmetro |
| `valor` | número, texto ou data | sim | valor do parâmetro |

### Chaves esperadas

| parametro | tipo esperado | descrição |
|---|---:|---|
| `seed` | inteiro | seed global para geração probabilística |
| `idade_perfil_ruido` | número | fração de colaboradores fora do perfil etário |
| `idade_perfil_distribuicao` | texto | distribuição da idade-base |
| `data_referencia` | data ISO | data base do modelo |
| `dt_admissao_minima_global` | data ISO | menor data possível de admissão |
| `idade_minima_admissao` | inteiro | idade mínima para admissão |
| `max_tentativas_sorteio_admissao` | inteiro | limite de tentativas para validação idade × admissão |
| `unidade_tempo_casa` | texto | unidade usada para o sorteio de tempo de casa |
| `salario_campo_saida` | texto | nome do campo final de salário gerado na saída |
| `salario_tipo` | texto | tipo conceitual do salário gerado |
| `salario_moeda` | texto | moeda dos valores salariais |
| `salario_unidade` | texto | periodicidade do salário |
| `salario_inclui_bonus` | texto | indica se o salário inclui bônus |
| `salario_inclui_beneficios` | texto | indica se o salário inclui benefícios |
| `salario_inclui_encargos` | texto | indica se o salário inclui encargos |
| `salario_distribuicao` | texto | distribuição usada para sorteio salarial |
| `salario_desvio_log_padrao` | número | sigma da distribuição log-normal |
| `salario_fator_valor_provavel` | número | posição do valor provável dentro da faixa salarial |
| `salario_arredondamento` | inteiro | múltiplo usado para arredondamento salarial |
| `salario_permitir_centavos` | texto | indica se centavos são permitidos |
| `salario_respeitar_limites_cargo` | texto | indica se o salário final deve respeitar min/max do cargo |
| `salario_usar_teto_loja_gg` | texto | indica se lojas GG usam teto salarial específico |

### Restrições

- não permitir chaves duplicadas
- não permitir nulos em `parametro` ou `valor`
- `seed` deve ser inteiro
- `idade_perfil_ruido ∈ [0,1]`
- `idade_perfil_distribuicao` deve estar alinhado à distribuição prevista no blueprint
- datas devem ser válidas
- `data_referencia` não pode ser nula
- `dt_admissao_minima_global` não pode ser maior que `data_referencia`
- `idade_minima_admissao` deve ser inteiro positivo
- `max_tentativas_sorteio_admissao` deve ser inteiro positivo
- `unidade_tempo_casa` deve ser `MESES`
- `salario_campo_saida` deve ser `salario_base_colaborador`
- `salario_tipo` deve ser `BASE_FIXO_BRUTO`
- `salario_moeda` deve ser `BRL`
- `salario_unidade` deve ser `MENSAL`
- `salario_inclui_bonus`, `salario_inclui_beneficios`, `salario_inclui_encargos`, `salario_permitir_centavos`, `salario_respeitar_limites_cargo` e `salario_usar_teto_loja_gg` devem pertencer ao domínio `{SIM, NAO}`
- `salario_distribuicao` deve ser `Lognormal`
- `salario_desvio_log_padrao` deve ser número positivo
- `salario_fator_valor_provavel ∈ [0,1]`
- `salario_arredondamento` deve ser inteiro positivo

---

## 2.2 Aba `param_sexo_colaborador`

**Objetivo:** definir a distribuição probabilística de `sexo_colaborador`.

| coluna | tipo |
|---|---|
| `valor_sexo` | texto |
| `probabilidade` | número |

### Domínio

- `M`
- `F`

### Restrições

- exatamente 2 linhas
- `valor_sexo` sem duplicidade
- `valor_sexo` sem nulos
- `probabilidade` sem nulos
- soma de `probabilidade` = 1
- nenhuma probabilidade pode ser negativa

---

## 2.3 Aba `param_estrutura_nome`

**Objetivo:** definir os padrões de montagem do `nome_colaborador`.

| coluna | tipo |
|---|---|
| `id_estrutura_nome` | inteiro |
| `qtd_partes_nome` | inteiro |
| `padrao_montagem` | texto |
| `descricao_padrao` | texto |
| `probabilidade` | número |

### Tokens permitidos

- `PN`
- `NI`
- `SB`

### Restrições

- `id_estrutura_nome` sem duplicidade
- `qtd_partes_nome` deve ser compatível com o número de tokens em `padrao_montagem`
- `padrao_montagem` deve usar apenas tokens permitidos
- tokens em `padrao_montagem` devem ser separados por `+`
- soma de `probabilidade` = 1
- não permitir nulos
- nenhuma probabilidade pode ser negativa

---

## 2.4 a 2.8 — Tabelas de nomes

Abas:

- `param_primeiro_nome_m`
- `param_primeiro_nome_f`
- `param_nome_intermediario_m`
- `param_nome_intermediario_f`
- `param_sobrenome`

### Estrutura

| coluna | tipo |
|---|---|
| `nome` | texto |
| `probabilidade` | número |

### Restrições

- `nome` sem duplicidade dentro da mesma aba
- `nome` sem nulos
- `probabilidade` sem nulos
- soma de `probabilidade` = 1 por aba
- nenhuma probabilidade pode ser negativa

---

## 2.9 Aba `param_idade_perfil`

**Objetivo:** definir o perfil etário usado na geração de `dt_nascimento_colaborador`.

| coluna | tipo |
|---|---|
| `lider_cargo` | texto |
| `grupo_cargo` | texto |
| `idade_min` | inteiro |
| `idade_moda` | inteiro |
| `idade_max` | inteiro |

### Domínio

- `lider_cargo`: `{SIM, NAO}`
- `grupo_cargo`: `{Diretor, Gerente, Coordenador, Supervisor, Analista, Especialista, Atendente, Vendedor, Operador}`

### Restrições

- chave única por `lider_cargo` + `grupo_cargo`
- toda combinação de `lider_cargo` + `grupo_cargo` presente em `d_cargos` deve existir em `param_idade_perfil`
- `idade_min <= idade_moda <= idade_max`
- idades devem ser inteiras positivas
- sem duplicidade
- sem nulos

---

## 2.10 Aba `param_tempo_casa_perfil`

**Objetivo:** mapear cargo para perfil de tempo de casa.

| coluna | tipo |
|---|---|
| `lider_cargo` | texto |
| `grupo_cargo` | texto |
| `perfil_tempo_casa` | texto |

### Domínio de `perfil_tempo_casa`

- `EXECUTIVO_ALTA_TENURE`
- `LIDERANCA_ALTA_TENURE`
- `LIDERANCA_MEDIA_TENURE`
- `SUPERVISAO_MEDIA_TENURE`
- `ADMIN_MEDIA_TENURE`
- `ESPECIALISTA_ALTA_TENURE`
- `ATENDIMENTO_ALTA_ROTACAO`
- `COMERCIAL_ALTA_ROTACAO`
- `OPERACAO_ALTA_ROTACAO`

### Restrições

- chave única por `lider_cargo` + `grupo_cargo`
- toda combinação de `lider_cargo` + `grupo_cargo` presente em `d_cargos` deve existir em `param_tempo_casa_perfil`
- `perfil_tempo_casa` deve pertencer ao domínio permitido
- sem duplicidade
- sem nulos

---

## 2.11 Aba `param_tempo_casa_faixas`

**Objetivo:** definir faixas de tempo de casa em meses.

| coluna | tipo |
|---|---|
| `faixa_tempo_casa` | texto |
| `meses_min` | inteiro |
| `meses_max` | inteiro |

### Restrições

- `faixa_tempo_casa` sem duplicidade
- `meses_min` e `meses_max` devem ser inteiros não negativos
- `meses_min <= meses_max`
- faixas não podem se sobrepor
- faixas devem formar cobertura contínua conforme regra definida no blueprint
- sem nulos

---

## 2.12 Aba `param_tempo_casa_distribuicao`

**Objetivo:** definir a distribuição probabilística das faixas de tempo de casa por perfil.

| coluna | tipo |
|---|---|
| `perfil_tempo_casa` | texto |
| `faixa_tempo_casa` | texto |
| `probabilidade` | número |

### Restrições

- `perfil_tempo_casa` deve existir em `param_tempo_casa_perfil`
- `faixa_tempo_casa` deve existir em `param_tempo_casa_faixas`
- chave única por `perfil_tempo_casa` + `faixa_tempo_casa`
- soma de `probabilidade` = 1 por `perfil_tempo_casa`
- todas as faixas devem existir por perfil
- nenhuma probabilidade pode ser negativa
- sem duplicidade
- sem nulos

---

## 2.13 Aba `param_tempo_casa_sorteio`

**Objetivo:** controlar o sorteio de tempo de casa dentro da faixa selecionada.

| coluna | tipo |
|---|---|
| `parametro` | texto |
| `valor` | número ou texto |

### Chaves esperadas

| parametro | tipo esperado | descrição |
|---|---:|---|
| `metodo_sorteio_dentro_faixa` | texto | método de sorteio dentro da faixa |
| `granularidade_sorteio` | texto | granularidade do sorteio |
| `permite_zero_meses` | texto | indica se tempo de casa igual a zero é permitido |

### Restrições

- não permitir chaves duplicadas
- não permitir nulos
- `permite_zero_meses` deve pertencer ao domínio `{SIM, NAO}`

---

## 2.14 Aba `param_admissao_validacoes`

**Objetivo:** controlar validações específicas da geração de `dt_admissao_colaborador`.

| coluna | tipo |
|---|---|
| `validacao` | texto |
| `obrigatoria` | texto |
| `severidade` | texto |

### Restrições

- `validacao` sem duplicidade
- `validacao` não pode ser nula
- `obrigatoria` deve pertencer ao domínio `{SIM, NAO}`
- `severidade` deve pertencer ao domínio `{ERRO, ALERTA}`
- sem nulos nas colunas obrigatórias

---

## 2.15 Aba `param_saida_intermediarios`

**Objetivo:** controlar quais variáveis intermediárias podem ou não ser materializadas na saída final.

| coluna | tipo |
|---|---|
| `campo_intermediario` | texto |
| `materializar_saida` | texto |

### Restrições

- `campo_intermediario` sem duplicidade
- `campo_intermediario` não pode ser nulo
- `materializar_saida` deve pertencer ao domínio `{SIM, NAO}`
- por padrão, variáveis intermediárias da entrega devem estar marcadas como `NAO`

### Campos intermediários esperados

A tabela deve contemplar, no mínimo, os seguintes campos intermediários:

- `idade_colaborador`
- `ruido_idade_aplicado`
- `perfil_tempo_casa`
- `faixa_tempo_casa`
- `tempo_casa_meses`
- `idade_admissao`
- `tentativas_sorteio_admissao`
- `salario_min_cargo`
- `salario_valor_provavel_cargo`
- `salario_max_cargo`
- `salario_valor_provavel_lojas_gg`
- `salario_max_lojas_gg`
- `salario_mediana_log_calculada`
- `salario_sigma_log`
- `salario_pre_truncamento`
- `salario_pre_arredondamento`
- `salario_teto_gg_aplicado`

---

## 2.16 Aba `param_salario_cargo`

**Objetivo:** definir faixas salariais por cargo para geração probabilística de `salario_base_colaborador`.

A tabela de salário deve representar o salário base mensal nominal fixo bruto, em reais, na `data_referencia`, sem bônus, sem benefícios e sem encargos.

| coluna | tipo |
|---|---|
| `id_cargo` | inteiro ou texto estável |
| `cargo_colaborador` | texto |
| `grupo_cargo` | texto |
| `senioridade_cargo` | texto |
| `lider_cargo` | texto |
| `nivel_cargo` | texto |
| `salario_min` | número |
| `salario_valor_provavel` | número |
| `salario_max` | número |
| `aplica_teto_loja_gg` | texto |
| `salario_valor_provavel_lojas_gg` | número |
| `salario_max_lojas_gg` | número |

### Relação com `d_cargos`

- `param_salario_cargo.cargo_colaborador` deve corresponder a `d_cargos.nome_cargo`
- deve existir exatamente uma linha em `param_salario_cargo` para cada cargo presente em `d_cargos`
- não deve existir cargo em `param_salario_cargo` que não exista em `d_cargos`

### Restrições de cadastro

- `cargo_colaborador` sem duplicidade
- não permitir cargos nulos
- `id_cargo`, `grupo_cargo`, `senioridade_cargo`, `lider_cargo` e `nivel_cargo` devem ser consistentes com `d_cargos`
- `lider_cargo` deve pertencer ao domínio `{SIM, NAO}`
- `aplica_teto_loja_gg` deve pertencer ao domínio `{SIM, NAO}`

### Restrições de faixa salarial

- `salario_min` deve ser positivo
- `salario_valor_provavel` deve ser positivo
- `salario_max` deve ser positivo
- `salario_min <= salario_valor_provavel <= salario_max`
- `salario_valor_provavel` deve ser calculado a partir da regra definida no blueprint:
  - `salario_min + salario_fator_valor_provavel * (salario_max - salario_min)`
- o valor deve ser arredondado conforme `salario_arredondamento`

### Restrições para teto de lojas GG

Se `aplica_teto_loja_gg = SIM`, então:

- `salario_valor_provavel_lojas_gg` deve estar preenchido
- `salario_max_lojas_gg` deve estar preenchido
- `salario_min <= salario_valor_provavel_lojas_gg <= salario_max_lojas_gg`
- `salario_max_lojas_gg >= salario_max`
- `salario_valor_provavel_lojas_gg` deve ser calculado a partir da regra:
  - `salario_min + salario_fator_valor_provavel * (salario_max_lojas_gg - salario_min)`
- o valor deve ser arredondado conforme `salario_arredondamento`

Se `aplica_teto_loja_gg = NAO`, então:

- `salario_valor_provavel_lojas_gg` deve estar vazio
- `salario_max_lojas_gg` deve estar vazio

---

## 2.17 Aba `param_salario_validacoes`

**Objetivo:** controlar validações específicas da geração salarial.

| coluna | tipo |
|---|---|
| `validacao` | texto |
| `obrigatoria` | texto |
| `severidade` | texto |

### Restrições

- `validacao` sem duplicidade
- `validacao` não pode ser nula
- `obrigatoria` deve pertencer ao domínio `{SIM, NAO}`
- `severidade` deve pertencer ao domínio `{ERRO, ALERTA}`
- sem nulos nas colunas obrigatórias

### Validações esperadas

A tabela deve contemplar, no mínimo, validações relacionadas a:

- salário não nulo
- salário positivo
- salário numérico
- salário sem centavos quando `salario_permitir_centavos = NAO`
- salário maior ou igual ao mínimo do cargo
- salário menor ou igual ao máximo aplicável do cargo
- cobertura total dos cargos
- ausência de duplicidade em `param_salario_cargo`
- coerência entre `salario_min`, `salario_valor_provavel` e `salario_max`
- coerência dos tetos de lojas GG
- domínio `{SIM, NAO}` em `aplica_teto_loja_gg`
- ausência de variáveis intermediárias salariais na saída final

---

## 3. Regras de uso dos parâmetros

### 3.1 Proibição de hardcode

- toda lógica deve vir de parâmetros ou de regras explicitamente documentadas nos artefatos `.md`
- não é permitido criar valores fixos no código quando existirem tabelas ou chaves paramétricas definidas
- ausência de parâmetro obrigatório deve interromper a execução com erro explícito
- não é permitido fallback silencioso

---

### 3.2 Reprodutibilidade

- todos os sorteios devem usar a seed definida em `param_global.seed`
- a seed não deve ser reinicializada por campo
- a execução deve ser determinística com a mesma entrada e os mesmos parâmetros

---

### 3.3 Regra de uso — nomes

Usar exclusivamente:

- `param_estrutura_nome`
- `param_primeiro_nome_m`
- `param_primeiro_nome_f`
- `param_nome_intermediario_m`
- `param_nome_intermediario_f`
- `param_sobrenome`

Regras:

- tokens permitidos: `PN`, `NI`, `SB`
- não inferir nomes fora das tabelas paramétricas
- não usar listas internas no código
- não permitir repetição interna exata dentro do mesmo nome

---

### 3.4 Regra de uso — idade

Usar apenas:

- `param_global`
- `param_idade_perfil`
- `d_cargos`

Regras:

- o perfil etário deve ser determinado por `lider_cargo` + `grupo_cargo`
- a distribuição deve ser a definida em `param_global.idade_perfil_distribuicao`
- a aplicação de ruído deve obedecer `param_global.idade_perfil_ruido`
- o ruído deve usar a regra explicitamente documentada no blueprint
- `idade_colaborador` é variável intermediária e não deve ser materializada na saída final

---

### 3.5 Regra de uso — tempo de casa

Usar apenas:

- `param_global`
- `param_tempo_casa_perfil`
- `param_tempo_casa_faixas`
- `param_tempo_casa_distribuicao`
- `param_tempo_casa_sorteio`
- `d_cargos`

Regras:

- o perfil de tempo de casa deve ser determinado por `lider_cargo` + `grupo_cargo`
- a faixa de tempo de casa deve ser sorteada conforme `param_tempo_casa_distribuicao`
- o valor de tempo de casa deve ser sorteado conforme `param_tempo_casa_sorteio`
- `tempo_casa_meses`, `faixa_tempo_casa` e `perfil_tempo_casa` são variáveis intermediárias e não devem ser materializadas na saída final

---

### 3.6 Regra idade × admissão

- a idade na admissão deve ser maior ou igual a `param_global.idade_minima_admissao`
- se a regra for violada, o sorteio deve ser rejeitado e refeito
- o número de tentativas deve respeitar `param_global.max_tentativas_sorteio_admissao`
- se o limite de tentativas for excedido, a execução deve falhar explicitamente
- não é permitido corrigir a admissão silenciosamente

---

### 3.7 Regra de uso — salário

Usar apenas:

- `param_global`
- `param_salario_cargo`
- `param_salario_validacoes`
- `param_saida_intermediarios`
- `d_cargos`
- `d_lojas`

Regras:

- o campo final deve ser definido por `param_global.salario_campo_saida`
- o valor representa salário base mensal nominal fixo bruto, em reais, sem bônus, sem benefícios e sem encargos
- a geração deve usar `cargo_colaborador` como chave natural para localizar a faixa salarial em `param_salario_cargo`
- a distribuição deve ser `Lognormal`
- `salario_valor_provavel` deve ser usado como mediana da distribuição log-normal padrão
- `salario_desvio_log_padrao` deve ser usado como sigma da distribuição log-normal
- o salário sorteado deve ser limitado entre `salario_min` e o teto salarial aplicável
- o teto salarial aplicável deve ser:
  - `salario_max`, como regra padrão
  - `salario_max_lojas_gg`, somente quando todas as condições abaixo forem verdadeiras:
    - `param_global.salario_usar_teto_loja_gg = SIM`
    - `param_salario_cargo.aplica_teto_loja_gg = SIM`
    - o colaborador está associado a uma loja com `d_lojas.loja_gg = SIM`
- quando o teto GG for aplicado, `salario_valor_provavel_lojas_gg` deve ser usado como mediana da distribuição log-normal
- quando o teto GG não for aplicado, `salario_valor_provavel` deve ser usado como mediana da distribuição log-normal
- o salário final deve ser arredondado conforme `param_global.salario_arredondamento`
- se `param_global.salario_permitir_centavos = NAO`, o salário final não pode conter centavos
- não é permitido inferir loja GG por nome de loja, cidade, UF, regional ou quantidade de colaboradores
- a classificação de loja GG deve vir exclusivamente de `d_lojas.loja_gg`

---

### 3.8 Regra de variável intermediária

Não devem ir para saída:

- `idade_colaborador`
- `ruido_idade_aplicado`
- `tempo_casa`
- `tempo_casa_meses`
- `faixa_tempo_casa`
- `perfil_tempo_casa`
- `idade_admissao`
- `tentativas_sorteio_admissao`
- `salario_min_cargo`
- `salario_valor_provavel_cargo`
- `salario_max_cargo`
- `salario_valor_provavel_lojas_gg`
- `salario_max_lojas_gg`
- `salario_mediana_log_calculada`
- `salario_sigma_log`
- `salario_pre_truncamento`
- `salario_pre_arredondamento`
- `salario_teto_gg_aplicado`

A lista acima pode ser expandida conforme novas variáveis intermediárias sejam criadas, desde que documentadas em `param_saida_intermediarios`.

---

## 4. Relação entre parâmetros e entradas auxiliares

### 4.1 Relação com `d_cargos`

`d_cargos` é entrada auxiliar estrutural e deve ser usado para:

- validar a existência dos cargos da base de colaboradores
- obter `lider_cargo` e `grupo_cargo` para parametrizações de idade e tempo de casa
- validar cobertura e consistência de `param_salario_cargo`

Relações esperadas:

- `d_colaboradores.cargo_colaborador` → `d_cargos.nome_cargo`
- `d_cargos.nome_cargo` → `param_salario_cargo.cargo_colaborador`

Não é permitido inferir perfis a partir de texto livre do cargo, exceto quando o próprio cargo for usado como chave natural explícita de tabela paramétrica.

---

### 4.2 Relação com `d_lojas`

`d_lojas` é entrada auxiliar estrutural e deve ser usado para:

- validar a existência das lojas associadas aos colaboradores de loja
- identificar explicitamente se uma loja é GG
- aplicar teto salarial específico para lojas GG, quando parametrizado

Relação esperada:

- `d_colaboradores.estrutura_n5_colaborador` → `d_lojas.nome_loja`

Aplicável apenas a colaboradores com:

- `local_colaborador = Lojas`

A classificação de loja GG deve vir exclusivamente de:

- `d_lojas.loja_gg`

---

## 5. Estado atual

A Entrega 02 contempla:

- sexo parametrizado
- nomes parametrizados
- idade parametrizada
- tempo de casa parametrizado
- salário base parametrizado por cargo
- validações parametrizadas
- controle de variáveis intermediárias

---

## 6. Regras futuras

- evitar hardcode
- manter separação entre entrada, parâmetros, lógica e saída
- evoluir via novas tabelas paramétricas quando novos fenômenos forem incorporados
- remuneração variável, bônus, benefícios e encargos devem ser modelados em iterações futuras, sem alterar o significado de `salario_base_colaborador`
- movimentações de folha, admissões, desligamentos e demais fenômenos futuros devem ser tratados em entregas próprias ou módulos específicos
