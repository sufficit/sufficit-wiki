---
title: "Fluxo de atendimento: horários, feriados e URA"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-11-30
pending:
  - text: "O destino do número de entrada não pode ser trocado pelo cliente no painel; para isso, peça ao suporte."
    section: "#desviar-a-ura-por-um-período"
---

# Fluxo de atendimento: horários, feriados e URA

## Objetivo

Explicar o caminho que uma ligação recebida percorre até ser atendida: horário de
expediente, feriados, URA (menu de opções) e mensagens. Também mostra como
desviar a URA por algum tempo, por exemplo para receber a ligação de
verificação de um aplicativo.

## Disponibilidade

| Recurso | Situação |
| --- | --- |
| **Condições de horário** (expediente, forçar aberto ou fechado) | Disponível. Desde 16/11/2026, todos os clientes usam as condições de horário do sistema novo. |
| **Feriados** (catálogos nacional, estaduais e próprio; escolhas por condição de horário) | Disponível desde 17/11/2026. |
| **IVR \| Menus** (URA) e **Anúncios** | Disponível. |
| Trocar o destino do número de entrada | Somente pelo suporte. Não há essa opção para o cliente no painel. |

Os recursos ficam no painel, em **Telefonia › Configuração**.

## Pré-requisitos

- Selecionar a empresa correta no painel.
- Para criar, alterar, forçar ou excluir condições de horário e feriados próprios,
  é preciso ter permissão para alterar o plano de discagem da empresa. Sem ela, a
  lista mostra **Somente leitura**, e o painel avisa "Sua conta não pode alterar os
  horários deste cliente."

## Como a ligação percorre o fluxo

1. A ligação chega a um número de entrada da empresa.
2. O número de entrada aponta para um destino: um ramal, uma fila, uma caixa
   postal, uma URA, um anúncio ou uma condição de horário.
3. Cada etapa termina em outro destino. Uma condição de horário pode apontar
   para outra condição. Por exemplo, primeiro "Feriados" e depois "Expediente".

Não existe correio de voz nem desvio no ramal. Recados e siga-me são destinos do
fluxo; veja [Ramal, caixa postal e siga-me](ramal-caixa-postal-siga-me.md).

## Condições de horário

Abra **Telefonia › Configuração › Condições de horário**.

### Criar ou editar

1. Use **Novo horário** ou o botão **Editar** na linha do horário.
2. Preencha o **Nome** (por exemplo, "Expediente"). Dá para renomear depois,
   porque as rotas apontam para o horário, não para o nome.
3. Escolha o **Fuso horário** da empresa.
4. Em **Semana**, ligue os dias de atendimento e informe as faixas de horário.
   Um horário novo já vem com segunda a sexta, das 09:00 às 18:00. Há atalhos
   **Seg–sex 09:00–18:00**, **24 horas** e **Desligar todos**.
5. Em **Datas e feriados**, inclua as datas e os feriados (veja abaixo).
6. Em **Para onde a chamada vai**, escolha o destino **Dentro do horário** e o
   destino **Fora do horário**.
7. Clique em **Salvar**. A alteração vale para as chamadas em até 30 segundos.

### Regras

- Cada dia aceita até quatro faixas, ou **Dia todo** (00:00 às 23:59).
- O minuto final da faixa conta como dentro do horário: em 09:00 às 18:00, uma
  ligação às 18:00 ainda entra no expediente.
- Uma faixa que passa da meia-noite vale no mesmo dia: de 00:00 até o fim e do
  início até 23:59.
- Um dia desligado fica fora do horário.
- Se a central não conseguir avaliar o horário, a ligação segue o destino
  **Dentro do horário**.
- Ao excluir um horário, as rotas que ainda apontam para ele seguem o último
  destino "dentro do horário" conhecido. Antes de excluir, troque essas rotas.

### Forçar aberto ou fechado

Na lista de horários, cada linha tem os botões **Forçar aberto**, **Forçar
fechado** e **Voltar ao automático**. Antes de forçar, escolha o **Prazo ao
forçar**:

| Prazo ao forçar | Efeito |
| --- | --- |
| **Até voltar para o automático** | Fica forçado até alguém clicar em **Voltar ao automático**. |
| **Por 1 hora** / **Por 4 horas** | Volta ao automático sozinho depois do prazo. |
| **Até o fim do dia** | Volta ao automático às 23:59 do dia. |

- Forçado aberto: todas as ligações seguem **Dentro do horário**. Forçado fechado:
  todas seguem **Fora do horário**.
