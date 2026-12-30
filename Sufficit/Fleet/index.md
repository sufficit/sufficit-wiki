---
title: Guia do Sufficit Fleet
namespace: Sufficit.Fleet
area: Sufficit Fleet
revised: 2026-12-29
revision_note: "Transcrição de mensagens de voz na triagem do Hermes. Reavaliação de pedidos complementados na fila de suporte do Hermes. Dossiê privado por conversa e conferência de mensagens novas antes da resposta no Hermes. Retomada de dependências e verificações antes da revisão no GitHub. Triagem silenciosa e encaminhamento ao especialista no Hermes. Reclassificação de pendências no GitHub. Contagem de pendências e correção de relatórios de encerramento. Validação da voz, do nome falado e da pronúncia antes de liberar chamadas externas. Transferência para ramais, telefone de destino e idempotência nas ferramentas de voz."
redirect_from:
  - /ai/fleet/
---

# Guia do Sufficit Fleet

O Fleet organiza o trabalho de agentes. Você pode configurar agentes, acompanhar suas tarefas e definir quando eles participam de uma conversa. A disponibilidade dos canais depende da configuração da sua empresa e das permissões da sua conta.

Nas versões com configuração de encerramento por contexto, quem pode administrar
agentes no contexto da empresa pode consultar ou editar suas instruções de
revisão via `GET/PUT /api/fleet/v1/contexts/prompt`. Use `contextId` com o contexto
autorizado e `key` com `github.closure-review.instruction` ou
`github.closure-review.return`. Nas versões com configuração de conflitos,
use `github.conflict-recovery.instruction` para PRs internos ou
`github.external-conflict.instruction` para PRs externos. Na edição, informe o `overrideVersion` retornado
pela consulta como `expectedVersion`, o mesmo `contextId` como `auditContextId`,
`kind` como `contract`, o texto e o motivo. Antes da primeira edição, o contexto
herda o texto padrão. As permissões de ferramentas continuam sendo verificadas
pelo Fleet.

## Gerar um token para a API

Em **Meus tokens do Fleet**, confirme seu login no Identity, dê um nome ao token e escolha por quantos dias o aplicativo precisa de acesso. Para uma manutenção de um dia, informe **1**. Clique em **Gerar token** e guarde o valor exibido.

Nas versões com validação de prazo, o campo **Validade em dias** mostra o intervalo permitido no seu ambiente. Se o Identity informar um limite menor, ajuste o prazo no mesmo formulário e tente novamente.

## Acompanhamento após uma correção

Nas versões com esta regra de encerramento, o revisor pode concluir uma solicitação de correção depois de conferir a entrega e os testes internos disponíveis. Quando o reteste depende de um usuário que a equipe não consegue contatar diretamente ou de uma instalação à qual a equipe não tem acesso, a confirmação fica como acompanhamento. O registro informa o que foi testado e o que ainda falta confirmar no aparelho original. Se o problema voltar, um novo relato com evidências permite retomar a investigação. As validações operacionais e a publicação exigida para a entrega continuam fazendo parte do trabalho.

## Ensinamentos globais

Em ambientes com a opção **Ensinamentos globais**, gestores globais podem definir orientações para todos os agentes atuais e novos. Selecione um contexto para registrar a alteração na auditoria. Escolha **Novo ensinamento**, escreva a orientação, informe o motivo e salve. Por padrão, o ensinamento está ativo.

Para abrir uma exceção, selecione o ensinamento, escolha o agente do contexto, marque **Ignorar este ensinamento** e salve com um motivo. Desmarque a opção para o agente voltar a seguir a regra global. Para suspender a orientação em toda a frota, selecione **Toda a frota** e desmarque **Ativo por padrão**.

A orientação inicial trata de como se dirigir às pessoas em voz e texto. Quando houver dúvida sobre o nome, o agente deve responder diretamente ou usar uma referência verificável, como o assunto ou o horário do pedido.

## Treinamento por cliente, agente e proprietário

Um bloco do cliente vale para os agentes daquele contexto. Um bloco do agente
vale para aquele agente. O proprietário de um executor pessoal também pode
manter uma biblioteca privada e escolher os blocos que deseja aplicar em seus
executores.

Na tela de treinamento de um agente de serviço, versões compatíveis do Genius
exibem os blocos compartilhados junto aos individuais. A revisão configurada
identifica o conteúdo compartilhado atual. A última entrega confirmada indica
qual revisão o Fleet enviou com sucesso à sessão de texto. Uma sessão que ainda
não recebeu essa revisão pode mostrar um valor anterior ou ficar sem confirmação.
Para agentes com voz sincronizada, o painel também identifica os módulos de voz,
a versão selecionada e a última versão confirmada pelo provedor.

## Consultar a API REST

Em versões com a convenção de rotas por família, o caminho identifica a operação e a query string identifica os recursos. Por exemplo, `GET /api/fleet/v1/agents/item?id={id}` consulta um agente e `GET /api/fleet/v1/agents?contextId={contextId}` lista os agentes de um contexto. Use o cabeçalho de autorização para a credencial. O Swagger da instalação em `/swagger/index.html` mostra a URL, os parâmetros obrigatórios e o corpo de cada operação. Integrações que usam os caminhos anteriores continuam funcionando.

Para acompanhar mudanças enquanto uma tela está aberta, use o fluxo SSE em `GET /api/fleet/v1/events/stream?contextId={id}&tail=true` nas versões com suporte a esse parâmetro. O evento `ready` informa o cursor inicial. Leia o estado atual nesse momento e atualize a tela ao receber `activity`. A conexão é renovada a cada 45 segundos para conferir o acesso. Para reproduzir eventos desde a última leitura, envie o cursor em `Last-Event-ID`.

### Quando uma tarefa fica na fila

O Fleet verifica se o executor está disponível e usa a versão esperada antes de
atribuir uma tarefa. Uma verificação pendente pode manter a tarefa na fila.
Acompanhe o estado do agente e da tarefa antes de reenviar o pedido para evitar
duplicidade.

Nas instalações com verificação em paralelo, o Fleet pode atualizar o estado de
um agente enquanto aguarda a resposta de outro. A mudança depende da atualização
do serviço web e do controlador.

Nas versões com reconciliação automática de executores em nuvem, o Fleet
confere a versão configurada e a que está em execução. Se precisar corrigir
uma divergência, aguarda o fim do trabalho ativo e a liberação do controle
humano. A tarefa pode continuar na fila até o Fleet confirmar a nova versão.

Enquanto o executor está suspenso, o Fleet adia a verificação automática de
credenciais e a sincronização do treinamento de voz. Essas verificações voltam
no próximo ciclo após a retomada. A suspensão por ociosidade, por si só, não
exige que você gere uma nova credencial.

### Capacidade do executor de um agente

