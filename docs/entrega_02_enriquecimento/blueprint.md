# Blueprint — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

## Objetivo

Consumir a estrutura determinística existente de colaboradores e enriquecer a base com novos campos probabilísticos, respeitando parametrização, rastreabilidade, reprodutibilidade e independência entre entregas.

A Entrega 02 é uma entrega de **enriquecimento**. Portanto:

- não cria colaboradores;
- não remove colaboradores;
- não altera a estrutura organizacional existente;
- não altera cargos, gestores, locais ou níveis hierárquicos;
- não corrige silenciosamente inconsistências da entrada;
- adiciona apenas os campos probabilísticos definidos neste blueprint.

---

## Entrada

1. Tabela de colaboradores (`d_colaboradores`)
2. Tabela de cargos (`d_cargos`)
3. Tabela de lojas (`d_lojas`)
4. Workbook de parâmetros (`param_entrega_02.xlsx`)

A tabela `d_lojas` é usada como cadastro mestre de lojas e fonte explícita para identificação de lojas GG.

A classificação de loja GG **não pode ser inferida** por:

- nome da loja;
- cidade;
- UF;
- regional;
- quantidade de colaboradores;
- qualquer outro critério não definido na entrada ou nos parâmetros.

---

## Escopo desta versão

Campos gerados nesta entrega:

