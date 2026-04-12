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
  7. validação final
  8. geração da saída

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