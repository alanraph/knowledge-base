# Particionamento no Athena

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Particionamento reduz dados lidos quando consultas filtram colunas de partição. Formato, tamanho dos arquivos e leitura seletiva de colunas também importam.

## Exemplo prático

Prefira Parquet e partições alinhadas aos filtros comuns, como event_date. Compare bytes lidos e planos de consulta antes e depois.

## Limitações e riscos

Partições granulares demais geram sobrecarga de metadados e arquivos pequenos. Partition projection pode simplificar layouts previsíveis.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **particionamento no athena** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
