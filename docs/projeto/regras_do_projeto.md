# Regras do Projeto — Dataset Sintético de People Analytics

---

## 1. Objetivo do projeto

Este projeto tem como finalidade construir datasets sintéticos para fins educacionais em People Analytics.

Os dados gerados devem ser:
- consistentes
- reprodutíveis
- parametrizados
- auditáveis

O objetivo NÃO é simular perfeitamente a realidade, mas sim gerar dados coerentes o suficiente para análise e aprendizado.

---

## 2. Princípios fundamentais

### 2.1 Parametrização obrigatória
Toda lógica deve ser controlada por parâmetros externos.

É proibido:
- hardcodar probabilidades
- hardcodar limites
- hardcodar regras de distribuição

Os parâmetros devem estar em:
- data/params/

**Limite (o que não precisa ser parâmetro):** detalhes puramente técnicos de implementação (estrutura de pastas fixa do repositório, formato de leitura/escrita de arquivos, bibliotecas) desde que não codifiquem regra de negócio. Tudo que altere contagens, probabilidades, limites, distribuições ou regras de consistência do dataset pertence a `data/params/` (ou ao blueprint da entrega, quando for convenção daquele case).

---

### 2.2 Reprodutibilidade
Toda execução deve ser reproduzível.

Isso implica:
- uso de seed controlada
- mesma entrada + mesmos parâmetros = mesmo resultado

---

### 2.3 Modularidade por entrega
O projeto é estruturado em entregas independentes.

Cada entrega:
- consome dados anteriores (staging)
- aplica sua própria lógica
- gera nova tabela

**Independência:** cada entrega tem pipeline e validações próprios; pode ler apenas **artefatos** já materializados em `data/staging/` ou `data/input/` (contrato explícito: colunas e significado documentados na especificação de saída da entrega anterior ou no blueprint).

**Lógica implícita (proibida):** assumir comportamento não documentado de outro módulo, depender de ordem de execução não declarada ou de detalhes internos de implementação de outra entrega.

---

### 2.4 Pipeline determinístico + probabilístico
O projeto combina dois tipos de lógica:

- determinística → regras estruturais
- probabilística → sorteios controlados

**Explícito significa:** no código, etapas determinísticas e etapas que consomem RNG devem estar separadas de forma identificável (funções/módulos ou ordem documentada no blueprint); nos dados, quando couber, colunas ou registros de auditoria que permitam distinguir resultado estrutural de resultado amostrado.

---

## 3. Arquitetura de dados

### 3.1 Camadas de dados

#### Input
Dados de origem do case:
- data/input/

#### Params
Parâmetros do modelo:
- data/params/

#### Staging
Resultados intermediários:
- data/staging/

#### Output
Dataset final do case:
- data/output/

---

### 3.2 Regra de ouro

- Input NÃO pode ser alterado
- Params NÃO podem ser sobrescritos automaticamente
- Staging pode ser sobrescrito por execução
- Output deve ser versionado por cenário

**Cenário:** combinação nomeável de entrada + conjunto de parâmetros usado na execução (ex.: subpasta sob `data/output/` derivada do identificador do cenário em `data/params/`, ou convenção equivalente descrita no blueprint). Dois runs com o mesmo cenário devem ser comparáveis; cenários diferentes não sobrescrevem o mesmo artefato final.

**Convenção recomendada (mínimo):**
- `data/output/<cenario_id>/...`
- `<cenario_id>` deve ser informado via parâmetro (ex.: em um arquivo de params do cenário) ou convenção definida no blueprint da entrega.

---

## 4. Estrutura das entregas

Cada entrega deve possuir:

- blueprint (docs)
- especificação de saída (docs)
- validações (código)
- pipeline próprio (src)

Formato padrão:
- src/entrega_X/
- docs/entrega_X/
- data/params/entrega_X/

---

## 5. Regras de consistência

### 5.1 Validação obrigatória

Nenhuma entrega é considerada concluída sem validação explícita.

Cada bloco deve validar:

- contagem total
- distribuição (quando aplicável)
- limites
- integridade de chaves

**“Quando aplicável” (distribuição e limites):** o blueprint ou a especificação de saída da entrega declara quais distribuições e quais limites numéricos/de domínio são exigidos; o validador cobre tudo o que estiver declarado. O que não estiver declarado não é obrigatório além de integridade e contagens coerentes com o escopo da entrega.

**Evidência mínima (ao concluir ou falhar):**
- total de registros do artefato final
- distribuição relevante (quando declarada como exigida) e comparação com o esperado (limites/targets)
- checagens de integridade (nulos/duplicidades em chaves e integridade referencial quando aplicável)

