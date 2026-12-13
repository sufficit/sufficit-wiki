---
title: "Relatórios de chamadas: tipos, filtros, Excel e erros"
namespace: Sufficit.Telephony.Reports
area: Telefonia
revised: 2026-11-30
redirect_from:
  - /Sufficit/Telephony/Reports/relatorios-de-chamadas.html
---

# Relatórios de chamadas: tipos, filtros, Excel e erros

A tela **Relatórios de telefonia** gera, para a empresa selecionada, relatórios
de chamadas tarifadas, chamadas de saída, chamadas perdidas, atendimento por
atendente e uso por ramal, com totais do período e arquivo Excel.

Para consultar chamadas uma a uma, ouvir gravações ou acompanhar as ligações em
tempo real, veja [Histórico de chamadas e painel de telefonia](../history.md).

## Disponibilidade e pré-requisitos

A tela está no novo painel Sufficit, no menu lateral, em **Relatórios de
telefonia**. Ambientes com telas antigas ainda podem exibir os relatórios
anteriores durante a transição; consulte o suporte se a sua tela não
corresponder a este guia.

- É preciso entrar com a conta Sufficit e ter **permissão de consulta de
  chamadas** na empresa. Ter uma conta válida não dá acesso a relatórios de
  outras empresas.
- A empresa precisa estar selecionada no painel. Sem empresa selecionada, a tela
  pede que você escolha uma antes de continuar.

## Tipos de relatório

Escolha o relatório em **Tipo de relatório**. A lista mostrada na tela é a que
vale para o seu ambiente.

| Tipo de relatório | O que mostra | Aceita DIDs e filtro de chamadas |
| --- | --- | --- |
| **Chamadas tarifadas** | Chamadas cobradas e o valor de cada uma | Não |
| **Tarifadas por atendente** | Chamadas tarifadas agrupadas por atendente | Sim |
| **Chamadas de saída** | Ligações feitas para números externos | Sim |
| **Saídas por atendente** | Ligações de saída agrupadas por atendente | Sim |
| **Chamadas perdidas** | Chamadas recebidas que não foram atendidas | Sim |
| **Atendentes** | Atendimento das chamadas recebidas por atendente | Sim |
| **Entradas por hora** | Chamadas recebidas, atendidas e perdidas, por hora | Sim |
| **Tarifadas por DID** | Chamadas tarifadas agrupadas por número (DID) | Não |
| **Uso por ramal** | Uso de cada ramal, separado por direção | Não; permite descartar chamadas curtas |

DID é o número de telefone pelo qual a chamada entra ou sai da empresa.

## Gerar um relatório

1. Selecione a empresa e abra **Relatórios de telefonia**.
2. Em **Configurar relatório**, escolha o **Tipo de relatório**, a **Data
   inicial**, a **Data final** e o **Fuso horário** (o padrão é **Brasília
   (UTC−3)**).
3. Se precisar, abra **Horários e opções**:
   - **Hora inicial (HH:mm:ss)** e **Hora final (HH:mm:ss)** limitam o horário.
     Sem alteração, o período vai de 00:00:00 da data inicial a 23:59:59 da
     data final; a data e a hora finais estão incluídas.
   - **DIDs (separados por vírgula)** e **Filtro de chamadas** aparecem só nos
     relatórios que aceitam esses filtros.
   - **Descartar chamadas de até (segundos)** aparece no relatório **Uso por
     ramal**.
4. Clique em **Carregar relatório**. Enquanto ele é preparado, a tela mostra
   **Preparando relatório…** e o botão **Cancelar consulta**.
5. O resultado mostra o título, o período, os totais, as observações e a tabela,
   com 50 registros por página (**Anterior** / **Próxima**) e o horário em que
   foi gerado.

Os filtros escolhidos ficam no endereço da página. Você pode guardar o link ou
enviá-lo a outra pessoa da empresa, que verá o relatório apenas se tiver a mesma
permissão.

Ao mudar a empresa ou qualquer filtro, o resultado anterior é descartado e é
preciso carregar de novo.

## Exportar para Excel

