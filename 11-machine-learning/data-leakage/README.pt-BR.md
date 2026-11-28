# Vazamento de Dados em Machine Learning

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Vazamento ocorre quando o treino utiliza informações indisponíveis no momento da previsão ou derivadas indevidamente do alvo.

## Exemplo prático

Em risco de crédito, uma variável registrada após a decisão não pode entrar no treino. Use separações temporais e ajuste preprocessamento apenas nos dados de treino.

## Limitações e riscos

Métricas offline excelentes podem esconder vazamento. Audite timestamps de disponibilidade, joins e target encoding.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **vazamento de dados em machine learning** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