- `sexo_colaborador`
- `nome_colaborador`
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_base_colaborador`

Fora do escopo desta versão:

- remuneração variável;
- bônus;
- benefícios;
- encargos trabalhistas;
- custo total do colaborador;
- histórico salarial;
- movimentações futuras de folha;
- alterações salariais por promoção, mérito, reajuste ou transferência.

Esses fenômenos poderão ser tratados em entregas futuras por meio de tabelas de eventos ou movimentações de folha.

---

## Lógica geral da entrega (ordem obrigatória)

1. Ler `d_colaboradores`
2. Ler `d_cargos`
3. Ler `d_lojas`
4. Validar estrutura de entrada
5. Carregar parâmetros
6. Inicializar gerador aleatório com `seed` de `param_global`
7. Gerar `sexo_colaborador`
8. Gerar `nome_colaborador` (dependente de sexo)
9. Gerar `dt_nascimento_colaborador`
10. Gerar `dt_admissao_colaborador`
11. Gerar `salario_base_colaborador`
12. Executar validações conforme `validacoes.md`
13. Retornar base enriquecida

A seed deve ser inicializada uma única vez por execução. Não é permitido reinicializar a seed por campo.

---

## Campo 01 — `sexo_colaborador`

### Objetivo

Gerar o sexo do colaborador de forma probabilística, respeitando a distribuição definida em parâmetros.

---

### Dependências

- `param_sexo_colaborador`
- `param_global.seed`

---

### Regra de geração

Para cada linha:

1. sortear valor com base em `param_sexo_colaborador`;
2. atribuir o valor sorteado a `sexo_colaborador`.

---

### Domínio permitido

- `M`
- `F`

---

### Reprodutibilidade

- usar `param_global.seed`;
- não reinicializar seed por campo;
- geração determinística com mesma entrada e parâmetros.

---

## Campo 02 — `nome_colaborador`

### Objetivo

Gerar um nome completo plausível para cada colaborador, respeitando o sexo sorteado e os padrões de montagem parametrizados.

---

### Dependência

- requer `sexo_colaborador`

---

### Parâmetros utilizados

- `param_estrutura_nome`
- `param_primeiro_nome_m`
- `param_primeiro_nome_f`
- `param_nome_intermediario_m`
- `param_nome_intermediario_f`
- `param_sobrenome`

---

### Estrutura do nome

Fonte:

- `param_estrutura_nome.padrao_montagem`

---

### Parsing do padrão

- o campo `padrao_montagem` deve ser interpretado como string separada por `"+"`;
- exemplo:
  - `PN+NI+SB` → lista `[PN, NI, SB]`.

---

### Tokens

| Token | Origem |
|------|--------|
| PN | primeiro nome |
| NI | nome intermediário |
| SB | sobrenome |

---

### Regra de origem dos tokens

#### PN

- sexo M → `param_primeiro_nome_m`
- sexo F → `param_primeiro_nome_f`

#### NI

- sexo M → `param_nome_intermediario_m`
- sexo F → `param_nome_intermediario_f`

#### SB

- `param_sobrenome`

---

### Regra de geração do nome

Para cada colaborador:

1. sortear uma linha de `param_estrutura_nome`;
2. obter `padrao_montagem`;
3. fazer split por `"+"`;
4. para cada token:
   - sortear valor da tabela correspondente;
5. validar não repetição interna:
   - se houver repetição, re-sortear token;
6. limite de tentativas por token: 10;
7. concatenar com espaço simples.

---

### Regra de consistência estrutural

- quantidade de tokens deve ser igual a `qtd_partes_nome`;
- se não for, a execução deve falhar com erro explícito.

---

### Regras de qualidade

- `nome_colaborador` não pode ser nulo;
- deve conter pelo menos 2 partes;
- deve conter no máximo 4 partes;
- não pode conter espaços duplicados;
- não pode conter espaço no início ou no fim;
- não pode haver repetição interna exata dentro do mesmo nome;
- é permitida repetição de nomes entre colaboradores diferentes.

---

## Campo 03 — `dt_nascimento_colaborador`

### Objetivo

Gerar uma data de nascimento plausível para cada colaborador, consistente com o perfil etário do cargo e com a data de referência da base.

---

### Dependências

- `cargo_colaborador`
- tabela `d_cargos`
- aba `param_idade_perfil`
- aba `param_global`

---

### Variáveis intermediárias

A geração ocorre em duas etapas:

1. sorteio de `idade_colaborador`;
2. conversão para `dt_nascimento_colaborador`.

Variáveis intermediárias de rastreabilidade:

- `idade_colaborador`
- `ruido_idade_aplicado`

Essas variáveis **não devem ser persistidas na saída final**.

---

### Determinação do perfil etário

Para cada colaborador:

1. identificar o `cargo_colaborador`;
2. buscar em `d_cargos`:
   - `lider_cargo`;
   - `grupo_cargo`;
3. usar essa combinação para localizar a linha correspondente em `param_idade_perfil`.

Nenhum perfil etário pode ser inferido diretamente a partir do texto de `cargo_colaborador`.

---

### Regra de sorteio da idade (base)

A idade deve ser sorteada utilizando:

- distribuição definida em `param_global.idade_perfil_distribuicao`;
- parâmetros:
  - `idade_min`;
  - `idade_moda`;
  - `idade_max`.

Distribuição atual:

- `Triangular`

---

### Regra de aplicação do ruído

Para cada colaborador:

1. sortear um valor uniforme `U` entre 0 e 1;
2. se `U <= param_global.idade_perfil_ruido`:
   - aplicar regra de ruído;
   - marcar `ruido_idade_aplicado = SIM`;
3. caso contrário:
   - aplicar regra base do perfil;
   - marcar `ruido_idade_aplicado = NAO`.

---

### Regra de ruído etário

Quando ativado:

- ignorar `param_idade_perfil`;
- usar distribuição triangular global:

| parâmetro | valor |
|----------|------|
| idade_min | 18 |
| idade_moda | 30 |
| idade_max | 65 |

A validação do ruído deve usar o trace `ruido_idade_aplicado`.

Não é obrigatório que todo registro com ruído aplicado gere idade fora da faixa base do perfil. O ruído indica que a idade foi sorteada pela regra global, não que o resultado necessariamente será externo ao intervalo do perfil.

---

### Conversão idade → data de nascimento

Dada:

- `idade_colaborador = X`
- `data_referencia = param_global.data_referencia`

Calcular:

- `data_inicio = data_referencia - (X + 1) anos + 1 dia`
- `data_fim = data_referencia - X anos`

Sortear:

- uma data uniforme entre `data_inicio` e `data_fim`.

Atribuir:

- valor sorteado a `dt_nascimento_colaborador`.

---

### Reprodutibilidade

- usar `param_global.seed`;
- não reinicializar seed por coluna;
- geração determinística com mesma entrada e parâmetros.

---

## Campo 04 — `dt_admissao_colaborador`

### Objetivo

Gerar uma data de admissão plausível para cada colaborador, consistente com:

- idade do colaborador;
- distribuição de tempo de casa;
- data de referência do modelo.

A data de admissão deve ser derivada a partir de uma variável-motor de tempo de casa, não sorteada diretamente.

---

### Dependências

- `dt_nascimento_colaborador`
- `cargo_colaborador`
- `d_cargos`
- `param_tempo_casa_perfil`
- `param_tempo_casa_faixas`
- `param_tempo_casa_distribuicao`
- `param_tempo_casa_sorteio`
- `param_global`

---

### Variáveis intermediárias

- `perfil_tempo_casa`
- `faixa_tempo_casa`
- `tempo_casa`
- `tempo_casa_meses`
- `idade_admissao`
- `tentativas_sorteio_admissao`

Nenhuma dessas variáveis deve ser persistida na saída final.

---

### Determinação do perfil de tempo de casa

Para cada colaborador:

1. identificar `cargo_colaborador`;
2. buscar em `d_cargos`:
   - `lider_cargo`;
   - `grupo_cargo`;
3. localizar `perfil_tempo_casa` em `param_tempo_casa_perfil`.

Nenhum perfil de tempo de casa pode ser inferido diretamente a partir do texto de `cargo_colaborador`.

---

### Sorteio da faixa de tempo de casa

1. filtrar `param_tempo_casa_distribuicao` pelo `perfil_tempo_casa`;
2. sortear `faixa_tempo_casa` conforme probabilidades.

---

### Sorteio do tempo de casa

1. obter `meses_min` e `meses_max` da faixa sorteada;
2. sortear um valor inteiro de `tempo_casa_meses` entre `meses_min` e `meses_max`, inclusive;
3. converter `tempo_casa_meses` em intervalo de dias compatível com a `data_referencia`;
4. sortear um deslocamento de dias dentro do mês sorteado para evitar concentração artificial no primeiro dia do mês;
5. calcular `tempo_casa` como o intervalo final sorteado.

---

### Derivação da data de admissão

Calcular:

- `dt_admissao_colaborador = data_referencia - tempo_casa`

Onde:

- `tempo_casa` é uma variável intermediária derivada do `tempo_casa_meses` sorteado e do deslocamento de dias sorteado;
- `dt_admissao_colaborador` não deve ser sorteada diretamente.

---

### Regra de validação (loop com rejeição)

Para cada colaborador:

1. inicializar contador de tentativas;
2. gerar `dt_admissao_colaborador`;
3. calcular idade na admissão;
4. validar:
   - idade ≥ `idade_minima_admissao`;
   - `dt_admissao_colaborador <= data_referencia`;
   - `dt_admissao_colaborador >= dt_admissao_minima_global`;
5. se inválido:
   - re-sortear tempo de casa;
   - incrementar contador;
6. se exceder `max_tentativas_sorteio_admissao`:
   - erro explícito.

---

### Regra de consistência

A geração deve preservar:

- concentração de colaboradores recentes;
- massa intermediária;
- cauda longa de colaboradores antigos.

Isso garante suporte futuro a:

- turnover por tempo de casa;
- análise de coorte;
- curva de sobrevivência;
- risco por safra;
- análise de onboarding.

---

### Reprodutibilidade

- usar `param_global.seed`;
- não reinicializar seed por campo;
- execução determinística.

---

## Campo 05 — `salario_base_colaborador`

### Objetivo

Gerar um salário base mensal plausível para cada colaborador, representando uma fotografia salarial na `data_referencia`.

O campo deve representar:

- salário base fixo bruto;
- mensal;
- em reais;
- sem bônus;
- sem benefícios;
- sem encargos;
- sem histórico de movimentação salarial.

Alterações futuras de remuneração, admissões, desligamentos, promoções, mérito, reajustes ou eventos de folha não fazem parte deste campo.

Esses fenômenos serão tratados em entregas futuras por tabelas de eventos ou movimentações de folha.

---

### Dependências

- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n5_colaborador`
- `d_cargos`
- `d_lojas`
- `param_salario_cargo`
- `param_global`

