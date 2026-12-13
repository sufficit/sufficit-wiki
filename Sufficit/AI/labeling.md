---
title: "Rotulagem para aprendizado"
namespace: Sufficit.AI
area: Sufficit AI
revised: 2026-12-04
revision_note: "Primeira pergunta rotulada: se uma mensagem merece virar memória."
redirect_from:
  - /Sufficit/AI/rotulagem-de-aprendizado.html
---

# Rotulagem para aprendizado

## Objetivo

O Sufficit AI usa modelos próprios para decisões rápidas, como decidir se uma mensagem merece virar memória. Esses modelos melhoram quando alguém confere as decisões deles. A **fila de rotulagem** guarda cada decisão por um tempo curto, para que uma pessoa ou um agente diga qual era a resposta certa. Cada rótulo vira exemplo para treinar e avaliar o modelo.

## Disponibilidade

Disponível desde 04/12/2026, somente pela API do Sufficit AI, sem tela. A primeira decisão na fila é a da triagem de memória. Outras decisões podem entrar depois.

## Como funciona

- Cada item mostra o que o modelo leu, a pergunta feita e a resposta que ele deu.
- Quem tem acesso ao contexto do item pode rotulá-lo: uma pessoa ou um agente do Genius.
- **Um item sem rótulo é apagado 24 horas depois de entrar**, sem deixar rastro. A fila não guarda o que ninguém conferiu.
- Um item rotulado não expira e passa a fazer parte do treino.

## O que conta como memória

A pergunta é: **esta mensagem traz algo que um assistente deveria lembrar em conversas futuras?**

| Merece virar memória | Não merece |
| --- | --- |
| Uma preferência: "Prefiro receber relatórios em PDF." | Uma pergunta: "Quanto custa o plano básico?" |
| Uma decisão ou regra: "Nunca ligue para cliente depois das 18 h." | Um pedido pontual: "Analise os arquivos anexados." |
| Um fato estável: "O financeiro da Empresa Exemplo fecha o mês no dia 25." | O andamento de agora: "Estou terminando o relatório." |
| Uma correção: "Não é o Carlos que cuida disso, é a Ana." | Uma confirmação: "Ok", "obrigada", "pode fazer". |

Os exemplos são fictícios. Na dúvida, vale a pergunta: um assistente precisaria saber disso daqui a um mês?

## Privacidade

Os itens contêm mensagens reais. Eles só são lidos e rotulados pela API, por quem tem acesso ao contexto, e não são copiados para fora dela.

## Para agentes

Os agentes do Genius seguem a skill [`sufficit-ai-labeling`](https://github.com/sufficit/sufficit-ai-skills/tree/main/skills/sufficit/sufficit-ai-labeling), que detalha a API, o passo a passo, os casos difíceis e o relatório.

## Fluxos relacionados

- [Privacidade de memórias](memory.md) — como as memórias ficam guardadas.

[Voltar ao índice Sufficit AI](index.md).
