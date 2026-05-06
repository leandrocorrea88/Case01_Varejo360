# Especificação de Entrada — Entrega 02 — Enriquecimento da Estrutura de Colaboradores

## Artefatos

### Arquivo 1 — Estrutura de colaboradores e cargos

- **Caminho:** `data/input/entrega_02_enriquecimento/d_colaboradores.xlsx`
- **Abas:**
  - `d_colaboradores`
  - `d_cargos`

### Arquivo 2 — Cadastro de lojas

- **Caminho:** `data/input/entrega_01_clusters/d_lojas.xlsx`
- **Abas:**
  - `d_lojas`

---

## Propósito

A Entrega 02 é um enriquecimento probabilístico de uma base de colaboradores **já estruturada**.

A pipeline desta entrega consome:

- a estrutura de colaboradores;
- a tabela mestre de cargos;
- o cadastro mestre de lojas;
- o workbook de parâmetros da entrega.

A pipeline aplica a lógica definida no blueprint e gera uma nova base enriquecida conforme `docs/entrega_02_enriquecimento/especificacao_saida.md`.

O cadastro de lojas é utilizado como dimensão auxiliar para validação das lojas associadas aos colaboradores alocados em lojas e para identificação explícita de lojas GG, quando aplicável à geração de salário base.

A entrada não deve conter os campos probabilísticos gerados pela Entrega 02.

---

## Arquivo `d_colaboradores.xlsx`

## Aba `d_colaboradores`

### Objetivo

Representar a estrutura organizacional completa de colaboradores, incluindo:

- hierarquia (N1 a N5);
- relação gestor → subordinado;
- vínculo com cargos;
- identificação do local de atuação.

---

### Colunas obrigatórias

| coluna | tipo esperado | regras |
|--------|----------------|--------|
| `id_colaborador` | inteiro ou texto estável | não nulo; **único** por linha (chave do colaborador) |
| `id_gestor_colaborador` | inteiro ou texto | pode ser nulo apenas para o topo (CEO); deve referenciar um `id_colaborador` válido |
| `cargo_colaborador` | texto | não nulo; deve existir em `d_cargos.nome_cargo` |
| `local_colaborador` | texto | não nulo; domínio esperado `{Administrativo, Lojas}` |
| `estrutura_n1_colaborador` | texto | não nulo |
| `estrutura_n2_colaborador` | texto | não nulo |
| `estrutura_n3_colaborador` | texto | não nulo |
| `estrutura_n4_colaborador` | texto | pode ser nulo dependendo do nível |
| `estrutura_n5_colaborador` | texto | para colaboradores com `local_colaborador = Lojas`, deve ser não nulo e existir em `d_lojas.nome_loja`; para colaboradores com `local_colaborador = Administrativo`, pode ser nulo dependendo da estrutura |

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
- `local_colaborador`:
  - não pode ser nulo
  - deve pertencer ao domínio `{Administrativo, Lojas}`
- `estrutura_n5_colaborador`:
  - para `local_colaborador = Lojas`, deve ser preenchido
  - para `local_colaborador = Lojas`, deve existir em `d_lojas.nome_loja`
- estrutura hierárquica:
  - não pode haver “salto de nível” (ex: N3 preenchido sem N2)

---

## Aba `d_cargos`

### Objetivo

Tabela mestre de cargos utilizada para:

- classificação organizacional;
- definição de liderança;
- definição de grupo de cargo;
- definição de senioridade explícita, quando aplicável;
- definição de nível funcional/hierárquico do cargo;
- base para parametrizações da Entrega 02.

A aba `d_cargos` representa atributos estruturais do cargo. Ela não deve conter faixas salariais, valores de salário ou regras de remuneração.

---

### Colunas obrigatórias

| coluna | tipo esperado | regras |
|--------|----------------|--------|
| `id_cargo` | inteiro ou texto estável | não nulo; **único** |
| `nome_cargo` | texto | não nulo; **único** |
| `grupo_cargo` | texto | não nulo; deve estar coberto pelas tabelas paramétricas da entrega |
| `senioridade_cargo` | texto | não nulo; domínio esperado `{-, JR, PL, SR}` |
| `lider_cargo` | texto | não nulo; domínio `{SIM, NAO}` |
| `nivel_cargo` | texto | não nulo; classificação hierárquica/funcional do cargo |

