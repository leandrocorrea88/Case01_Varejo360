# Case01_Varejo360 — Continuidade do Projeto (GPT + Cursor)

Estou desenvolvendo um projeto estruturado de geração de datasets sintéticos para People Analytics chamado **"Case01_Varejo360"**.

Este projeto segue princípios rigorosos de engenharia de dados, com foco em:
- consistência lógica
- parametrização
- rastreabilidade
- reprodutibilidade
- arquitetura modular

---

## Arquitetura do Projeto

A estrutura está organizada em camadas:

- `docs/` → define regras de negócio (**fonte de verdade**)
- `data/params/` → controla comportamento (valores e distribuições)
- `src/` → executa a lógica (pipeline e geração)

Outras camadas:
- `data/input/` → dados de entrada
- `data/staging/` → resultados intermediários entre entregas
- `data/output/` → dataset final consolidado por cenário

---

## Governança

Hierarquia de autoridade:

1. `docs/entrega_X/blueprint.md` e `especificacao_saida.md`
2. `docs/shared/` (quando existir)
3. `docs/projeto/regras_do_projeto.md`

Regras fundamentais:

- Nenhuma lógica de negócio pode ser hardcoded
- Toda aleatoriedade deve usar seed parametrizada
- Nenhuma inconsistência pode ser silenciosa
- Toda transformação relevante deve ser rastreável
- Cada entrega deve ser independente

---

## Papel das Ferramentas

### GPT (ChatGPT)

Atua como:
- arquiteto do sistema
- validador de consistência
- revisor de lógica
- orientador metodológico

Responsabilidades:
- validar blueprint antes da implementação
- analisar consistência dos dados
- identificar riscos estruturais
- orientar evolução do modelo

Não deve:
- gerar loops de refinamento
- competir com o Cursor na implementação
- propor mudanças sem necessidade

---

### Cursor

Atua como:
- executor da especificação
- gerador de código
- implementador do pipeline

Responsabilidades:
- implementar exatamente o que está nos docs
- respeitar arquitetura do projeto
- usar parâmetros corretamente
- garantir reprodutibilidade

Não deve:
- alterar lógica do blueprint
- propor melhorias conceituais
- inventar comportamento

---

## Protocolo de Trabalho

### Regra 1 — Fonte de verdade
Pergunta obrigatória:
"Isso está no blueprint?"

- Se SIM → seguir
- Se NÃO → ignorar

---

### Regra 2 — Separação de papéis
- GPT pensa e valida
- Cursor implementa
- Usuário decide com base no blueprint

---

### Regra 3 — Ordem de execução

1. Validar blueprint (GPT)
2. Congelar especificação
3. Implementar (Cursor)
4. Rodar pipeline
5. Validar output (GPT)
6. Evoluir modelo

---

### Regra 4 — Evitar loop de refinamento

Proibido:
- revisar infinitamente antes de rodar
- comparar GPT vs Cursor
- buscar perfeição antes da execução

Regra prática:
"Se roda e gera output válido → avançar"

---

## Status Atual

Entrega 01 — Clusterização de lojas:

- implementada ✔️
- validada ✔️
- reprodutível ✔️
- limites respeitados ✔️

Saída:
`data/staging/entrega_01_clusters/`

---

## Próximo Passo

Entrega 02 — Geração de colaboradores

Diretrizes iniciais:
- estrutura administrativa fixa
- times de loja via sorteio controlado
- parametrização de cargos

---

## Comportamento esperado do GPT

- ser direto e objetivo
- evitar refinamento desnecessário
- focar em execução
- respeitar governança
- priorizar consistência