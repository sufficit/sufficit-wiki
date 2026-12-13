---
title: "Boletos, pagamentos e vencimento"
namespace: Sufficit.Finance
area: Financeiro
revised: 2026-11-30
pending:
  - text: "Cartão de crédito recorrente: ativação gradual por conta, ainda sem liberação para todos os clientes."
    section: "#cartão-de-crédito-recorrente"
  - text: "Dia preferencial de vencimento: sem tela para o próprio cliente alterar; a mudança é pedida ao atendimento."
    section: "#dia-preferencial-de-vencimento"
redirect_from:
  - /Sufficit/Finance/boletos-e-pagamentos.html
---

# Boletos, pagamentos e vencimento

Esta página explica como a empresa recebe uma cobrança da Sufficit, como paga por PIX, boleto ou cartão, onde consulta o que está em aberto e o que fazer quando o código de barras não funciona, quando o boleto venceu ou quando o valor parece errado.

## Disponibilidade e pré-requisitos

- **Link de pagamento:** a cobrança é enviada como um link para a página de pagamento da Sufficit, que não exige login. As formas de pagamento oferecidas dependem da cobrança: nem toda cobrança mostra PIX, boleto e cartão.
- **Painel:** no menu **Financeiro**, a tela **Meus boletos** lista os boletos da empresa e **Histórico financeiro** mostra as movimentações e o saldo. O usuário precisa ter acesso ao financeiro da empresa; quem não vê o menu deve pedir esse acesso ao administrador da conta da empresa.
- O cartão de crédito recorrente ainda não está disponível para todas as contas. Veja [Cartão de crédito recorrente](#cartão-de-crédito-recorrente).

## Como a cobrança chega

A Sufficit envia ao responsável financeiro da empresa o link de pagamento ou o boleto. Na mensagem de mensalidade ou de cobrança vencida enviada pelo atendimento, por exemplo no WhatsApp, o boleto vai anexado.

Algumas contas recebem um link permanente de cobranças. O mesmo link serve para pagar cada nova competência (o mês ou período de serviço cobrado) quando ela é emitida. Se não houver nada a pagar, a página mostra **Cobranças em dia** e, quando houver, a data da próxima competência.

## Como pagar pelo link

1. Abra o link recebido. A página **Revise e escolha como pagar** mostra o total, a **Competência**, o **Beneficiário** e, em **Ver composição do valor**, os itens cobrados.
2. Se forem pedidos os **Dados do pagador**, informe **Nome completo ou razão social**, **CPF ou CNPJ** e **E-mail** de quem vai pagar.
3. Em **Como você prefere pagar?**, escolha uma das opções disponíveis:
   - **PIX:** toque em **Gerar código PIX**. Leia o QR Code no aplicativo do banco ou use **Copiar código** no campo **PIX copia e cola**.
   - **Boleto:** toque em **Gerar boleto**. Copie a **Linha digitável do boleto** com **Copiar código** e use a opção “Pagar boleto” do aplicativo do banco. Também é possível ler o código de barras. Quando disponível, o boleto traz ainda um QR Code PIX, em **Prefere pagar por PIX?**.
   - **Cartão:** toque em **Continuar com cartão**. O cartão é informado apenas na página segura da plataforma de pagamentos, em outra aba. Depois de pagar, volte à página da Sufficit para acompanhar a confirmação.
4. Aguarde a confirmação na própria página. Quando o pagamento é registrado, ela mostra **Pagamento confirmado**.

Se você trocar a forma de pagamento, a tentativa anterior que ainda não foi paga é cancelada. Algumas cobranças aceitam pagamento parcial: nesse caso, a página mostra o campo **Valor deste pagamento**, e a cobrança só fica quitada quando o total é confirmado.

### Mensagens da página de pagamento

| Mensagem | O que significa |
| --- | --- |
| **Aguardando confirmação do pagamento** | O pagamento foi iniciado e a confirmação ainda não chegou. Use **Atualizar situação** depois de alguns instantes. |
| **A próxima cobrança ainda não foi emitida** | Ainda não há valor a pagar nesse link; a página pode informar o vencimento previsto. |
| **Esta competência precisa de atendimento** | O prazo de pagamento por esse link terminou. Fale com o atendimento para regularizar. |
| **Esta cobrança não está mais disponível.** ou **Este link não está disponível.** | O link foi encerrado ou o endereço está incompleto. Confira o endereço ou peça um novo link ao atendimento. |

## Consultar boletos e pagamentos no painel

1. Abra **Financeiro** → **Meus boletos** e, se for pedido, selecione a empresa.
2. A lista **Boletos disponíveis** mostra **Emissão**, **Valor**, **Vencimento**, **Pagamento** e **Situação**. Para consultar boletos mais antigos, use a paginação. Para filtrar pela situação, use o filtro da lista.
3. Em **Ações**, use **Abrir boleto em HTML** para ver a página de pagamento do boleto ou **Baixar boleto em PDF**, quando o documento estiver disponível.

Principais situações:

| Situação | Significado |
| --- | --- |
| **Solicitado** / **Processando** | O boleto está sendo gerado e ainda não pode ser pago. |
| **Pronto** | O boleto está disponível para pagamento. |
| **Pago** | O pagamento foi confirmado. A coluna **Pagamento** mostra a data, quando informada. |
| **Cancelado** | O boleto não deve ser pago. Peça uma nova via, se ainda houver valor a pagar. |
| **Falhou** / **Conciliação pendente** | A geração ou a confirmação precisa de análise. Fale com o atendimento antes de pagar. |

Em **Financeiro** → **Histórico financeiro**, a seção **Movimentações** mostra os lançamentos com **Data**, **Tipo**, **Descrição**, **Valor** e **Saldo**, além do **Saldo atual** da empresa.

## Quando o pagamento é reconhecido

A confirmação é automática: o pagamento só vale quando a plataforma de pagamentos informa à Sufficit que o recebeu. Voltar do aplicativo do banco ou fechar a página não confirma nada.

- **Boleto:** a compensação pode levar até 3 dias úteis.
- **PIX e cartão:** a situação muda quando a confirmação chega. Esta página não define prazo para esses meios.

Um comprovante de pagamento não muda a situação da cobrança. Se o prazo passar e a cobrança continuar em aberto, envie o comprovante ao atendimento.

## Nova via do boleto (segunda via)

- **Boleto ainda válido:** baixe novamente o PDF em **Meus boletos** ou abra outra vez o link de pagamento recebido.
- **Boleto vencido:** peça uma nova via ao atendimento. Links de mensagens antigas que ofereciam renovar a data de um boleto vencido não geram mais um boleto novo.
- Se houver mais de um boleto para a mesma cobrança, confirme com o atendimento qual deve ser pago antes de pagar.

## Código de barras não funciona

1. Use **Copiar código** em vez de digitar a linha digitável e escolha no banco a opção de pagar boleto, não PIX.
2. Confira em **Meus boletos** se o boleto está **Cancelado** ou já **Pago**.
3. Se o boleto venceu, peça uma nova via (veja a seção anterior).
4. Quando o boleto traz um QR Code PIX, você pode pagar por ele.
5. Se o banco continuar recusando, informe ao atendimento a mensagem exibida pelo banco e o vencimento do boleto.

## Quando o valor parece errado

- Abra **Ver composição do valor** na página de pagamento para conferir os itens e a **Competência**.
- O primeiro pagamento pode incluir valores proporcionais ao período inicial do serviço.
- Compare com **Histórico financeiro** e com os boletos já pagos em **Meus boletos**.

Se a dúvida continuar, fale com o atendimento **antes de pagar**, informando a competência, o valor e o vencimento. A análise pode concluir que o valor está correto ou exigir correção. Esta página não garante devolução, abatimento nem crédito.

## Dia preferencial de vencimento

O cadastro da empresa pode ter um dia preferencial de vencimento, de 1 a 31. Ele é usado como referência nas cobranças. Quando a empresa não tem dia preferencial salvo, o sistema não deduz um dia a partir das datas dos contratos.

O vencimento de um boleto não é obrigatoriamente o mesmo do serviço. Fique atento à data impressa no boleto.

Para mudar o dia preferencial, peça ao atendimento. Nesta revisão, não há tela para o próprio cliente fazer essa alteração. Saiba o que a mudança afeta:

| Item | Efeito da mudança do dia preferencial |
| --- | --- |
| Dia preferencial no cadastro da empresa | Alterado. |
| Boletos e cobranças já emitidos | Mantêm o vencimento original. |
| Link de cobrança já existente | Mantém o dia configurado nele. Alterá-lo é um ajuste separado. |
| Datas e calendário dos contratos de serviço | Mantidos. Alterá-los é um ajuste separado. |

Se quiser alinhar também as cobranças existentes, deixe isso claro no pedido: cada ajuste é avaliado separadamente.

## Cartão de crédito recorrente

Disponibilidade: **ativação gradual**, somente para algumas contas.

Quando oferecido, o link mostra **Autorizar cartão recorrente**. A autorização é feita na página segura da plataforma de pagamentos. A página informa o valor e o vencimento da primeira cobrança, que pode incluir proporcionais, e o valor mensal seguinte. Depois de autorizado, você não precisa gerar PIX ou boleto todo mês. Para cancelar os próximos débitos, peça ao atendimento.

## Exemplo ilustrativo

A Clínica Exemplo recebe no WhatsApp o link da mensalidade. Na página de pagamento, abre **Ver composição do valor**, confere os dois serviços da competência e escolhe **Boleto**. Copia a linha digitável e paga pelo aplicativo do banco. Dois dias úteis depois, o boleto aparece como **Pago** em **Meus boletos**. Em seguida, a clínica pede ao atendimento para mudar o dia preferencial para 10. As próximas cobranças passam a considerar esse dia, mas o boleto já pago mantém o vencimento original.

## Limitações desta página

- A página não define prazos de confirmação de PIX e cartão, multa, juros, política de bloqueio por atraso nem regras de devolução.
- Boletos antigos, gerados antes da plataforma atual, podem aparecer na lista sem o PDF disponível. Nesse caso, peça uma nova via.
- O envio automático de aviso de boleto por e-mail não foi confirmado como regra para todas as contas nesta revisão.

## Páginas relacionadas

- [Notas fiscais de serviço](invoices.md)
- [Tronco tarifado: recargas, validade e compromisso](../Sales/trunks.md)
- [Financeiro](index.md)
- [Wiki Sufficit](../../README.md)
