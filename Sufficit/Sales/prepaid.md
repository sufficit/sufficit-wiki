---
title: "Serviços pré-pagos, limites e renovação"
namespace: Sufficit.Sales
area: Serviços
revised: 2026-11-30
pending:
  - text: "Piloto autorizado desde 10/2026, sem ativação comercial nem contratos de clientes."
  - text: "Política de revogação e estorno: pendente."
    section: "#pendências-e-recuperação"
  - text: "Métricas comerciais de IA e mensagens: ainda não definidas; a aplicação pode receber uma política de uso opcional."
    section: "#pendências-e-recuperação"
redirect_from:
  - /Sufficit/Sales/servicos-pre-pagos.html
---

# Serviços pré-pagos, limites e renovação

Disponibilidade: **em validação**. A integração está publicada para um piloto autorizado desde outubro de 2026 e já teve uma compra de teste concluída de ponta a ponta, do pagamento ao uso do direito. Não há ativação comercial nem contratos de clientes associados. Esta página não afirma disponibilidade para clientes nem define o catálogo comercial definitivo.

O serviço pré-pago permite comprar um período de uso com capacidades e franquias. Cada conta possui seu próprio contrato: um cliente pode ter várias contas cobradas separadamente. Serviços decide oferta e preço, Checkout confirma o pagamento e a aplicação utiliza os direitos autorizados.

## Contratação e pagamento

1. Um gestor associa a conta a um contrato pré-pago ativo e configura as ofertas permitidas.
2. O administrador da conta solicita uma compra e acompanha seu processamento.
3. Quando a cotação fica pronta, abre o link do Checkout e confere valor e validade.
4. O recebimento confirmado autoriza os direitos; a aplicação os recebe por reconciliação assíncrona.

Uma solicitação aceita, um pagamento ainda pendente ou o retorno do navegador não liberam franquias. A mesma compra não deve ser repetida com outra identidade quando seu resultado estiver incerto. A integração oferece APIs e reaproveita o acesso ao Checkout. A gestão configura contratos e ofertas numa tela interna; não há catálogo para o cliente nesta fase, e a compra é iniciada pela aplicação que usa os direitos, como o Hermes no piloto.

## Duração e limites

A oferta define a duração do ciclo, de 1 a 12 meses, e o preço é o do ciclo inteiro. A primeira cobertura começa no recebimento confirmado, e uma renovação antecipada começa após a última cobertura paga. A cobertura usa UTC, meses reais de calendário e fim exclusivo. Num ciclo de vários meses, a franquia é concedida para o período inteiro; não existe reset mensal implícito.

Capacidade é a quantidade simultânea de recursos permitidos. Franquia representa unidades consumíveis. O saldo de franquia não utilizado expira; não acumula. Adicionais vencem junto com o plano vigente. Métricas, preços e pacotes definitivos serão definidos posteriormente.

Ao atingir um limite, somente a operação dependente é bloqueada e pode exigir compra adicional. Recursos existentes e histórico são preservados. Esgotamento não suspende automaticamente o login. A gestão pode aplicar suspensão manual dos direitos; pagar uma compra não remove essa suspensão.

## Renovação

A renovação automática, quando habilitada no contrato associado, prepara uma nova compra antes do vencimento e disponibiliza um link de pagamento. **Não representa débito automático.** A antecedência é configurável, de 1 a 31 dias; o padrão é sete dias. A cobrança da renovação vence no dia anterior ao início da nova cobertura, no horário de Brasília.

Pagar antecipadamente agenda o próximo período e não permite gastar sua franquia antes do início. Sem recebimento confirmado, não existe nova cobertura. Uma indisponibilidade temporária de integração preserva direitos já autorizados até sua validade; a reconciliação recupera atualizações pendentes.

## Upgrade, downgrade e adicionais

Upgrade entra em vigor após pagamento confirmado. Dentro do mesmo ciclo, cobra a diferença positiva de preço proporcional ao tempo restante. O vencimento é mantido e o consumo anterior não é zerado. A franquia extra incluída no upgrade também é proporcional ao tempo restante, arredondada para baixo em unidades inteiras.

Exemplo fictício: pacote vigente de R$ 100, novo pacote de R$ 200, período com metade do tempo restante: upgrade de R$ 50. Um segundo upgrade compara com o pacote já atualizado.

Downgrade fica agendado para a próxima compra de renovação e preserva os períodos já pagos. Não gera crédito automático. Trocar a duração do ciclo utiliza renovação. Um adicional de consumo é cobrado pelas unidades completas; um adicional de capacidade temporária utiliza proporcionalidade. Ambos expiram com a cobertura vigente.

O Checkout exige valor mínimo de R$ 5 nesta integração. Uma diferença proporcional abaixo desse mínimo é rejeitada; não é aumentada silenciosamente nem concede direitos gratuitamente.

## Pendências e recuperação

Pagamento confirmado que não puder ser aplicado com segurança exige revisão da gestão. Não faça outra compra para tentar resolver uma divergência financeira. Expiração, estorno e contestação são situações diferentes; a política de revogação e estorno ainda está pendente nesta fase.

As métricas comerciais de operações de IA e mensagens ainda não foram definidas; a oferta pode enviar à aplicação uma política de uso opcional, e no piloto o Hermes aplica uma cota de IA. Testes isolados não comprovam implantação ou integração completa em uma instalação. O piloto deve validar contratos distintos para duas contas, confirmação de recebimento, limites, vencimento e recuperação de falhas antes da ativação comercial.

[Voltar ao domínio Serviços](index.md) · [Índice da wiki](../../README.md)
