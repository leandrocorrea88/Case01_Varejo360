# Especificação de Saída — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

## Tabela

`entrega_02_colaboradores_enriquecidos`

## Chave primária

- `id_colaborador`

---

## Colunas obrigatórias

### Colunas propagadas da entrada (`d_colaboradores`)

- `id_colaborador`
- `id_gestor_colaborador`
- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n1_colaborador`
- `estrutura_n2_colaborador`
- `estrutura_n3_colaborador`
- `estrutura_n4_colaborador`
- `estrutura_n5_colaborador`

### Colunas geradas nesta entrega

- `sexo_colaborador`
- `nome_colaborador`
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_base_colaborador`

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

#### `dt_nascimento_colaborador`

- tipo: data
- domínio: datas válidas
- representa a data de nascimento do colaborador
- gerada de forma probabilística a partir do perfil etário do cargo
- coerente com a `data_referencia` definida em `param_global`

#### `dt_admissao_colaborador`

- tipo: data
- domínio: datas válidas
- representa a data de admissão do colaborador
- derivada a partir do `tempo de casa` sorteado
- coerente com a `data_referencia` definida em `param_global`

#### `salario_base_colaborador`

- tipo: número
- domínio: valor monetário positivo
- unidade: reais
- moeda: BRL
- periodicidade: mensal
- natureza: salário base fixo bruto
- não inclui bônus
- não inclui benefícios
- não inclui encargos
- não representa custo total do colaborador
- não deve possuir centavos quando `param_global.salario_permitir_centavos = NAO`
- deve ser arredondado conforme `param_global.salario_arredondamento`
- deve ser gerado de forma probabilística a partir do cargo do colaborador
- deve ser coerente com a `data_referencia` definida em `param_global`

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

## Regra de não propagação automática de tabelas auxiliares

As tabelas `d_cargos` e `d_lojas` são usadas apenas para validação, relacionamento e geração dos campos probabilísticos.

A saída final não deve propagar automaticamente colunas de `d_cargos` ou `d_lojas`, tais como:

- `id_cargo`
- `grupo_cargo`
- `senioridade_cargo`
- `lider_cargo`
- `nivel_cargo`
- `id_loja`
- `cidade_loja`
- `uf_loja`
- `id_regional`
- `nome_regional`
- `porte_loja`
- `loja_gg`

Essas colunas podem ser utilizadas internamente no pipeline para validação, relacionamento e geração, mas não fazem parte do contrato da tabela final desta entrega.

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

## Regra de consistência — `dt_nascimento_colaborador`

A coluna `dt_nascimento_colaborador` deve respeitar o contrato definido no blueprint e nos parâmetros:

- todos os registros devem possuir valor não nulo
- deve ser uma data válida
- deve ser coerente com o perfil etário do cargo
- deve ser consistente com a `data_referencia` definida em `param_global`

Formalmente:

- a idade implícita na data de nascimento deve ser compatível com a idade sorteada no pipeline
- a data deve estar dentro do intervalo permitido para a idade calculada

A geração deve considerar:

- parâmetros de `param_idade_perfil`
- regra de ruído definida em `param_global`

---

## Regra de consistência — `dt_admissao_colaborador`

A coluna `dt_admissao_colaborador` deve respeitar:

- não pode ser nula
- deve ser uma data válida
- deve ser menor ou igual à `data_referencia`
- deve ser maior ou igual à `dt_admissao_minima_global`
- deve ser coerente com a idade do colaborador

Formalmente:

- idade na admissão ≥ `idade_minima_admissao`
- deve ser derivada exclusivamente de parâmetros
- não pode ser sorteada diretamente sem passar pelo tempo de casa

---

## Regra de consistência — `salario_base_colaborador`

A coluna `salario_base_colaborador` deve respeitar:

- não pode ser nula
- deve ser numérica
- deve ser positiva
- deve representar salário base mensal fixo bruto em reais
- não pode conter centavos quando `param_global.salario_permitir_centavos = NAO`
- deve respeitar o arredondamento definido em `param_global.salario_arredondamento`
- deve ser gerada exclusivamente a partir dos parâmetros salariais
- deve ser consistente com o cargo do colaborador

Formalmente:

- o `cargo_colaborador` deve existir em `param_salario_cargo.cargo_colaborador`
- o salário deve ser sorteado por distribuição `Lognormal`
- o sigma da distribuição deve ser definido por `param_global.salario_desvio_log_padrao`
- o valor provável da distribuição deve ser definido em `param_salario_cargo`
- o salário final deve respeitar `salario_min` e `salario_max` do cargo
- quando aplicável, o teto de loja GG deve usar `salario_max_lojas_gg`
- a regra de loja GG só pode ser aplicada quando:
  - `param_global.salario_usar_teto_loja_gg = SIM`
  - `param_salario_cargo.aplica_teto_loja_gg = SIM`
  - o colaborador estiver associado a uma loja com `d_lojas.loja_gg = SIM`

A saída final deve conter apenas o salário final gerado. Faixas salariais, parâmetros de cálculo e indicadores internos de aplicação de teto não devem ser materializados na saída final.

