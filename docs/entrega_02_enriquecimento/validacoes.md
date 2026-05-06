# Validações — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

Este documento define o contrato de validação da Entrega 02.

Fonte de verdade:
- pipeline: `docs/entrega_02_enriquecimento/blueprint.md`
- especificação da entrada: `docs/entrega_02_enriquecimento/especificacao_entrada.md`
- especificação da saída: `docs/entrega_02_enriquecimento/especificacao_saida.md`
- parâmetros: `docs/entrega_02_enriquecimento/dicionario_params.md`

Se qualquer validação falhar:
→ a execução deve parar e reportar erro explícito, sem correção silenciosa, sem fallback não documentado e sem ajuste automático.

---

## 1. Validações estruturais — schema da saída

A tabela final deve conter todas as colunas obrigatórias definidas na especificação de saída.

Não pode existir ausência de:

- `id_colaborador`
- `id_gestor_colaborador`
- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n1_colaborador`
- `estrutura_n2_colaborador`
- `estrutura_n3_colaborador`
- `estrutura_n4_colaborador`
- `estrutura_n5_colaborador`
- `sexo_colaborador`
- `nome_colaborador`
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_base_colaborador`

Nenhuma coluna obrigatória pode estar totalmente nula.

---

## 2. Validações de entrada — `d_colaboradores`

A aba `d_colaboradores` deve existir em `d_colaboradores.xlsx`.

### Colunas obrigatórias

A aba deve conter:

