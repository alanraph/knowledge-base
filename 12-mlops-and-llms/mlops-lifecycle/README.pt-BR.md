# Ciclo de Vida MLOps

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

MLOps conecta pipelines, rastreamento de experimentos, validação, implantação e monitoramento para reproduzir e operar modelos com segurança.

## Exemplo prático

Versione código, referências dos dados, parâmetros, métricas e artefatos. Defina critérios de promoção e procedimentos de rollback.

## Limitações e riscos

Drift dos dados não é igual à queda de desempenho. Monitore distribuições, qualidade das previsões quando houver rótulos, latência e custo.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **ciclo de vida mlops** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
