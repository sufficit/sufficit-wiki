# Wiki Sufficit

Base pública de conhecimento do CRM/ERP Sufficit, um produto em desenvolvimento destinado à comercialização.

Este repositório centraliza documentação em Markdown sobre fluxos de negócio, funcionalidades, conceitos e regras de funcionamento para clientes, potenciais clientes, parceiros, integradores e equipes de suporte.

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
| [Sufficit Fleet](Sufficit/Fleet/index.md) | `Sufficit.Fleet` | Agentes, modos de resposta no WhatsApp, modos de operação das missões (em validação) e triagem do Hermes. |
| [Financeiro](Sufficit/Finance/index.md) | `Sufficit.Finance` | Boletos, pagamentos, vencimento e notas fiscais. |

Ainda sem páginas: catálogo e contratos, renovação e recorrência em geral, cancelamento, estados e permissões funcionais, integrações públicas com exemplos e perguntas frequentes. Esta lista não afirma disponibilidade de funcionalidades no produto.

[Pendências e recursos em validação](pendencias.md) reúne o que as páginas declaram como planejado, em validação ou com limitação conhecida.

Use a caixa **Buscar na wiki**, no topo de cada página, para procurar em todo o conteúdo.

## Organização por namespaces

A documentação segue os namespaces do produto. Cada segmento corresponde a um diretório a partir de `Sufficit/`, preservando o nome e a capitalização, e o endereço de cada página é o caminho do arquivo. Os títulos e textos ficam em português; o namespace, a data da última revisão e a área responsável vêm do cabeçalho da página.

## Contribuições

Leia [AGENTS.md](https://github.com/sufficit/sufficit-wiki/blob/main/AGENTS.md) antes de criar ou atualizar documentação. Descreva o comportamento verificado, use exemplos fictícios e preserve links entre assuntos relacionados.

Todo o conteúdo é público. Não inclua dados reais de clientes, credenciais, documentos privados ou detalhes de acesso à infraestrutura interna.
