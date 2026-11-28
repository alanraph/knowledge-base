# Desbalanceamento de Dados no Apache Spark

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Data skew ocorre quando poucas partições recebem registros ou trabalho desproporcionais, deixando executores ociosos enquanto tarefas lentas terminam.

## Exemplo prático

Inspecione duração das tarefas, shuffle read e tamanho das partições no Spark UI. Investigue chaves frequentes, nulas e joins desbalanceados.

## Limitações e riscos

Adaptive Query Execution pode dividir partições desbalanceadas. Salting distribui chaves frequentes, mas aumenta complexidade e volume. Broadcast do lado pequeno pode evitar shuffle.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **desbalanceamento de dados no apache spark** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
