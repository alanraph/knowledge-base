# Funções de Janela SQL

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Funções de janela calculam valores entre linhas relacionadas sem agrupá-las em uma só linha. PARTITION BY define grupos e ORDER BY define a sequência.

## Exemplo prático

ROW_NUMBER seleciona o último evento por cliente; LAG compara medidas atual e anterior; SUM OVER cria acumulados.

## Limitações e riscos

Defina critério de desempate determinístico para ROW_NUMBER. A janela ROWS pode ter semântica diferente de RANGE quando existem valores repetidos.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **funções de janela sql** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