---

## Regra de variáveis intermediárias

As seguintes variáveis **não devem ser materializadas na saída**:

### Variáveis intermediárias de idade e admissão

- `idade_colaborador`
- `ruido_idade_aplicado`
- `tempo_casa`
- `tempo_casa_meses`
- `faixa_tempo_casa`
- `perfil_tempo_casa`
- `idade_admissao`
- `tentativas_sorteio_admissao`

### Variáveis intermediárias de salário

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

Essas variáveis devem existir apenas no pipeline ou em estruturas internas de rastreabilidade, nunca na saída final.

---

## Regra de rastreabilidade mínima

Mesmo que a saída final contenha apenas os campos finais gerados, a geração deve ser rastreável no pipeline.

Isso significa que o processo precisa permitir auditoria lógica sobre:

### Sexo

- qual distribuição de sexo foi aplicada
- qual tabela paramétrica foi usada para geração

### Nome

- quais tabelas paramétricas foram usadas para montagem do nome
- qual padrão de estrutura de nome foi consumido
- quais tokens foram sorteados
- se houve necessidade de novo sorteio por repetição interna

### Data de nascimento

- qual perfil etário foi aplicado
- se a regra de ruído etário foi acionada
- qual idade intermediária foi sorteada
- qual intervalo de datas foi usado para conversão idade → data de nascimento

### Data de admissão

- qual perfil de tempo de casa foi aplicado
- qual faixa de tempo de casa foi sorteada
- qual tempo de casa intermediário foi sorteado
- quantas tentativas foram necessárias para validar a data de admissão, quando aplicável

### Salário base

- qual cargo foi usado para localizar a faixa salarial
- qual linha de `param_salario_cargo` foi aplicada
- se a regra de teto GG foi aplicável
- se o colaborador estava associado a uma loja GG
- qual valor provável salarial foi usado
- qual teto salarial foi usado
- qual sigma log-normal foi usado
- qual salário foi obtido antes do truncamento
- qual salário foi obtido antes do arredondamento

A necessidade de materializar colunas auxiliares na saída final será decidida apenas se explicitamente documentada em versões futuras do blueprint.

Nesta versão da entrega:

- não é obrigatório expor colunas auxiliares de sorteio na tabela final
- variáveis intermediárias de idade, admissão e salário não devem ser expostas na tabela final

---

## Regra de reprodutibilidade

Com mesma:

- entrada
- parametrização
- seed

A saída deve ser exatamente a mesma.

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
7. `dt_nascimento_colaborador` é válida;
8. `dt_nascimento_colaborador` é coerente com a `data_referencia`;
9. `dt_admissao_colaborador` é válida;
10. `dt_admissao_colaborador` respeita as regras de admissão;
11. `salario_base_colaborador` existe;
12. `salario_base_colaborador` não é nulo;
13. `salario_base_colaborador` é numérico;
14. `salario_base_colaborador` é positivo;
15. `salario_base_colaborador` respeita a faixa salarial aplicável ao cargo;
16. `salario_base_colaborador` respeita a regra de teto GG, quando aplicável;
17. `salario_base_colaborador` não possui centavos quando proibido;
18. nenhuma variável intermediária salarial foi materializada indevidamente;
19. nenhuma coluna estrutural foi alterada indevidamente.

Se qualquer uma dessas regras falhar:
→ a execução deve parar e reportar erro explícito.

---

## Observação sobre distribuição observada

Como os campos novos são probabilísticos:

- a distribuição observada de `sexo_colaborador` não precisa fechar exatamente as probabilidades definidas
- a frequência observada de nomes não precisa reproduzir exatamente as probabilidades das tabelas
- a distribuição etária observada não precisa reproduzir exatamente os parâmetros
- a distribuição observada de tempo de casa não precisa reproduzir exatamente as probabilidades por perfil
- a distribuição observada de `salario_base_colaborador` não precisa reproduzir exatamente a distribuição log-normal teórica
- a média, mediana e dispersão observadas por cargo podem variar por efeito do sorteio e do tamanho amostral

As probabilidades e distribuições devem ser tratadas como distribuição-alvo, não como fechamento determinístico.

Mesmo sendo probabilístico, todo salário individual deve respeitar os limites obrigatórios definidos para o cargo e, quando aplicável, para lojas GG.

---

## Observação sobre escopo

A Entrega 02 contempla, nesta versão:

- `sexo_colaborador`
- `nome_colaborador`
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_base_colaborador`

A Entrega 02 não contempla, nesta versão:

- `salario_colaborador` como campo genérico
- remuneração variável
- bônus
- benefícios
- encargos trabalhistas
- custo total do colaborador
- movimentações futuras de folha
- histórico salarial
- alterações salariais por promoção, mérito, reajuste ou transferência

Esses fenômenos poderão ser tratados em entregas futuras por meio de tabelas de eventos ou movimentações de folha.

Todos os campos definidos nesta especificação fazem parte do escopo obrigatório da entrega.
