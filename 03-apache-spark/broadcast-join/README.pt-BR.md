# Broadcast Joins

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Um broadcast hash join distribui o lado menor do join aos executores, evitando shuffle do conjunto maior. Spark pode escolhê-lo automaticamente ou por dica explícita.

## Exemplo prático

Use explain() para confirmar BroadcastHashJoin e meça memória e duração. Compare com sort-merge join em dados representativos.

## Limitações e riscos

Broadcast nem sempre é melhor: um broadcast grande pode esgotar memória ou exceder timeout. Meça o tamanho serializado antes de forçar a estratégia.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **broadcast joins** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
