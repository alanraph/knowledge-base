# Batch versus Streaming

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Batch processa conjuntos finitos; streaming processa eventos continuamente ou em microlotes. A escolha depende de latência, custo e requisitos de correção.

## Exemplo prático

Um painel atualizado às 9h pode precisar só de batch. Alertas antifraude com latência de segundos podem justificar streaming com estado.

## Limitações e riscos

Tempo do evento difere do tempo de processamento. Atrasos, deduplicação, checkpoints, replay e backpressure precisam ser definidos antes de prometer baixa latência.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **batch versus streaming** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
