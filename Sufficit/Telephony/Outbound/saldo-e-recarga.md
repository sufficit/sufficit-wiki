---
title: "Saldo para chamadas: consulta, recarga e alerta de saldo baixo"
namespace: Sufficit.Telephony.Outbound
area: Telefonia
revised: 2026-11-30
pending:
  - text: "Compra de recarga pelo próprio cliente: não disponível; a recarga é lançada pela gestão."
    section: "#comprar-uma-recarga"
  - text: "Ativação do alerta de saldo baixo pelo próprio cliente no painel novo: não confirmada; peça ao atendimento."
    section: "#alerta-de-saldo-baixo"
---

# Saldo para chamadas: consulta, recarga e alerta de saldo baixo

O **saldo para chamadas** (também exibido como **Saldo de créditos para
chamadas**) é o crédito que paga as ligações tarifadas: as que saem pelo tronco
tarifado e as recebidas em números de entrada tarifados, como um 0800 tarifado.
Esta página explica como acompanhar esse saldo, como pedir uma recarga, quando o
crédito aparece, como receber um aviso de saldo baixo e o que acontece quando o
saldo acaba.

As regras comerciais da recarga (validade de seis meses, substituição da
recarga anterior e compromisso) ficam em
[Tronco tarifado: recargas, validade e compromisso](../../Sales/tronco-tarifado.md).

## Saldo para chamadas não é saldo financeiro

A empresa tem dois saldos diferentes:

| Saldo | O que é | Onde aparece |
| --- | --- | --- |
| **Saldo financeiro** | Dinheiro recebido pela Sufficit (boleto, PIX, cartão) menos os lançamentos de serviços. | **Financeiro** → **Histórico financeiro**. Veja [Boletos, pagamentos e vencimento](../../Finance/boletos-e-pagamentos.md). |
| **Saldo para chamadas** | Créditos que pagam as ligações tarifadas, em reais, com quatro casas decimais. | Veja [Consultar o saldo](#consultar-o-saldo). |

Pagar um boleto aumenta o saldo financeiro, mas **não coloca crédito para
chamadas sozinho**. O crédito só entra no saldo para chamadas quando uma compra
de créditos (a recarga) é lançada e entregue. Veja
[Quando o crédito aparece](#quando-o-crédito-aparece).

## Consultar o saldo

Disponível no painel novo desde 30/11/2026, em **Telefonia › Ramais & Chamadas ›
Saldo para chamadas**, para quem tem acesso às chamadas da empresa.

1. Selecione a empresa e abra **Saldo para chamadas**.
2. O cartão **Saldo atual para chamadas** mostra o saldo (com quatro casas
   decimais), a última atualização e, quando houver, o **Limite de créditos**.
   Saldo negativo aparece em destaque.
3. Em **Últimas recargas**, cada linha mostra a data da recarga, os créditos,
   até quando vai o período e a situação. O período termina na próxima recarga
   ou depois de seis meses, o que vier primeiro.
4. O botão **Chamadas do período** abre o relatório de chamadas tarifadas já
   filtrado com a empresa e o intervalo exato daquela recarga. Veja
   [Relatórios de telefonia](../Reports/relatorios-de-chamadas.md).

O consumo dentro de um período pode usar saldo de recargas anteriores: o
relatório mostra as ligações do intervalo, não o consumo exclusivo daquela
recarga. Use **Atualizar** para consultar de novo.

Outras formas de consulta:

- **Tela antiga:** em **Telefonia**, a tela **Chamadas** mostra no rodapé
  "(saldo para chamadas: R$ …)".
- **Atendimento:** o atendimento informa o saldo atual e as recargas da empresa.
- **Alerta de saldo baixo:** a mensagem do alerta informa o saldo do momento.
  Veja [Alerta de saldo baixo](#alerta-de-saldo-baixo).

No painel novo, a tela **Chamadas** marca com um ícone as ligações tarifadas
(**Chamada tarifada**).

O custo de cada ligação é descontado **depois que ela termina**, numa rotina
que roda a cada poucos minutos. Por isso o saldo exibido pode levar cerca de
10 minutos, às vezes mais, para refletir as últimas ligações.

## Comprar uma recarga

Disponibilidade: não há, nesta versão, uma tela para o próprio cliente escolher
o valor e comprar créditos. A recarga é lançada pela gestão de serviços da
Sufficit a pedido da empresa ou conforme o compromisso contratado.

1. Peça a recarga ao atendimento ou ao comercial, informando o valor desejado.
2. A gestão lança a compra de créditos. O valor é descontado do **saldo
   financeiro** da empresa (ou do responsável pelo pagamento, quando houver).
3. Se o saldo financeiro não cobrir a compra, a recarga não é concluída: é
   preciso pagar antes. A cobrança é paga pelo link de pagamento ou pelo boleto,
   como em [Boletos, pagamentos e vencimento](../../Finance/boletos-e-pagamentos.md).

Não existe recarga "de confiança", lançada sem pagamento. Quando a empresa
precisa continuar ligando ou recebendo ligações tarifadas antes de pagar, a
gestão pode conceder um **Limite de créditos**: um valor que o saldo para
chamadas pode ficar negativo. Esse limite é definido apenas pela gestão.

A recarga soma ao saldo existente; não apaga o saldo anterior. Se o saldo
estiver negativo, a recarga primeiro cobre o valor negativo. Validade e
compromisso estão em [Tronco tarifado](../../Sales/tronco-tarifado.md).

## Quando o crédito aparece

O crédito aparece no saldo para chamadas quando duas coisas acontecem: o
pagamento foi confirmado (veja
[Quando o pagamento é reconhecido](../../Finance/boletos-e-pagamentos.md#quando-o-pagamento-é-reconhecido))
e a compra de créditos foi lançada e entregue.

- **Recarga avulsa:** o crédito entra quando a gestão lança a compra, depois
  que o pagamento já está no saldo financeiro. Pagar não dispara uma recarga
  avulsa automaticamente.
- **Tarifado mensal (compromisso com renovação automática):** a compra do ciclo
  é gerada no calendário do contrato. Se o saldo financeiro ainda não a cobre,
  ela fica aguardando. Quando um pagamento deixa o saldo financeiro sem valor
  negativo, a compra é retomada em seguida; há também uma nova tentativa diária.

Um pagamento confirmado, sozinho, não comprova que o crédito foi entregue.
Se o pagamento consta como **Pago** e o saldo para chamadas não mudou, informe
ao atendimento a data do pagamento.

## Alerta de saldo baixo

O alerta **Saldo atual para chamadas** avisa um contato da empresa quando o
saldo para chamadas fica **abaixo** de um valor escolhido.

**Como ativar:** peça ao atendimento, informando o valor e quem deve receber o
aviso. O destinatário precisa ser um contato de notificação válido da empresa
(e-mail, WhatsApp ou Telegram). Se o valor não for informado:

- o atendimento propõe um valor inicial proporcional ao consumo da empresa
  entre recargas;
- sem histórico suficiente, o valor padrão do alerta é **R$ 50,00**.

O valor e o destinatário podem ser ajustados depois. Um alerta já existente é
mantido; não é criado outro igual.

**Como funciona:**

- O saldo é conferido sempre que o consumo das ligações é descontado. O aviso
  é enviado quando o saldo fica abaixo do valor; saldo exatamente igual ao
  valor não dispara.
- Cada destinatário recebe **um aviso por recarga** para o mesmo valor. Depois
  de uma nova recarga, o aviso pode ser enviado de novo.
- A mensagem informa o saldo atual, por exemplo: "Seu saldo atual é R$ 42,1350".
- Se o saldo já estiver abaixo do valor quando o alerta é ativado, o aviso pode
  chegar no próximo desconto de consumo. A ativação não garante envio imediato.
- A pedido, o atendimento pode enviar uma mensagem de teste para o destinatário
  escolhido. O teste usa o saldo real da empresa.

O alerta apenas avisa. Ele **não bloqueia** ligações e não compra créditos.

## Quando o saldo acaba

O saldo é conferido **no início de cada nova ligação**. Ligações em andamento
**não são interrompidas** por falta de saldo: não há duração máxima nem
desligamento no meio da conversa por esse motivo. Como o consumo é descontado
depois, o saldo pode ficar negativo após uma ligação longa.

### Ligações de saída

O tronco tarifado é usado como **última alternativa**: primeiro a ligação tenta
os serviços de saída contratados (por exemplo, ilimitados, individual ou
flexível). Só quando nenhum deles está disponível ela usa o saldo para chamadas.

- A ligação sai pelo tarifado se o saldo for maior que zero ou, quando houver
  **Limite de créditos**, maior que esse limite negativo.
- Sem saldo e sem outro serviço disponível, a ligação não completa.
- Em **Telefonia** → **Configuração** → **Saída de chamadas**, a opção
  **Usar saldo como última alternativa** liga ou desliga esse uso (é preciso
  ter permissão de telefonia). Ela vem ligada. Desligada, nenhuma ligação sai pelo saldo, mesmo com crédito.

Planos e limites dos outros serviços: [Limites dos planos de saída](limites-planos-saida.md).

### Números de entrada tarifados

Num número de entrada tarifado, a ligação recebida consome o saldo para
chamadas. Para a ligação entrar, o saldo precisa ser de pelo menos
**R$ 5,00**. Com **Limite de créditos**, a ligação entra enquanto o saldo
estiver mais de R$ 5,00 acima desse limite negativo. Abaixo disso, a ligação é
recusada antes de ser atendida e não é tarifada.

### Falha na consulta do saldo

Se a consulta ao saldo falhar por um problema do sistema, a ligação segue
normalmente. Uma falha da Sufficit não impede a ligação.

## Exemplo ilustrativo

A Clínica Exemplo usa o tronco tarifado só quando o plano Flexível está sem
canal livre. Ela pede um alerta de R$ 40,00 para o e-mail do financeiro. Numa
tarde, o saldo cai de R$ 45,00 para R$ 38,50 depois de algumas ligações; minutos
depois do desconto, o e-mail chega com o saldo atual. A clínica pede uma recarga
de R$ 200,00; o pagamento é confirmado, a gestão lança a compra e o saldo passa a
R$ 238,50. Se o saldo tivesse chegado a zero, as novas ligações que dependessem
do tarifado não sairiam, mas uma conversa já em andamento continuaria até o fim.

## Limitações desta página

- Não há compra de recarga pelo próprio cliente no painel novo nesta revisão.
- A ativação do alerta pelo próprio cliente, sem o atendimento, não foi
  confirmada nesta revisão.
- A página não define tarifas, valores de recarga nem o prazo de confirmação
  de PIX e cartão.
- Configurações antigas de números 0800 podem usar outro valor mínimo para
  aceitar ligações. Em caso de dúvida, consulte o atendimento.

## Páginas relacionadas

- [Tronco tarifado: recargas, validade e compromisso](../../Sales/tronco-tarifado.md) — em Serviços.
- [Limites dos planos de saída](limites-planos-saida.md)
- [Boletos, pagamentos e vencimento](../../Finance/boletos-e-pagamentos.md) — em Financeiro.
- [Não recebo ou não consigo fazer chamadas](../problemas-com-chamadas.md)
- [Saída de chamadas](index.md)
