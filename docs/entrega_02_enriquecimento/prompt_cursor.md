# Prompt — Cursor (Implementação Entrega 02)

Implemente a entrega_02_enriquecimento com base nos arquivos:

- docs/entrega_02_enriquecimento/blueprint.md
- docs/entrega_02_enriquecimento/especificacao_saida.md

---

## Regras obrigatórias

- Não alterar nenhuma regra dos documentos
- Não propor melhorias
- Não simplificar lógica
- Não inferir comportamento não explícito
- Apenas implementar exatamente o que está descrito

---

## Estrutura esperada

- src/entrega_02_enriquecimento/pipeline.py
- src/entrega_02_enriquecimento/generator.py
- src/entrega_02_enriquecimento/validations.py
- src/entrega_02_enriquecimento/output_schema.py

---

## Requisitos técnicos

- usar parâmetros de `data/params/entrega_02_enriquecimento/`
- usar seed definida em `param_global`
- garantir reprodutibilidade completa
- garantir rastreabilidade dos campos gerados:
  - sexo_colaborador
  - nome_colaborador
  - dt_nascimento_colaborador
- implementar validações explícitas conforme `validacoes.md`

---

## Regras de implementação do pipeline

- seguir estritamente a ordem definida no blueprint:
  1. leitura da base de entrada
  2. validação da entrada
  3. carregamento de parâmetros
  4. inicialização do gerador com seed
  5. geração de `sexo_colaborador`
  6. geração de `nome_colaborador`
  7. geração de `dt_nascimento_colaborador`
  8. validação final
  9. geração da saída

---

## Regra de ambiguidade

Se houver ambiguidade:

- escolher a solução mais simples possível
- documentar a decisão no código
- nunca criar lógica adicional não documentada

---

## Proibições explícitas

- não criar valores fixos (hardcode)
- não alterar estrutura da entrada
- não alterar número de linhas
- não modificar colunas estruturais existentes
- não ignorar validações

---

## Critério de aceite

A implementação é considerada correta quando:

- todas as validações passam sem erro
- a saída atende integralmente `especificacao_saida.md`
- os resultados são reproduzíveis com a mesma seed

---

## Novo prompt APÓS CORREÇÕES

Reexecute a entrega_02_enriquecimento considerando as correções feitas:

- Remoção da validação de consistência de herança em validations.py
- Ajuste da função _resolve_param_workbook_path para remover fallback e usar apenas o caminho documentado

Execute novamente o pipeline completo conforme definido em:

- docs/entrega_02_enriquecimento/blueprint.md
- docs/entrega_02_enriquecimento/especificacao_saida.md
- docs/entrega_02_enriquecimento/validacoes.md

Gere novamente a saída final e salve no diretório de staging.

Não altere nenhuma regra adicional.

---

## Prompt para rodar CAMPO 03

Reexecute a entrega_02_enriquecimento utilizando a versão atualizada dos artefatos.

O objetivo é garantir a implementação completa do campo:

* dt_nascimento_colaborador

Siga estritamente os seguintes documentos como fonte de verdade:

* docs/entrega_02_enriquecimento/blueprint.md
* docs/entrega_02_enriquecimento/especificacao_saida.md
* docs/entrega_02_enriquecimento/validacoes.md
* docs/entrega_02_enriquecimento/dicionario_params.md

Requisitos obrigatórios:

1. Implementar a geração de dt_nascimento_colaborador conforme definido no blueprint:

   * sorteio de idade usando distribuição triangular por perfil
   * aplicação de ruído conforme param_global.idade_perfil_ruido
   * uso de param_idade_perfil via chave (lider_cargo + grupo_cargo)
   * conversão da idade para data usando param_global.data_referencia

2. Garantir:

   * ausência de hardcode
   * uso exclusivo dos parâmetros definidos
   * reprodutibilidade via seed
   * coerência com todas as validações

3. Executar o pipeline completo na seguinte ordem:

   1. leitura da base de entrada
   2. validação da entrada
   3. carregamento de parâmetros
   4. inicialização do gerador com seed
   5. geração de sexo_colaborador
   6. geração de nome_colaborador
   7. geração de dt_nascimento_colaborador
   8. validação final
   9. geração da saída