- A etiqueta da linha mostra **Automático**, **Forçado aberto** ou **Forçado
  fechado**, com o horário de término quando há prazo.
- O forçamento vale para todas as entradas que usam aquele horário, inclusive
  rotas de WhatsApp.
- Não há código de discagem no telefone para forçar o horário. Isso é feito
  somente pelo painel.

## Feriados

### Catálogos

| Catálogo | Quem mantém | Conteúdo |
| --- | --- | --- |
| **Feriados nacionais** | Sufficit | Feriados nacionais, inclusive os móveis (Carnaval, Paixão, Corpus Christi), calculados a cada ano. |
| **Feriados estaduais** | Sufficit | Um catálogo por estado. |
| **Feriados próprios** | A empresa | Feriados municipais, recessos, férias coletivas e datas da empresa. |

Para cadastrar os feriados próprios, abra **Telefonia › Configuração ›
Feriados**:

- **Novo feriado**: informe o **Nome** e, em **Quando**, escolha **Todo ano, no
  mesmo dia**, **Contado a partir da Páscoa** ou **Uma data só**. Os campos **Vale
  a partir do ano** e **Vale até o ano** são opcionais.
- **Novo período**: informe o nome e as datas **Do dia** e **Até o dia** (até 60
  dias). Cada dia vira um feriado, e a lista mostra o período numa linha só.

Um feriado próprio só vale nas condições de horário que incluem o catálogo
"Feriados próprios" ou que o adicionam como feriado avulso.

### Usar feriados numa condição de horário

Na edição do horário, em **Datas e feriados**:

- **Feriado ou intervalo salvo** e **Incluir**: segue um catálogo inteiro. Se o
  horário segue os nacionais e nenhum estadual, o painel sugere **Feriados do
  estado**.
- **Ver feriados** abre a lista do catálogo. Desligar **Fecha neste feriado**
  tira o feriado do horário em todos os anos ("Trabalha todo ano").
- **Trabalhar só em dd/mm/aaaa** ignora o feriado apenas naquele ano. Use
  **Desfazer** para voltar atrás.
- **Feriados avulsos**: adiciona um único feriado de qualquer catálogo, sem
  incluir a lista inteira, com **Adicionar feriado avulso**.
- **Data**: data digitada à mão, que vale todo ano. Se a data já existir num
  catálogo, o painel oferece usar o catálogo. Para feriados móveis, use o
  catálogo, porque uma data fixa cai no dia errado nos outros anos.

### Importante: num feriado, a ligação segue "Dentro do horário"

Num dia de feriado incluído, a condição considera que a data **corresponde** ao
horário, e a ligação segue o destino **Dentro do horário** daquela condição.
Por isso, os feriados ficam numa condição própria, antes do expediente:

| Condição | Datas | Dentro do horário | Fora do horário |
| --- | --- | --- | --- |
| "Feriados" | Catálogos e datas de feriado | Mensagem de fechado (anúncio) ou caixa postal | Condição "Expediente" |
| "Expediente" | Dias e faixas da semana | Fila ou URA | Mensagem de fora do expediente |

Não inclua feriados na condição "Expediente": nesses dias, a ligação seguiria
para o atendimento normal.

## URA (IVR | Menus)

Abra **Telefonia › Configuração › IVR | Menus** e use **Nova IVR/Menu** ou edite
uma URA existente.

- **Áudio de saudação**: mensagem com as opções. **Áudio de despedida**: tocado
  depois da escolha.
- **Permite pular a saudação**: uma tecla interrompe o áudio.
- **Discar para ramal diretamente**: quem liga pode digitar um ramal, como 6001.
- **Opções de discagem**: para cada **Dígito**, um **Destino** e um **Título da
  opção** usado nos relatórios.

Regras:

- Depois da saudação, a URA espera alguns segundos por uma tecla.
- Se ninguém digitar nada, a ligação segue para a opção com o **menor dígito**. O
  painel marca essa opção como "Usado como destino de falha".
- Sem nenhuma opção cadastrada, a ligação é desligada depois do áudio de
  despedida.
