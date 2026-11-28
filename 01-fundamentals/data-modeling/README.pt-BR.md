# Modelagem Dimensional

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Um esquema estrela separa fatos (eventos mensuráveis) de dimensões (contexto de negócio). A granularidade define exatamente o que cada linha da tabela fato representa.

## Exemplo prático

Uma fato de vendas na granularidade item do pedido contém order_id, item_id, product_key, date_key, quantity e net_amount. Produto e data são dimensões.

## Limitações e riscos

Mudar a granularidade sem documentar causa contagens duplicadas. Dimensão lentamente mutável tipo 2 preserva atributos históricos com datas de vigência.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **modelagem dimensional** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
