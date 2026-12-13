# Wiki Sufficit

Esta é a base pública de conhecimento do CRM/ERP Sufficit. Consulte os guias para configurar serviços, entender as regras de uso e resolver problemas.

## Habilidades de inteligência artificial

O [Sufficit AI Skills](https://github.com/sufficit/sufficit-ai-skills) reúne instruções para que diferentes assistentes de IA possam trabalhar com os serviços da Sufficit.

No [catálogo de habilidades no GitHub](https://github.com/sufficit/sufficit-ai-skills/blob/main/catalog/SKILLS.md#sufficit), escolha uma tarefa, como consultar ramais, gerar relatórios de chamadas ou pesquisar nesta wiki. Abra a habilidade para conferir as instruções e os recursos necessários.

## Conteúdo

| Domínio | Namespace | Assuntos |
| --- | --- | --- |
| [Telefonia](Sufficit/Telephony/index.md) | `Sufficit.Telephony` | Ramal e aparelhos, presença, gravação, horários, feriados e URA, caixas postais, filas, 0800, servidores de voz e problemas com chamadas. |
| [Saída de chamadas](Sufficit/Telephony/Outbound/index.md) | `Sufficit.Telephony.Outbound` | Limites dos planos, tronco individual, identificação (BINA), saldo e recarga. |
| [Relatórios de telefonia](Sufficit/Telephony/Reports/index.md) | `Sufficit.Telephony.Reports` | Relatórios de chamadas, filtros e exportação Excel. |
| [Serviços e contratação](Sufficit/Sales/index.md) | `Sufficit.Sales` | Serviços pré-pagos, recargas, validade e compromisso. |
| [Integrações](Sufficit/Gateway/index.md) | `Sufficit.Gateway` | [WhatsApp](Sufficit/Gateway/WhatsApp/index.md) (`Sufficit.Gateway.WhatsApp`) e [Zabbix](Sufficit/Gateway/Zabbix/index.md) (`Sufficit.Gateway.Zabbix`). |
| [Sufficit AI](Sufficit/AI/index.md) | `Sufficit.AI` | Privacidade de memórias e o [Guia do Genius](Sufficit/AI/Genius/index.md) (`Sufficit.AI.Genius`). |
| [Identidade e acesso](Sufficit/Identity/index.md) | `Sufficit.Identity` | Login no painel, senha, duas etapas e permissões. |
| [Sufficit Fleet](Sufficit/Fleet/index.md) | `Sufficit.Fleet` | Agentes, modos de resposta no WhatsApp, modos de operação das missões e triagem do Hermes. |
| [Financeiro](Sufficit/Finance/index.md) | `Sufficit.Finance` | Boletos, pagamentos, vencimento e notas fiscais. |

Ainda sem páginas: catálogo e contratos, renovação e recorrência em geral, cancelamento, estados e permissões funcionais, integrações públicas com exemplos e perguntas frequentes. Esta lista não afirma disponibilidade de funcionalidades no produto.

[Pendências e recursos em validação](pendencias.md) reúne o que as páginas declaram como planejado, em validação ou com limitação conhecida.

Use a busca da wiki para encontrar um assunto em qualquer guia.

## Organização por namespaces

A documentação segue os namespaces do produto. Cada segmento corresponde a um diretório a partir de `Sufficit/`, preservando o nome e a capitalização, e o endereço de cada página é o caminho do arquivo. Os títulos e textos ficam em português; o namespace, a data da última revisão e a área responsável vêm do cabeçalho da página.

## Contribuições

Leia as [orientações para contribuir](https://github.com/sufficit/sufficit-wiki/blob/main/AGENTS.md) antes de criar ou atualizar documentação. Descreva a tarefa, os dados necessários e o resultado esperado. Evite caminhos de menus e endereços de telas que mudam com a interface. Use exemplos fictícios e preserve links entre assuntos relacionados.

Todo o conteúdo é público. Não inclua dados reais de clientes, credenciais, documentos privados ou detalhes de acesso à infraestrutura interna.
