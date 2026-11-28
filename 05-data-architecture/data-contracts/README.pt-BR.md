# Contratos de Dados

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Um contrato de dados explicita expectativas entre produtores e consumidores: esquema, semântica, responsáveis, atualização, qualidade e política de mudanças.

## Exemplo prático

Para pedidos, defina order_id como único e não nulo, status como enumeração e SLA de atualização mensurável.

## Limitações e riscos

Checagem de esquema não é contrato completo. Inclua significado de negócio, versionamento, compatibilidade, escalonamento e responsável pelo monitoramento.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **contratos de dados** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
