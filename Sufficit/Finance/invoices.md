---
title: "Notas fiscais de serviço"
namespace: Sufficit.Finance
area: Financeiro
revised: 2026-11-30
pending:
  - text: "Emissão automática da NFS-e após o pagamento: não habilitada; cada nota é emitida pela equipe da Sufficit."
    section: "#quando-a-nota-é-emitida"
redirect_from:
  - /Sufficit/Finance/notas-fiscais.html
---

# Notas fiscais de serviço

A Nota Fiscal de Serviço eletrônica (NFS-e) da Sufficit é emitida a partir de um pagamento recebido. Esta página explica quando a nota é emitida, como a empresa a recebe e consulta, e o que fazer se ela não chegar ou vier com dados errados.

## Quando a nota é emitida

1. A emissão parte de um pagamento já recebido, e a nota fica vinculada a ele. Cobrança em aberto ou pagamento ainda não confirmado não gera nota. Veja [Quando o pagamento é reconhecido](payments.md#quando-o-pagamento-é-reconhecido).
2. A emissão automática não está habilitada: cada nota é emitida pela equipe da Sufficit a partir dos pagamentos recebidos.
3. Depois da solicitação, a nota fica agendada até a prefeitura autorizá-la. Só depois dessa autorização a nota está emitida, e a autorização não é imediata.

A forma de pagamento (PIX, boleto ou cartão) não muda o direito à nota. Não é preciso pagar por boleto para receber a NFS-e.

## Como a empresa recebe a nota

- **Por e-mail:** a nota autorizada é enviada ao e-mail do cadastro do pagador, a partir do sistema oficial da prefeitura ou do emissor nacional. O remetente não é necessariamente a Sufficit, por isso vale conferir a caixa de spam.
- **No painel:** em **Financeiro** → **Notas fiscais**, aba **Documentos**, selecione a empresa. A lista **Documentos emitidos** mostra **Emitida em**, **Valor** e **Arquivos disponíveis**. Em **Ações**, use **Baixar PDF da nota fiscal**, **Baixar XML da nota fiscal** ou **Ver detalhes da nota fiscal**. Use **Emitidas a partir de** e **Emitidas até** para filtrar por período.

A nota aparece no painel depois que os arquivos autorizados são importados. Enquanto isso, a coluna pode mostrar **Processando arquivos**. Para ver o menu é preciso ter acesso ao financeiro da empresa. Peça esse acesso ao administrador da conta da empresa.

## Dados que aparecem na nota

O tomador (a empresa que contratou o serviço) é identificado pelo cadastro na Sufficit: CPF ou CNPJ, endereço completo (logradouro, número, bairro e CEP) e e-mail. Mantenha esses dados atualizados com o atendimento. Sem um CPF ou CNPJ válido no cadastro, a nota não pode ser emitida.

## Se a nota não chegou

1. Confira se o pagamento já foi confirmado em **Financeiro** → **Meus boletos** ou **Histórico financeiro**.
2. Procure a nota em **Financeiro** → **Notas fiscais**. Se ela estiver lá, baixe o PDF ou o XML.
3. Confira a caixa de spam do e-mail cadastrado.
4. Se não encontrar a nota, fale com o atendimento e informe a data e o valor do pagamento. A equipe confere se a nota foi emitida, se está aguardando autorização ou se foi recusada pela prefeitura.

Para que as próximas notas cheguem a outro e-mail, peça a alteração do destinatário fiscal ao atendimento. A mudança vale para as notas futuras. O envio continua sendo feito pelo sistema oficial, e a Sufficit não acompanha a entrega na caixa de entrada.

## Se a nota veio errada

Fale com o atendimento e informe o número da nota e o dado errado (CNPJ, razão social, endereço, descrição ou valor).

- Primeiro, o cadastro da empresa é corrigido.
- Para corrigir uma nota já autorizada, ela precisa ser cancelada e emitida de novo. O cancelamento depende das regras e dos prazos da prefeitura, que pode recusá-lo. Por isso, a correção não é garantida.
- Uma nota recusada pela prefeitura pode ser emitida de novo depois de corrigido o motivo da recusa.

## Exemplo ilustrativo

A Clínica Exemplo paga a mensalidade por PIX. Dias depois, a nota ainda não chegou por e-mail. O responsável abre **Financeiro** → **Notas fiscais**, encontra a nota com **Emitida em** na data da autorização e baixa o PDF. Como o e-mail cadastrado era de um funcionário que saiu, a clínica pede ao atendimento a troca do destinatário das próximas notas.

## Limitações desta página

- A página não informa prazo de emissão após o pagamento nem prazo de autorização pela prefeitura.
- Não foi confirmado se todo pagamento gera nota. A equipe pode decidir não emitir em casos como pagamento devolvido ou nota já emitida por outro meio.
- Os códigos de serviço, as alíquotas e os impostos da nota não estão descritos aqui.

## Páginas relacionadas

- [Boletos, pagamentos e vencimento](payments.md)
- [Financeiro](index.md)
- [Wiki Sufficit](../../README.md)
