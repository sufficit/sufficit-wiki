---
title: "Código de verificação do WhatsApp por ligação"
namespace: Sufficit.Gateway.WhatsApp
area: Telefonia
revised: 2026-11-30
revision_note: "Motivos reunidos da documentação da Meta para a API oficial do WhatsApp Business, de guias de provedores e da experiência do suporte; a Meta não informa a causa em cada caso."
---

# Código de verificação do WhatsApp por ligação

## Objetivo

Ativar o WhatsApp ou o WhatsApp Business em um número da Sufficit que não recebe
SMS, como um 0800 ou uma linha fixa, recebendo o código de verificação por uma
ligação da Meta.

## Disponibilidade

Funciona em qualquer número da Sufficit que receba ligações. A ligação vem da
Meta, empresa responsável pelo WhatsApp. A Sufficit não envia o código, não sabe
quando ele será enviado e não pode reenviá-lo.

## Pré-requisitos

- A ligação recebida no número precisa tocar em um ramal, uma fila ou um celular
  em que alguém possa atender e anotar o código. Um destino com menu de teclas
  (URA) ou uma mensagem gravada impede que o código seja ouvido. Se o número
  hoje vai para um menu, peça ao suporte que o direcione temporariamente a um
  ramal.
- O ramal escolhido precisa estar registrado, ou seja, ligado e conectado à central.
- Use o aplicativo oficial do WhatsApp ou do WhatsApp Business, atualizado, em um
  aparelho comum.

## Passos

1. Combine com o suporte em qual ramal a ligação vai tocar e aguarde a
   confirmação de que o número já foi direcionado.
2. No aplicativo, informe o número com o DDI e o DDD e, quando a opção aparecer,
   escolha receber o código por ligação.
3. Atenda no ramal combinado e anote o código ditado pela ligação.
4. Digite o código no aplicativo.
5. Avise o suporte para que o número volte ao destino anterior, se for o caso.

## Quando a ligação não chega

Primeiro o suporte confere o histórico de chamadas do número no horário em que
você pediu o código.

- **A ligação chegou à central:** o histórico mostra para onde ela foi e se foi
  atendida. O suporte corrige o destino e você pede o código de novo.
- **Nenhuma ligação chegou à central:** a Meta não ligou, ou a ligação foi barrada
  antes de chegar, por exemplo porque o número não aceita ligações
  internacionais. O problema não está no ramal.

A Meta pode mostrar que vai ligar e não fazer a ligação, ou a ligação pode não
completar. Os motivos conhecidos são:

| Motivo | O que fazer |
| --- | --- |
| Falha no fornecedor de telefonia que a própria Meta usa para ligar. | Tentar mais tarde; costuma ser passageira. |
| Muitos pedidos seguidos: a Meta aumenta o tempo de espera a cada novo pedido. Na API oficial do WhatsApp Business, o limite é de 10 pedidos em 72 horas por número; depois disso o número fica bloqueado por 72 horas (erro 133016). | Esperar o contador do aplicativo terminar. Se o limite foi atingido, aguardar o prazo. |
| Conta do WhatsApp banida ou restrita para esse número. | Pedir a revisão pelo próprio aplicativo. A Sufficit não tem acesso a esse processo. |
| Número ainda ligado a outra conta do WhatsApp ou a outro provedor da API oficial. A Meta orienta excluir a conta antiga antes; desinstalar o aplicativo não basta. Com outro provedor, o caminho é a migração do número, não um cadastro novo. | Excluir a conta antiga pelo aplicativo ou pedir a migração ao provedor atual. |
| Aparelho ou aplicativo não homologado pela Meta, como versões modificadas do aplicativo ou emuladores. | Usar o aplicativo oficial atualizado em um aparelho comum. |
| Número digitado sem o DDI ou com DDD errado. | Conferir o número no formato +55 DDD número. |
| A ligação da Meta vem do exterior. A Meta exige que o número aceite ligações internacionais, o que nem todo 0800 aceita. | O suporte confere se a linha recebe ligações internacionais. |
| A ligação caiu em um menu de teclas (URA), em uma mensagem gravada ou num destino sem ninguém para atender. A Meta informa que a ligação de cadastro não navega em menus. | Direcionar o número para um ramal ou celular com alguém atendendo (veja os pré-requisitos). |
| Linha ocupada: o número já usava todos os canais simultâneos contratados no momento da ligação. | Pedir a ligação com a linha livre. O histórico mostra a tentativa. |
| No cadastro de um número na API oficial feito pelo navegador do celular, a Meta pode recusar o código. | Fazer o cadastro pelo navegador de um computador. |

A Meta não recomenda linhas fixas, 0800 e números VoIP para receber o código por
SMS. Nesses números, use sempre a opção de ligação.

O que fazer em qualquer caso:

- Espere o contador do aplicativo terminar antes de pedir a ligação de novo.
  Pedir várias vezes seguidas só aumenta a espera.
- Mantenha o número direcionado ao ramal enquanto estiver tentando.
- Avise o suporte o horário de cada pedido, para que ele confira o histórico.

## Exemplo fictício

A "Clínica Exemplo" quer ativar o WhatsApp Business no 0800 dela. O suporte
direciona o 0800 para o ramal 6001 e ela pede a ligação às 15h15. A ligação não
chega. O histórico do 0800 não mostra nenhuma chamada entre 15h10 e 15h30, então
a Meta não ligou. A clínica espera o contador do aplicativo terminar, pede a
ligação de novo às 16h e recebe o código no ramal 6001. Depois, o 0800 volta para
a fila de atendimento.

## Fontes públicas

- [Meta: números de telefone do WhatsApp Business](https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/phone-numbers/) (URA, 0800, tipos de número, ligações internacionais).
- [Meta: cadastro de números](https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/registration) e [códigos de erro](https://developers.facebook.com/docs/whatsapp/cloud-api/support/error-codes/) (limite de pedidos, erro 133016).
- [SendPulse: motivos pelos quais o código de registro não chega](https://sendpulse.com/br/knowledge-base/chatbot/whatsapp/whatsapp-registration-issues) (conta antiga, outro provedor, navegador do celular).

## Fluxos relacionados

- [Chamadas recebidas pelo WhatsApp](chamadas-whatsapp.md)
- [Conectar e reconectar um número de WhatsApp (QuePasa)](conectar-numero.md)
- [Voltar ao índice do WhatsApp](index.md)
