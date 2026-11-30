---
title: "Conectar e reconectar um número de WhatsApp (QuePasa)"
namespace: Sufficit.Gateway.WhatsApp
area: Telefonia
revised: 2026-11-30
pending:
  - text: "Recebimento, depois da reconexão, das mensagens enviadas enquanto o número estava desconectado: não confirmado."
    section: "#limitações-desta-página"
  - text: "Prazo em que o WhatsApp desconecta aparelhos quando o celular principal fica sem uso: regra do WhatsApp, não confirmada nesta página."
    section: "#limitações-desta-página"
---

# Conectar e reconectar um número de WhatsApp (QuePasa)

## Objetivo

Conectar um número de WhatsApp à Sufficit pelo QuePasa, lendo um QR Code ou
digitando um código de pareamento no celular, e reconectar esse número quando
ele cair, sem perder o destino das chamadas.

Para entender o que é o QuePasa e como ele se diferencia da API oficial da
Meta, veja [O que é o QuePasa?](o-que-e-quepasa.md). Para escolher para onde
vão as ligações recebidas, veja
[Chamadas recebidas pelo WhatsApp](chamadas-whatsapp.md).

## Disponibilidade

Disponível no painel, no menu **WhatsApp** (subtítulo "Chamadas e conexões"),
item **Conexões**. A tela lista os números em **Seus numeros de WhatsApp
configurados**, com as colunas **Provedor**, **Destino**, **Status**,
**Conexao** e **Chamadas**.

Na tela, os textos aparecem sem acento em alguns lugares (por exemplo,
**Codigo de pareamento**). Esta página reproduz os rótulos como aparecem.

## Pré-requisitos

- O celular com o WhatsApp do número, ligado e com internet, à mão durante o
  pareamento.
- Acesso à empresa no painel para gerar o QR Code ou o código de um número novo.
- Permissão de edição do plano de discagem da empresa para salvar o destino,
  **Reconectar**, parar, iniciar, reiniciar ou remover a conexão.

## Conectar um número novo

1. Abra **WhatsApp › Conexões** e use **Adicionar** (botão **+** no quadro dos
   números). Se a empresa ainda não tem números, a escolha aparece direto.