---

### Variáveis intermediárias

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

Nenhuma dessas variáveis deve ser persistida na saída final.

---

### Determinação da faixa salarial

Para cada colaborador:

1. identificar `cargo_colaborador`;
2. localizar exatamente uma linha em `param_salario_cargo.cargo_colaborador`;
3. obter:
   - `salario_min`;
   - `salario_valor_provavel`;
   - `salario_max`;
   - `aplica_teto_loja_gg`;
   - `salario_valor_provavel_lojas_gg`;
   - `salario_max_lojas_gg`.

Se o cargo não existir em `param_salario_cargo`, a execução deve falhar explicitamente.

O relacionamento com `param_salario_cargo` deve usar o cargo como chave natural explícita. Não é permitido inferir salário por texto de cargo fora da tabela paramétrica.

---

### Regra de teto para lojas GG

A regra de teto salarial de loja GG deve ser aplicada somente quando todas as condições abaixo forem verdadeiras:

1. `param_global.salario_usar_teto_loja_gg = SIM`
2. `param_salario_cargo.aplica_teto_loja_gg = SIM`
3. `local_colaborador = Lojas`
4. `estrutura_n5_colaborador` existir em `d_lojas.nome_loja`
5. `d_lojas.loja_gg = SIM`

Quando a regra for aplicada:

- o limite superior passa a ser `salario_max_lojas_gg`;
- o valor provável passa a ser `salario_valor_provavel_lojas_gg`;
- `salario_teto_gg_aplicado = SIM`.

Caso contrário:

- o limite superior permanece `salario_max`;
- o valor provável permanece `salario_valor_provavel`;
- `salario_teto_gg_aplicado = NAO`.

Não é permitido inferir loja GG por nome da loja, cidade, UF, regional ou quantidade de colaboradores.

---

### Cálculo do valor provável

O valor provável informado em `param_salario_cargo` deve respeitar a regra:

- `salario_valor_provavel = salario_min + salario_fator_valor_provavel * (salario_max - salario_min)`

Quando houver teto de loja GG aplicável, o valor provável GG deve respeitar:

- `salario_valor_provavel_lojas_gg = salario_min + salario_fator_valor_provavel * (salario_max_lojas_gg - salario_min)`

Ambos devem considerar o arredondamento definido em `param_global.salario_arredondamento`.

---

### Sorteio do salário base

A geração deve usar distribuição `Lognormal`, conforme definido em `param_global.salario_distribuicao`.

Para cada colaborador:

1. determinar `salario_min_aplicavel`;
2. determinar `salario_valor_provavel_aplicavel`;
3. determinar `salario_max_aplicavel`;
4. obter `sigma = param_global.salario_desvio_log_padrao`;
5. calcular:
   - `mu = ln(salario_valor_provavel_aplicavel)`;
6. sortear:
   - `salario_pre_truncamento ~ Lognormal(mu, sigma)`;
7. limitar o valor sorteado ao intervalo aplicável:
   - se `salario_pre_truncamento < salario_min_aplicavel`, usar `salario_min_aplicavel`;
   - se `salario_pre_truncamento > salario_max_aplicavel`, usar `salario_max_aplicavel`;
   - caso contrário, manter `salario_pre_truncamento`;