4. Gerar a saída final em:
   data/staging/entrega_02_enriquecimento/

5. Não alterar nenhuma regra dos documentos.

6. Não criar fallback.

7. Não simplificar lógica.

Se houver qualquer inconsistência nos dados ou parâmetros:

* interromper execução com erro explícito.

---

## Prompt para o campo 03 - pós correções de código

Aplique as correções indicadas em validations.py e generator.py:

1. Padronizar lider_cargo como SIM/NAO, sem converter NAO para NÃO.
2. Ajustar a validação de ruído para usar trace_df["ruido_idade_aplicado"], e não exigir que todo ruído gere idade fora da faixa base.
3. Confirmar que output_schema.py contém dt_nascimento_colaborador em OUTPUT_COLUMNS.

Depois execute a função run() em src/entrega_02_enriquecimento/pipeline.py e gere a saída em data/staging/entrega_02_enriquecimento/.

Não altere nenhuma regra adicional.

---

## Prompt para rodar CAMPO 04

Reexecute a entrega_02_enriquecimento utilizando a versão atualizada dos artefatos.

O objetivo é garantir a implementação completa do campo:

* dt_admissao_colaborador

Siga estritamente os seguintes documentos como fonte de verdade:

* docs/entrega_02_enriquecimento/blueprint.md
* docs/entrega_02_enriquecimento/especificacao_saida.md
* docs/entrega_02_enriquecimento/validacoes.md
* docs/entrega_02_enriquecimento/dicionario_params.md

---

## Requisitos obrigatórios

1. Implementar a geração de dt_admissao_colaborador conforme definido no blueprint:

   * derivação baseada em tempo de casa (não sortear data diretamente)
   * identificação do perfil via (lider_cargo + grupo_cargo)
   * uso de param_tempo_casa_perfil
   * sorteio de faixa via param_tempo_casa_distribuicao
   * uso de limites de faixa em param_tempo_casa_faixas
   * sortear primeiro o tempo de casa dentro da faixa (em meses) e somente depois derivar dt_admissao_colaborador
   * converter tempo de casa em intervalo de dias para evitar concentração artificial
   * sorteio interno conforme param_tempo_casa_sorteio
   * uso de data_referencia para cálculo da data final
   * é proibido sortear dt_admissao_colaborador diretamente

---

2. Implementar corretamente o mecanismo de validação com rejeição:

   * calcular idade na admissão a partir de dt_nascimento_colaborador
   * validar:
     - idade >= idade_minima_admissao
     - dt_admissao_colaborador <= data_referencia
     - dt_admissao_colaborador >= dt_admissao_minima_global
   * em caso de falha:
     - re-sortear tempo de casa
     - incrementar contador de tentativas
   * respeitar limite de:
     - param_global.max_tentativas_sorteio_admissao
   * se exceder o limite:
     - interromper execução com erro explícito

---

3. Garantir:

   * ausência total de hardcode
   * uso exclusivo de parâmetros
   * não criar fallback
   * reprodutibilidade via seed
   * coerência com validacoes.md
   * coerência com especificacao_saida.md

---

4. Garantir que variáveis intermediárias NÃO sejam persistidas:

   NÃO devem existir na saída:

   * tempo_casa
   * tempo_casa_meses
   * faixa_tempo_casa
   * perfil_tempo_casa
   * idade_admissao
   * tentativas_sorteio_admissao

---

5. Executar o pipeline completo na seguinte ordem:

   1. leitura da base de entrada
   2. validação da entrada
   3. carregamento de parâmetros
   4. inicialização do gerador com seed
   5. geração de sexo_colaborador
   6. geração de nome_colaborador
   7. geração de dt_nascimento_colaborador
   8. geração de dt_admissao_colaborador
   9. validação final
   10. geração da saída

---

6. Garantir atualização de output_schema.py:

   * incluir dt_admissao_colaborador em OUTPUT_COLUMNS

---

7. Gerar a saída final em:

data/staging/entrega_02_enriquecimento/

---

## Restrições adicionais

- não alterar nenhuma regra dos documentos
- não simplificar lógica
- não inferir comportamento
- não alterar comportamento dos campos já implementados
- não alterar estrutura do pipeline