---

### 5.2 Proibição de inconsistência silenciosa

Se houver erro:
- a execução deve parar
- o erro deve ser explícito

É proibido:
- ajustar valores automaticamente sem regra definida
- ignorar inconsistências

---

### 5.3 Integridade entre tabelas

As tabelas devem manter consistência entre si:

- funcionários devem pertencer a uma loja válida
- eventos devem referenciar funcionários existentes
- datas devem ser coerentes com a linha do tempo

---

## 6. Estrutura das tabelas

### 6.1 Tipos de tabela

O projeto utiliza:

- `d_` → dimensões (ex: d_lojas, d_funcionarios)
- `f_` → fatos/eventos (ex: f_ferias, f_licencas, f_ponto)

---

### 6.2 Padrões obrigatórios

- nomes de colunas em snake_case
- datas com prefixo `dt_`
- IDs com prefixo `id_`
- chaves estrangeiras explícitas: colunas com prefixo `id_` (ou nome acordado na entrega) apontando para a dimensão referenciada; integridade referencial conferida nas validações. Não é obrigatório declarar FK no banco de dados se o projeto for baseado em arquivos — basta o contrato na tabela e a checagem no código.

---

## 7. Rastreamento de transformações

**Transformação relevante:** altera classificação, pertencimento a grupos, valores usados em regras de negócio ou chaves de junção; ou aplica ruído/recategorização que possa ser auditada. Transformações puramente mecânicas (parse de data, renomeação estável 1:1 sem impacto semântico) podem omitir colunas de rastro, salvo se o blueprint exigir.

Quando for relevante, deve ser possível rastrear:

- estado inicial
- estado intermediário
- estado final

Exemplo:
- cluster_inicial
- cluster_antes_ruido
- cluster

---

## 8. Regras de aleatoriedade

- toda aleatoriedade deve usar seed
- a seed deve vir de parâmetro
- a aleatoriedade deve ser controlada (não livre)

**Controlada:** além da seed em parâmetro, todo sorteio passa por parâmetros (distribuições, limites, taxas); não usar fontes não determinísticas fora do fluxo do pipeline (ex.: hora do sistema como seed implícita). Sub-seeds derivadas de uma seed-mãe por etapa são permitidas desde que o resultado permaneça reprodutível com a mesma entrada.

---

## 9. Separação de responsabilidades

### Código (src)
Executa a lógica

### Parâmetros (data/params)
Controlam o comportamento

### Documentação (docs)
Define a regra de negócio

Nenhuma dessas camadas deve assumir o papel da outra.

---

## 10. Governança do projeto

### 10.1 Fonte de verdade

- regras → docs/
- execução → src/
- parâmetros → data/params/

**Ordem de prevalência em conflito de documentação:**
1. `docs/entrega_X/blueprint.md` e `docs/entrega_X/especificacao_saida.md` da entrega em questão
2. `docs/shared/` (ex.: arquitetura do dataset), quando existir
3. `docs/projeto/regras_do_projeto.md`

**Documentação vs parâmetros:** o blueprint e a especificação definem regras de negócio e o contrato da saída; os arquivos em `data/params/` definem valores e opções de execução. Se um texto em `docs/` fixar um valor que deveria ser tunável, prevalece o documento quanto à regra — e o conjunto de parâmetros deve ser alinhado (ou a chave removida em favor do fixo), nunca alterar o comportamento documentado em silêncio.

---

### 10.2 Alterações no projeto

Toda alteração deve:

- respeitar a estrutura existente
- não quebrar entregas anteriores
- manter compatibilidade com parâmetros: novos campos opcionais em YAML/JSON de params com default documentado; não remover chaves usadas por entregas já concluídas sem migração ou versão explícita do schema de parâmetros no blueprint.

---

## 11. Critério de conclusão de uma entrega

Uma entrega só é considerada finalizada se:

- segue o blueprint
- respeita os parâmetros
- passou por validação completa
- gera output consistente
- pode ser reproduzida

---

## 12. Proibições gerais

É proibido:

- gerar dados sem validação
- apresentar resultados sem conferência
- misturar lógica de entregas diferentes
- alterar dados de input
- ignorar parâmetros

---

## 13. Objetivo final do dataset

O dataset final deve permitir:

- análise de indicadores de People Analytics
- exploração de relações entre eventos de RH
- construção de narrativas de negócio
- uso em ferramentas como Power BI, SQL e Python

---

## 14. Filosofia do projeto

Este projeto prioriza:

- consistência > complexidade
- clareza > sofisticação
- controle > aleatoriedade livre
- método > improviso

---