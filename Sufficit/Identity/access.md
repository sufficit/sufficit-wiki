---
title: "Acesso ao painel: login, senha e permissões"
namespace: Sufficit.Identity
area: Identidade e acesso
revised: 2026-11-30
pending:
  - text: "A empresa cliente não cadastra nem remove usuários sozinha: a liberação é feita pela equipe Sufficit, a pedido."
    section: "#usuários-da-empresa-quem-libera-o-acesso"
redirect_from:
  - /Sufficit/Identity/acesso-ao-painel.html
---

# Acesso ao painel: login, senha e permissões

Esta página explica como entrar no painel Sufficit, o que fazer quando a senha não funciona, como proteger a conta com uma segunda etapa e por que um menu ou uma página pode não aparecer para você.

## Disponibilidade e pré-requisitos

- O painel fica em **blazor.sufficit.com.br**. Ao clicar em **Entrar**, você é levado à página de login da Sufficit, em **identity.sufficit.com.br**. Depois de autenticado, volta ao painel.
- Você precisa de uma conta (e-mail e senha, ou um provedor vinculado) **e** de acesso liberado para pelo menos uma empresa. Criar uma conta não dá acesso, por si só, aos dados de nenhuma empresa.
- O que cada pessoa vê no painel depende das permissões liberadas para ela em cada empresa.

## Formas de entrar

Na página de login aparecem, conforme o que estiver disponível:

| Forma | Como funciona |
| --- | --- |
| **E-mail** e **Senha** | Informe o e-mail da sua conta e a senha e clique em **Entrar**. Marque **Manter conectado** para não precisar entrar de novo a cada visita neste navegador. |
| **Entrar com Google** / **Entrar com Facebook** | Usa a sua conta desse provedor. Funciona quando o provedor informa o mesmo e-mail da sua conta ou quando o provedor já foi vinculado em **Minha conta › Logins externos**. |
| **Entrar com passkey** | Entrada sem senha, com biometria, PIN do aparelho ou chave de segurança. Só aparece em navegadores compatíveis e só funciona depois que você cadastrou uma passkey (veja [Passkeys](#passkeys)). |

Não há entrada por código enviado por e-mail, nem por conta Microsoft. Os códigos de 6 dígitos que aparecem no login são da autenticação em duas etapas, gerados pelo seu aplicativo autenticador.

Se você já estiver autenticado, a página mostra **Você já está autenticado**, com **Continuar com esta conta** ou **Usar outra conta**.

### Mensagens comuns no login

| Mensagem | O que fazer |
| --- | --- |
| **Usuário ou senha inválidos.** | Confira o e-mail e a senha. Se não lembrar a senha, use [Esqueceu a senha?](#esqueci-a-senha). |
| **Não foi possível entrar com essa senha. Tente novamente, recupere a senha ou entre com o provedor que já utiliza.** | A conta pode ter sido criada pelo Google ou Facebook. Entre pelo provedor ou recupere a senha. |
| **Login não permitido. Confirme seu e-mail ou contate o suporte.** | O e-mail da conta ainda não foi confirmado. Use **Reenviar confirmação de e-mail** na página de login. |
| **Conta bloqueada por muitas tentativas. Tente novamente mais tarde.** | Aguarde e tente de novo. Não insista com senhas diferentes; use a recuperação de senha. |
| **Muitas tentativas de entrar nesta conta. Confirme que você não é um robô e tente de novo.** | Responda à verificação exibida e tente novamente. |
| **Muitas tentativas a partir desta rede. Aguarde alguns minutos e tente de novo.** | Aguarde alguns minutos antes de tentar outra vez. |
| **A página de login expirou. Recarregue-a e tente novamente.** | Recarregue a página e entre de novo. |

## Esqueci a senha

1. Na página de login, clique em **Esqueceu a senha?**.
2. Informe o **E-mail** da conta, responda à verificação de segurança e clique em **Enviar link de redefinição**.
3. A tela mostra **Se o e-mail existir, você receberá instruções para redefinir a senha.** Essa mensagem é sempre a mesma, exista ou não uma conta com esse e-mail, por segurança.
4. Abra o e-mail **Redefinir senha** e clique no link. Na tela **Redefinir senha**, informe a **Nova senha**, repita em **Confirmar senha** e clique em **Redefinir**.

Ao redefinir a senha, as sessões abertas da conta são encerradas. Entre de novo nos aparelhos e aplicativos que você usa.

Se aparecer **Link de redefinição inválido ou expirado.**, use **Solicitar novo link** e repita o processo com o e-mail mais recente.

### O e-mail de redefinição não chegou

O link só é enviado quando o endereço informado corresponde a uma conta **com e-mail confirmado**. Para evitar abuso, pedidos repetidos em sequência também podem não gerar um novo envio.

1. Procure nas pastas de spam, lixo eletrônico e promoções, pelo assunto **Redefinir senha**.
2. Confira se digitou o mesmo e-mail usado no cadastro do acesso, sem espaços nem erros de digitação.
3. Se você nunca confirmou o e-mail, use primeiro **Reenviar confirmação de e-mail** na página de login, confirme pelo link recebido e depois peça a redefinição.
4. Se a conta foi criada pelo Google ou Facebook, você pode simplesmente entrar pelo mesmo provedor.
5. Aguarde alguns minutos antes de pedir outro link e use o e-mail mais recente.
6. Se ainda assim não receber, fale com o suporte informando o e-mail da conta e a empresa. A equipe não pede sua senha.

## Autenticação em duas etapas

A autenticação em duas etapas (2FA) acrescenta um código de 6 dígitos de um aplicativo autenticador ao login com senha.

**Ativar:** em **Minha conta**, abra **Autenticação em 2 etapas**, clique em **Configurar aplicativo autenticador**, leia o QR code no aplicativo (ou digite a chave exibida), informe o **Código de verificação** e clique em **Ativar duas etapas**. Em seguida, guarde os **Códigos de recuperação**: eles não são exibidos de novo e cada um funciona uma única vez.

**Entrar com 2FA:** depois da senha, informe o código do aplicativo e clique em **Verificar**. A opção **Lembrar este dispositivo e manter a sessão por 30 dias** dispensa o código nesse aparelho durante esse período.

**Perdeu o celular:** na tela do código, clique em **Usar código de recuperação** e informe um dos códigos guardados. Depois, em **Autenticação em 2 etapas**, use **Reconfigurar autenticador** com o aparelho novo e **Gerar novos códigos**. Sem aplicativo e sem códigos de recuperação, fale com o suporte.

Se o código for recusado, ative data e hora automáticas no celular, espere o próximo código e tente de novo.

## Passkeys

Uma passkey permite entrar sem digitar senha, com a biometria ou o PIN do aparelho ou com uma chave de segurança. Para cadastrar, entre normalmente e abra **Minha conta › Passkeys (WebAuthn)** › **Adicionar passkey**. Nas próximas vezes, use **Entrar com passkey** na página de login. Se a conta tiver duas etapas ativada, o login por passkey pode ainda pedir a segunda etapa.

## Minha conta

Em **Minha conta** (na página de login da Sufficit, depois de entrar) você encontra **Alterar senha**, **Autenticação em 2 etapas**, **Passkeys (WebAuthn)**, **Logins externos**, **Aplicações conectadas** e **Sessões ativas**. Em **Sessões ativas**, **Encerrar todas as sessões e acessos** desconecta a conta em todos os aparelhos; use essa opção se suspeitar que alguém usou sua conta, e troque a senha em seguida.

## Escolher a empresa

As permissões são liberadas por empresa. Uma mesma pessoa pode ter acesso a várias empresas, com permissões diferentes em cada uma.

- Se você tem acesso a uma única empresa, o painel a seleciona automaticamente.
- Se tem acesso a mais de uma, as áreas que dependem de empresa mostram **Selecione um cliente**. Clique em **Selecionar cliente**, pesquise pelo nome em **Pesquisar** e escolha a empresa na lista. **Limpar** desfaz a seleção.
- A empresa escolhida fica no endereço da página. Um link copiado abre a mesma empresa para quem também tem acesso a ela; para quem não tem, o painel não abre os dados.

Antes de alterar qualquer configuração, confira se a empresa selecionada é a correta.

## Usuários da empresa: quem libera o acesso

Hoje a empresa cliente não cadastra, convida nem remove usuários por conta própria no painel. As telas de gestão de usuários e de permissões são usadas pela equipe Sufficit.

Para liberar, alterar ou retirar o acesso de alguém, peça ao suporte, a partir de um contato autorizado da empresa, informando:

- o e-mail da pessoa;
- a empresa;
- o que ela precisa acessar (por exemplo, acompanhar o painel de telefonia, ouvir chamadas, consultar boletos);
- no caso de desligamento, que o acesso deve ser retirado.

Quem ainda não tem conta recebe um e-mail para criar a senha. Quem já tem conta passa a ver o novo acesso depois de sair e entrar de novo.

Retirar o acesso de uma pessoa a uma empresa não apaga a conta dela: ela continua podendo entrar, mas deixa de ver os dados daquela empresa. Como uma sessão aberta pode manter o acesso anterior até a pessoa sair, peça também que as sessões dela sejam encerradas quando o desligamento for imediato.

## "Sem permissão" ou menu que não aparece

O painel mostra cada área somente para quem tem a permissão correspondente **na empresa selecionada**.

| O que você vê | O que significa |
| --- | --- |
| Um item de menu não aparece | Você não tem a permissão daquela área. |
| **Acesso restrito** — "Parece que você está tentando acessar um recurso ao qual ainda não possui permissão." | Sua conta está autenticada, mas não tem permissão para essa página ou para essa empresa. **Trocar de Usuário** permite entrar com outra conta. |
| **Autenticação** — "recurso disponível somente para membros" | Você não está autenticado. Clique em **Entrar**. |
| A área pede **Selecione um cliente** | A página depende de uma empresa. Escolha a empresa antes. |

**Depois de receber uma permissão nova, saia do painel e entre novamente.** As permissões são carregadas no momento do login; uma sessão aberta antes da liberação continua mostrando o acesso antigo.

Se mesmo depois de entrar de novo a área continuar indisponível, confira se a empresa selecionada é aquela em que o acesso foi liberado e informe ao suporte o e-mail da conta, a empresa e o endereço da página.

## Exemplo ilustrativo

A Clínica Exemplo pede ao suporte acesso ao painel de telefonia para a recepcionista Ana, que ainda não tem conta. Ana recebe um e-mail para criar a senha, entra pelo painel e a empresa é selecionada automaticamente, porque é a única à qual ela tem acesso. Mais tarde, a clínica pede que Ana também possa ouvir chamadas. Ana só vê a nova opção depois de sair e entrar de novo.

## Limitações desta página

- Não há, hoje, autosserviço para a empresa cliente gerenciar os próprios usuários; se essa tela passar a existir, esta página será atualizada.
- O número de tentativas antes do bloqueio, o tempo de bloqueio e a validade do link de redefinição dependem da configuração do serviço e não são informados aqui.
- Os provedores externos exibidos na página de login podem mudar; vale o que a página mostrar.

## Páginas relacionadas

- [Boletos, pagamentos e vencimento](../Finance/payments.md)
- [Conectar um aparelho ao ramal](../Telephony/registration.md)
- [Presença do ramal e "Não perturbe"](../Telephony/presence.md)