---

### Domínio esperado de `grupo_cargo`

O campo `grupo_cargo` representa o agrupamento funcional/hierárquico do cargo, e não o local de atuação.

Domínio esperado:

- `Diretor`
- `Gerente`
- `Coordenador`
- `Supervisor`
- `Analista`
- `Especialista`
- `Atendente`
- `Vendedor`
- `Operador`

---

### Domínio esperado de `senioridade_cargo`

Domínio esperado:

- `-`
- `JR`
- `PL`
- `SR`

A senioridade deve ser informada explicitamente na aba `d_cargos`. Não é permitido inferir senioridade a partir do texto de `nome_cargo` ou `cargo_colaborador`.

---

### Domínio esperado de `nivel_cargo`

Domínio esperado:

- `01.Diretores`
- `02.Gerentes`
- `03.Coord/Supv`
- `03.Consult/Espec`
- `04.Equipe Adm`
- `05.Operacional`

---

### Regras de integridade mínima

- contagem de linhas \(> 0\)
- `id_cargo`:
  - sem nulos
  - sem duplicidade
- `nome_cargo`:
  - sem nulos
  - sem duplicidade
- `lider_cargo`:
  - não nulo
  - valores permitidos: `SIM` ou `NAO`
- `grupo_cargo`:
  - não nulo
  - deve pertencer ao domínio esperado
- `senioridade_cargo`:
  - não nulo
  - deve pertencer ao domínio esperado
- `nivel_cargo`:
  - não nulo
  - deve pertencer ao domínio esperado
- todo `cargo_colaborador` da aba `d_colaboradores` deve existir em `d_cargos.nome_cargo`
- toda combinação de `lider_cargo` + `grupo_cargo` presente em `d_cargos` deve existir nas tabelas paramétricas aplicáveis
- todo cargo utilizado em `d_colaboradores` deve possuir cobertura nas parametrizações aplicáveis da entrega

---

## Arquivo `d_lojas.xlsx`

## Aba `d_lojas`

### Objetivo

Tabela mestre de lojas utilizada para:

- validar lojas associadas aos colaboradores alocados em lojas;
- identificar cidade, UF e regional;
- identificar porte da loja;
- identificar explicitamente se a loja é GG para aplicação de regras salariais específicas.

A aba `d_lojas` representa atributos estruturais das lojas. Ela não deve conter faixas salariais, valores de salário ou regras probabilísticas de remuneração.

---

### Colunas obrigatórias

| coluna | tipo esperado | regras |
|--------|----------------|--------|
| `id_loja` | inteiro ou texto estável | não nulo; **único** |
| `nome_loja` | texto | não nulo; **único**; deve corresponder a `estrutura_n5_colaborador` para colaboradores de loja |
| `cidade_loja` | texto | não nulo |
| `uf_loja` | texto | não nulo |
| `id_regional` | inteiro ou texto estável | não nulo |
| `nome_regional` | texto | não nulo |
| `porte_loja` | texto | não nulo; domínio `{P, M, G, GG}` |
| `loja_gg` | texto | não nulo; domínio `{SIM, NAO}` |

---

### Domínio esperado de `porte_loja`

Domínio esperado:

- `P`
- `M`
- `G`
- `GG`

---

### Regras de integridade mínima

- contagem de linhas \(> 0\)
- `id_loja`:
  - sem nulos
  - sem duplicidade
- `nome_loja`:
  - sem nulos
  - sem duplicidade
  - não pode conter espaços no início ou no fim
- `porte_loja`:
  - não nulo
  - deve pertencer ao domínio `{P, M, G, GG}`
- `loja_gg`:
  - não nulo
  - deve pertencer ao domínio `{SIM, NAO}`
- toda loja presente em `d_colaboradores.estrutura_n5_colaborador` para colaboradores com `local_colaborador = Lojas` deve existir em `d_lojas.nome_loja`
- `loja_gg = SIM` deve ser coerente com `porte_loja = GG`
- `loja_gg = NAO` deve ser coerente com `porte_loja` diferente de `GG`

---

## Proibições

### Proibições na aba `d_colaboradores`

