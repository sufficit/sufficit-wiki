---
title: "Não recebo ou não consigo fazer chamadas"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-11-30
redirect_from:
  - /Sufficit/Telephony/problemas-com-chamadas.html
---

# Não recebo ou não consigo fazer chamadas

## Objetivo

Conferir os motivos mais comuns antes de abrir um chamado e, se o problema
continuar, enviar ao suporte as informações que permitem localizar a ligação.
Cada item aponta para a página que explica a regra.

## Não recebo chamadas

Confira na ordem:

1. **O ramal está disponível?** Com a presença em "Não perturbe" ou
   "Indisponível", as filas não oferecem chamadas ao ramal. Um "Não perturbe"
   ligado no próprio telefone ou aplicativo recusa as ofertas e aparece no
   painel como **DND?**. Veja [Presença do ramal e "Não perturbe"](presence.md).
2. **Há um aparelho conectado ao ramal?** Sem aparelho conectado, a fila não
   chama o ramal e uma ligação direta termina sem tocar. Veja
   [Conectar um aparelho ao ramal](registration.md). Se o aparelho for uma
   ONT Nokia ou Alcatel-Lucent que faz chamadas mas não recebe, veja
   [Ramal em ONT Nokia ou Alcatel-Lucent](ont.md).
3. **O fluxo de atendimento leva a ligação para o lugar certo?** Fora do
   horário de expediente ou num feriado, a ligação segue o destino configurado
   para esse caso, como um anúncio ou a caixa postal. Veja
   [Fluxo de atendimento: horários, feriados e URA](routing.md).
4. **A fila oferece ao ramal?** Confira se o ramal participa da fila e os
   tempos de toque e de espera. Veja
   [Filas: ramal ocupado, sem resposta e sem aparelho](queues.md).
5. **A ligação vem pelo WhatsApp?** Com mais de quatro aparelhos conectados ao
   número, parte das ligações toca só no celular. Veja
   [Chamadas recebidas pelo WhatsApp](../Gateway/WhatsApp/calls.md).
6. **É um 0800?** O número tem uma quantidade de chamadas simultâneas; acima
   dela, novas ligações não entram. Veja
   [Chamadas simultâneas no 0800](concurrency.md).

O ramal não tem correio de voz nem desvio próprios: ligação direta que não é
atendida termina. Para recados ou desvio, use o fluxo de atendimento (veja
[Ramal, caixa postal e siga-me](extensions.md)).

## Não consigo ligar

1. **O número está num formato aceito?**

   | Destino | Formatos aceitos |
   | --- | --- |
   | Fixo ou celular do mesmo DDD | Só o número: 8 dígitos (fixo) ou 9 dígitos (celular). O DDD da empresa é completado automaticamente. |
   | Fixo ou celular de outro DDD | DDD + número, ou 0 + DDD + número. |
   | Formato internacional | `+55` + DDD + número, ou `55` + DDD + número. |
   | 0800 | 0800 + 7 dígitos. |

   Não use código de operadora (por exemplo, 0 + código + DDD): a operadora é
   escolhida pelo serviço de saída contratado.

   **Só falha sem o DDD?** Se a empresa não tem número próprio, ou tem números de
   DDDs diferentes, o sistema pode não saber qual DDD completar e recusa a ligação.
   Disque com o DDD e peça ao suporte para cadastrar o DDD padrão da empresa.
2. **O serviço de saída tem canal e limite disponíveis?** Cada plano tem um
   número de ligações simultâneas e um limite de tentativas numa janela de 72
   horas. Veja [Limites dos planos de saída](Outbound/limits.md).
3. **O destino está incluído no plano?** Nos planos ilimitados, os destinos
   dependem da modalidade contratada (fixos ou móveis).
4. **Há saldo no tronco tarifado?** Ligações pelo tarifado dependem do saldo
   para chamadas (e do limite de créditos, quando houver). Veja
   [Saldo para chamadas](Outbound/balance.md).
5. **O ramal está conectado?** Se as ligações entre ramais também falham, o
   problema está no aparelho. Veja
   [Conectar um aparelho ao ramal](registration.md).
6. **Aparece "Bad Request" no MicroSIP?** Troque o transporte da conta para TCP.
   Veja [Configurar o ramal no MicroSIP](Softphone/microsip.md#se-algo-der-errado).

## Áudio mudo ou num sentido só

Se a ligação completa e um ou ambos os lados ficam sem som, faça o
[teste de eco com `*43`](echo.md) no mesmo aparelho e na mesma rede.
Se o eco funcionar e a falha ocorrer só em chamadas encaminhadas, veja
[como o áudio passa entre servidores de voz](servers.md#áudio-das-chamadas-encaminhadas).
O suporte também pode conferir os [ajustes de rede do ramal](servers.md#exceções).

## O que informar ao suporte

- O ramal e a empresa.
- O número que ligou ou foi discado, e o horário aproximado da tentativa.
- O que aconteceu: não tocou, deu ocupado, ouviu uma mensagem (qual), caiu ou
  ficou muda.
- Se acontece com todos os ramais ou só com um, e desde quando.

## Exemplo fictício

Na "Clínica Exemplo", o ramal 6002 não recebe as ligações da fila desde a
manhã. O painel mostra **DND?** no card do ramal: o "Não perturbe" do
aplicativo do computador estava ligado. A atendente desliga o "Não perturbe"
do aplicativo e passa a usar a disponibilidade da extensão Sufficit Phone, e as
ofertas da fila voltam.

## Fluxos relacionados

- [Presença do ramal e "Não perturbe"](presence.md)
- [Conectar um aparelho ao ramal](registration.md)
- [Fluxo de atendimento: horários, feriados e URA](routing.md)
- [Limites dos planos de saída](Outbound/limits.md)
- [Voltar ao índice de Telefonia](index.md)