Em instalações com a API de capacidade habilitada, administradores de infraestrutura
com acesso ao contexto podem solicitar um perfil de CPU e memória para agentes
gerenciados pelo Sufficit Run.
Consulte primeiro a revisão em
`GET /api/fleet/v1/agents/executor/capacity?contextId={contextId}&id={agentId}`.
Envie um `PUT` à mesma rota com `revision`, um UUID novo em `requestId`,
o motivo (`reason`) e o perfil (`tier`). Os perfis disponíveis são `standard`,
`code` e `standard-large`. O perfil `standard-large` tem limite de 4 vCPU
e 4 GiB de RAM. Para condicionar a troca ao perfil atual, informe `expectedTier`.

O HTTP 202 confirma o registro do pedido. Consulte a mesma rota com `GET`
e confira o `requestId` para acompanhar o resultado.

| Estado | O que significa |
| --- | --- |
| `pending` | O Fleet aguarda a conclusão do trabalho em andamento e a confirmação do Run. Novas missões aguardam. |
| `verified` | O Run confirmou o perfil. Se o executor estiver suspenso, o perfil entra em uso na próxima retomada. |
| `refused` | O pedido foi recusado. Consulte o código em `error` antes de enviar outro pedido. |

Se a resposta do envio se perder, consulte o estado antes de repetir o mesmo
corpo e o mesmo `requestId`. Para detalhes dos campos e permissões, consulte o
[Swagger do Fleet](https://fleet.sufficit.com.br/swagger/index.html).

### Acesso externo dos executores em nuvem

Em instalações com esse recurso configurado, o gestor pode habilitar ou
desabilitar conexões de saída para a internet pública em um executor pessoal
de sessão ou agente em nuvem. O `executorId` é o GUID do executor, disponível
como `workspaceId` no diretório do Run. Cada executor começa com a política
de rede padrão.

Consulte `GET /api/fleet/v1/executors/egress?contextId={id}&executorId={executorId}`
para ver a revisão e o estado efetivo do executor. Envie um `PUT` à mesma
rota com `enabled`, `expectedRevision` e `reason`. Enquanto `pending`
estiver ativo, consulte novamente para confirmar a aplicação.

O Controle de Serviços pode consultar o histórico do contexto em
`GET /api/fleet/v1/contexts/executor/egress?contextId={id}`.
Cada registro informa o `executorId` e quando a mudança entrou em vigor.
Use `afterRevision` para continuar a leitura do histórico.

### Teto de ambientes da conta pessoal

A cota da conta pessoal no Genius indica quantos ambientes de nuvem a conta
pode manter. Ambientes suspensos continuam contando até serem retirados. Uma
conta no limite pode receber `executor_limit_reached` ao criar um ambiente.
O ajuste desse teto é feito por um administrador do Sufficit Run. O perfil de
CPU e memória é escolhido individualmente para cada executor.

## Ensinar os agentes a marcar issues do GitHub

Em ambientes com a integração GitHub e a ferramenta `issue_add_label` habilitadas, a triagem, a engenharia e a revisão podem marcar a issue aberta que deu origem à missão. Cada cliente define o nome das etiquetas (labels) e quando aplicá-las. Por exemplo, uma equipe pode usar `acessibilidade` quando a proposta incluir navegação por teclado ou suporte a leitores de tela.

Para cadastrar o critério, use uma credencial autorizada no contexto e envie `PUT /api/fleet/v1/contexts/lessons?contextId={contextId}&blockId={blockId}`. Escolha um UUID estável para o ensinamento. No corpo JSON, informe o mesmo contexto em `auditContextId`, o motivo em `reason`, o tipo `customer-training` em `kind` e a orientação em `text`. Use `expectedVersion: 0` na criação. Consulte os ensinamentos em `GET /api/fleet/v1/contexts/lessons?contextId={contextId}` e use a versão retornada para editar o mesmo critério.

Em versões com a nova rota do MCP, configure o executor para enviar JSON-RPC por `POST /api/fleet/github/mcp?agentId={agentId}`, usando o UUID do agente na URL e a credencial dele no cabeçalho de autorização. O método `tools/list` lista as ferramentas disponíveis para esse agente. Para executores com as integrações correspondentes, o workspace do WhatsApp usa `POST /api/fleet/whatsapp/mcp?agentId={agentId}` e a consulta à documentação do suporte Telegram usa `POST /api/fleet/telegram/mcp?agentId={agentId}`. Cada integração exige a credencial do agente.

Durante uma missão com permissão de escrita, o agente pode aplicar a etiqueta conforme o treinamento. No primeiro uso, a ferramenta cria a etiqueta se ela ainda estiver ausente do repositório. As demais etiquetas da issue são preservadas.

## Acompanhar entregas do GitHub

Na **Visão geral**, o painel **Pendências** conta cada missão uma vez, mesmo
quando ela aparece em várias categorias. Nas versões que mostram os agentes
vinculados, confira também quantas missões aguardam resposta durante a execução.
Cada uma delas ocupa uma vaga. Uma missão escalada libera a vaga. Por isso,
um revisor pode ter várias pendências e continuar disponível para outras tarefas.

Nas versões que preservam a pergunta original no GitHub, mudar apenas a
categoria da pendência mantém o comentário da issue. Quem já respondeu
com permissão de escrita não precisa repetir a resposta. Se o agente fizer
uma nova pergunta, o Fleet publica outro comentário.

Nas versões com correção de relatórios de encerramento pelo Genius, o revisor
pode completar informações que faltaram sobre o trabalho restante ou o aceite.
A correção usa a mesma sessão, sem ferramentas, e compartilha o limite de duas
correções por execução. Se o relatório continuar inválido, confira a falha no
histórico da missão. Um pedido de aceite válido continua pendente até a
retomada da missão.

Nas versões com verificação da origem, o Fleet confere se a branch de trabalho
é compatível com a base escolhida para a issue. Se houver um bloqueio, consulte
o histórico da missão e confirme a base com quem mantém o repositório antes
de retomar a tarefa. Preserve os commits e os pedidos de revisão em andamento.

O realinhamento automático vem desativado. Em ambientes com essa opção,
um administrador pode habilitá-lo por issue ao definir a base pela API.
O Fleet só pode realinhar a branch de trabalho se confirmar que ela não tem
commits exclusivos e que não existe pedido de revisão aberto, inclusive
em rascunho. Alterar a base exige renovar essa autorização. A próxima
preparação da branch verifica as condições novamente.

### Acompanhar uma espera por outra entrega

Nas versões com retomada por dependências, a visão geral separa as revisões
que aguardam outras issues dos pedidos que precisam da sua resposta.
Quando todas as issues vinculadas forem encerradas como concluídas, o Fleet
pode devolver a conferência ao revisor. Uma issue encerrada como não planejada
continua sem comprovação de entrega. Nas versões com esse aviso, o Fleet pergunta
a uma pessoa como seguir quando uma das issues não será concluída. Se houver um
responsável humano ou uma pausa, o Fleet respeita essa reserva.

Às vezes, uma tarefa precisa de parte da entrega de outra issue do mesmo
repositório. Se o Fleet confirmar que essa parte foi integrada depois do
registro da dependência, pode reavaliar a tarefa enquanto a outra issue
continua aberta. A equipe ainda precisa conferir os critérios de aceite.
A retomada depende do acompanhamento das issues e do acesso à referência
ou do recebimento do evento de conclusão.

O agente de aceite por navegador depende de uma execução autorizada em
ambiente isolado. Atribuir a issue a uma pessoa mantém o trabalho com ela.

### Conferir o andamento de um pedido de integração

Nas versões compatíveis, o Fleet aguarda as etapas de compilação que
identifica em andamento no GitHub antes de antecipar a revisão do código.
A revisão pode ocorrer em paralelo às demais verificações. Em projetos
com a regra compatível de tamanho dos arquivos C#, a edição que excede
400 linhas é recusada antes da gravação. O agente recebe o caminho do
arquivo e a quantidade de linhas para ajustar a alteração.

Quando uma nova versão do PR já está em verificação, uma correção da versão
anterior que ainda não começou pode aparecer como **Expirada**. O parecer
anterior permanece no histórico. A aprovação e a integração exigem
verificações aprovadas no commit atual.

Quando o Fleet confirma o fim de todas as verificações e o trabalho da
mesma issue permanece na fila por pelo menos 15 minutos, a visão geral
pode mostrar um aviso. Abra a missão indicada para conferir o impedimento.

Se um PR externo já revisado voltar a apresentar conflito, a revisão
aguarda a resolução pelo fluxo configurado para o repositório. A equipe
continua responsável pelas decisões que exigem autorização.

Nas versões com decisão de conflitos externos habilitada para o repositório,
o Fleet abre uma pendência quando um PR de outro autor já revisado entra em
conflito com a base. Você pode responder pelo painel ou pelo tópico do Telegram
com permissão de decisão. O prazo de **72 horas** começa quando o Telegram
confirma a entrega. Sem confirmação, o painel mostra que a entrega está pendente.

Nas versões com diagnóstico de conflitos, o aviso mostra o título do PR e as
branches que o GitHub não conseguiu integrar automaticamente. Quando o Fleet
consegue verificar os arquivos, ele indica até cinco caminhos em conflito e
explica a causa identificada. Por exemplo, o PR e a branch de destino podem
ter definido versões diferentes do mesmo plugin. Se os arquivos ainda não
estiverem confirmados, abra o link do PR para consultar o conflito no GitHub.

Tópicos que já estavam abertos podem receber um complemento com o diagnóstico.
Use os botões da mensagem original. O prazo continua contando desde a primeira
entrega.

- **Delegar ao Fleet agora** permite que o Fleet avalie e resolva o conflito.
- **Aguardar o autor até o prazo** preserva as 72 horas originais. Se ninguém
  responder ou o prazo terminar sem solução, o Fleet poderá assumir o caso.
- **Não delegar nesta revisão** deixa a correção com o autor mesmo após o prazo.

Fechar o tópico sem responder mantém o prazo. Se o conflito desaparecer ou o PR
for fechado, o Fleet encerra a pendência. Se o autor enviar uma nova revisão
que ainda tenha conflito, o Fleet pede uma nova decisão. A integração continua
sujeita à revisão e às verificações do GitHub.

Se a revisão de um impedimento falhar por falta de uma ferramenta, confira
o diagnóstico no histórico da missão. Depois de corrigir o acesso, um operador
autorizado pode devolver a missão à engenharia pelo fluxo de recuperação
manual nas versões que reconhecem esse diagnóstico. A nova sessão recebe
as ferramentas habilitadas para o agente. A retomada preserva as decisões
que ainda dependem de uma pessoa.

Se o código já foi incorporado e o pedido ainda depende de publicação ou teste,
consulte a missão do Fleet para localizar o responsável e a evidência solicitada.
Registre o resultado na própria missão para retomar a conferência. Quando a
triagem encontra uma entrega já em andamento para o mesmo pedido, a missão
identifica o trabalho existente para que você possa acompanhá-lo.

Nas versões com verificação antes da primeira execução, uma missão automática
pode aparecer como **Expirada** se o GitHub confirmar que a issue ou o pedido
de revisão externo já foi encerrado. Abra o histórico da missão para conferir
qual referência foi fechada. Se houver um PR de entrega vinculado à issue,
o Fleet também precisa confirmar o fechamento desse PR para expirar a missão.

Uma falha na consulta mantém o fluxo normal da fila. Essa verificação preserva
pedidos manuais, retomadas e missões em que um operador já interveio.
A expiração indica que o agente não chegou a iniciar aquele trabalho.
Para confirmar a entrega, confira o resultado no GitHub.

Nas versões que reconhecem transferências entre repositórios, o Fleet verifica
se a issue foi fechada no destino autorizado. Quando o GitHub confirma o
fechamento, a pergunta vinculada à referência antiga sai das pendências.
O histórico da missão mostra a origem e o destino. A pergunta continua
pendente se a issue estiver aberta ou se o Fleet não puder confirmar a
transferência e o fechamento. A expiração da pergunta não comprova a entrega.

## Conversar em um tópico do Telegram

Nos tópicos com conversa livre habilitada, escreva sua pergunta no próprio
tópico. O agente pode mostrar uma prévia enquanto prepara a resposta. Nas
versões com a correção de duplicidade, se a prévia já contém a resposta
completa, essa mesma mensagem fica como resposta final.

## Modos de resposta em grupos do WhatsApp

Use os modos abaixo em um grupo integrado ao Fleet com um agente anfitrião. O modo define quando o agente pode responder no grupo. O acesso às ferramentas e a autorização para executar ações seguem as permissões da integração.

| Modo | Quando o agente responde | Quando usar |
| --- | --- | --- |
| **Suporte** (`support`) | O Fleet trata as mensagens dos participantes como dirigidas ao agente. Ele pode responder inclusive quando uma mensagem menciona outra pessoa. | Quando o grupo funciona como um canal de atendimento do agente. |
| **Menção** (`mention`) | O agente responde quando o Fleet reconhece seu nome, a referência `@agente` ou uma resposta a uma mensagem dele. As demais mensagens ficam no histórico, sem iniciar uma resposta. | Quando as pessoas conversam entre si e chamam o agente apenas quando precisam dele. |
| **Discreto** (`discreet`) | O agente responde quando é chamado por `@agente` ou por uma resposta a uma mensagem dele. Em outros casos, pode intervir se identificar uma contribuição relevante para o objetivo do grupo e justificar a intervenção. | Quando o grupo quer ajuda pontual sem precisar chamar o agente em todas as ocasiões. |

Grupos criados ou adotados com um agente anfitrião começam em **Suporte**. Se o dono do grupo já escolheu outro modo, essa escolha vale para o grupo.

Em versões com os avisos de fila, o Fleet pode confirmar o recebimento quando uma solicitação dirigida ao agente fica esperando uma revisão automática do grupo. A confirmação depende de os avisos de recebimento estarem habilitados. Se a solicitação vencer enquanto aguarda atendimento na fila, o Fleet avisa no grupo e orienta a reenviar. A entrega desses avisos depende da conexão com o WhatsApp. Ao reenviar, acompanhe a nova solicitação pela confirmação vinculada à mensagem reenviada.

## Alterar o modo de resposta

1. Como dono do grupo, abra sua conversa privada autorizada com o Fleet no WhatsApp.
2. Informe o nome do grupo e o modo. Em um grupo fictício, você poderia pedir “Mude o grupo Equipe de Testes para o modo Menção”.
3. Confira se o Fleet confirmou o grupo e o modo. Se houver grupos com nomes parecidos, identifique o grupo correto antes de confirmar.
4. Para testar **Menção**, envie uma mensagem entre participantes e depois dirija uma pergunta ao agente com `@agente`. Somente a pergunta dirigida ao agente deve iniciar uma resposta.

Em **Menção**, escrever o nome do agente pode acionar uma resposta. Use `@agente` ou responda a uma mensagem dele quando quiser deixar claro o destinatário.

## Desativar um vínculo do Hermes

Se uma instância do Hermes sair de serviço, quem administra o contexto pode
desativar o vínculo pela API do Fleet mesmo com o Hermes indisponível. A ação
interrompe novas consultas por esse vínculo e preserva a configuração e o
histórico. Os demais vínculos continuam ativos.

1. Consulte `GET /api/fleet/v1/hermes/bindings/item?id={id}` e confira a conta e as caixas do vínculo.
2. Envie `POST /api/fleet/v1/hermes/bindings/disable?id={id}` com o contexto em `contextId`, a revisão consultada em `expectedRevision` e o motivo em `reason`.
3. Confirme que a resposta contém `enabled` igual a `false`. Se receber HTTP 409, consulte o vínculo novamente e confira o que mudou antes de repetir a operação.

## Consultar o dossiê do atendimento no Hermes

Nas caixas com dossiê habilitado, abra a missão de atendimento mais recente
concluída no Fleet e expanda **Dossiê do atendimento**. O agente atualiza
o registro a cada interação, inclusive ao consultar um especialista e ao
receber a resposta. Cada missão guarda a versão daquela etapa.

O dossiê reúne o pedido, as evidências, as hipóteses e o próximo passo.
Confira a origem dos dados e as limitações dos testes antes de concluir
o diagnóstico. Quando a leitura de imagens estiver habilitada, o agente
poderá considerar o texto reconhecido nas capturas enviadas pelo cliente.

O dossiê é interno. Para conferir o que o cliente recebeu, consulte o histórico
do Hermes. Se o Fleet detectar outra mensagem antes do envio, ele descarta a
resposta preparada e reavalia as mensagens que ainda precisam de atendimento.

Nas caixas com consulta de telefonia habilitada, o Fleet revisa a resposta uma
vez antes do envio. Se o cliente já informou o número ou o ramal e o agente
preparou uma pergunta sem consultar nada, a resposta volta para o agente
verificar primeiro. A atividade da missão mostra essa revisão.

Quando o agente passa o atendimento para uma pessoa, ele registra uma nota
privada com o que verificou e avisa o cliente. A conversa fica sem responsável
individual e volta para a equipe configurada na triagem. O aviso depende de o
contato ter vínculo com o cliente.

## Acompanhar a triagem do Hermes

Em contas com a triagem do Hermes habilitada, abra a missão no Fleet e consulte
as atividades recentes. O Fleet registra separadamente o desfecho de cada
nota privada ou encaminhamento para uma equipe.

- **Confirmado:** o Hermes confirmou a nota ou a atribuição à equipe.
- **Descartado por proteção:** o Fleet encontrou uma mudança relevante, como
  uma mensagem mais recente ou uma atribuição que precisa ser preservada.
- **Falha de confirmação:** confira a conversa no Hermes antes de reenviar.
  Uma interrupção pode ocorrer mesmo depois de o Hermes aceitar uma ação.

Quando o agente decide ficar em silêncio, não há uma ação a entregar. A
disponibilidade dos eventos depende da versão do Fleet na sua conta.
Consulte as atividades geradas após a atualização.

Nas caixas com **encaminhamento ao especialista** habilitado, a triagem
pode encaminhar uma conversa aberta, sem responsável e sem equipe para o
suporte de telefonia. A regra é a mesma para grupos e conversas diretas. O contato precisa ter vínculo com o cliente
e o pedido atual deve indicar o recurso afetado e o problema. Por exemplo,
“O ramal 203 não registra” permite iniciar a análise. Uma saudação ou
um pedido genérico de suporte não bastam para encaminhar ao especialista.

Nas versões com transcrição de áudio habilitada, a triagem pode identificar o
pedido em uma mensagem de voz. Isso vale para conversas sem equipe e sem
atendente ou atribuídas ao agente de triagem. Entre as cinco últimas mensagens
do cliente, o agente tenta ler até dois anexos compatíveis de até 5 MB cada,
começando pelos mais recentes. Se o áudio não puder ser transcrito e o pedido
continuar incerto, o agente poderá pedir um esclarecimento quando a pergunta
de triagem estiver habilitada.

Quando há apenas uma saudação, a triagem não escolhe equipe, mesmo que o
contato já tenha solicitado suporte antes.

Com a **pergunta de triagem** habilitada, o próprio agente pergunta ao cliente o
que falta saber. Isso só acontece se ninguém responder durante o tempo de espera
configurado na caixa. Se uma pessoa responder, assumir a conversa ou o cliente
enviar outra mensagem nesse intervalo, a pergunta é descartada e a triagem
considera a nova situação. A resposta do cliente volta para a triagem.

Quando a análise das mensagens acumuladas está habilitada, a triagem considera
o que o cliente escreveu nos últimos 30 minutos e ainda aguarda resposta.
Por exemplo, “Estamos com problema para receber chamadas” já permite iniciar
o diagnóstico. Se o cliente enviar o número da linha em seguida, o agente
relaciona o número à falha relatada.

Esse complemento também permite reavaliar uma conversa que já está na equipe
de suporte e segue sem responsável individual. O Fleet preserva a equipe.
Se uma pessoa já assumiu ou outra equipe cuida da conversa, a triagem
automática não a transfere ao especialista.

Fora essa pergunta, o agente de triagem não fala com o cliente e registra o
resumo em nota privada.
Depois de confirmar a equipe e a nota, o Fleet verifica se a conversa continua
livre e se há novas mensagens. Consulte **Atribuição ao especialista** nas
atividades da missão para conferir o resultado. O especialista que assumir
a conversa poderá responder ao cliente.

Um atendente também pode atribuir uma conversa aberta ao usuário do agente de
triagem no Hermes. Nesse caso, o agente analisa a conversa uma vez, mesmo que já
tenha visto as mensagens. Ele registra uma nota privada **Resumo da triagem**
com o pedido do cliente e o que falta saber. Se o pedido estiver claro e a
conversa não tiver equipe, ele também a encaminha para a equipe adequada. Ao
final, o agente libera a própria atribuição, sem alterar o estado da conversa.
As atividades da missão mostram a **Liberação da atribuição** com os mesmos
desfechos. Esse comportamento depende da versão do Fleet e de a triagem com a
Wiki estar habilitada nas caixas da conta.

## Consultar o treinamento de um agente no Genius

Abra as configurações do agente e selecione **Treinamento**. Expanda um bloco
para ler o conteúdo que o agente recebe. Os blocos aparecem por prioridade,
da menor para a maior.

A consulta usa o acesso já concedido ao agente. As ações de criar, editar e
remover blocos, e a conversa de treinamento, dependem de uma permissão própria.
A consulta em somente leitura depende da versão do Fleet, do Genius e do
executor do agente.

## Notificações de novos e-mails no coletor Gmail

Nas versões com notificações para caixas compartilhadas, o administrador pode
habilitar a opção `gmailPushEnabled` pela API do coletor. Quando o Gmail avisa
que a caixa mudou, o Fleet consulta as novas mensagens e aplica os filtros de
remetente e assunto da coleta.

A consulta programada continua ativa para recuperar mensagens se um aviso
atrasar ou se perder. Após confirmar que os avisos chegam, ajuste o intervalo
da consulta de acordo com o prazo de recuperação que a operação precisa.

## E-mail a operadoras pelo coletor Gmail

O agente pode enviar e-mail a um contato verificado de uma operadora (fornecedor) pela ferramenta `collector_gmail_send_supplier`, sem pedir a aprovação de um operador a cada mensagem. As respostas podem seguir dentro da mesma conversa do Gmail.

### Disponibilidade

Este recurso está **em implantação**: não o trate como disponível em todas as contas. Ele depende de duas condições:

- **Rollout do Fleet:** a resposta na mesma conversa (`receiptId`) e o limite por conversa só existem depois da publicação da [entrega correspondente do Fleet (PR 159)](https://github.com/sufficit/sufficit-fleet/pull/159). Antes dela, não estão disponíveis.
- **Configuração do agente:** o agente precisa ter um coletor Gmail individual e um vínculo de correspondência com operadoras no Hermes, que define os contatos verificados.

### Quem pode receber

A única lista de destinatários permitidos é a de contatos verificados (`SupplierEmails`) do vínculo de correspondência com operadoras do Hermes do agente. Qualquer outro destinatário continua exigindo o caminho com aprovação do operador (`collector_gmail_send_approved`) e é recusado aqui com uma mensagem de erro clara.

### Registro, repetição e envio incerto

- O envio é registrado em nome do próprio agente (`agent:<id>`), não de um operador.
- O `requestId` é idempotente: repetir o mesmo `requestId` nunca envia duas vezes. O Fleet reserva a mensagem antes de transmiti-la.
- Se o resultado do envio for incerto, a mensagem fica como `Unconfirmed`. Confira a pasta **Enviados** da caixa antes de tentar enviar de novo.

### Limites

Por padrão, o Fleet limita o envio autônomo a **20 mensagens por agente** e **5 mensagens por conversa do Gmail** em uma janela móvel de 24 horas.

Nas versões com ajuste de limites pela API, gestores da frota com permissão `AIControl` podem consultar e alterar os dois valores no coletor Gmail individual. Use `GET` e `PUT` em `/api/fleet/v1/collectors/gmail/limits` com `contextId` da frota e `id` do coletor. Na atualização, informe `agentDailyLimit`, `threadLimit`, a revisão retornada na consulta em `expectedRevision` e o motivo em `reason`.

O valor zero no limite por agente bloqueia novos envios autônomos. Zero no limite por conversa bloqueia novas respostas autônomas em conversas existentes. As aprovações do operador e os envios já reservados mantêm seu estado.

### Responder dentro da conversa da operadora

O parâmetro opcional `receiptId` é o recibo de uma mensagem coletada, devolvido pela ferramenta `collector_supplier_mail`. Com ele, a resposta sai dentro da conversa do Gmail dessa mensagem: o Fleet envia o `threadId` ao Gmail e preenche `In-Reply-To` e `References` com os identificadores das mensagens da conversa.

- Só são aceitos recibos da caixa do próprio agente cujo remetente seja um contato verificado.
- O destinatário nunca é tirado de `From` ou `Reply-To` da mensagem recebida e continua precisando ser um contato verificado.
- O assunto é definido pelo servidor como `Re: <assunto da operadora>`, sem repetir prefixos `Re:`. O `subject` informado pelo agente é ignorado.
- O envio é recusado, antes de qualquer registro ou transmissão, se o assunto da operadora tiver mais de 160 caracteres ou caracteres de controle.
- Ao repetir um `requestId`, o Fleet devolve o estado já registrado sem enviar de novo e mantém o assunto gravado na primeira vez.
- Sem `receiptId`, o envio funciona como antes.

### Ferramentas relacionadas

- `collector_supplier_mail` lista as mensagens coletadas dos contatos verificados do agente, pode filtrar as que citam um protocolo no assunto e abre um recibo. É dela que vem o `receiptId`.
- `collector_supplier_attachment` abre um anexo de um desses recibos.

## Ações por e-mail no sistema da empresa

Nas versões do Fleet com suporte a `collectorSource`, a empresa pode configurar
pela API uma ferramenta HTTP vinculada ao coletor de e-mail de um agente.
Por exemplo, quando um fornecedor confirma um pedido, o agente pode registrar
esse pedido no ERP da empresa.

1. Configure o coletor com o agente, os remetentes e os assuntos esperados.
2. Cadastre a ferramenta HTTP na mesma frota. Informe o endereço HTTPS do
   sistema, os campos que devem ser extraídos e o formato do pedido. Cada
   registro precisa de um identificador, como o número do pedido.
3. Teste a extração com uma mensagem fictícia. Para ferramentas vinculadas ao
   coletor, essa prévia mostra só os nomes dos campos e não envia o pedido.
4. Libere a escrita para o agente responsável pelo coletor e indique nas
   instruções quando ele deve registrar o pedido ou pedir revisão.

O Fleet confere a missão, o recibo, o remetente e o assunto. Se a mensagem
contiver vários pedidos, o agente indica qual deles processar. Os valores são
extraídos do registro correspondente. Se houver mais de uma correspondência
para o mesmo identificador, o envio é bloqueado.

Nas versões com `collectorSource.reviewPattern`, é possível bloquear a ação
quando a mensagem exigir conferência. Por exemplo, um pedido marcado como
“aguardando aprovação” pode exigir revisão antes do envio ao ERP. O Fleet
aplica o padrão ao assunto, ao corpo e ao texto extraído dos anexos incluídos
na regra. Uma ocorrência em qualquer desses trechos bloqueia a ação para todos
os itens da mensagem. Teste também um exemplo que deva ser bloqueado.

Por padrão, a confirmação de entrega indica que a API de destino aceitou a
requisição. Consulte o ERP para confirmar a conclusão do pedido. A proteção
contra repetição se aplica ao item do mesmo recibo.

### Confirmação de uma operação privada

Nas versões com suporte a `collectorSource.confirmEvidence`, o administrador
pode configurar uma operação privada da empresa que exige confirmação do
sistema de destino. Use um coletor dedicado e um endereço HTTPS com autenticação.
Verifique o padrão de extração com dados fictícios antes de liberar a escrita.

O destino recebe o trecho selecionado e os metadados de origem. Escolha o menor
trecho necessário para a operação e use como chave um identificador que o agente
possa ver. A partir do cadastro da ferramenta, a leitura do coletor pelo agente
passa a mostrar somente as ações disponíveis e os identificadores encontrados.
A proteção abrange o corpo, os anexos e a consulta do mesmo recibo por
outras ferramentas do coletor. Os cabeçalhos ainda podem aparecer em listas.
Ações antigas sem confirmação ficam bloqueadas nesse coletor. Confira quais
agentes e rotinas dependem delas antes de salvar a nova definição.

Se o mesmo agente também atende conversas, as ferramentas de provedores que
ele usa no atendimento ficam temporariamente indisponíveis enquanto uma missão
privada estiver atribuída, em execução ou aguardando resposta. Isso também
afeta conversas simultâneas. Para manter o atendimento disponível durante a
coleta, use um agente separado. Ao reativar o coletor privado, o Fleet inclui
apenas o leitor de recibos entre as ferramentas de leitura necessárias.

Retirar a permissão ou desativar a ferramenta mantém a proteção. Para mudar
de coletor ou remover a proteção, exclua a definição. A leitura normal volta
ao excluir a última definição com confirmação nesse coletor. Revise também
os acessos à mesma caixa por outros coletores ou serviços.

- `Confirmed` indica que a API confirmou a operação com a mesma referência.
- `AlreadyConfirmed` indica que o Fleet encontrou a confirmação anterior.
- `needsReview` indica a necessidade de revisão humana mesmo após a gravação.
- Uma resposta HTTP 202 ou uma confirmação inválida deixa o resultado incerto.
  Consulte a referência no sistema de destino antes de repetir a operação.

Para um pedido que só pode ser registrado uma vez, a opção
`deduplicateByItem` permite reconhecer o mesmo item em outros e-mails do
coletor. Alterações no registro, remetente, assunto ou configuração exigem
revisão. Deixe a opção desativada para eventos sucessivos do mesmo pedido.

Pausar o coletor ou retirar a permissão impede novas chamadas. Para editar uma
ferramenta com confirmação, retire os vínculos, confira as alterações e
conceda novamente a permissão. Ferramentas vinculadas ao coletor ficam fora
do atendimento por voz.

## Recepção do escritório

Nas versões do Fleet e do escritório com **recepção compartilhada**, a seleção em **Atendente da recepção** vale para quem visita a mesma frota. Escolha um agente ativo ou **Sem atendente**. Se outra pessoa alterar a escolha enquanto a página estiver aberta, confira o atendente atual antes de tentar novamente. A mesa do agente continua reservada enquanto ele atende no balcão ou participa de uma reunião.

## Modos de operação das missões

Um modo de operação é uma orientação escrita que o Fleet acrescenta ao pedido de uma missão para indicar como ela deve ser executada. Cada contexto cria os próprios modos. O nome é livre e serve só para exibição; o Fleet identifica o modo pelo seu identificador.

### Disponibilidade dos modos

A API de gerenciamento de modos foi validada em produção. A montagem do brief da missão com a orientação do modo e o evento registrado na atividade foram verificados em um teste isolado, sem usar um agente de produção. Por isso, esta página descreve esse comportamento como validado nesses dois níveis, mas não afirma que ele foi observado na execução de um agente real.

A disponibilidade depende da versão do Fleet da sua conta; confirme-a antes de contar com o recurso. Nenhum modo vem pré-criado; eles só existem depois de um usuário autorizado cadastrá-los.

### O que um modo contém

- **Nome**: até 120 caracteres, único dentro do contexto.
- **Instruções**: obrigatórias, até 20.000 caracteres.
- **Entrega esperada, evidência de conclusão e limites de escopo**: opcionais, até 4.000 caracteres cada. Os limites só restringem o trabalho; nunca ampliam o que a missão pode fazer.
- **Ativo**: quando desmarcado, o modo deixa de ser aplicado.

Um modo **não concede permissões nem ferramentas** e não altera os limites do Fleet. Ele apenas orienta a execução.

### Como gerenciar

Use uma credencial autorizada no contexto. A lista fica em `GET /api/fleet/v1/catalog/modes?contextId={contextId}` e um modo em `GET /api/fleet/v1/catalog/modes/item?id={id}`. Para criar ou alterar, envie `PUT /api/fleet/v1/catalog/modes/item?id={id}` com `contextId`, o motivo (`reason`, até 500 caracteres), a `configuration` e, na alteração, a revisão lida em `expectedRevision`. Se outra pessoa alterou o modo antes, a resposta indica conflito: leia novamente e repita. Para excluir, use `DELETE` na mesma rota com `contextId`, `expectedRevision` e `reason`. A exclusão é recusada enquanto algum modelo de missão do contexto ainda selecionar o modo.

### Como o modo chega à missão

1. Ao aceitar a missão, o Fleet registra uma cópia do texto do modo. Alterações posteriores no cadastro não reescrevem o que uma missão já aceita carrega.
2. A opção **Ativo** e a existência do modo são conferidas continuamente. Se o modo for desativado ou excluído, a orientação deixa de ser aplicada, inclusive em missões já aceitas.
   O texto aplicado vem sempre da cópia registrada na aceitação, nunca do cadastro atual. Se uma missão selecionou um modo, mas a cópia está ausente ou ilegível, a orientação é omitida e a missão segue sem ela; o Fleet registra essa omissão na atividade da missão.
3. Em uma missão criada manualmente com um modo desativado, o Fleet recusa o pedido. Quando uma automação (gatilho) usa um modelo cujo modo está desativado, a missão é criada sem a orientação, para não bloquear o trabalho automático.
4. Missões sem modo continuam como antes.

### Exemplo fictício

Uma equipe pode cadastrar modos como **Prototipagem** (para experimentos), **Implementação** (para trabalho já aprovado), **Simplificação** (para reduzir complexidade sem mudar comportamento), **Evolução** (para melhorias medidas) e **Manutenção** (para confiabilidade). Esses nomes são apenas uma sugestão: cada contexto escolhe os seus.

## Agentes de voz

Um agente do Fleet pode também atender e fazer ligações telefônicas. A conversa
é conduzida por um provedor de voz com inteligência artificial contratado pela
Sufficit; a empresa não precisa de conta própria nesse provedor e o provedor
pode ser trocado sem mudar a forma de uso.

- **Ramal**: o agente recebe um ramal virtual da empresa. Ele aparece no
  [painel de telefonia](../Telephony/history.md#acompanhar-as-chamadas-em-tempo-real)
  como qualquer ramal, e as ligações chegam a ele pelo fluxo de atendimento já
  configurado.
- **Treinamento**: a persona (quem é o agente, tom, o que pode e não pode dizer)
  e as instruções são definidas no Fleet e publicadas para o agente de voz. Toda
  alteração precisa ser publicada de novo.
- **Ferramentas**: o agente pode consultar sistemas da própria empresa (por
  exemplo, um ERP) por meio de ferramentas HTTP cadastradas no Fleet.
  Veja [como as ferramentas funcionam nas ligações](#ferramentas-http-nas-chamadas).
- **Missões**: uma missão orienta o agente a, por exemplo, ligar para uma lista
  de contatos e registrar o resultado de cada ligação. Os resultados ficam na
  atividade da missão.
  Em empresas com a integração de voz habilitada, uma pessoa com permissão
  para criar tarefas de voz também pode delegar pela API uma tarefa com destino
  fixo. Essa tarefa permite uma ligação para o destino informado. Ao consultar
  o status ou reenviar o mesmo pedido, use o identificador original da ligação.
- **Acompanhamento**: as ligações do agente ficam no
  [histórico de Chamadas](../Telephony/history.md#chamadas-de-agentes-de-voz-com-ia),
  com gravação, transcrição e tags; ao vivo, é possível
  [ouvir e sussurrar](../Telephony/history.md#escutar-e-sussurrar)
  pelo painel de telefonia.

Nas versões com o status **Voz no provedor**, o Fleet usa esse status para
agentes configurados apenas para voz sincronizada. O status indica que o
vínculo de voz está ativo. O histórico de chamadas mostra as ligações
registradas.

A Sufficit ativa o agente de voz a pedido da empresa, após definir a persona.
Antes de liberar chamadas externas, a equipe confere a voz, o nome falado na
apresentação e a pronúncia em português do Brasil em uma ligação interna
autorizada. Repita essa conferência sempre que a voz mudar.

### Atendimento por voz no navegador

Nas páginas com a integração comercial habilitada, o agente recebe o tema
da página de origem. Depois da primeira resposta em áudio, escolha **Pedir
uma ligação** para encerrar a voz e abrir o formulário de contato do Hermes.
Confira o assunto e o telefone com DDD. Ao escolher **Solicitar ligação**,
você autoriza o retorno e a equipe comercial recebe uma atividade no CRM.

Quando há vendedores disponíveis no horário de atendimento, **Falar com
vendas pelo chat** abre diretamente o Hermes. O chat solicita a identificação
conforme a configuração da equipe e o histórico da conversa. Se a equipe
ficar indisponível, você ainda pode pedir uma ligação.

Administradores dos contextos habilitados podem consultar os indicadores dos
últimos 30 dias em **Atividades operacionais**. A conversão mede quantas
conversas com áudio geraram um pedido de retorno registrado no CRM.
Os pedidos de chat são contados separadamente. Uma mesma conversa pode gerar
os dois pedidos. A confirmação da venda depende do acompanhamento comercial.

### Consulta à wiki durante a conversa

Nas versões com essa opção, um agente com treinamento sincronizado pode
consultar a documentação pública da Sufficit enquanto conversa por telefone
ou pelo navegador. Por exemplo, ao perguntar sobre [portabilidade](../Telephony/portability.md),
você pode receber orientações sobre como preparar a troca de operadora.
A equipe comercial ainda precisa confirmar a cobertura, o prazo e o orçamento
da sua linha.

Quem administra o agente pode ativar a consulta em **Voz do agente**.

1. Em **Acesso e contexto**, marque **Consultar a Wiki Sufficit durante a conversa**.
2. Escolha **Salvar vínculo de voz** e depois **Publicar treinamento e ferramentas salvos**.
3. Aguarde a confirmação da publicação. Para conversas pelo navegador, o agente
   também precisa ter permissão de leitura no atendimento ao público.

A consulta usa apenas documentação pública. Ela não dá acesso à memória do
agente ou ao cadastro de clientes. Se a wiki estiver indisponível ou não
esclarecer a dúvida, o agente pode indicar o atendimento da equipe.
Para bloquear novas consultas, desmarque a opção e salve o vínculo. Publique
o treinamento novamente para remover a ferramenta.

### Saudação, teclado e transferência pela API

Quem administra um agente com voz habilitada e número vinculado pode ajustar
as chamadas recebidas pela API do Fleet nas versões que oferecem a rota
`/api/fleet/v1/agents/voice/settings?agentId={agentId}`. Use um token do
Fleet autorizado para a empresa. O identificador é o do agente no Fleet.

1. Consulte a rota com `GET` e guarde a revisão recebida em `revision`.
2. Envie um `PUT` à mesma rota com essa revisão em `expectedRevision` e os
   campos que deseja alterar. Os demais ajustes ficam como estavam.
3. Confira os valores retornados e teste uma nova ligação. A alteração já
   vale para as próximas chamadas, sem republicar o treinamento.

| Campo | Como configurar |
| --- | --- |
| `firstMessage` | Escreva a primeira fala em uma linha, com até 500 caracteres. |
| `dtmfInputTimeout` | Defina de 0,5 a 10 segundos de espera após a última tecla. A tecla `#` encerra a digitação imediatamente. |
| `transferNumber` | Para um ramal da empresa, prefira o identificador (GUID) com 32 caracteres hexadecimais, sem hífens, ou informe os quatro dígitos do ramal. Para uma linha de entrada ativa da empresa, use de 10 a 15 dígitos com código do país e DDD. O sinal `+` é opcional nesse caso. |

Por exemplo, para mudar só a espera do teclado, envie a revisão consultada
e `"dtmfInputTimeout": 7`. A tecla `#` não dispensa a validação da quantidade
de dígitos exigida pela ferramenta.

Para transferir a um ramal, a telefonia precisa encontrar um único ramal ativo
da empresa. Prefira usar o GUID, como neste exemplo fictício de `PUT`.

```json
{
  "expectedRevision": "<revisão recebida no GET>",
  "transferNumber": "d172ce34170e487bb0549794104119c1"
}
```

Se você informar os quatro dígitos, por exemplo `"transferNumber": "4321"`,
o Fleet devolve e salva o GUID correspondente. Se a empresa atribuir esse
número a outro ramal, a transferência continua vinculada ao ramal original.
Um celular externo avulso não é aceito como destino direto.

Se usar uma linha de entrada, confira se o menu leva à equipe e evita devolver
a chamada ao agente. Para retirar a transferência, envie `clearTransfer` como
`true`, sem informar um número.
Se `transferEditable` vier como `false`, a configuração tem regras especiais
e apenas a saudação e o tempo de espera podem ser alterados por essa rota.
Mantenha as instruções do agente em dia com o menu e o momento do repasse.

Se a revisão mudar ou a gravação não for confirmada, consulte a rota de novo
antes de tentar outra alteração.

### Ferramentas HTTP nas chamadas

Cada ferramenta HTTP liberada para voz é publicada no provedor como
uma ferramenta própria, com o nome `http_<nome>`, a descrição e os parâmetros
cadastrados no Fleet. Durante a conversa, é o provedor de voz que decide quando
usar cada ferramenta, com base na descrição.

Quando a empresa configura os tamanhos aceitos para um campo numérico de texto
(`digitLengths`), o Fleet verifica a quantidade de dígitos e preserva os zeros à
esquerda. Marque o campo como obrigatório para impedir o envio sem o número.

A opção `oncePerVoiceConversation` limita o envio da ferramenta a uma vez por
ligação. Dados inválidos podem ser corrigidos antes do envio. Se a API demorar
ou falhar depois da tentativa, a equipe deve conferir o resultado no destino
antes de repetir a operação. O limite vale para chamadas de voz. Um teste
manual da ferramenta pode gerar um novo envio.

A chamada à API da empresa, porém, é feita sempre pelo Fleet:

1. o provedor de voz envia ao Fleet o pedido da ferramenta, com os parâmetros
   escolhidos na conversa;
2. o Fleet confere se a ligação está em andamento e se a ferramenta está liberada
   para aquele agente;
3. o Fleet monta a requisição com o endereço e o modelo cadastrados, acrescenta a
   credencial e chama a API da empresa;
4. a resposta, reduzida aos campos escolhidos, volta ao provedor de voz, que a usa
   na conversa.

Por isso:

- **As credenciais ficam só no Fleet.** O provedor de voz não recebe usuário,
  senha nem token da API da empresa.
- **Os parâmetros são só dados.** Eles não mudam o endereço, o método nem os
  cabeçalhos. Só são aceitos endereços HTTPS públicos, sem redirecionamento.
- **Toda chamada é registrada** na auditoria do Fleet (ferramenta, agente,
  status e duração), sem o conteúdo da requisição nem da resposta.
- **Trocar de provedor de voz não exige refazer as integrações**: elas estão
  cadastradas no Fleet.
- **Tempo de resposta:** a passagem pelo Fleet acrescenta pouco tempo em relação
  ao tempo da própria API da empresa. Cada ferramenta tem um limite de 1 a 10
  segundos (padrão de 8 segundos), e a resposta é limitada a 8 KB. Em ligações,
  prefira APIs que respondam em até 2 ou 3 segundos e escolha só os campos
  necessários.
- **Ferramentas que alteram dados** (`effect: write`) precisam de liberação
  explícita por agente. A descrição publicada pede que o agente confirme com a
  pessoa antes de usar. Em ligações com acesso público limitado, elas são
  recusadas.

Depois de cadastrar, alterar ou retirar uma ferramenta de um agente, publique o
treinamento do agente de voz de novo para atualizar as ferramentas no provedor.
Teste a ferramenta antes pela API do Fleet
(`POST /api/fleet/v1/contexts/{contextId}/http-tools/{toolId}/test`); a resposta
informa o status e a duração da chamada (`durationMs`).

### Dados da ligação nas ferramentas HTTP

O Fleet preenche os dados da ligação a partir da central e dos registros da
chamada. As variáveis são textos com o prefixo `sufficit_`.

| Variável | Conteúdo |
|---|---|
| `sufficit_caller_number` | Na entrada, número de quem ligou. Na saída, destino da chamada individual ou da campanha, só com dígitos. Pode vir vazio se indisponível. |
| `sufficit_conversation_id` | Identificador original da conversa, como `conv_exemplo`. O formato pode variar. |
| `sufficit_idempotency_key` | Identificador único no formato UUID v4 que o Fleet gera para a ferramenta HTTP naquela conversa. |
| `sufficit_call_kind` | tipo da ligação (por exemplo, pública ou interna) |

Outros dados enviados pela central, como o ramal de origem, a entrada (fila,
número ou menu) e os dados de campanha, aparecem com o mesmo prefixo. Valores
têm até 200 caracteres.

Para mandar um desses dados à API da empresa, use o nome no modelo da ferramenta,
por exemplo {% raw %}`{{sufficit_caller_number}}`{% endraw %} no corpo, na consulta, no caminho ou num
cabeçalho. Esses nomes são reservados: não podem ser cadastrados como parâmetros
da ferramenta, e o agente não consegue alterá-los. No teste da ferramenta, você
pode simular os valores mandando, junto com os parâmetros, por exemplo
`"sufficit_caller_number": "+5521999990000"`.

O número discado identifica o destino da chamada. Confirme a identidade de
quem atendeu antes de revelar informações ou alterar um pedido.

Se a API exigir UUID v4 na chave de idempotência, substitua o identificador da
conversa apenas nesse campo do modelo da ferramenta. Por exemplo, no corpo
da requisição, use
{% raw %}`"idempotency_key": "{{sufficit_idempotency_key}}"`{% endraw %}.
O Fleet mantém a mesma chave nas repetições da ferramenta durante a ligação,
mesmo se os parâmetros mudarem. Para criar e cancelar um pedido, use ferramentas
distintas. Cada uma recebe sua própria chave. Uma nova ligação gera outra chave.
Em testes manuais e no chat, cada execução recebe uma chave nova.
Para impedir um segundo envio durante a ligação, use também
`oncePerVoiceConversation`.

**O áudio da ligação não passa pelo Fleet.** A conversa acontece direto entre a
central telefônica e o provedor de voz com IA. Passar o áudio por um serviço
intermediário aumenta a latência e a conversa deixa de ser fluida, por isso o
Fleet não entra nesse caminho. O Fleet cuida da configuração do agente, dos
dados da ligação e das ferramentas HTTP, que são chamadas por webhook e não
pelo áudio.

**Teclas digitadas.** Pelo mesmo motivo, as teclas que a pessoa digita no
telefone (por exemplo, o CPF) são tratadas só entre os serviços de voz: a central
envia as teclas ao provedor de voz, que as entrega ao agente como texto. Esse
recurso ainda está em teste para ligações de fora e será confirmado aqui quando
estiver disponível. Quando o agente passar as teclas a uma ferramenta, declare o
parâmetro como texto, para não perder zeros à esquerda.

**Respostas em JSON.** A troca entre o agente e a API da empresa é sempre em
JSON. A requisição usa o modelo JSON cadastrado, e a resposta da API chega ao
agente como JSON. Se a API responder algo que não seja JSON, o agente recebe um
objeto de erro com `error` e o início do texto recebido (até 1.000 caracteres).

## Guias relacionados

- [Sufficit AI](../AI/index.md)
- [Guia do Genius](../AI/Genius/index.md)