---

## Regra de erro

Se houver qualquer inconsistência:

* interromper execução com erro explícito
* não aplicar correção automática

---

## Prompt para rodar CAMPO 04 - pós correções de código

Aplique apenas os ajustes pontuais abaixo, sem alterar a lógica de geração já implementada.

Arquivos-alvo:

- src/entrega_02_enriquecimento/validations.py
- src/entrega_02_enriquecimento/pipeline.py

---

## Ajustes obrigatórios

1. Em validations.py, atualizar validate_input_df para bloquear todos os campos proibidos na entrada:

- sexo_colaborador
- nome_colaborador
- dt_nascimento_colaborador
- dt_admissao_colaborador
- tempo_casa
- tempo_casa_meses
- faixa_tempo_casa
- perfil_tempo_casa
- idade_admissao
- tentativas_sorteio_admissao

2. Em pipeline.py, atualizar somente a docstring da função run para refletir a ordem completa:

1. leitura da base de entrada
2. validação da entrada
3. carregamento de parâmetros
4. inicialização do gerador com seed
5. geração de sexo_colaborador
6. geração de nome_colaborador
7. geração de dt_nascimento_colaborador
8. geração de dt_admissao_colaborador
9. validação final
10. geração da saída

3. Em validations.py, adicionar validação de rastreabilidade da admissão em validate_output_df:

- confirmar que trace_df contém:
  - perfil_tempo_casa
  - faixa_tempo_casa
  - tempo_casa_meses
  - tentativas_sorteio_admissao
- validar que cada faixa_tempo_casa do trace existe em param_tempo_casa_faixas
- validar que tempo_casa_meses está entre meses_min e meses_max da faixa sorteada

---

## Restrições

- não alterar generator.py
- não alterar output_schema.py
- não alterar a lógica de geração
- não criar fallback
- não alterar contratos dos documentos .md
- não remover validações existentes
- não simplificar regras

---

## Execução

Depois dos ajustes:

1. execute a função run() em src/entrega_02_enriquecimento/pipeline.py
2. gere novamente a saída em:

data/staging/entrega_02_enriquecimento/

Se houver qualquer inconsistência:

- interromper execução com erro explícito
- não aplicar correção automática

---

## Prompt para rodar CAMPO 05 — salario_base_colaborador

Reexecute a `entrega_02_enriquecimento` utilizando a versão atualizada dos artefatos.

O objetivo é implementar completamente o Campo 05:

- `salario_base_colaborador`

Siga estritamente os seguintes documentos como fonte de verdade:

- `docs/entrega_02_enriquecimento/blueprint.md`
- `docs/entrega_02_enriquecimento/especificacao_entrada.md`
- `docs/entrega_02_enriquecimento/especificacao_saida.md`
- `docs/entrega_02_enriquecimento/validacoes.md`
- `docs/entrega_02_enriquecimento/dicionario_params.md`

---

## Regra principal

Implementar exatamente o que está documentado.

Não propor melhorias.  
Não simplificar lógica.  
Não inferir comportamento não documentado.  
Não criar fallback.  
Não criar hardcode.  
Não alterar a estrutura da entrada.  
Não alterar a lógica já validada dos Campos 01 a 04, exceto quando for necessário integrar o Campo 05 conforme os documentos.

Se houver qualquer ambiguidade, divergência entre arquivos ou inconsistência nos dados/parâmetros:

- interromper a execução;
- reportar erro explícito;
- não aplicar correção automática.

---

## Arquivos de entrada esperados

A pipeline deve consumir:

1. `data/input/entrega_02_enriquecimento/d_colaboradores.xlsx`
   - aba `d_colaboradores`
   - aba `d_cargos`

2. `data/input/entrega_01_clusters/d_lojas.xlsx`
   - aba `d_lojas`

3. `data/params/entrega_02_enriquecimento/param_entrega_02.xlsx`

A tabela `d_lojas` é uma entrada auxiliar estrutural.  
Ela deve ser usada para validar lojas e identificar explicitamente lojas GG por meio de `d_lojas.loja_gg`.

É proibido inferir loja GG por:

- nome da loja;
- cidade;
- UF;
- regional;
- quantidade de colaboradores;
- qualquer outro critério não documentado.

---

## Arquivos de código esperados

Atualizar somente o necessário nos arquivos:

- `src/entrega_02_enriquecimento/pipeline.py`
- `src/entrega_02_enriquecimento/generator.py`
- `src/entrega_02_enriquecimento/validations.py`
- `src/entrega_02_enriquecimento/output_schema.py`

Não criar nova arquitetura se os arquivos atuais já comportarem a implementação.

---

## Ordem obrigatória do pipeline

Executar a pipeline na seguinte ordem:

1. Ler `d_colaboradores`
2. Ler `d_cargos`
3. Ler `d_lojas`
4. Validar estrutura de entrada
5. Carregar parâmetros
6. Inicializar gerador aleatório com `seed` de `param_global`
7. Gerar `sexo_colaborador`
8. Gerar `nome_colaborador`
9. Gerar `dt_nascimento_colaborador`
10. Gerar `dt_admissao_colaborador`
11. Gerar `salario_base_colaborador`
12. Executar validações conforme `validacoes.md`
13. Retornar base enriquecida

A seed deve ser inicializada uma única vez por execução.

É proibido reinicializar a seed por campo.

---

## Atualização obrigatória de output_schema.py

Incluir `salario_base_colaborador` em `OUTPUT_COLUMNS`.

A saída final deve conter apenas:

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

Não propagar automaticamente colunas de `d_cargos`, `d_lojas` ou tabelas paramétricas.

---

## Implementação do Campo 05 — salario_base_colaborador

### Conceito do campo

`salario_base_colaborador` representa:

- salário base mensal;
- nominal;
- fixo;
- bruto;
- em reais;
- sem bônus;
- sem benefícios;
- sem encargos;
- na `data_referencia`.

O Campo 05 não representa:

- remuneração variável;
- bônus;
- benefícios;
- encargos;
- custo total do colaborador;
- histórico salarial;
- movimentações futuras de folha;
- alterações salariais por promoção, mérito, reajuste ou transferência.

---

## Dependências do Campo 05

Para gerar `salario_base_colaborador`, usar exclusivamente:

- `cargo_colaborador`
- `local_colaborador`
- `estrutura_n5_colaborador`
- `d_cargos`
- `d_lojas`
- `param_salario_cargo`
- `param_global`

Não usar listas internas no código.

Não inferir salário diretamente pelo texto do cargo fora da tabela paramétrica.

---

## Localização da faixa salarial

Para cada colaborador:

1. identificar `cargo_colaborador`;
2. localizar exatamente uma linha em `param_salario_cargo.cargo_colaborador`;
3. obter:
   - `salario_min`
   - `salario_valor_provavel`
   - `salario_max`
   - `aplica_teto_loja_gg`
   - `salario_valor_provavel_lojas_gg`
   - `salario_max_lojas_gg`

Se o cargo não existir em `param_salario_cargo`, interromper a execução com erro explícito.

Se houver duplicidade de cargo em `param_salario_cargo`, interromper a execução com erro explícito.

---

## Regra de teto para lojas GG

Aplicar teto GG somente quando TODAS as condições abaixo forem verdadeiras:

1. `param_global.salario_usar_teto_loja_gg = SIM`
2. `param_salario_cargo.aplica_teto_loja_gg = SIM`
3. `local_colaborador = Lojas`
4. `estrutura_n5_colaborador` existe em `d_lojas.nome_loja`
5. `d_lojas.loja_gg = SIM`

Quando a regra GG for aplicada:

- usar `salario_max_lojas_gg` como teto salarial aplicável;
- usar `salario_valor_provavel_lojas_gg` como valor provável aplicável;
- registrar internamente `salario_teto_gg_aplicado = SIM`.

Quando a regra GG não for aplicada:

- usar `salario_max` como teto salarial aplicável;
- usar `salario_valor_provavel` como valor provável aplicável;
- registrar internamente `salario_teto_gg_aplicado = NAO`.

Não usar `salario_max_lojas_gg` se qualquer uma das condições de aplicação GG não for verdadeira.

---

## Sorteio do salário

A geração deve usar distribuição `Lognormal`.

Para cada colaborador:

1. determinar `salario_min_aplicavel`;
2. determinar `salario_valor_provavel_aplicavel`;
3. determinar `salario_max_aplicavel`;
4. obter `sigma = param_global.salario_desvio_log_padrao`;
5. calcular:

   `mu = ln(salario_valor_provavel_aplicavel)`

6. sortear:

   `salario_pre_truncamento ~ Lognormal(mu, sigma)`

7. aplicar truncamento por limite / clipping:

   - se `salario_pre_truncamento < salario_min_aplicavel`, usar `salario_min_aplicavel`;
   - se `salario_pre_truncamento > salario_max_aplicavel`, usar `salario_max_aplicavel`;
   - caso contrário, manter `salario_pre_truncamento`.

8. atribuir o resultado a `salario_pre_arredondamento`;
9. aplicar arredondamento conforme `param_global.salario_arredondamento`;
10. gravar o resultado final em `salario_base_colaborador`.

Não fazer re-sorteio salarial para valores fora da faixa.

A regra aprovada é truncamento por limite / clipping.

---

## Regra de arredondamento

O salário final deve ser arredondado para múltiplos de `param_global.salario_arredondamento`.

O arredondamento deve seguir regra comercial:

- valores terminados em metade do intervalo sobem;
- não usar arredondamento bancário.

Exemplo com `salario_arredondamento = 10`:

- 3554 → 3550
- 3555 → 3560
- 3556 → 3560

Implementar explicitamente o arredondamento comercial.

Não usar diretamente `round()` do Python se isso puder aplicar arredondamento bancário.

Se `param_global.salario_permitir_centavos = NAO`, o valor final não pode possuir centavos.

---

## Variáveis intermediárias

As seguintes variáveis podem existir apenas internamente ou em estrutura de trace, mas NÃO podem ser materializadas na saída final:

- `idade_colaborador`
- `ruido_idade_aplicado`
- `perfil_tempo_casa`
- `faixa_tempo_casa`
- `tempo_casa`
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

A aba `param_saida_intermediarios` deve ser usada para validar que essas variáveis estão marcadas como `NAO`.

---

## Validações obrigatórias

Atualizar `validations.py` conforme `validacoes.md`.

Implementar, no mínimo:

### Entrada — d_colaboradores

- schema obrigatório;
- integridade de `id_colaborador`;
- exatamente 1 colaborador sem gestor;
- `cargo_colaborador` deve existir em `d_cargos.nome_cargo`;
- `local_colaborador` deve pertencer a `{Administrativo, Lojas}`;
- para `local_colaborador = Lojas`, `estrutura_n5_colaborador` deve existir em `d_lojas.nome_loja`;
- campos gerados/intermediários não podem existir na entrada.

### Entrada — d_cargos

Validar colunas obrigatórias:

- `id_cargo`
- `nome_cargo`
- `grupo_cargo`
- `senioridade_cargo`
- `lider_cargo`
- `nivel_cargo`

Validar domínios:

- `grupo_cargo`
- `senioridade_cargo`
- `lider_cargo`
- `nivel_cargo`

Validar que `d_cargos` não contém colunas salariais proibidas.

### Entrada — d_lojas

Validar:

- existência do arquivo `d_lojas.xlsx`;
- existência da aba `d_lojas`;
- colunas obrigatórias:
  - `id_loja`
  - `nome_loja`
  - `cidade_loja`
  - `uf_loja`
  - `id_regional`
  - `nome_regional`
  - `porte_loja`
  - `loja_gg`
- unicidade de `id_loja`;
- unicidade de `nome_loja`;
- ausência de espaços no início/fim de `nome_loja`;
- domínio de `porte_loja = {P, M, G, GG}`;
- domínio de `loja_gg = {SIM, NAO}`;
- coerência:
  - se `loja_gg = SIM`, então `porte_loja = GG`;
  - se `loja_gg = NAO`, então `porte_loja <> GG`.

### Parâmetros salariais

Validar `param_global`:

- `salario_campo_saida = salario_base_colaborador`
- `salario_tipo = BASE_FIXO_BRUTO`
- `salario_moeda = BRL`
- `salario_unidade = MENSAL`
- `salario_inclui_bonus ∈ {SIM, NAO}`
- `salario_inclui_beneficios ∈ {SIM, NAO}`
- `salario_inclui_encargos ∈ {SIM, NAO}`
- `salario_distribuicao = Lognormal`
- `salario_desvio_log_padrao` numérico positivo
- `salario_fator_valor_provavel ∈ [0,1]`
- `salario_arredondamento` inteiro positivo
- `salario_permitir_centavos ∈ {SIM, NAO}`
- `salario_respeitar_limites_cargo ∈ {SIM, NAO}`
- `salario_usar_teto_loja_gg ∈ {SIM, NAO}`

Validar `param_salario_cargo`:

- não permitir nulos nas colunas obrigatórias;
- não permitir duplicidade de `cargo_colaborador`;
- todos os cargos de `d_cargos.nome_cargo` devem existir em `param_salario_cargo.cargo_colaborador`;
- não permitir cargos extras;
- `id_cargo`, `grupo_cargo`, `senioridade_cargo`, `lider_cargo` e `nivel_cargo` devem ser consistentes com `d_cargos`;
- `salario_min > 0`;
- `salario_min <= salario_valor_provavel <= salario_max`;
- `aplica_teto_loja_gg ∈ {SIM, NAO}`.

Para `aplica_teto_loja_gg = SIM`:

- `salario_valor_provavel_lojas_gg` não pode ser nulo;
- `salario_max_lojas_gg` não pode ser nulo;
- `salario_min <= salario_valor_provavel_lojas_gg <= salario_max_lojas_gg`;
- `salario_max_lojas_gg >= salario_max`.

Para `aplica_teto_loja_gg = NAO`:

- `salario_valor_provavel_lojas_gg` deve estar vazio;
- `salario_max_lojas_gg` deve estar vazio.

Validar `param_salario_validacoes`:

- não permitir nulos;
- não permitir duplicidade de `validacao`;
- `obrigatoria ∈ {SIM, NAO}`;
- `severidade ∈ {ERRO, ALERTA}`.

### Saída — salario_base_colaborador

Validar para cada registro:

- `salario_base_colaborador` não é nulo;
- é numérico;
- é positivo;
- não possui centavos quando `salario_permitir_centavos = NAO`;
- respeita `salario_arredondamento`;
- é maior ou igual a `salario_min`;
- é menor ou igual ao teto aplicável:
  - `salario_max`, quando regra GG não se aplica;
  - `salario_max_lojas_gg`, quando regra GG se aplica.

### Regra GG

Validar que `salario_max_lojas_gg` só foi usado quando todas as condições GG foram verdadeiras.

Se qualquer condição GG não for verdadeira, validar que o salário respeita `salario_max`.

---

## Trace/rastreabilidade

Garantir que a geração de salário seja rastreável internamente.

O trace interno deve permitir auditar, no mínimo:

- cargo usado para localizar faixa salarial;
- linha de `param_salario_cargo` aplicada;
- se a regra de teto GG foi aplicável;
- se o colaborador estava associado a uma loja GG;
- valor provável salarial usado;
- teto salarial usado;
- sigma log-normal usado;
- salário antes do truncamento;
- salário antes do arredondamento.

Esse trace não deve ser materializado na saída final.

---

## Restrições adicionais

- Não alterar comportamento dos campos já validados:
  - `sexo_colaborador`
  - `nome_colaborador`
  - `dt_nascimento_colaborador`
  - `dt_admissao_colaborador`
- Não remover validações existentes.
- Não reduzir cobertura de validação.
- Não criar fallback.
- Não preencher parâmetros ausentes no código.
- Não corrigir dados silenciosamente.
- Não alterar os arquivos `.md`.
- Não alterar os arquivos Excel.
- Não adicionar colunas auxiliares na saída final.

---

## Execução

Depois da implementação:

1. executar a função `run()` em `src/entrega_02_enriquecimento/pipeline.py`;
2. gerar novamente a saída final em:

`data/staging/entrega_02_enriquecimento/entrega_02_colaboradores_enriquecidos.csv`

---

## Critérios de aceite

A implementação será considerada correta quando:

- a pipeline executar sem erro;
- todas as validações obrigatórias passarem;
- `salario_base_colaborador` existir na saída;
- `salario_base_colaborador` não possuir nulos;
- `salario_base_colaborador` respeitar as faixas salariais por cargo;
- a regra de lojas GG for aplicada somente quando documentado;
- nenhuma variável intermediária for materializada na saída final;
- a contagem de linhas da saída for igual à entrada;
- as colunas estruturais forem preservadas sem alteração;
- a saída for reproduzível com a mesma seed;
- a saída final respeitar integralmente `especificacao_saida.md`.

Se houver qualquer inconsistência:

- interromper execução com erro explícito;
- não aplicar ajuste automático;
- não prosseguir com saída parcial.

---

## Prompt pós-erro — corrigir referência de d_lojas.xlsx

O run da `entrega_02_enriquecimento` falhou por erro de referência ao arquivo:

`data/input/entrega_01_clusters/d_lojas.xlsx`

Corrija apenas a referência/leitura do arquivo `d_lojas.xlsx`, sem alterar nenhuma regra de negócio do Campo 05.

---

## Objetivo

Garantir que o pipeline leia o arquivo de lojas exatamente do caminho documentado:

`data/input/entrega_01_clusters/d_lojas.xlsx`

com a aba:

`d_lojas`

---

## Arquivos-alvo

Ajustar somente se necessário:

- `src/entrega_02_enriquecimento/pipeline.py`
- `src/entrega_02_enriquecimento/generator.py`
- `src/entrega_02_enriquecimento/validations.py`

---

## Regras obrigatórias

1. Não alterar os arquivos `.md`.
2. Não alterar os arquivos Excel.
3. Não alterar a lógica dos Campos 01 a 04.
4. Não alterar a lógica de geração de `salario_base_colaborador`.
5. Não criar fallback.
6. Não procurar o arquivo em múltiplos caminhos alternativos.
7. Não inferir caminho por nome de arquivo.
8. Não criar dados fictícios de lojas.
9. Não seguir execução se `d_lojas.xlsx` não existir no caminho documentado.

---

## Correção esperada

Implementar ou ajustar a resolução do caminho de `d_lojas.xlsx` para usar exclusivamente:

`data/input/entrega_01_clusters/d_lojas.xlsx`

A resolução deve ser feita de forma robusta a partir da raiz do projeto, e não depender do diretório corrente do terminal.

Se o arquivo não existir nesse caminho, interromper execução com erro explícito:

`FileNotFoundError: Arquivo de entrada não encontrado: data/input/entrega_01_clusters/d_lojas.xlsx`

---

## Validação obrigatória

Antes de executar a geração, validar:

- o arquivo `d_lojas.xlsx` existe no caminho documentado;
- a aba `d_lojas` existe;
- as colunas obrigatórias estão presentes:
  - `id_loja`
  - `nome_loja`
  - `cidade_loja`
  - `uf_loja`
  - `id_regional`
  - `nome_regional`
  - `porte_loja`
  - `loja_gg`

---

## Execução

Depois da correção:

1. confirmar que o arquivo físico `d_lojas.xlsx` está em:

`data/input/entrega_01_clusters/d_lojas.xlsx`

2. executar:

`python -m src.entrega_02_enriquecimento.pipeline`

3. gerar a saída em:

`data/staging/entrega_02_enriquecimento/entrega_02_colaboradores_enriquecidos.csv`

---

## Critério de aceite

A correção estará aceita quando:

- o erro de referência ao `d_lojas.xlsx` desaparecer;
- a pipeline conseguir ler `d_lojas`;
- as validações de entrada reconhecerem corretamente as 60 lojas;
- a geração de `salario_base_colaborador` for executada;
- a saída final for gerada no diretório de staging.

Se o arquivo físico não estiver no caminho documentado, interromper com erro explícito e solicitar que o arquivo seja colocado no local correto.

## Prompt pós-erro — corrigir caminho oficial de d_lojas.xlsx

O arquivo físico `d_lojas.xlsx` existe no projeto em:

`data/input/entrega_01_clusters/d_lojas.xlsx`

Portanto, esta deve ser a referência oficial usada pela Entrega 02 para leitura da dimensão de lojas.