8. atribuir o resultado a `salario_pre_arredondamento`;
9. aplicar arredondamento conforme `param_global.salario_arredondamento`;
10. atribuir o resultado final a `salario_base_colaborador`.

A limitação ao intervalo deve ser feita por truncamento por limite, também chamado de clipping.

Não deve haver re-sorteio para salário fora da faixa.

---

### Regra de truncamento por limite

A regra aprovada para esta entrega é:

- se o salário sorteado estiver abaixo do mínimo aplicável, o salário pré-arredondamento será igual ao mínimo aplicável;
- se o salário sorteado estiver acima do máximo aplicável, o salário pré-arredondamento será igual ao máximo aplicável;
- se o salário sorteado estiver dentro da faixa aplicável, o valor sorteado será preservado.

Essa regra simplifica a implementação e evita a criação de parâmetros adicionais de tentativas para salário.

---

### Regra de arredondamento

O salário final deve ser arredondado para múltiplos de `param_global.salario_arredondamento`.

O arredondamento deve seguir regra comercial:

- valores terminados em metade do intervalo sobem;
- não usar arredondamento bancário.

Exemplo com `salario_arredondamento = 10`:

- 3554 → 3550
- 3555 → 3560
- 3556 → 3560

Se `param_global.salario_permitir_centavos = NAO`, o valor final não pode possuir centavos.

---

### Regra de referência temporal

O salário gerado representa o salário base do colaborador na `data_referencia`.

O Campo 05 não deve simular:

- evolução salarial histórica;
- promoções;
- reajustes;
- mérito;
- movimentações futuras de folha;
- remuneração variável;
- benefícios;
- encargos.

Esses fenômenos pertencem a entregas futuras.

---

### Reprodutibilidade

- usar `param_global.seed`;
- não reinicializar seed por campo;
- o salário deve ser gerado na sequência do pipeline, após `dt_admissao_colaborador`;
- mesma entrada + mesmos parâmetros + mesma seed devem produzir a mesma saída.

---

## Saída

Tabela `d_colaboradores` acrescida de:

- `sexo_colaborador`
- `nome_colaborador`
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_base_colaborador`

As colunas auxiliares de `d_cargos`, `d_lojas` e das tabelas paramétricas não devem ser propagadas automaticamente para a saída.

Variáveis intermediárias não devem ser persistidas na saída final.

---

## Regras gerais de rastreabilidade

Mesmo que a saída final contenha apenas os campos finais gerados, a geração deve ser rastreável no pipeline.

O processo precisa permitir auditoria lógica sobre:

- qual distribuição de sexo foi aplicada;
- quais tabelas paramétricas foram usadas para montagem do nome;
- qual padrão de estrutura de nome foi consumido;
- qual perfil etário foi aplicado;
- se a regra de ruído etário foi acionada;
- qual perfil de tempo de casa foi aplicado;
- qual faixa de tempo de casa foi sorteada;
- quantas tentativas foram necessárias para validar a data de admissão, quando aplicável;
- qual cargo foi usado para localizar a faixa salarial;
- qual linha de `param_salario_cargo` foi aplicada;
- se a regra de teto GG foi aplicável;
- se o colaborador estava associado a uma loja GG;
- qual valor provável salarial foi usado;
- qual teto salarial foi usado;
- qual sigma log-normal foi usado;
- qual salário foi obtido antes do truncamento;
- qual salário foi obtido antes do arredondamento.

A necessidade de materializar colunas auxiliares na saída final será decidida apenas se explicitamente documentada em versões futuras do blueprint.

Nesta versão da entrega:

- não é obrigatório expor colunas auxiliares de sorteio na tabela final;
- variáveis intermediárias não devem ser expostas na tabela final.