2. Em **Escolha a sua rota de conexao**, use o cartão **Quepasa (Nao Oficial)**
   ("Conecta seu WhatsApp normal (o do celular) via QR Code ou codigo de
   pareamento").
3. Escolha uma das abas:
   - **QR Code**: clique em **Gerar QR Code**. No celular, abra o WhatsApp, vá em
     **Aparelhos conectados** e leia o código exibido na tela.
   - **Codigo de pareamento**: informe o **Numero de WhatsApp (com DDI)** e
     clique em **Gerar codigo**. No celular, siga **Aparelhos conectados ›
     Conectar um aparelho › Conectar com numero de telefone** e digite o código.
4. Aguarde. A tela confere a conexão sozinha e mostra "Numero … conectado com
   sucesso via Quepasa".
5. Em **Para onde as chamadas devem tocar**, escolha o **Ramal ou fila de
   destino** e clique em **Salvar destino**. As regras do destino estão em
   [Chamadas recebidas pelo WhatsApp](chamadas-whatsapp.md).

Cuidados com o código de pareamento:

- O código expira em poucos minutos. Se expirar, use **Gerar novo codigo** e
  digite só o código mais recente.
- A notificação automática no celular pode não chegar. Abra manualmente a tela
  **Conectar com numero de telefone** e digite o código.
- Se o WhatsApp não aceitar o número, confira o DDI. Contas antigas do Brasil
  podem estar registradas sem o nono dígito. Se continuar falhando, use o QR Code.

Cada conexão nova ocupa um lugar em **Aparelhos conectados** no celular, como um
WhatsApp Web.

## Por que um número desconecta

Na coluna **Conexao**, o estado normal é **Conectado**. Os demais estados são:

| Estado na tela | O que significa | O que fazer |
| --- | --- | --- |
| **Sincronizando**, **Autenticando...**, **Conectando...** | A conexão está em andamento. | Aguarde e atualize a lista. Não reconecte. |
| **Parado** | A conexão foi parada no painel, sem perder o pareamento. | Use **Iniciar sessao do Quepasa**. |
| **Aguardando pareamento** | O QR Code ou o código ainda não foi confirmado no celular. | Conclua o pareamento ou use **Reconectar**. |
| **Desconectado** | O WhatsApp encerrou a conexão ou ela falhou. | Veja a causa em **Diagnosticar conexao**. |
| **Sessão não encontrada** | O número continua cadastrado, mas a conexão não existe mais. | Use **Reconectar**; se não funcionar, remova e cadastre de novo. |
| **Servidor não alcançável** | O serviço de conexão está indisponível; o estado do número não pode ser confirmado. | Não reconecte. Aguarde ou fale com o suporte. |

As causas que o diagnóstico pode apontar são:

- **Aparelho removido no celular:** alguém desconectou o aparelho em **Aparelhos
  conectados**, ou o WhatsApp encerrou a conexão a partir de outro aparelho.
  É preciso parear de novo.
- **Sessão encerrada pelo WhatsApp:** o WhatsApp desconectou este aparelho por
  outro motivo. É preciso parear de novo.
- **Banimento ou suspensão da conta:** o WhatsApp encerrou a sessão e informou
  banimento ou suspensão da conta.
- **Restrição temporária:** o WhatsApp impede a conta de iniciar conversas ou de
  parear por um tempo. Só resta aguardar.
- **Outra conexão assumiu a sessão:** outro cliente se conectou com a mesma
  sessão.
- **Falha de rede ou de reconexão:** queda de comunicação com o WhatsApp. Pode
  se resolver sozinha; se persistir, use **Reiniciar sessao do Quepasa**.

**Mais de quatro aparelhos conectados não desconecta o número**, mas faz parte
das ligações não chegar à central, mesmo com as mensagens funcionando. Veja a
regra em [Aparelhos conectados](chamadas-whatsapp.md#aparelhos-conectados).

## Reconectar um número

1. Em **WhatsApp › Conexões**, localize o número e use **Reconectar** (ícone de
   QR Code, "novo QR Code / codigo de pareamento").
2. A tela mostra "RECONECTAR — Vincule novamente o numero …" e o aviso de que
   o destino e as configurações são preservados.
3. Gere o **QR Code** ou o **Codigo de pareamento** e confirme no celular, como na
   conexão inicial. O código de pareamento só aparece se o número foi salvo com
   o telefone; caso contrário, use o QR Code.

O que a reconexão preserva:

- A mesma conexão é reaproveitada: o número, o destino das chamadas e as
  demais configurações continuam iguais. Nada precisa ser recriado.
- Se o número também atende mensagens no Hermes pela mesma conexão, o Hermes
  volta a receber as mensagens assim que o número reconecta, sem nova
  configuração.

**Reconectar** só aparece quando faz sentido. Ele não aparece com o número
conectado ou em conexão, porque parear de novo ocuparia outro lugar em
**Aparelhos conectados** e poderia derrubar a conexão que funciona. Também não
aparece com o número **Parado** (basta iniciar) nem com o servidor
indisponível.

Se o WhatsApp estiver limitando os pedidos de pareamento, a tela avisa para
aguardar alguns minutos. Tentar de novo durante o bloqueio só o prolonga.

### Números que também atendem no Hermes

- **Não use "Remover"** para resolver uma desconexão. Remover o número apaga
  também a conexão no WhatsApp (o aparelho sai de **Aparelhos conectados**), e
  o Hermes deixa de receber as mensagens desse número.
- Na coluna **Chamadas**, o aviso **Mensagens ON** é esperado para esses
  números. **Não use** o botão de chave ("Aplicar a politica desta tela"): ele
  desativa o processamento de mensagens da conexão e as mensagens param de
  chegar ao Hermes.

## O que o diagnóstico mostra

Use **Diagnosticar conexao** na linha do número. A página **Diagnóstico de
WhatsApp** mostra:

- **Resumo:** provedor, número, estado, se está habilitado e a hora do
  diagnóstico, com uma conclusão ("Rota aparenta funcionar corretamente", avisos
  ou erros que impedem o funcionamento).
- **Checklist**, com cada item marcado como correto, aviso ou erro:
  - **Servidor Quepasa alcançável**;
  - **Estado da conexão WhatsApp**;
  - **Causa do último desconecte/erro**, quando houver, indicando se é preciso
    um novo pareamento. O texto da causa vem do serviço de conexão e pode
    aparecer em inglês;
  - **Política de chamadas habilitada** e **Processamento de mensagens
    desativado** (veja a observação sobre o Hermes acima);
  - **Posição nos dispositivos conectados** e **Quantidade de dispositivos
    vinculados**, com o link "Como desvincular aparelhos antigos".
- **Timeline:** os eventos recentes da conexão, com data e hora.

O botão **Aparelhos conectados** da mesma linha lista os aparelhos do número e a
posição desta conexão entre eles. O número da coluna **Device** é um
identificador do WhatsApp e não indica a posição.

## Números oficiais da Meta

Os números oficiais (cartão **Meta (Oficial)**) não usam QuePasa: não há QR
Code, código de pareamento nem **Reconectar**. Nesta tela, a conexão oficial
serve para as chamadas; as mensagens continuam com o fornecedor atual do
cliente. A diferença entre as duas modalidades está em
[O que é o QuePasa?](o-que-e-quepasa.md).

### O "ID de negócios" da Sufficit

É o identificador da empresa Sufficit na Meta. Ele é usado quando o responsável
pela conta Meta do cliente adiciona a Sufficit como parceira da conta do
WhatsApp Business (Configurações do negócio › Contas do WhatsApp › Parceiros),
com permissão para gerenciar o número. A tela de ativação oficial mostra o ID,
com botão para copiar, e o passo a passo.

Esse compartilhamento não transfere as mensagens para a Sufficit; só permite
apontar as chamadas de voz para a central. Se a conta já tem outro parceiro na
Meta, a tela pergunta "Este numero ja tem outro parceiro Meta?" e oferece o
caminho por acesso temporário de quem administra a conta.

O ID de negócios não é usado com números conectados pelo QuePasa.

## Exceções

- **Número já cadastrado em outra empresa:** o painel recusa o cadastro; peça a
  transferência ao suporte.
- **"O WhatsApp esta limitando temporariamente os pedidos de pareamento":**
  aguarde alguns minutos antes de tentar de novo.
- **"O WhatsApp restringiu temporariamente esta conta":** não é possível parear
  até a restrição expirar.
- **"A sessão Quepasa não foi encontrada":** remova o número e cadastre de novo
  (veja antes o cuidado com o Hermes).

## Exemplo fictício

A "Clínica Exemplo" atende no Hermes e recebe ligações pelo número
+55 11 90000-0000. Alguém desconectou por engano o aparelho em **Aparelhos
conectados** no celular, e a coluna **Conexao** passou a mostrar
**Desconectado**. O diagnóstico aponta que o WhatsApp removeu o aparelho e que
é preciso um novo pareamento. A recepcionista usa
**Reconectar**, lê o QR Code em **Aparelhos conectados** e, em seguida, o
número volta a **Conectado**: as ligações seguem para a fila "Recepção", como
antes, e as mensagens voltam a chegar ao Hermes.

## Limitações desta página

- Não está confirmado se as mensagens recebidas enquanto o número estava
  desconectado chegam ao Hermes depois da reconexão.
- O WhatsApp pode desconectar aparelhos quando o celular principal fica muito
  tempo sem uso ou sem internet. O prazo é definido pelo WhatsApp e não foi
  confirmado nesta página; consulte a Central de Ajuda do WhatsApp.
- Números que atendem só no Hermes, sem rota de chamadas, não aparecem em
  **WhatsApp › Conexões**. Para reconectá-los, fale com o suporte.

## Fluxos relacionados

- [Chamadas recebidas pelo WhatsApp](chamadas-whatsapp.md)
- [O que é o QuePasa?](o-que-e-quepasa.md)
- [Voltar ao índice do WhatsApp](index.md)