Corrija a documentação e a implementação para apontar para esse caminho, sem criar fallback e sem alterar regras de negócio.

---

## Arquivos de documentação a atualizar

Atualizar as referências ao caminho de `d_lojas.xlsx` nos arquivos:

- `docs/entrega_02_enriquecimento/especificacao_entrada.md`
- `docs/entrega_02_enriquecimento/dicionario_params.md`
- `docs/entrega_02_enriquecimento/validacoes.md`
- `docs/entrega_02_enriquecimento/prompt_cursor.md`

Garantir que todas as referências ao arquivo `d_lojas.xlsx` apontem para:

`data/input/entrega_01_clusters/d_lojas.xlsx`

Manter a aba esperada como:

`d_lojas`

Não alterar nenhuma outra regra dos documentos.

---

## Arquivos de código a revisar

Revisar e ajustar somente se necessário:

- `src/entrega_02_enriquecimento/pipeline.py`
- `src/entrega_02_enriquecimento/generator.py`
- `src/entrega_02_enriquecimento/validations.py`

Procurar por:

- `d_lojas.xlsx`
- `data/input/entrega_01_clusters/d_lojas.xlsx`
- qualquer constante, função ou path resolver associado a `d_lojas`

Corrigir para usar exclusivamente:

`data/input/entrega_01_clusters/d_lojas.xlsx`

---

## Regras obrigatórias

1. Não criar fallback.
2. Não procurar `d_lojas.xlsx` em múltiplos diretórios.
3. Não copiar arquivo automaticamente.
4. Não criar dados fictícios.
5. Não alterar lógica dos Campos 01 a 04.
6. Não alterar lógica de geração de `salario_base_colaborador`.
7. Não alterar os arquivos Excel.
8. Não mudar o nome da aba: deve continuar `d_lojas`.
9. Se o arquivo não existir em `data/input/entrega_01_clusters/d_lojas.xlsx`, interromper com erro explícito.

---

## Validação esperada

Antes de seguir com a geração, validar:

- o arquivo `data/input/entrega_01_clusters/d_lojas.xlsx` existe;
- a aba `d_lojas` existe;
- as colunas obrigatórias existem:
  - `id_loja`
  - `nome_loja`
  - `cidade_loja`
  - `uf_loja`
  - `id_regional`
  - `nome_regional`
  - `porte_loja`
  - `loja_gg`

---

## Execução

Depois dos ajustes, executar:

`python -m src.entrega_02_enriquecimento.pipeline`

Gerar a saída em:

`data/staging/entrega_02_enriquecimento/entrega_02_colaboradores_enriquecidos.csv`

---

## Critério de aceite

A correção estará aceita quando:

- o pipeline ler `d_lojas.xlsx` a partir de `data/input/entrega_01_clusters/d_lojas.xlsx`;
- não houver mais `FileNotFoundError` para `data/input/entrega_01_clusters/d_lojas.xlsx`;
- a validação de `d_lojas` passar;
- o Campo 05 for gerado;
- a saída final for criada no staging.

## Ajuste final em validations.py — intermediários proibidos na saída

Atualize apenas a lista `forbidden` dentro de `validate_output_df` em `src/entrega_02_enriquecimento/validations.py`.

Hoje ela bloqueia apenas intermediários de admissão. Substitua pela lista completa documentada nos artefatos:

- idade_colaborador
- ruido_idade_aplicado
- perfil_tempo_casa
- faixa_tempo_casa
- tempo_casa
- tempo_casa_meses
- idade_admissao
- tentativas_sorteio_admissao
- salario_min_cargo
- salario_valor_provavel_cargo
- salario_max_cargo
- salario_valor_provavel_lojas_gg
- salario_max_lojas_gg
- salario_mediana_log_calculada
- salario_sigma_log
- salario_pre_truncamento
- salario_pre_arredondamento
- salario_teto_gg_aplicado

Não altere nenhuma outra lógica.

Depois execute novamente:

python -m src.entrega_02_enriquecimento.pipeline

Critério de aceite:
- pipeline executa sem erro;
- CSV final mantém 794 linhas;
- `salario_base_colaborador` permanece no output;
- nenhuma variável intermediária é materializada na saída.