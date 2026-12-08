---
title: "Conectar um aparelho ao ramal"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-11-30
pending:
  - text: "Aplicativo Sufficit Phone para celular: em piloto no Android; versão para iPhone ainda não distribuída."
    section: "#disponibilidade"
  - text: "Opção CGNAT do ramal: alterada somente pela equipe Sufficit, sem autosserviço no painel."
    section: "#o-aparelho-registra-mas-o-áudio-falha"
---

# Conectar um aparelho ao ramal

## Objetivo

Mostrar como fazer um ramal tocar em um computador, celular ou telefone IP: onde
ficam os dados de conexão no painel, qual opção escolher para cada aparelho e o
que conferir quando o aparelho não registra.

## Disponibilidade

| Forma de conectar | Situação |
| --- | --- |
| **Sufficit Phone no Chrome** (extensão do navegador) | Disponível. É a opção marcada como **Recomendado** no painel. |
| Zoiper e Linphone, configurados por QR code | Disponível. |
| **Telefone IP ou outro aplicativo** (MicroSIP, por exemplo), com os dados digitados | Disponível. |
| Telefone IP configurado automaticamente pelo MAC, em **Provisionamento › Meu Provisionamento** | Disponível para os modelos listados na própria tela. |
| **Aplicativo Sufficit Phone** para celular | Em piloto no Android. A versão para iPhone ainda não é distribuída. |

## Pré-requisitos

