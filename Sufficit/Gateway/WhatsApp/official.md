---
title: "Ativar ligações no WhatsApp oficial pela Meta"
namespace: Sufficit.Gateway.WhatsApp
area: Telefonia
revised: 2026-12-23
revision_note: "Campos conferidos nas telas da Meta em português. A Meta pode mudar nomes e posições."
---

# Ativar ligações no WhatsApp oficial pela Meta

## Objetivo

Fazer as ligações recebidas no WhatsApp oficial da empresa tocarem na central
telefônica da Sufficit. A configuração é feita por você, direto na Meta.

## Disponibilidade

Disponível para números na **API oficial do WhatsApp** (Cloud API). Não serve
para números conectados por QR Code: nesse caso, siga
[Conectar e reconectar um número](connection.md).

## Antes de começar

- Entre na Meta com uma conta que **administre** o WhatsApp da empresa.
- Confirme com a Sufficit que o número já tem um destino na central. Sem isso, a
  ligação chega, mas não tem para onde ir.
- Se outro sistema já atende as **ligações** desse WhatsApp, fale com o
  fornecedor antes: no fim deste guia, elas passam a ir para a central.

As **mensagens** continuam no sistema que você já usa. Não remova esse sistema nem
altere as configurações dele.

## Passo 1: dar acesso à Sufficit

O app da Sufficit só recebe as ligações se a empresa dona dele for **parceira da
conta do WhatsApp**. Ser parceira da sua empresa não basta: a conta precisa estar
atribuída a ela.

1. Nas [configurações da empresa na Meta](https://business.facebook.com/settings/whatsapp-business-accounts),
   abra **Contas do WhatsApp** e clique na conta que tem o número.
2. Abra a aba **Parceiros** (1 na imagem) e pesquise o ID `1421185536083528`.
3. Se a **Sufficit** aparecer com **Acesso total** (3), siga para o passo 2.
4. Se não aparecer, clique em **Atribuir parceiro** (2), informe o ID
   `1421185536083528`, marque o acesso total e salve.

![Aba Parceiros da conta do WhatsApp: 1 indica a aba, 2 o botão Atribuir parceiro e 3 a Sufficit com acesso total](images/official/partner.png)

**Confira pelo ID, não só pelo nome:** pode haver outra empresa chamada Sufficit
na lista. Não remova os outros parceiros, pois eles podem cuidar das mensagens.

## Passo 2: abrir as configurações de ligação

1. Abra o [Gerenciador do WhatsApp](https://business.facebook.com/wa/manage/phone-numbers/).
2. Confira se a empresa selecionada é a correta e clique no número.
3. Abra a aba **Configurações de ligação** (1 na imagem).
4. Se as ligações estiverem desativadas, ative-as.

![Aba Configurações de ligação: 1 indica a aba, 2 a chave do SIP e 3 o lápis de edição do servidor](images/official/settings.png)

## Passo 3: informar o servidor da Sufficit

1. Em **Configurações do desenvolvedor**, ative **Usar Protocolo de Iniciação de
   Sessão (SIP)** (2 na imagem acima).
2. Se já houver um servidor, clique no lápis (3) para editar.
3. Preencha como na tabela e clique em **Salvar** (4 na imagem abaixo).

![Janela de conexão SIP com o servidor, a porta, o ID do app e o botão Salvar numerados](images/official/server.png)

| Nº | Campo | O que colocar |
| --- | --- | --- |
| 1 | **Servidor SIP** | `voip.sufficit.com.br` |
| 2 | **Porta SIP** | `26500` |
| 3 | **ID do app** | `3040087496352988` |
| – | **Parâmetros de usuário do URI** | Deixe em branco. |

**Confira o ID do app antes de salvar:** depois disso, a Meta não deixa editar
esse campo. Se ele ficou errado, exclua o servidor na lixeira e cadastre de novo.

A opção **Permitir retornos de ligação** é uma escolha da empresa e não interfere
no recebimento.

## Passo 4: escolher a Sufficit para receber as ligações

Faça este passo se outro sistema também usa esse WhatsApp. Nesse caso, a Meta
entrega as ligações **somente** a quem estiver escolhido nesta tela, mesmo com o
servidor certo no passo 3.

1. Volte à tela da conta do WhatsApp, a mesma do passo 1, e abra a aba
   **Encaminhamento de conversas** (1 na imagem).
2. Em **Encaminhamento de mensagens**, clique em **Manage** (2). A linha
   **Calls with customers** (3) mostra quem recebe as ligações hoje.

   ![Aba Encaminhamento de conversas: 1 indica a aba, 2 o botão Manage e 3 a linha Calls with customers](images/official/routing.png)

   Nas imagens, as faixas cinza cobrem os nomes de outras empresas. Na sua tela, eles
   aparecem normalmente.

3. Em **Calls with customers** (1 na imagem abaixo), escolha **Sufficit** com o BM
   ID `1421185536083528` (2).

   ![Lista de responsáveis pelas ligações: 1 indica Calls with customers e 2 a opção Sufficit](images/official/responder.png)

4. Deixe os outros itens como estão, para as mensagens continuarem no sistema
   atual, e clique em **Aplicar**.

**Não escolha "Nenhum":** a ligação não chega à central. Também não é preciso
ativar o quadro **Set up smart routing**.

## Passo 5: testar

1. De **outro** celular, abra a conversa com o número da empresa e faça uma
   **ligação pelo WhatsApp**. A ligação comum, pela operadora, não testa esta
   configuração.
2. Confira se ela toca no ramal ou na fila combinados.
3. Atenda e confirme que os dois lados se ouvem.
4. Envie uma mensagem e confira se ela chega ao sistema de sempre.

## Se algo der errado

| O que acontece | O que fazer |
| --- | --- |
| A aba **Configurações de ligação** não aparece | Confira se a conta administra o WhatsApp e se o número usa a API oficial. |
| O botão de ligar não aparece para quem liga | Confira se as ligações estão ativadas. Feche e abra a conversa e tente de novo. |
| Chama no celular, mas não toca na central | Compare o servidor, a porta e o ID do app com a tabela. Confira também o parceiro, no passo 1, e quem recebe as ligações, no passo 4. Se estiver tudo certo, fale com o suporte. |
| Toca na central, mas ninguém atende | Peça ao suporte para conferir o destino do número. |
| A Meta mostra erro ao salvar | Não repita o cadastro do número nem conecte outra conta: isso pode duplicar o vínculo. Envie a mensagem ao suporte. |

Ao falar com o suporte, informe o número da empresa, o número que ligou, o horário
da tentativa e uma imagem da tela. **Nunca envie senhas, códigos ou PIN.**

## Fluxos relacionados

- [Chamadas recebidas pelo WhatsApp](calls.md): destinos aceitos e limites
- [Voltar ao índice do WhatsApp](index.md)
