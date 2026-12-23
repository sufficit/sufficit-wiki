---
title: "Configurar o ramal no MicroSIP"
namespace: Sufficit.Telephony.Softphone
area: Telefonia
revised: 2026-12-23
revision_note: "Telas e nomes dos campos conferidos no MicroSIP 3.23.11 em português."
---

# Configurar o ramal no MicroSIP

O MicroSIP é um softphone gratuito para Windows, feito por terceiros. Com ele, o computador faz e recebe as chamadas do ramal. Esta página mostra o que preencher em cada campo.

**Estes dados valem só para o MicroSIP.** Se a configuração for em outro sistema com **WSS**, **WebRTC**, porta `443` ou usuário com `wss-`, o domínio e a porta são outros: siga [Registrar o ramal por WSS](../wss.md).

## Antes de começar

1. Baixe o MicroSIP no [site oficial](https://www.microsip.org/downloads) e instale.
2. No cadastro do ramal, na área de telefonia do painel, separe o **ID do ramal sem hífens** (campo **Usuário** do perfil PJSIP) e a **senha do ramal**. Veja [Onde ficam os dados de conexão](../registration.md#onde-ficam-os-dados-de-conexão).

## Passo 1: abrir a tela da conta

![Tela do MicroSIP: a seta à direita das abas abre o menu, e a primeira opção é Adicionar conta](images/microsip/menu.png)

1. Clique na seta à direita das abas.
2. Escolha **Adicionar conta...**. Se a conta já existe, escolha **Editar conta**.

## Passo 2: preencher os campos

[![Janela Conta do MicroSIP com dez campos numerados e o valor de cada um, repetidos na tabela abaixo](images/microsip/account.png)](images/microsip/account.png)

Clique na imagem para ampliar. Os textos entre colchetes, como `[ID do ramal]`, devem ser trocados pelos dados do seu ramal.

| Nº | Campo (nome em inglês) | O que colocar |
| --- | --- | --- |
| 1 | **Nome da conta** (Account Name) | Um nome livre, como `Ramal 6001`. |
| 2 | **Servidor SIP** (SIP Server) | `voip.sufficit.com.br:26498` |
| 3 | **Usuário** (Username) | ID do ramal, sem hífens: 32 letras e números. O número curto, como `6001`, não serve. |
| 4 | **Domínio** (Domain) | No MicroSIP, `voip.sufficit.com.br:26498`, igual ao Servidor SIP. Sem a porta, o ramal registra, mas não consegue ligar. Em [WSS](../wss.md), o domínio vai sem porta. |
| 5 | **Login** | O mesmo ID do campo Usuário. |
| 6 | **Senha** (Password) | A senha do ramal. |
| 7 | **Nome de exibição** (Display Name) | O nome de quem usa o ramal. Opcional. |
| 8 | **Criptografia de mídia** (Media Encryption) | **Desativado**. |
| 9 | **Transporte** (Transport) | **TCP**. O MicroSIP vem com UDP: é preciso trocar. |
| 10 | **Permitir reescrita de IP** (Allow IP Rewrite) | Desmarcado. |

Deixe os outros campos como estão, inclusive o **Proxy SIP**, que fica em branco. Depois, clique em **Salvar**.

## Passo 3: testar

1. Confira se o rodapé do MicroSIP mostra **Online**.
2. Ligue para [`*43`](../echo.md) e confirme que você ouve a própria voz.
3. Ligue para o ramal a partir de outro telefone e atenda no MicroSIP.

## Se algo der errado

| O que aparece | Causa provável | O que fazer |
| --- | --- | --- |
| A ligação completa, mas ninguém ouve nada, nem no [`*43`](../echo.md) | O roteador pode estar alterando a ligação (**SIP ALG**). | Siga [Ligação muda: usar TLS](#ligação-muda-usar-tls). |
| **Bad Request** ao ligar, com o ramal registrado | Transporte em **UDP+TCP**. O registro vai por UDP e a ligação, que é uma mensagem maior, passa para TCP. Em algumas redes ela chega incompleta ao servidor. | Em **Editar conta**, escolha **TCP** e desmarque **Permitir reescrita de IP**. |
| Registra, mas nenhuma ligação sai | **Domínio** sem a porta. O registro usa o Servidor SIP, mas a ligação usa o Domínio e vai para a porta errada. | Em **Editar conta**, deixe o Domínio como `voip.sufficit.com.br:26498`. |
| **Os dados contêm caracteres inválidos** ao salvar | Espaço, colchete ou outro símbolo no Usuário ou no Login. | Cole de novo só o ID, sem espaços. |
| **Senha incorreta** | Usuário, Login ou Senha diferentes do cadastro. | Confira os três campos. Veja ["Senha incorreta" ou "não registrado"](../registration.md#senha-incorreta-ou-não-registrado). |
| Não registra com **TLS** | A porta `26498` não aceita TLS. | Use a porta `26500` no Servidor SIP e no Domínio, ou volte para **TCP** na `26498`. |
| Registra, mas não toca nas filas | "Não perturbe" ligado no MicroSIP (botão **DND**). | Desligue o **DND**. Veja [Presença do ramal e "Não perturbe"](../presence.md). |

Se o problema continuar, envie ao suporte o ramal, o horário da tentativa e a mensagem que apareceu.

## Ligação muda: usar TLS

Use esta configuração se o ramal registra e a ligação completa, mas fica sem som nos dois sentidos. Com **TLS**, a sinalização vai criptografada e o roteador não consegue alterá-la.

1. Em **Editar conta**, mude só estes três campos:
   - **Servidor SIP**: `voip.sufficit.com.br:26500`
   - **Domínio**: `voip.sufficit.com.br:26500`
   - **Transporte**: **TLS**
2. Deixe a **Criptografia de mídia** em **Desativado** e clique em **Salvar**.
3. Feche o MicroSIP pelo ícone perto do relógio e abra de novo.
4. Ligue para [`*43`](../echo.md) e confirme que você ouve a própria voz.

Se o som voltar, o ramal pode continuar em TLS. Peça também a quem cuida do roteador para desligar o [SIP ALG](../transport.md#o-que-muda-e-o-que-não-muda), que pode afetar outros aparelhos da rede. Se continuar mudo, informe ao suporte o ramal e o horário do teste.

## Agenda de contatos (opcional)

O MicroSIP pode mostrar os contatos da empresa. No painel, gere o endereço da agenda do MicroSIP e cole em **Configurações**, no campo **Diretório de usuários**. O endereço é pessoal e abre a agenda sem login: não compartilhe. Gerar um novo invalida o anterior.

## Fluxos relacionados

- [Conectar um aparelho ao ramal](../registration.md)
- [Transporte da conexão do aparelho: TCP, UDP e WSS](../transport.md)
- [Não recebo ou não consigo fazer chamadas](../troubleshooting.md)
- [Voltar aos softphones](index.md)
