---
title: "Histórico de chamadas e painel de telefonia"
namespace: Sufficit.Telephony
area: Telefonia
revised: 2026-11-30
pending:
  - text: "O histórico de Chamadas não tem exportação para Excel; use os relatórios de telefonia."
    section: "#histórico-de-chamadas"
  - text: "O acesso ao painel de telefonia e às telas de monitoramento é liberado pela Sufficit, a pedido da empresa."
    section: "#acompanhar-as-chamadas-em-tempo-real"
---

# Histórico de chamadas e painel de telefonia

Há três formas de acompanhar as chamadas da empresa:

| Você quer… | Use |
| --- | --- |
| Encontrar uma chamada, ver quem atendeu e ouvir a gravação | Histórico de **Chamadas** |
| Totais de um período, por tipo, com arquivo Excel | [Relatórios de telefonia](Reports/relatorios-de-chamadas.md) |
| Ver o que está acontecendo agora (ramais, chamadas e filas) | Painel de telefonia |

## Histórico de chamadas

### Disponibilidade e pré-requisitos

Disponível no novo painel Sufficit, em **Telefonia › Ramais & Chamadas ›
Chamadas**. É necessário acesso à telefonia da empresa e permissão de consulta
de chamadas. Sem empresa selecionada, a tela pede que você escolha uma.

### Consultar chamadas

1. Selecione a empresa e abra **Chamadas**. A tela mostra as chamadas mais
   recentes.
2. Use os filtros para restringir a busca:
   - **Período**: início e fim das chamadas. Informe pelo menos uma data.
   - **Filtro**: telefone, origem, destino, DID ou outros dados da chamada.
   - **DIDs**: números de entrada, separados por vírgula.
   - **Limite de Registros**: 50, 100 ou 200 chamadas por consulta.
   - **Tarifadas** e **Atendidas**: **Todas**, **Sim** ou **Não**.
3. Para buscar de novo com os mesmos filtros, clique em **Atualizar chamadas**.

Cada linha mostra **Data / Hora** (no horário do seu computador), **DID**,
**Origem**, **Destino**, **Tempo (s)**, **(R$) Custo** e **Estado**. No
**Estado**, os ícones indicam a direção, se a chamada foi atendida, se foi
tarifada e se foi atendida por uma pessoa ou por um agente de IA. Quando o
custo não está disponível, a coluna mostra um traço.

Quando a chamada passou por uma fila, o nome da fila aparece no destino e pode
ser usado para mostrar só as chamadas dessa fila; **Limpar filtro da fila**
volta à lista completa.

O histórico mostra, no máximo, o número de chamadas escolhido em **Limite de
Registros**. Para totais de um período inteiro ou para exportar para Excel, use
os [relatórios de telefonia](Reports/relatorios-de-chamadas.md): o histórico
não tem exportação.

### Ouvir a gravação

Quando a chamada tem gravação, aparece o botão de áudio (**Ouvir, baixar ou
transcrever**) na coluna **Ações**. Ele abre a **Gravação da chamada**, com o
áudio, o botão **Baixar áudio** e a área **Transcrição**.

A mensagem **Gravação indisponível para esta chamada. O arquivo pode não ter
sido gravado ou já ter expirado.** aparece quando o ramal não gravava, a
chamada não teve conversa ou a gravação passou do prazo de guarda. O que é
gravado e por quanto tempo está em [Gravação de chamadas](gravacao-chamadas.md).

### Se a consulta der erro

- Uma mensagem iniciada por **Erro ao buscar chamadas** ou **Consulta
  indisponível** costuma indicar uma busca ampla demais para o tempo da
  consulta. Reduza o **Período**, use **Filtro** ou **DIDs** e tente de novo.
- **Não autorizado** indica falta de permissão de consulta de chamadas na
  empresa selecionada. Peça ao gestor da empresa que confira o seu acesso.
- **Nenhum registro encontrado** indica que nenhuma chamada atende aos filtros.
  Revise ou remova filtros.
- **Tags indisponíveis. Atualize as chamadas para tentar novamente.** afeta só
  as etiquetas da chamada; a lista continua válida.

## Acompanhar as chamadas em tempo real

O **painel de telefonia** (Sufficit Telephony Panel) é uma tela de
monitoramento: mostra ramais, chamadas em andamento e filas da empresa, para
quem acompanha o atendimento. Ele foi feito para ficar aberto, inclusive em uma
TV na sala de atendimento. A configuração (filas, ramais, horários) continua no
painel Sufficit; o painel de telefonia só exibe.

### Disponibilidade e acesso

O acesso é liberado pela Sufficit, por pessoa, a pedido da empresa. Peça ao
suporte informando o e-mail de quem vai usar. Há dois níveis:

| Acesso | Permite |
| --- | --- |
| **Painel** | Acompanhar o painel da empresa |
| **Painel e escuta** | Acompanhar e também escutar e sussurrar em chamadas |

Quem ainda não tem conta recebe um e-mail para criar a senha. Depois da
liberação, a pessoa precisa sair e entrar de novo para ver o acesso novo.

### O que aparece no painel

- **Mesa de operação**: visão geral dos ramais, troncos e entradas da empresa,
  com cores que indicam o estado de cada um.
- **Telefonia ao vivo**: ramais, chamadas e canais em andamento.
- **Filas e registros**: situação das filas e do registro dos aparelhos.

As cores mostram o que foi observado, não garantem que um ramal está
disponível. Um ramal que recusa chamadas sem estar ocupado aparece como **Não
perturbe provável**; veja [Presença do ramal e "Não perturbe"](presenca-ramal.md).

### Tela de monitoramento (TV)

Para deixar o painel numa TV ou monitor sem entrar com a conta de uma pessoa:

1. Na TV ou monitor, abra **panel.sufficit.com.br/display**. A tela mostra um
   código de 8 letras e números.
2. Informe o código ao suporte, com o nome da tela (por exemplo, "Recepção"),
   antes que ele expire (alguns minutos).
3. A Sufficit conecta a tela à empresa. Ela passa a mostrar o painel e continua
   conectada sem novo login.

A tela de monitoramento só mostra o painel daquela empresa e nunca escuta
chamadas. Para desligá-la, peça ao suporte que revogue o acesso; ela sai do
painel na renovação seguinte.

## Exemplo ilustrativo

Na Clínica Exemplo, um paciente diz que ligou às 10h e ninguém atendeu. A
gestora abre **Chamadas**, filtra o **Período** da manhã e digita o telefone em
**Filtro**: a chamada aparece como não atendida, na fila "Recepção". Para
acompanhar a fila ao vivo, a clínica pede à Sufficit uma tela de monitoramento
para a TV da recepção. Para o total de perdidas do mês, usa o relatório
**Chamadas perdidas**.

## Páginas relacionadas

- [Relatórios de chamadas: tipos, filtros, Excel e erros](Reports/relatorios-de-chamadas.md)
- [Gravação de chamadas](gravacao-chamadas.md)
- [Filas: ramal ocupado, sem resposta e sem aparelho](filas-ramal-ocupado.md)
- [Não recebo ou não consigo fazer chamadas](problemas-com-chamadas.md)
- [Telefonia](index.md)