Não deve existir na aba `d_colaboradores` nenhum dos seguintes campos:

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
- `salario_min`
- `salario_valor_provavel`
- `salario_max`
- `salario_valor_provavel_lojas_gg`
- `salario_max_lojas_gg`
- `salario_pre_truncamento`
- `salario_pre_arredondamento`
- `salario_teto_gg_aplicado`
- `porte_loja`
- `loja_gg`
- qualquer outro campo de enriquecimento gerado ou derivado pela Entrega 02

As colunas `porte_loja` e `loja_gg` são permitidas apenas no arquivo `d_lojas.xlsx`, não na aba `d_colaboradores`.

---

### Proibições na aba `d_cargos`

A aba `d_cargos` não deve conter campos salariais ou regras probabilísticas de remuneração.

Não deve existir na aba `d_cargos` nenhum dos seguintes campos:

- `salario_base_colaborador`
- `salario_colaborador`
- `salario_min`
- `salario_valor_provavel`
- `salario_max`
- `salario_valor_provavel_lojas_gg`
- `salario_max_lojas_gg`
- `min_salario_cargo`
- `max_salario_cargo`
- qualquer outro campo de remuneração gerado, parametrizado ou derivado pela Entrega 02

---

## Integração entre arquivos e abas

### Relação colaboradores → cargos

- `d_colaboradores.cargo_colaborador` → `d_cargos.nome_cargo`
- cardinalidade esperada:
  - muitos colaboradores → 1 cargo

---

### Relação colaboradores → lojas

Aplicável apenas a colaboradores com `local_colaborador = Lojas`:

- `d_colaboradores.estrutura_n5_colaborador` → `d_lojas.nome_loja`
- cardinalidade esperada:
  - muitos colaboradores → 1 loja

---

### Relação cargos → parâmetros salariais

Para o Campo 05 — `salario_base_colaborador`:

- `d_cargos.nome_cargo` → `param_salario_cargo.cargo_colaborador`

Todo cargo presente em `d_cargos` e utilizado em `d_colaboradores` deve possuir exatamente uma linha correspondente em `param_salario_cargo`.

---

## Uso de `d_cargos` nas parametrizações

A aba `d_cargos` fornece os atributos estruturais necessários para o enriquecimento probabilístico.

Nesta entrega:

- `lider_cargo` + `grupo_cargo` são usados para definição do perfil etário via `param_idade_perfil`
- `lider_cargo` + `grupo_cargo` são usados para definição do perfil de tempo de casa via `param_tempo_casa_perfil`
- `nome_cargo` é usado como chave natural para validação de cobertura salarial em `param_salario_cargo`
- `id_cargo`, `grupo_cargo`, `senioridade_cargo`, `lider_cargo` e `nivel_cargo` podem ser usados para validação de consistência entre `d_cargos` e `param_salario_cargo`

Nenhum perfil deve ser inferido diretamente a partir do texto de `cargo_colaborador`, exceto quando o próprio cargo for usado como chave natural explícita de uma tabela paramétrica.

---

## Uso de `d_lojas` nas parametrizações

A aba `d_lojas` fornece atributos estruturais das lojas.

Nesta entrega:

- `nome_loja` é usado para validar a existência das lojas associadas aos colaboradores de loja
- `loja_gg` é usado para determinar se a regra de teto salarial de lojas GG deve ser aplicada
- `porte_loja` é usado como atributo estrutural de loja e deve ser coerente com `loja_gg`

A classificação de loja GG deve vir exclusivamente de `d_lojas.loja_gg`.

Não é permitido inferir porte ou loja GG a partir do nome da loja, cidade, UF, regional ou quantidade de colaboradores.

---

## Propagação para a saída

- todas as colunas de `d_colaboradores` devem ser mantidas **sem alteração**
- nenhuma linha pode ser removida ou criada
- os campos de enriquecimento serão **acrescentados**, não substituídos
- as colunas de `d_cargos` e `d_lojas` são usadas apenas para validação e geração dos campos probabilísticos
- as colunas de `d_cargos` e `d_lojas` não devem ser propagadas automaticamente para a saída final

---

## Observação importante

Esta entrega **não altera a estrutura organizacional**.

Ela apenas:

- consome a estrutura existente;
- consome dimensões auxiliares de cargos e lojas;
- adiciona novos atributos probabilísticos.

Qualquer inconsistência estrutural na entrada deve:

→ interromper a execução com erro explícito  
→ nunca ser corrigida silenciosamente pelo pipeline
