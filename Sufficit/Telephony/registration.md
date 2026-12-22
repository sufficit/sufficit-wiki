---
title: "Conectar um aparelho ao ramal"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-12-13
revision_note: "Revisão dos dados de registro por PJSIP e WSS."
pending:
  - text: "Aplicativo Sufficit Phone para celular: em piloto no Android; versão para iPhone ainda não distribuída."
    section: "#disponibilidade"
  - text: "Opção CGNAT do ramal: alterada somente pela equipe Sufficit, sem autosserviço no painel."
    section: "#o-aparelho-registra-mas-o-áudio-falha"
redirect_from:
  - /Sufficit/Telephony/configurar-aparelho.html
---

# Conectar um aparelho ao ramal

## Objetivo

Use o mesmo ramal em um computador, celular ou telefone IP. Para configurar um
aparelho manualmente, consulte os dados de [PJSIP](#telefone-ip-ou-outro-aplicativo-dados-digitados)
ou de [WSS](#registrar-por-wss), conforme o tipo de conexão.

## Disponibilidade

| Forma de conectar | Situação |
| --- | --- |
| **Sufficit Phone no Chrome** (extensão do navegador) | Disponível e recomendado para uso no navegador. |
| Zoiper e Linphone, configurados por QR code | Disponível. |
| **Telefone IP ou outro aplicativo**, com os dados digitados | Disponível. Para o MicroSIP, há um [passo a passo com imagens](Softphone/microsip.md). |
| **Cliente SIP compatível com WSS**, configurado manualmente | Disponível. |
| Telefone IP configurado automaticamente pelo endereço MAC | Disponível para modelos compatíveis com o provisionamento da Sufficit. |
| **Aplicativo Sufficit Phone** para celular | Em piloto no Android. A versão para iPhone ainda não é distribuída. |

## Pré-requisitos

- Acesso à área **Telefonia** do painel e um ramal já criado.
- Internet no aparelho. Se a rede da empresa tiver firewall, ela precisa permitir
  o tráfego de voz para os servidores Sufficit (veja
  [Servidores de voz](servers.md#quando-o-modo-direto-pode-falhar)).
- Para trocar a senha do ramal: permissão de administrar os ramais do cliente.

## Onde ficam os dados de conexão

Consulte os dados de conexão no cadastro do ramal, na área de telefonia.
O campo **Usuário** do perfil PJSIP já contém o identificador (ID) do ramal
sem hífens. O número curto, como `6001`, serve para discar.

Você pode consultar os dados sem alterar o cadastro e conectar o mesmo ramal
em vários aparelhos ao mesmo tempo.

## Passos por tipo de aparelho

### Sufficit Phone no Chrome (recomendado)

1. Instale a extensão **Sufficit Phone** no Chrome e entre com a sua conta Sufficit.
2. Escolha os ramais que deseja usar na extensão e salve a seleção.

A extensão registra todos os ramais selecionados ao mesmo tempo, inclusive
os de clientes diferentes. O ramal principal é o padrão para fazer ligações.

A opção **Reconexão SIP** define quanto tempo a extensão tenta se
reconectar antes de mostrar erro (padrão 180 segundos, de 30 a 900).

### Aplicativo Sufficit Phone (celular, piloto)

1. Instale o Sufficit Phone. O QR code de download abre apenas a página do aplicativo.
2. Entre com a sua conta Sufficit.
3. No provisionamento, associe o ramal à instalação pendente. O aplicativo
   recebe a configuração e passa ao estado **Configurado**.

### Zoiper ou Linphone (QR code)

1. Instale o Zoiper ou o Linphone no celular ou computador.
2. Nos dados de conexão do ramal, escolha o QR code do aplicativo.
3. Leia o código pelo aplicativo. No Linphone, use a configuração remota.

O QR code carrega a configuração completa do ramal, com a senha. Mostre-o só a
quem vai usar esse ramal e oculte o código depois. Se o ramal estiver
sem senha cadastrada, o QR code do Zoiper não é gerado.

### Telefone IP ou outro aplicativo (dados digitados)

Para registrar o ramal por **PJSIP**, crie uma conta SIP no telefone ou no aplicativo.

| Campo | Valor |
| --- | --- |
| **Servidor** | `voip.sufficit.com.br` |
| **Porta** | `26498` |
| **Transporte** | TCP (recomendado) ou UDP. Veja [qual transporte usar](transport.md#qual-usar). |
| **Usuário e login de autenticação** | ID do ramal sem hífens. |
| **Senha** | A senha do ramal. |

Se o telefone limitar o tamanho do usuário, quem administra os ramais pode
ativar o **Login curto**. Essa opção cria um segundo usuário de 10 dígitos com
a mesma senha. Ao desativá-la, os aparelhos que usam esse login perdem o registro. Veja
[Aparelhos que exigem login curto](short-login.md).

No MicroSIP, siga [Configurar o ramal no MicroSIP](Softphone/microsip.md), que mostra
cada campo da tela e a [agenda de contatos](Softphone/microsip.md#agenda-de-contatos-opcional).

### Registrar por WSS

Em um cliente SIP compatível com WSS (WebSocket seguro), acrescente `wss-`
ao início do usuário PJSIP padrão. Mantenha o hífen do prefixo. O Sufficit Phone
para Chrome faz essa configuração automaticamente.

| Campo | Valor |
| --- | --- |
| **Servidor** | `https://voip.sufficit.com.br`, com o caminho `/ws` opcional. |
| **URL do WebSocket**, se solicitada | `wss://voip.sufficit.com.br` ou `wss://voip.sufficit.com.br/ws` |
| **Porta**, se solicitada | `443` |
| **Usuário e login de autenticação** | `wss-` seguido do ID do ramal sem hífens. |
| **Senha** | A mesma senha do ramal. |

Para o ID fictício `12345678-1234-4abc-8def-1234567890ab`, o usuário PJSIP é
`1234567812344abc8def1234567890ab` e o usuário WSS é
`wss-1234567812344abc8def1234567890ab`.

### Telefone IP com configuração automática (pelo MAC)

Cadastre o aparelho no serviço de provisionamento com os seguintes dados.

1. Informe o **endereço MAC** da etiqueta, o fabricante, o modelo e o nome do telefone.
2. Para restringir a entrega à rede do local, informe o **IPv4 público autorizado**.
   Deixe esse campo em branco para usar o modo de aprendizado.
3. Associe o **ramal** ao telefone.

Configure o telefone para buscar os dados no servidor de provisionamento.
Confira o resultado da entrega no cadastro do telefone. Os estados possíveis
são **Entregue**, **Entregue sem credenciais** e **Falha na entrega**.
Depois, confirme o registro do ramal no próprio aparelho.

### Buscar a configuração atualizada

Depois de alterar a configuração de um telefone provisionado, você pode pedir
ao suporte que solicite uma nova busca. O aparelho precisa estar registrado e
aceitar o comando do fabricante. Faça isso fora de uma ligação, pois alguns
modelos reiniciam ao receber o pedido.

Na ficha do telefone, confira se há uma entrega de configuração com horário
posterior ao pedido. Se a mudança exigir reinicialização, confira também se o
ramal voltou a registrar e teste a função alterada.

## Testar

1. Confira se o aparelho indica que o ramal está registrado.
2. Faça uma ligação e confirme que os dois lados conseguem se ouvir.
3. Ligue para o ramal a partir de outro telefone e atenda no aparelho configurado.

## Regras da senha do ramal

| Regra | Detalhe |
| --- | --- |
| Formato | Exatamente 10 caracteres: letras, números ou `! $ & *`. Outros símbolos, como `@`, não são aceitos. |
| Senha gerada | O gerador evita caracteres parecidos, como 0 e O, 1 e l. |
| Senha padrão do cliente | Se houver uma senha padrão, os ramais novos criados sem senha própria usam esse valor. Cada ramal pode ter sua própria senha. Para voltar à senha padrão, selecione essa opção e salve o ramal. |
| Troca de senha | Ao salvar uma nova senha, atualize os aparelhos que usam a senha do ramal para que voltem a registrar. O Sufficit Phone usa a conta Sufficit para entrar. |
| Sigilo | Mostre a senha, o QR code ou os dados copiados somente a quem vai usar o ramal. |

## Exceções

### "Senha incorreta" ou "não registrado"

Confira, nesta ordem:

1. **Usuário:** use o mesmo valor nos campos de usuário e de autenticação.
   Em PJSIP, use o ID sem hífens ou o login curto, se estiver ativo. Em WSS,
   confira o [usuário com o prefixo `wss-`](#registrar-por-wss).
2. **Senha:** revise caracteres parecidos (O e 0, l e 1). Se a senha foi trocada
   recentemente, atualize todos os aparelhos.
3. **Servidor, porta e transporte:** confira os dados do perfil escolhido.
4. **Internet e firewall:** o aparelho precisa alcançar o servidor de voz.
5. **QR code:** refaça a leitura.

"Senha incorreta" no aparelho nem sempre significa senha digitada errada: usuário
ou login trocados também produzem essa mensagem. Antes de pedir uma nova senha,
confira os itens acima.

### O ramal registra, mas não toca nas filas

Um aparelho registrado pode estar em "Não perturbe" ou Offline. Veja
[Presença do ramal e "Não perturbe"](presence.md) e
[Filas: ramal ocupado, sem resposta e sem aparelho](queues.md).

### O aparelho registra, mas o áudio falha

Áudio mudo ou só de um lado costuma vir da rede (NAT, CGNAT da operadora, SIP ALG
do roteador). Só a equipe Sufficit pode alterar a opção **CGNAT**. Peça ao suporte
que confira esse ajuste e informe o ramal e um exemplo de ligação com problema.
Para problemas em chamadas encaminhadas entre servidores, veja
[Servidores de voz](servers.md#áudio-das-chamadas-encaminhadas).

### "Senha indisponível para este ramal"

O painel não tem a senha para mostrar. Peça a quem administra os ramais do
cliente para definir uma nova senha.

## Exemplo fictício

Na Clínica Exemplo, a recepcionista usa o ramal 6005 no Chrome e em um telefone
de mesa. A extensão funciona, mas o telefone indica “senha incorreta”. O técnico
usou `6005` como usuário. Ao preencher os campos de usuário e de autenticação
com o ID do ramal sem hífens, ele consegue registrar o telefone com a mesma senha.

## Fluxos relacionados

- [Servidores de voz](servers.md)
- [Ramal em ONT Nokia ou Alcatel-Lucent](ont.md) — configuração obrigatória para receber chamadas.
- [Aparelhos que exigem login curto](short-login.md) — Cisco SEP, ATA 200, TIP 120 e outros.
- [Presença do ramal e "Não perturbe"](presence.md)
- [Ramal, caixa postal e siga-me](extensions.md)
- [Filas: ramal ocupado, sem resposta e sem aparelho](queues.md)
- [Voltar ao índice de Telefonia](index.md)
