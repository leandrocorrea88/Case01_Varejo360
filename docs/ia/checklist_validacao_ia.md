# Checklist de Validação

Antes de finalizar qualquer resposta:

## Estrutura
- [ ] Resposta tem racional?
- [ ] Resposta tem execução?
- [ ] Resposta tem validação?

## Dados
- [ ] Total de registros confere (contra o escopo/contrato da entrega)?
- [ ] Integridade de chaves confere (nulos/duplicidades nas chaves relevantes e FKs quando aplicável)?
- [ ] Distribuição confere (quando exigida no blueprint/especificação/params, com tolerância explícita para floats)?
- [ ] Limites e regras de negócio conferem (quando declarados em blueprint/especificação/params)?
- [ ] Parâmetros respeitados (sem hardcode de probabilidades/limites/distribuições)?

## Pipeline
- [ ] Todas as etapas executadas?
- [ ] Nenhuma etapa foi ignorada?

## Saída
- [ ] Tabela final correta?
- [ ] Não é tabela intermediária?

Se qualquer item falhar:
→ resposta inválida