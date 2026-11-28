# Pipelines RAG

> Nota de estudo | Base de Engenharia de Dados | Última revisão: 2026-11

## Conceito central

Geração aumentada por recuperação busca trechos externos relevantes antes de gerar respostas, fundamentando a saída em uma base selecionada.

## Exemplo prático

Pipeline: ingerir documentos, limpar, dividir, gerar embeddings, indexar, recuperar, opcionalmente reranquear, gerar com fontes e avaliar.

## Limitações e riscos

Avalie recall da recuperação separadamente da fidelidade da resposta. Aplique controle de acesso na recuperação e trate textos recuperados como entrada não confiável.

## Como validar

1. Registre uma hipótese mensurável antes de alterar o sistema.
2. Capture uma linha de base (tempo, bytes lidos, falhas ou métricas do modelo).
3. Altere uma variável por vez e repita com entradas representativas.
4. Documente os resultados observados e as condições em que não se aplicam.

## Prática para entrevistas

- Explique **pipelines rag** em 90 segundos.
- Descreva uma falha realista e como investigá-la.
- Que evidência faria você escolher outra abordagem?

## Leituras adicionais

- Consulte a documentação oficial do mecanismo, serviço ou formato.
- Confirme hipóteses na versão executada em seu ambiente.

**Nota:** Os exemplos são didáticos e não contêm dados de produção ou de empregadores.
