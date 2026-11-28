# Pipelines Idempotentes

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Um pipeline idempotente produz o mesmo resultado observável quando a mesma entrada lógica é processada várias vezes.

## Exemplo prático

Para agregados diários, grave em área temporária, valide e substitua ou faça merge da partição lógica quando o armazenamento suportar.

## Limitações e riscos

Processamento exatamente uma vez é propriedade ponta a ponta, não opção do agendador. Chaves estáveis, deduplicação e gravações atômicas precisam ser projetadas juntas.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **pipelines idempotentes** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
