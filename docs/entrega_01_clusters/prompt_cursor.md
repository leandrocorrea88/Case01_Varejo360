# Prompt — Cursor (Implementação Entrega 01)

Implemente a entrega_01_clusters com base nos arquivos:

- docs/entrega_01_clusters/blueprint.md
- docs/entrega_01_clusters/especificacao_saida.md

---

## Regras obrigatórias

- Não alterar nenhuma regra dos documentos
- Não propor melhorias
- Não simplificar lógica
- Apenas implementar exatamente o que está descrito

---

## Estrutura esperada

- src/entrega_01_clusters/pipeline.py
- src/entrega_01_clusters/generator.py
- src/entrega_01_clusters/validations.py
- src/entrega_01_clusters/output_schema.py

---

## Requisitos técnicos

- usar parâmetros de data/params
- usar seed para reprodutibilidade
- garantir rastreabilidade das colunas:
  - cluster_inicial
  - cluster_antes_ruido
  - flag_ruido
  - cluster
- implementar validações explícitas

---

## Regra de ambiguidade

Se houver ambiguidade:
- escolher a solução mais simples possível
- documentar a decisão