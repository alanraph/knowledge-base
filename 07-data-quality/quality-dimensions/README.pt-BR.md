# Dimensões de Qualidade de Dados

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Regras de qualidade devem estar ligadas a decisões e SLAs. Dimensões comuns incluem completude, validade, unicidade, consistência, pontualidade e acurácia.

## Exemplo prático

Para pagamentos, valide IDs não nulos, chaves únicas, valores não negativos e atualização dentro do limite acordado.

## Limitações e riscos

Contagem de linhas isolada é evidência fraca. Monitore desvios, isole registros inválidos, defina severidade e diferencie causas na origem de sintomas no destino.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **dimensões de qualidade de dados** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