Quando o resultado aparece, clique em **Baixar Excel**. O arquivo é o mesmo
resultado exibido na tela, não uma nova consulta. Além dos dados, ele tem a aba
**Resumo**, com o relatório, o período, o fuso, o horário de geração, os totais
e as observações. Na aba **Resumo**, os horários estão em UTC (tempo universal)
e o cliente aparece pelo identificador interno, não pelo nome.

Não há exportação em PDF ou CSV.

## Regras

- **Período:** não há limite fixo de dias. Um mês inteiro ou vários meses
  podem ser pedidos de uma vez.
- **Tempo de processamento:** cada geração tem até **três minutos**. Períodos
  longos, com muitas chamadas, podem ultrapassar esse tempo.
- **Tamanho:** um relatório pode ter até **100.000 linhas**. Acima disso, ele
  não é gerado.
- **Geração em segundo plano:** a tela pede o relatório e acompanha o
  andamento. Se você fechar ou recarregar a página com os mesmos filtros, a
  consulta já iniciada é retomada, sem começar outra. Um relatório concluído
  fica disponível por **um dia**. Clicar de novo em **Carregar relatório**
  depois do resultado gera um relatório atualizado.
- **Resultado vazio:** a mensagem **Nenhum registro encontrado para este
  período.** indica que não houve registros daquele tipo, para aquela empresa e
  aquele período. Não significa erro.
- **Tarifação pendente:** chamadas que ainda não foram tarifadas são avisadas
  nas observações do relatório. Os valores podem mudar quando a tarifação for
  concluída.
- **Duração:** os tempos aparecem em segundos.
- **Caixa postal da operadora:** chamadas de saída que caem na caixa postal
  costumam constar como atendidas. Veja a explicação em
  [Gravação de chamadas](../recording.md#o-que-é-gravado).

## O relatório deu erro

| Mensagem | O que fazer |
| --- | --- |
| **A geração do relatório excedeu o tempo de processamento.** | Divida o período em partes menores (por exemplo, um mês por vez) e gere cada uma. |
| **Não foi possível concluir o relatório. Tente novamente.** | Tente mais uma vez. Se o período for muito longo, ele pode ter passado de 100.000 linhas: divida-o. |
| **Não foi possível consultar o relatório. Recarregue a página para recuperar a consulta.** | Recarregue a página sem mudar os filtros. A consulta já iniciada é retomada. |
| **Consulta cancelada ou tempo limite excedido.** | Gere novamente. Se repetir, reduza o período. |
| **Confira o cliente, relatório, período e filtros.** ou **O fim deve ser igual ou posterior ao início.** | Confira se a empresa está selecionada e se a data final não é anterior à inicial. |
| **Confira os horários no formato HH:mm:ss.** | Escreva as horas com dois dígitos e segundos, como 08:00:00. |
| **Há filtros inválidos no link. Confira as datas e os campos.** | O link recebido está incompleto ou alterado. Escolha os campos na tela e clique em **Carregar relatório**. |
| **Não foi possível carregar o catálogo de relatórios. Atualize a página para tentar novamente.** | Atualize a página. |
| **Não foi possível baixar o arquivo. Tente novamente.** | Clique novamente em **Baixar Excel**. |

Um erro ou tempo esgotado não significa que não houve chamadas. Não repita
várias vezes seguidas a mesma consulta longa: divida o período.

Se o erro continuar, informe ao suporte o tipo de relatório, o período, o fuso e
o horário da tentativa. Se a tela indicar falta de autorização, peça ao gestor da
sua empresa que confira a sua permissão de consulta de chamadas.

## Exemplo ilustrativo

A Clínica Exemplo quer o total gasto em ligações de outubro. A gestora escolhe
**Chamadas tarifadas**, de 01/10 a 31/10, fuso **Brasília (UTC−3)**, e clica em
**Carregar relatório**. A tela mostra os totais de registros, segundos e valor
em reais e ela clica em **Baixar Excel**. Ao gerar o ano inteiro, ela recebe o
aviso de tempo excedido; gera então um relatório por trimestre.

## Páginas relacionadas

- [Histórico de chamadas e painel de telefonia](../history.md)
- [Gravação de chamadas](../recording.md)
- [Tronco tarifado: recargas, validade e compromisso](../../Sales/trunks.md) — o ícone de relatório das recargas abre este relatório com o período preenchido.
- [Relatórios de telefonia](index.md)