- `id_colaborador`
- `id_gestor_colaborador`
- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n1_colaborador`
- `estrutura_n2_colaborador`
- `estrutura_n3_colaborador`
- `estrutura_n4_colaborador`
- `estrutura_n5_colaborador`

### Integridade mínima

- contagem de linhas deve ser maior que 0
- `id_colaborador`:
  - não pode ser nulo
  - deve ser único
- deve existir exatamente 1 colaborador sem gestor
- `id_gestor_colaborador` deve referenciar um `id_colaborador` válido, exceto para o topo da hierarquia
- `cargo_colaborador`:
  - não pode ser nulo
  - deve existir em `d_cargos.nome_cargo`
- `local_colaborador`:
  - não pode ser nulo
  - deve pertencer ao domínio `{Administrativo, Lojas}`
- estrutura hierárquica:
  - não pode haver salto de nível
  - exemplo inválido: `estrutura_n3_colaborador` preenchida com `estrutura_n2_colaborador` nula

### Regra específica para colaboradores de loja

Para registros com `local_colaborador = Lojas`:

- `estrutura_n5_colaborador` não pode ser nula
- `estrutura_n5_colaborador` deve existir em `d_lojas.nome_loja`

---

## 3. Validações de entrada — `d_cargos`

A aba `d_cargos` deve existir em `d_colaboradores.xlsx`.

### Colunas obrigatórias

A aba deve conter:

- `id_cargo`
- `nome_cargo`
- `grupo_cargo`
- `senioridade_cargo`
- `lider_cargo`
- `nivel_cargo`

### Integridade mínima

- contagem de linhas deve ser maior que 0
- `id_cargo`:
  - não pode ser nulo
  - deve ser único
- `nome_cargo`:
  - não pode ser nulo
  - deve ser único
- `grupo_cargo`:
  - não pode ser nulo
  - deve pertencer ao domínio esperado:
    - `Diretor`
    - `Gerente`
    - `Coordenador`
    - `Supervisor`
    - `Analista`
    - `Especialista`
    - `Atendente`
    - `Vendedor`
    - `Operador`
- `senioridade_cargo`:
  - não pode ser nulo
  - deve pertencer ao domínio `{-, JR, PL, SR}`
- `lider_cargo`:
  - não pode ser nulo
  - deve pertencer ao domínio `{SIM, NAO}`
- `nivel_cargo`:
  - não pode ser nulo

### Proibição de colunas salariais em `d_cargos`

A aba `d_cargos` não pode conter colunas salariais ou regras de remuneração.

Campos proibidos em `d_cargos` incluem, mas não se limitam a:

- `salario_min`
- `salario_max`
- `min_salario_cargo`
- `max_salario_cargo`
- `salario_valor_provavel`
- `salario_valor_provavel_lojas_gg`
- `salario_max_lojas_gg`

Salários devem ser definidos exclusivamente em `param_salario_cargo`.

---

## 4. Validações de entrada — `d_lojas`

O arquivo `d_lojas.xlsx` deve existir no diretório de entrada da entrega_01_clusters.

A aba `d_lojas` deve existir em `d_lojas.xlsx`.

### Colunas obrigatórias

A aba deve conter:

- `id_loja`
- `nome_loja`
- `cidade_loja`
- `uf_loja`
- `id_regional`
- `nome_regional`
- `porte_loja`
- `loja_gg`

### Integridade mínima

- contagem de linhas deve ser maior que 0
- `id_loja`:
  - não pode ser nulo
  - deve ser único
- `nome_loja`:
  - não pode ser nulo
  - deve ser único
  - não pode conter espaços no início ou no fim
- `cidade_loja`:
  - não pode ser nula
  - não pode conter espaços no início ou no fim
- `uf_loja`:
  - não pode ser nula
- `id_regional`:
  - não pode ser nulo
- `nome_regional`:
  - não pode ser nulo
- `porte_loja`:
  - não pode ser nulo
  - deve pertencer ao domínio `{P, M, G, GG}`
- `loja_gg`:
  - não pode ser nulo
  - deve pertencer ao domínio `{SIM, NAO}`

### Consistência entre porte e loja GG

- se `loja_gg = SIM`, então `porte_loja` deve ser `GG`
- se `loja_gg = NAO`, então `porte_loja` deve ser diferente de `GG`

### Cobertura de lojas na base de colaboradores

Toda `estrutura_n5_colaborador` de registros com `local_colaborador = Lojas` deve existir em `d_lojas.nome_loja`.

Não é permitido inferir loja GG a partir de:

- nome da loja
- cidade
- UF
- regional
- quantidade de colaboradores
- qualquer outra variável não documentada

---

## 5. Validações de campos proibidos na entrada

A entrada não deve conter campos gerados ou intermediários da Entrega 02.

Campos proibidos na entrada incluem:

- `sexo_colaborador`
- `nome_colaborador`
- `dt_nascimento_colaborador`
- `dt_admissao_colaborador`
- `salario_base_colaborador`
- `salario_colaborador`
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
- qualquer outro campo de enriquecimento ou variável intermediária da Entrega 02

As colunas `porte_loja` e `loja_gg` são permitidas apenas no arquivo `d_lojas.xlsx`, não na aba `d_colaboradores`.

---

## 6. Validações de contagem e integridade da saída

- contagem total de registros da saída deve ser igual à contagem da entrada (`d_colaboradores`)
- nenhum registro pode ser criado
- nenhum registro pode ser removido
- `id_colaborador`:
  - deve ser não nulo
  - deve ser único
- deve existir correspondência 1:1 entre entrada e saída

---

## 7. Validações de propagação — estrutura preservada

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
- correção silenciosa de inconsistências da entrada

As colunas de `d_cargos` e `d_lojas` não devem ser propagadas automaticamente para a saída final.

---

## 8. Validações de domínio — `sexo_colaborador`

- todos os valores devem pertencer ao domínio `{M, F}`
- não pode haver valores nulos
- não pode haver valores fora do domínio
- a geração deve estar coerente com a tabela `param_sexo_colaborador`

---

## 9. Validações de domínio — `nome_colaborador`

Para cada registro:

- `nome_colaborador` não pode ser nulo
- deve conter pelo menos 2 partes separadas por espaço
- não pode conter apenas espaços ou strings vazias

---

## 10. Validação de estrutura do nome

Para cada `nome_colaborador`:

- a quantidade de partes deve ser:
  - 2
  - 3
  - 4
- a separação deve ser feita por espaço simples
- não pode haver espaços duplicados
- não pode haver espaço no início ou no fim

---

## 11. Validação de consistência com `param_estrutura_nome`

Para cada nome gerado:

- o padrão de montagem utilizado deve existir em `param_estrutura_nome`
- a quantidade de partes deve ser compatível com `qtd_partes_nome`
- a ordem dos tokens deve ser respeitada

---

## 12. Validação de origem dos tokens

Cada parte do nome deve ser validada contra as tabelas de origem.

### Primeiro nome (`PN`)

Deve existir em:

- `param_primeiro_nome_m`, se `sexo_colaborador = M`
- `param_primeiro_nome_f`, se `sexo_colaborador = F`

### Nome intermediário (`NI`)

Deve existir em:

- `param_nome_intermediario_m`, se `sexo_colaborador = M`
- `param_nome_intermediario_f`, se `sexo_colaborador = F`

### Sobrenome (`SB`)

Deve existir em:

- `param_sobrenome`

---

## 13. Validação de não repetição interna do nome

Para cada nome:

- não pode existir repetição exata entre partes do mesmo nome

Exemplos inválidos:

- João João Silva
- Maria Clara Clara Souza
- Pedro Silva Silva

---

## 14. Validações de domínio — `dt_nascimento_colaborador`

Para cada registro:

- `dt_nascimento_colaborador` não pode ser nulo
- deve ser uma data válida
- deve estar em formato consistente de data

---

## 15. Validações de consistência temporal — nascimento

Para cada registro:

- a data deve ser coerente com a `data_referencia` definida em `param_global`
- a idade implícita na data de nascimento deve ser válida
- a idade implícita não pode ser negativa
- a idade implícita deve estar dentro de um intervalo plausível entre 18 e 65 anos

---

## 16. Validação de coerência com perfil etário

Para cada registro:

1. identificar `cargo_colaborador`
2. buscar em `d_cargos`:
   - `lider_cargo`
   - `grupo_cargo`
3. localizar a linha correspondente em `param_idade_perfil`

Validar que:

- registros sem ruído etário respeitam o intervalo base do perfil
- registros com ruído etário respeitam o intervalo global de ruído

---

## 17. Validação da aplicação de ruído etário

A validação de ruído etário deve usar o trace interno `ruido_idade_aplicado`.

Dado `param_global.idade_perfil_ruido`:

- a proporção de registros com `ruido_idade_aplicado = SIM` deve ser compatível com o parâmetro
- não se deve exigir que todo caso com ruído gere idade fora da faixa base
- registros sem ruído devem respeitar a faixa etária base do perfil
- registros com ruído devem respeitar a faixa global de ruído

Observação:

- esta validação é estatística e não deve ser aplicada como equivalência exata linha a linha entre proporção esperada e proporção observada

---

## 18. Validações de domínio — `dt_admissao_colaborador`

Para cada registro:

- `dt_admissao_colaborador` não pode ser nulo
- deve ser uma data válida
- deve estar em formato consistente de data
- não pode ser maior que `param_global.data_referencia`
- não pode ser menor que `param_global.dt_admissao_minima_global`

---

## 19. Validação de consistência temporal — admissão

Para cada registro:

- `dt_admissao_colaborador` deve ser posterior a `dt_nascimento_colaborador`
- a idade na admissão deve ser maior ou igual a `param_global.idade_minima_admissao`
- a data de admissão deve respeitar o limite global de admissão
- a data de admissão deve ser coerente com a `data_referencia`

---

## 20. Validação de coerência com perfil de tempo de casa

Para cada registro:

1. identificar `cargo_colaborador`
2. buscar em `d_cargos`:
   - `lider_cargo`
   - `grupo_cargo`
3. localizar `perfil_tempo_casa` em `param_tempo_casa_perfil`
4. validar que o perfil existe em `param_tempo_casa_distribuicao`

A geração deve ser possível apenas quando houver mapeamento completo entre:

- `d_cargos`
- `param_tempo_casa_perfil`
- `param_tempo_casa_distribuicao`
- `param_tempo_casa_faixas`

---

## 21. Validações de domínio — `salario_base_colaborador`

Para cada registro:

- `salario_base_colaborador` não pode ser nulo
- deve ser numérico
- deve ser positivo
- deve representar salário mensal em reais
- não deve possuir centavos quando `param_global.salario_permitir_centavos = NAO`
- deve respeitar o arredondamento definido em `param_global.salario_arredondamento`

---

## 22. Validação de coerência salarial por cargo

Para cada registro:

1. identificar `cargo_colaborador`
2. localizar exatamente uma linha em `param_salario_cargo.cargo_colaborador`
3. obter:
   - `salario_min`
   - `salario_valor_provavel`
   - `salario_max`
   - `aplica_teto_loja_gg`
   - `salario_valor_provavel_lojas_gg`
   - `salario_max_lojas_gg`
4. determinar se a regra de teto GG é aplicável
5. validar os limites salariais aplicáveis

Regras:

- `salario_base_colaborador >= salario_min`
- se a regra GG não for aplicável:
  - `salario_base_colaborador <= salario_max`
- se a regra GG for aplicável:
  - `salario_base_colaborador <= salario_max_lojas_gg`

A validação de limite individual é obrigatória e deve falhar com erro se violada.

---

## 23. Validação da regra de teto salarial para lojas GG

A regra de teto GG só pode ser aplicada quando todas as condições abaixo forem verdadeiras:

- `param_global.salario_usar_teto_loja_gg = SIM`
- `param_salario_cargo.aplica_teto_loja_gg = SIM`
- `local_colaborador = Lojas`
- `estrutura_n5_colaborador` existe em `d_lojas.nome_loja`
- `d_lojas.loja_gg = SIM`

Se qualquer condição não for verdadeira:

- o salário deve respeitar `salario_max`
- não pode usar `salario_max_lojas_gg` como teto aplicável
- `salario_teto_gg_aplicado`, se rastreado internamente, deve ser `NAO`

Se todas as condições forem verdadeiras:

- o salário pode respeitar `salario_max_lojas_gg`
- `salario_teto_gg_aplicado`, se rastreado internamente, deve ser `SIM`

---

## 24. Validação estatística — salário

A distribuição observada de `salario_base_colaborador` não precisa reproduzir exatamente a distribuição log-normal teórica.

Validar como controle estatístico, preferencialmente com severidade de alerta:

- não há salários nulos
- não há salários fora dos limites aplicáveis
- há variação salarial dentro de cargos com múltiplos colaboradores, quando o tamanho amostral permitir
- a média salarial geral é maior ou igual à mediana geral, salvo variação amostral justificada

Observação:

- limites individuais de salário são validações obrigatórias de erro
- características globais da distribuição são validações estatísticas e não devem exigir fechamento exato

---

## 25. Validação de variáveis intermediárias

As seguintes variáveis não podem existir na saída final:

### Intermediárias de nascimento

- `idade_colaborador`
- `ruido_idade_aplicado`

### Intermediárias de admissão

- `perfil_tempo_casa`
- `faixa_tempo_casa`
- `tempo_casa`
- `tempo_casa_meses`
- `idade_admissao`
- `tentativas_sorteio_admissao`

### Intermediárias de salário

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

Elas podem existir apenas durante a execução do pipeline ou em estruturas internas de rastreabilidade.

---

## 26. Validação de reprodutibilidade

Para a mesma combinação de:

- entrada
- parametrização
- seed

o resultado deve ser idêntico.

Com alteração da seed:

- os valores probabilísticos podem mudar
- a estrutura da saída deve permanecer válida
- os domínios e limites obrigatórios devem continuar sendo respeitados

---

## 27. Validações do pipeline — etapas obrigatórias

Conforme blueprint, a entrega deve executar e deixar rastreável:

- leitura da base de colaboradores
- leitura da tabela de cargos
- leitura da base de lojas
- validação de entrada
- validação de `d_cargos`
- validação de `d_lojas`
- carregamento de parâmetros
- aplicação de seed
- geração de `sexo_colaborador`
- geração de `nome_colaborador`
- geração de `dt_nascimento_colaborador`
- geração de `dt_admissao_colaborador`
- geração de `salario_base_colaborador`
- validação final da saída

---

## 28. Validações de parâmetros — pré-execução

Antes da execução, todas as tabelas paramétricas devem ser validadas.

### `param_sexo_colaborador`

- exatamente 2 linhas
- soma das probabilidades = 1
- domínio válido (`M`, `F`)
- sem nulos
- sem duplicidade de `valor_sexo`

### `param_estrutura_nome`

- soma das probabilidades = 1
- padrões válidos
- `qtd_partes_nome` coerente com padrão
- sem nulos
- sem duplicidade de `id_estrutura_nome`

### Tabelas de nomes

Aplicável a:

- `param_primeiro_nome_m`
- `param_primeiro_nome_f`
- `param_nome_intermediario_m`
- `param_nome_intermediario_f`
- `param_sobrenome`

Validações:

- sem nulos
- sem duplicidade de `nome`
- soma das probabilidades = 1
- probabilidades devem estar entre 0 e 1

### `param_idade_perfil`

- não permitir nulos
- não permitir duplicidade da chave (`lider_cargo`, `grupo_cargo`)
- todas as combinações de `d_cargos` devem existir
- não permitir combinações extras
- validar:
  - `idade_min <= idade_moda <= idade_max`

### `param_global`

Validações gerais:

- não permitir chaves duplicadas
- não permitir parâmetros obrigatórios nulos
- `seed` deve ser inteiro
- `idade_perfil_ruido` deve estar entre 0 e 1
- `idade_perfil_distribuicao` deve ser válida
- `data_referencia` deve ser uma data válida
- `dt_admissao_minima_global` deve ser uma data válida
- `dt_admissao_minima_global <= data_referencia`
- `idade_minima_admissao` deve ser inteiro positivo
- `max_tentativas_sorteio_admissao` deve ser inteiro positivo
- `unidade_tempo_casa` deve ser válida

Validações salariais em `param_global`:

- `salario_campo_saida` deve ser `salario_base_colaborador`
- `salario_tipo` deve ser `BASE_FIXO_BRUTO`
- `salario_moeda` deve ser `BRL`
- `salario_unidade` deve ser `MENSAL`
- `salario_inclui_bonus` deve pertencer ao domínio `{SIM, NAO}`
- `salario_inclui_beneficios` deve pertencer ao domínio `{SIM, NAO}`
- `salario_inclui_encargos` deve pertencer ao domínio `{SIM, NAO}`
- `salario_distribuicao` deve ser `Lognormal`
- `salario_desvio_log_padrao` deve ser número positivo
- `salario_fator_valor_provavel` deve estar entre 0 e 1
- `salario_arredondamento` deve ser inteiro positivo
- `salario_permitir_centavos` deve pertencer ao domínio `{SIM, NAO}`
- `salario_respeitar_limites_cargo` deve pertencer ao domínio `{SIM, NAO}`
- `salario_usar_teto_loja_gg` deve pertencer ao domínio `{SIM, NAO}`

### `param_tempo_casa_perfil`

- não permitir nulos
- não permitir duplicidade da chave (`lider_cargo`, `grupo_cargo`)
- todas as combinações de `d_cargos` devem existir
- não permitir combinações extras
- todos os `perfil_tempo_casa` devem existir em `param_tempo_casa_distribuicao`

### `param_tempo_casa_faixas`

- não permitir nulos
- não permitir duplicidade de `faixa_tempo_casa`
- `meses_min <= meses_max`
- não permitir faixas sobrepostas
- não permitir lacunas entre faixas
- nenhuma faixa pode ultrapassar o limite máximo imposto por:
  - `data_referencia`
  - `dt_admissao_minima_global`

### `param_tempo_casa_distribuicao`

- não permitir nulos
- não permitir duplicidade da chave (`perfil_tempo_casa`, `faixa_tempo_casa`)
- todos os perfis de `param_tempo_casa_perfil` devem existir
- todas as faixas de `param_tempo_casa_faixas` devem existir para cada perfil
- soma das probabilidades por `perfil_tempo_casa` = 1
- probabilidades devem estar entre 0 e 1

### `param_tempo_casa_sorteio`

- `metodo_sorteio_dentro_faixa` deve ser válido
- `granularidade_sorteio` deve ser válida
- `permite_zero_meses` deve pertencer ao domínio `{SIM, NAO}`

### `param_admissao_validacoes`

- não permitir nulos
- não permitir duplicidade de `validacao`
- `obrigatoria` deve pertencer ao domínio `{SIM, NAO}`
- `severidade` deve pertencer ao domínio `{ERRO, ALERTA}`

### `param_saida_intermediarios`

- não permitir nulos
- não permitir duplicidade de `campo_intermediario`
- `materializar_saida` deve pertencer ao domínio `{SIM, NAO}`
- todos os campos intermediários definidos no blueprint devem estar contemplados

### `param_salario_cargo`

- não permitir nulos nas colunas obrigatórias:
  - `id_cargo`
  - `cargo_colaborador`
  - `grupo_cargo`
  - `senioridade_cargo`
  - `lider_cargo`
  - `nivel_cargo`
  - `salario_min`
  - `salario_valor_provavel`
  - `salario_max`
  - `aplica_teto_loja_gg`
- não permitir duplicidade de `cargo_colaborador`
- todos os cargos de `d_cargos.nome_cargo` devem existir em `param_salario_cargo.cargo_colaborador`
- não permitir cargos extras
- `id_cargo`, `grupo_cargo`, `senioridade_cargo`, `lider_cargo` e `nivel_cargo` devem ser consistentes com `d_cargos`
- `salario_min > 0`
- `salario_min <= salario_valor_provavel <= salario_max`
- `salario_valor_provavel` deve estar coerente com:

  `salario_min + param_global.salario_fator_valor_provavel * (salario_max - salario_min)`

- o resultado da regra de valor provável deve respeitar `param_global.salario_arredondamento`
- o arredondamento deve usar regra comercial
- `aplica_teto_loja_gg` deve pertencer ao domínio `{SIM, NAO}`

Se `aplica_teto_loja_gg = SIM`:

- `salario_valor_provavel_lojas_gg` não pode ser nulo
- `salario_max_lojas_gg` não pode ser nulo
- `salario_min <= salario_valor_provavel_lojas_gg <= salario_max_lojas_gg`
- `salario_max_lojas_gg >= salario_max`
- `salario_valor_provavel_lojas_gg` deve estar coerente com:

  `salario_min + param_global.salario_fator_valor_provavel * (salario_max_lojas_gg - salario_min)`

- o resultado da regra de valor provável GG deve respeitar `param_global.salario_arredondamento`
- o arredondamento deve usar regra comercial

Se `aplica_teto_loja_gg = NAO`:

- `salario_valor_provavel_lojas_gg` deve estar vazio
- `salario_max_lojas_gg` deve estar vazio

### `param_salario_validacoes`

- não permitir nulos
- não permitir duplicidade de `validacao`
- `obrigatoria` deve pertencer ao domínio `{SIM, NAO}`
- `severidade` deve pertencer ao domínio `{ERRO, ALERTA}`

---

## 29. Regra de falha obrigatória

Se qualquer validação de erro falhar:

- o pipeline deve parar imediatamente
- deve ser gerado erro explícito
- não é permitido:
  - ajuste automático
  - correção silenciosa
  - fallback não documentado

Validações estatísticas marcadas como alerta podem registrar aviso, mas não devem corrigir dados automaticamente.