- Acesso à área **Telefonia** do painel e um ramal já criado.
- Internet no aparelho. Se a rede da empresa tiver firewall, ela precisa permitir
  o tráfego de voz para os servidores Sufficit (veja
  [Servidores de voz](servidores-voz.md#quando-o-modo-direto-pode-falhar)).
- Para trocar a senha do ramal: permissão de administrar os ramais do cliente.

## Onde ficam os dados de conexão

1. No painel, abra **Telefonia › Ramais & Chamadas › Extensões** e escolha o ramal.
2. Na tela do ramal, no quadro **Conectar um aparelho**, clique em **Conectar este ramal**.
3. A tela **Conectar o ramal** tem três etapas: **Escolher**, **Conectar** e **Testar**.

O passo a passo só mostra dados: ele não altera o ramal. Você pode repeti-lo para
cada aparelho; um mesmo ramal pode ficar conectado em mais de um aparelho ao
mesmo tempo (por exemplo, no Chrome e num telefone IP).

## Passos por tipo de aparelho

Na etapa **Escolher** ("Onde este ramal vai tocar?"), selecione uma opção e clique
em **Continuar**.

### Sufficit Phone no Chrome (recomendado)

1. Instale a extensão **Sufficit Phone** no Chrome (botão **Abrir na Chrome Web Store**).
2. Clique no ícone da extensão e entre com a sua conta Sufficit. Não é preciso
   digitar a senha do ramal.
3. Escolha os ramais em **Telefonia › Ramais & Chamadas › Sufficit Phone**
   (seção **Ramais no Sufficit Phone**) e clique em **Salvar ramais**. Todos os
   ramais escolhidos registram ao mesmo tempo, inclusive de clientes diferentes;
   o principal é usado por padrão nas ligações.

Na mesma tela, **Reconexão SIP** define quanto tempo a extensão tenta se
reconectar antes de mostrar erro (padrão 180 segundos, de 30 a 900).

### Aplicativo Sufficit Phone (celular, piloto)

1. Instale o aplicativo pelo botão **Baixar o Sufficit Phone** ou pelo QR code da
   tela. Esse QR code só abre a página de download; não contém dados do ramal.
2. No aplicativo, toque em **Entrar com a Sufficit** e conclua o login. Não é
   preciso digitar a senha do ramal.
3. No painel, em **Meu Provisionamento › Aplicativos conectados**, a instalação
   aparece como **Pendente**. Escolha o ramal em **Ramal desta instalação**. O
   aplicativo se configura sozinho e passa a **Configurado**.

### Zoiper ou Linphone (QR code)

1. Instale o Zoiper ou o Linphone no celular ou computador.
2. No aplicativo, escolha a leitura de QR code (no Linphone, **buscar
   configuração remota**).
3. Na tela do painel, clique em **Mostrar QR code** e aponte a câmera.

O QR code carrega a configuração completa do ramal, com a senha. Mostre-o só a
quem vai usar esse ramal e clique em **Ocultar QR code** depois. Se o ramal estiver
sem senha cadastrada, o QR code do Zoiper não é gerado.

### Telefone IP ou outro aplicativo (dados digitados)

A tela **Dados para registrar o ramal** mostra, com botão de copiar em cada campo:
**Protocolo**, **Servidor**, **Porta**, **Transporte**, **Usuário** e **Senha**
(clique em **Mostrar** para ver a senha).

- Copie os valores exatamente como aparecem, um campo por vez.
- O servidor é `voip.sufficit.com.br`. Não use o nome de um servidor específico:
  isso tira do aparelho o redirecionamento automático (veja
  [Servidores de voz](servidores-voz.md#qual-endereço-usar)).
- Use a porta e o transporte mostrados na tela (o transporte indicado é TCP). As
  diferenças entre TCP, UDP e WSS estão em
  [Transporte da conexão do aparelho](transporte-sip.md).
- O **Usuário** é uma sequência longa de letras e números, não o número do ramal.
  Use esse mesmo valor nos campos de usuário e de login (autenticação) do
  aparelho. O número curto do ramal (por exemplo, 6001) serve para discar, não
  para registrar.
- Alguns telefones não aceitam um usuário tão longo. Nesse caso, quem administra
  os ramais pode ligar o **Login curto**, no quadro **Login curto para aparelhos**
  da tela do ramal: ele cria um segundo usuário numérico de 10 dígitos, com a
  mesma senha. Ao desligá-lo, os aparelhos configurados com ele deixam de registrar.

No MicroSIP, a agenda de contatos do cliente pode ser ligada em
**Telefonia › Ramais & Chamadas › Agenda do MicroSIP** (o endereço gerado é
pessoal e dá acesso à agenda sem login; não compartilhe).

### Telefone IP com configuração automática (pelo MAC)

Em **Provisionamento › Meu Provisionamento**, use **Adicionar um telefone IP ›
Começar** e informe:

1. **Endereço MAC** (está na etiqueta do telefone), **Fabricante e modelo**
   (só aparecem modelos compatíveis) e **Nome do telefone**.
2. **IPv4 público autorizado (opcional)**: deixe em branco para o modo de
   aprendizado ou informe o IP público do local para que só essa rede receba a
   configuração.
3. **Ramal** que o telefone deve usar.

O telefone baixa a configuração, já com usuário e senha, quando é configurado para
buscar o servidor de provisionamento. A ficha do telefone mostra se a
**Configuração** foi **Entregue**, **Entregue sem credenciais** ou teve
**Falha na entrega**. Configuração entregue não prova que o ramal registrou:
confira o registro no próprio aparelho.

### Buscar a configuração atualizada

Depois de alterar a configuração de um telefone provisionado, você pode pedir
ao suporte que solicite uma nova busca. O aparelho precisa estar registrado e
aceitar o comando do fabricante. Faça isso fora de uma ligação, pois alguns
modelos reiniciam ao receber o pedido.

Na ficha do telefone, confira se há uma entrega de configuração com horário
posterior ao pedido. Se a mudança exigir reinicialização, confira também se o
ramal voltou a registrar e teste a função alterada.

## Testar

Na etapa **Testar**, marque as três conferências:

1. O aparelho mostra o ramal como registrado ("Registrado", "Online" ou indicador verde).
2. Fiz uma ligação e ouvi o outro lado.
3. Recebi uma ligação neste aparelho.

Com as três marcadas, a tela mostra **Ramal ... conectado**. Use **Conectar outro
aparelho** para repetir o processo.

## Regras da senha do ramal

| Regra | Detalhe |
| --- | --- |
| Formato | Exatamente 10 caracteres: letras, números ou `! $ & *`. Outros símbolos, como `@`, não são aceitos. |
| Senha gerada | O botão **Gerar** cria uma senha sem caracteres parecidos (0 e O, 1 e l), mais fácil de digitar em teclado de telefone. |
| Senha padrão do cliente | O cliente pode ter uma senha comum a todos os seus ramais, para facilitar a instalação. Ela é usada nos ramais novos criados sem senha. É uma facilidade, não uma obrigação: cada ramal pode ter outra senha. O botão **Usar a senha padrão do cliente** preenche a nova senha com ela; nada é salvo até você salvar o ramal. |
| Troca de senha | Ao salvar uma **Nova senha**, os aparelhos já conectados param de registrar até receberem a senha nova. Aplicativos que entram com a conta Sufficit (Chrome e Sufficit Phone) não pedem a senha do ramal. |
| Sigilo | Mostre a senha, o QR code ou os dados copiados somente a quem vai usar o ramal. |

## Exceções

### "Senha incorreta" ou "não registrado"

Confira, nesta ordem:

1. **Usuário:** o aparelho deve usar o **Usuário** da tela de conexão (ou o
   login curto), tanto no usuário quanto no login de autenticação. Usar o número
   curto do ramal é a causa mais comum de recusa.
2. **Senha:** revise caracteres parecidos (O e 0, l e 1). Se a senha foi trocada
   recentemente, atualize todos os aparelhos.
3. **Servidor, porta e transporte:** os mesmos da tela, sem erros de digitação no
   nome do servidor.
4. **Internet e firewall:** o aparelho precisa alcançar o servidor de voz.
5. **QR code:** refaça a leitura.

"Senha incorreta" no aparelho nem sempre significa senha digitada errada: usuário
ou login trocados também produzem essa mensagem. Antes de pedir uma nova senha,
confira os itens acima.

### O ramal registra, mas não toca nas filas

Um aparelho registrado pode estar em "Não perturbe" ou Offline. Veja
[Presença do ramal e "Não perturbe"](presenca-ramal.md) e
[Filas: ramal ocupado, sem resposta e sem aparelho](filas-ramal-ocupado.md).

### O aparelho registra, mas o áudio falha

Áudio mudo ou só de um lado costuma vir da rede (NAT, CGNAT da operadora, SIP ALG
do roteador). O ajuste **CGNAT** aparece na tela do ramal, no quadro **Rede e
NAT**, mas é alterado somente pela equipe Sufficit: peça ao suporte, informando o
ramal e um exemplo de ligação com problema. Os casos e o ajuste entre servidores
estão em [Servidores de voz](servidores-voz.md#áudio-das-chamadas-encaminhadas).

### "Senha indisponível para este ramal"

O painel não tem a senha para mostrar. Peça a quem administra os ramais do
cliente para definir uma nova senha.

## Exemplo fictício

A "Clínica Exemplo" quer o ramal 6005 na recepção, no Chrome e num telefone IP de
mesa. A recepcionista instala a extensão Sufficit Phone, entra com a conta dela e
escolhe o 6005. Para o telefone de mesa, o técnico abre **Conectar este ramal ›
Telefone IP ou outro aplicativo**, copia servidor, porta, transporte, usuário e
senha, e digita no telefone. O telefone mostra "senha incorreta": o técnico tinha
colocado 6005 como usuário. Trocando pelo **Usuário** da tela, o telefone registra
e as três conferências da etapa **Testar** passam.

## Fluxos relacionados

- [Servidores de voz](servidores-voz.md)
- [Presença do ramal e "Não perturbe"](presenca-ramal.md)
- [Ramal, caixa postal e siga-me](ramal-caixa-postal-siga-me.md)
- [Filas: ramal ocupado, sem resposta e sem aparelho](filas-ramal-ocupado.md)
- [Voltar ao índice de Telefonia](index.md)