- Ligações recebidas pelo WhatsApp não enviam teclas. Não aponte essas rotas
  para uma URA; veja [Chamadas recebidas pelo WhatsApp](../Gateway/WhatsApp/chamadas-whatsapp.md#chamadas-de-whatsapp-não-enviam-teclas-dtmf).

## Mensagens (Anúncios)

Em **Telefonia › Configuração › Anúncios**, um anúncio toca um áudio e depois
segue para outro destino (**Depois do áudio, seguir para**). Também permite
**Repetições automáticas adicionais**, uma **Tecla para ouvir novamente** e
**Voltar à URA que iniciou o anúncio**. É o destino comum para "fora do
expediente" e "feriado".

O anúncio antes de uma fila toca antes da entrada na fila. Para medir a espera a
partir da entrada, use a saudação da própria fila; veja [Saudação da fila de
espera](saudacao-da-fila.md).

## Desviar a URA por um período

Pedido comum: receber uma ligação de verificação (por exemplo, a do WhatsApp, que
fala um código) sem que a URA atenda primeiro. Uma gravação automática não digita
opções e não espera a URA. Por isso, a ligação precisa chegar direto a um ramal
atendido por uma pessoa. Uma caixa postal também recebe a ligação, mas a
saudação da caixa toca antes e parte do código pode não ficar gravada; veja
[Caixas postais](caixas-postais.md).

Antes de tudo, confira se o número de entrada passa por uma condição de horário
e de que lado dela está a URA.

**Opção 1: forçar o horário (o cliente faz no painel)**

Use quando o outro lado da condição já leva a um ramal ou a uma caixa postal, sem
URA.

1. Em **Condições de horário**, escolha o **Prazo ao forçar**, por exemplo **Por 1
   hora**.
2. Clique em **Forçar fechado** (ou **Forçar aberto**) na linha do horário, para
   o lado que não passa pela URA.
3. Aguarde até 30 segundos e peça a ligação de verificação.
4. Ao terminar, clique em **Voltar ao automático** (ou deixe o prazo acabar).

**Opção 2: trocar o destino temporariamente (o cliente faz no painel)**

Use quando os dois lados passam pela URA.

1. Edite o horário e troque o destino que hoje leva à URA (normalmente **Dentro
   do horário**) por um ramal ou uma caixa postal. Salve.
2. Receba a ligação de verificação.
3. Edite de novo e volte o destino para a URA. Anote o destino original antes de
   trocar.

**Opção 3: pelo suporte**

Se o número de entrada vai direto para a URA, sem condição de horário, o cliente
não consegue trocar esse destino no painel. Peça ao suporte, informando o número
de entrada, o destino temporário e por quanto tempo.

Em todas as opções, as outras ligações recebidas no período também seguem o
destino temporário, e o mesmo vale para outras entradas que usam aquele horário.

## Exceções e mensagens

| Situação | O que fazer |
| --- | --- |
| "Sua conta não pode alterar os horários deste cliente." ou **Somente leitura** | Peça a permissão de alteração do plano de discagem ao administrador da empresa. |
| "Já existe um horário com esse nome neste cliente." | Use outro nome. |
| "Marque pelo menos um dia, uma data ou um feriado." | O horário precisa de ao menos uma regra. |
| "Este horário não existe mais. Atualize a lista." | Outra pessoa excluiu o horário; recarregue a página. |
| "Não consegui falar com a central agora. Tente de novo em instantes." | Tente novamente; se persistir, procure o suporte. |
| Num feriado, a ligação foi para o atendimento normal | O feriado está na condição do expediente ou foi desligado em **Fecha neste feriado**. Veja [a regra dos feriados](#importante-num-feriado-a-ligação-segue-dentro-do-horário). |

## Exemplo fictício

A "Clínica Exemplo", de Blumenau (SC), atende de segunda a sexta, das 08:00 às
18:00. O número de entrada aponta para a condição "Feriados", que inclui os
feriados nacionais, os de Santa Catarina e os próprios (aniversário da cidade e
recesso de fim de ano). Num feriado, a ligação vai para o anúncio "Estamos
fechados" e depois para a caixa postal. Nos outros dias, segue para a condição
"Expediente": dentro do horário, a URA "Principal"; fora dele, o anúncio de fora
do expediente.

Para ativar o WhatsApp do número fixo, a recepção precisa receber a ligação com o
código. A gerente edita a condição "Expediente", anota o destino **Dentro do
horário** (a URA "Principal") e o troca pelo ramal 6001 da recepção. A
recepcionista atende a ligação de verificação e anota o código. Em seguida, a
gerente volta o destino **Dentro do horário** para a URA "Principal".

## Fluxos relacionados

- [Chamadas recebidas pelo WhatsApp](../Gateway/WhatsApp/chamadas-whatsapp.md)
- [Saudação da fila de espera](saudacao-da-fila.md)
- [Filas: ramal ocupado, sem resposta e sem aparelho](filas-ramal-ocupado.md)
- [Caixas postais](caixas-postais.md)
- [Ramal, caixa postal e siga-me](ramal-caixa-postal-siga-me.md)
- [Voltar ao índice de Telefonia](index.md)
