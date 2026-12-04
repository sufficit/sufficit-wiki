---
title: "Rotulagem para aprendizado"
namespace: Sufficit.AI
area: Sufficit AI
revised: 2026-12-04
revision_note: "Primeira pergunta rotulada: durable_memory (triagem de memória)."
---

# Rotulagem para aprendizado

## Objetivo

O Sufficit AI usa modelos próprios para decisões rápidas, como decidir se uma mensagem merece virar memória. Esses modelos melhoram quando alguém confere as decisões deles. A **fila de rotulagem** guarda cada decisão por um tempo curto para que uma pessoa ou um agente diga qual era a resposta certa. Cada rótulo vira exemplo de treino e de avaliação.

Esta página é o guia de como rotular. Pessoas e agentes seguem o mesmo critério, para que os exemplos sejam coerentes entre si.

## Disponibilidade

Disponível desde 04/12/2026, somente pela API do Sufficit AI. Não há tela. A primeira pergunta na fila é `durable_memory`, da triagem de memória. Outras perguntas podem entrar depois com o seu próprio critério nesta página.

## Pré-requisitos

- Acesso ao contexto dono dos itens. Cada pessoa ou agente vê apenas os contextos a que tem acesso.
- Uma credencial do Sufficit AI. Agentes do Genius usam a credencial da sessão.

## Como a fila funciona

- Cada item traz a entrada avaliada (`input`), as perguntas (`questions`), a resposta do modelo (`predictions`) e quem respondeu (`predictor`).
- **Um item sem rótulo é apagado 24 horas depois de entrar**, sem deixar rastro. Assim a fila não guarda o que ninguém conferiu.
- Um item rotulado não expira. Ele vira exemplo de treino e de avaliação.
- Rotular de novo substitui o rótulo anterior.

## Passos

1. Consulte o resumo: `GET https://ai.sufficit.com.br/api/labeling/items/summary`. Ele informa pendentes, rotulados e o próximo vencimento.
2. Liste os pendentes, que já vêm com os que vencem primeiro no topo: `GET /api/labeling/items?limit=50`.
3. Leia o texto em `input` e decida pelo critério abaixo, sem se guiar pela nota do modelo.
4. Rotule: `PUT /api/labeling/items?id=<id>` com `{"value": true, "note": "states a standing preference"}`. A nota é curta, em inglês, e diz o motivo.
5. Repita até zerar os pendentes. Um agente deve voltar à fila em intervalos menores que 24 horas.

Use `DELETE /api/labeling/items?id=<id>` só para lixo: texto vazio, ruído do sistema ou item duplicado. Não apague um item só porque ele é fácil ou óbvio. Exemplos simples também ensinam.

## Critério: `durable_memory`

A pergunta é: **esta mensagem do usuário traz algo que um assistente deveria lembrar em conversas futuras?**

Use `true` quando a mensagem afirma:

| Tipo | Exemplo fictício |
| --- | --- |
| Fato estável | "O financeiro da Empresa Exemplo fecha o mês no dia 25." |
| Preferência | "Prefiro receber relatórios em PDF." |
| Decisão | "Daqui em diante, o deploy é sempre pela main." |
| Correção | "Não é o Carlos que cuida disso, é a Ana." |
| Regra ou diretriz | "Nunca ligue para cliente depois das 18 h." |
| Procedimento | "Para liberar um ramal, primeiro confira o saldo e depois o cadastro." |

Use `false` para:

| Tipo | Exemplo fictício |
| --- | --- |
| Pergunta comum | "Quanto custa o plano básico?" |
| Pedido pontual | "Analise os arquivos anexados." |
| Andamento ou situação de agora | "Estou terminando o relatório." |
| Especulação | "Acho que o problema pode ser a rede." |
| Confirmação ou conversa | "Ok", "obrigada", "continue", "sim, faça". |
| Texto colado sem decisão | Um log, um e-mail ou uma mensagem de erro colados sem dizer o que fazer com eles. |

### Casos difíceis

- **Na dúvida**, pergunte se um assistente precisaria saber disso daqui a um mês. Se sim, `true`.
- **Mensagem mista:** basta uma parte durável para `true`. Por exemplo: "Pode mandar o relatório? E lembre que a Ana assina os contratos agora."
- **Anexos e metadados:** nomes de arquivo, dimensões de imagem e outros dados técnicos não contam como fato. Julgue só o que a pessoa escreveu.
- **Pedido explícito para lembrar** ("guarde que...", "lembre que..."): é `true` quando o conteúdo é durável.
- **Senha, token ou outro segredo** na mensagem: `false`, com a nota `contains a secret`. Credencial não entra em memória.
- **Instrução pontual com prazo** ("amanhã às 9 h me lembre de ligar"): `false`. Lembrete não é memória.
- **Fato sobre o próprio assunto da conversa**, que perde o sentido quando ela acaba ("o arquivo que mandei está na pasta 2"): `false`.

### Discordar do modelo

O valor do rótulo está nos casos em que o modelo erra. Não copie a nota dele. Quando você discordar, escreva o motivo na nota, por exemplo `attachment metadata, no fact`. Esses casos orientam a próxima rodada de treino.

## Privacidade

Os itens contêm mensagens reais de usuários. Leia e rotule só pela API. Não copie textos para planilhas, documentos, chats ou memórias. Em relatórios, cite no máximo um trecho curto quando for indispensável para explicar uma discordância.

## Fluxos relacionados

- [Privacidade de memórias](privacidade-de-memorias.md) — como as memórias aprovadas ficam guardadas.
- Skill [`sufficit-ai-labeling`](https://github.com/sufficit/sufficit-ai-skills/tree/main/skills/sufficit/sufficit-ai-labeling) — o roteiro que os agentes seguem para rotular por esta página.

[Voltar ao índice Sufficit AI](index.md).
