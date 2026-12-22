# Instruções para agentes — Wiki pública Sufficit

## Propósito e público

Este repositório é a base pública de conhecimento do CRM/ERP Sufficit, um produto em desenvolvimento que será comercializado no futuro. Documenta fluxos de negócio, funcionalidades, conceitos e comportamento do produto para clientes, potenciais clientes, parceiros, integradores e equipes de suporte.

A documentação deve ser pública por intenção. Escreva para alguém que não conhece a operação interna da Sufficit e precisa entender como usar o produto e quais regras se aplicam. Informações sobre o funcionamento podem ser publicadas quando não contiverem dados sensíveis.

## Escopo

Documentar:

- Fluxos de contratação, serviços, renovação, cobrança, pagamentos, créditos e cancelamento.
- Estados, transições, permissões funcionais, pré-requisitos e regras de negócio.
- Passos no produto, resultados esperados, limites, exceções e recuperação de falhas.
- Integrações e interfaces destinadas ao público, com exemplos fictícios.
- Diferenças entre funcionalidades disponíveis, legadas, em validação e planejadas.
- Conceitos e perguntas frequentes necessários para compreender o CRM/ERP.

Procedimentos internos de infraestrutura, incidentes privados, acesso a produção e instruções administrativas restritas pertencem aos repositórios internos apropriados. Quando um fluxo depender de configuração interna, explique o efeito e a condição para o usuário, sem publicar o mecanismo privado de acesso.

## Conteúdo público e dados sensíveis

Trate todo arquivo, imagem, anexo, diff e histórico deste repositório como acessível ao público.

Nunca incluir:

- Senhas, tokens, chaves, cookies, credenciais, strings de conexão ou URLs com segredos.
- Dados reais de clientes ou usuários: nomes identificáveis, documentos, contatos, endereços, identificadores de contas, contratos, pagamentos ou transações.
- Extratos, faturas, valores negociados, logs ou capturas de tela que exponham informações reais ou confidenciais.
- Topologia interna, endereços privados, hosts operacionais, portas administrativas, caminhos de acesso ou instruções que facilitem acesso indevido.
  Exceção: endereços que o próprio cliente digita ou configura podem ser citados — os servidores de voz (`voip.sufficit.com.br` e `<servidor>-voip.sufficit.com.br`, decisão do responsável em 30/11/2026), o painel, a página de login e a tela de monitoramento (`blazor.`, `identity.` e `panel.sufficit.com.br`). Endereços IP, portas administrativas e acesso aos servidores continuam fora da wiki.
- Links para tickets, conversas, documentos ou sistemas privados como fonte necessária à compreensão de uma página pública.
- Condições comerciais internas, custos de fornecedores ou informações protegidas por contrato.

Use dados inteiramente fictícios e identifique exemplos como ilustrativos. Substituir apenas o nome de um cliente não basta: todos os campos e metadados devem ser revisados. Confira também URLs, nomes de arquivos, propriedades de imagens e conteúdo de anexos.

Não copie documentos internos integralmente. Extraia a regra pública, reescreva para o público do produto e revise antes de adicionar. Descrever uma funcionalidade não autoriza divulgar os dados usados para verificá-la.

Se encontrar um segredo, não o reproduza no chat, nos commits ou em relatórios. Interrompa sua publicação e informe o responsável. Remover do arquivo atual não remove o histórico; revogação e tratamento do histórico precisam ser coordenados com o responsável.

## Evidência e fidelidade ao produto

Antes de afirmar uma regra, consulte a implementação, documentação oficial ou decisão explícita do responsável pelo produto. Diferencie fatos verificados de hipóteses; não invente regras para preencher lacunas.

- Código implementado não prova que a funcionalidade está disponível no ambiente do cliente.
- Uma funcionalidade planejada não deve ser apresentada como disponível nem como promessa comercial.
- Uma configuração padrão não prova que todos os ambientes usam esse valor.
- Comportamento exclusivo da operação interna Sufficit não deve ser apresentado como regra universal do CRM/ERP.
- Não confunda renovação, geração de competência, emissão de cobrança, pagamento confirmado e liberação operacional. Explique separadamente quando esses eventos ocorrerem em etapas distintas.
- Distinga estado do tipo no catálogo, estado do contrato e estado financeiro quando forem entidades diferentes.

Declare condições de disponibilidade, configuração e versão quando relevantes. Se não houver comprovação, registre a limitação e peça esclarecimento ao responsável antes de apresentar o comportamento como definitivo.

Fontes publicadas devem ser acessíveis ao público. Prefira links permanentes para código público quando a referência técnica ajudar. Não use caminhos absolutos de máquinas do workspace nem exponha referências privadas; mantenha a evidência interna no local apropriado.

## Idioma do código e das páginas

- Escreva o código e a documentação do código em inglês por padrão. Isso inclui identificadores, comentários, docstrings e exemplos de código.
- O público principal da wiki é brasileiro. Escreva o conteúdo exibido aos leitores em português do Brasil (pt-BR), inclusive títulos, textos de navegação, rótulos e textos dos links. Preserve nomes oficiais e termos técnicos quando necessário.

## Forma das páginas

Use linguagem simples, direta e consistente. Explique siglas na primeira ocorrência e use os nomes exibidos no produto. Evite linguagem promocional, jargão desnecessário e afirmações absolutas sem evidência.

Cada página de fluxo deve conter, proporcionalmente ao assunto:

1. Objetivo: o que o usuário consegue fazer.
2. Disponibilidade: disponível, legado, em validação ou planejado; versão quando conhecida.
3. Pré-requisitos: perfil/permissão funcional, configuração e estado necessário.
4. Passos: ações do usuário em ordem e resultado esperado.
5. Regras: datas, estados, valores e efeitos relevantes.
6. Exceções: bloqueios, mensagens, tentativa novamente e como obter ajuda.
7. Exemplo fictício quando ajudar a compreensão.
8. Fluxos relacionados e fontes públicas, quando houver.
9. Data da última revisão e área responsável, sem contatos pessoais privados, declaradas no cabeçalho da página (veja [Cabeçalho das páginas](#cabeçalho-das-páginas)).

Não declare uma página revisada apenas por ter sido editada: revisão exige conferir as regras descritas. Diagramas Mermaid e tabelas são úteis quando esclarecem decisões, estados ou sequências.

## Organização e manutenção

- Use Markdown como fonte principal e links relativos entre páginas.
- Organize a documentação pela hierarquia dos namespaces Sufficit existentes, preservando seus nomes, idioma e capitalização. Dentro de cada namespace, organize as páginas por tarefa do usuário.
- Mantenha um índice navegável; inclua páginas novas no índice existente.
- Use inglês nos caminhos das URLs da wiki e nos destinos dos links internos. Preserve os endereços originais de recursos externos.
- Organize os caminhos por famílias, do assunto mais amplo ao mais específico. Separe os níveis com `/` e use uma única palavra por segmento. Não crie nomes compostos, mesmo que os termos estejam unidos por hífen, sublinhado, maiúsculas internas ou simples concatenação.
- Preserve a grafia oficial dos namespaces. Escreva o nome do arquivo de cada página em minúsculas, com a extensão `.md`.
- Ao migrar uma página existente, preserve o endereço anterior com `redirect_from` e atualize os links afetados.
- Mantenha uma página canônica para cada regra; outras páginas devem referenciá-la em vez de duplicá-la.
- Detalhes técnicos específicos podem continuar no projeto de origem; a wiki centraliza a explicação pública do fluxo.
- Atualize as páginas relacionadas quando uma mudança alterar comportamento, termos ou estados.
- Não migre toda a documentação nem desenvolva um portal sem uma solicitação que autorize esse escopo.

### Mapeamento dos namespaces

A hierarquia de namespaces começa em `Sufficit/`, diretamente na raiz do repositório, sem prefixo `docs/`. Cada segmento depois de `Sufficit` corresponde a um diretório. Por exemplo, `Sufficit.Sales` corresponde a `Sufficit/Sales/`; um subnamespace corresponde a um subdiretório, desde que exista no produto.

| Namespace | Diretório | Conteúdo |
| --- | --- | --- |
| `Sufficit.Sales` | `Sufficit/Sales/` | Contratação, catálogo, contratos, vigência, renovação, recargas e validade de serviços. |
| `Sufficit.Finance` | `Sufficit/Finance/` | Cobrança, pagamentos, vencimento, notas fiscais e conceitos financeiros. |
| `Sufficit.Telephony` | `Sufficit/Telephony/` | Funcionamento dos recursos de telefonia. |
| `Sufficit.Telephony.Outbound` | `Sufficit/Telephony/Outbound/` | Serviços de saída de chamadas, limites, identificação e saldo. |
| `Sufficit.Telephony.Reports` | `Sufficit/Telephony/Reports/` | Relatórios de telefonia. |
| `Sufficit.Telephony.Softphone` | `Sufficit/Telephony/Softphone/` | Configuração do ramal em softphones; imagens em `images/<programa>/`. |
| `Sufficit.Identity` | `Sufficit/Identity/` | Acesso ao painel, conta e permissões. |
| `Sufficit.Gateway` | `Sufficit/Gateway/` | Integrações; subnamespaces `WhatsApp` e `Zabbix`. |
| `Sufficit.AI` | `Sufficit/AI/` | Sufficit AI; subnamespace `Genius`. |
| `Sufficit.Fleet` | `Sufficit/Fleet/` | Agentes, modos de resposta e triagem do Hermes. |

Por exemplo, uma página intitulada **Relatório de chamadas** pode usar o arquivo `Sufficit/Telephony/Reports/calls.md` e declarar `namespace: Sufficit.Telephony.Reports`. O caminho segue a família do produto até a tarefa específica.

Antes de adicionar um domínio ou subdomínio, confirme o namespace na implementação ou em uma decisão explícita do responsável. Não invente namespaces com base em um título de tela nem traduza `Sales` para `Vendas` ou `Finance` para `Financeiro` nos caminhos. Os títulos e explicações das páginas continuam em português.

Use o namespace do domínio responsável pela regra, compartilhado entre as camadas do produto. Uma página sobre contratos pertence a `Sufficit.Sales`, mesmo que sua tela esteja implementada em uma camada Blazor. Documentação específica de uma biblioteca ou camada pode usar seu namespace real quando esse for o assunto.

Fluxos que atravessam namespaces têm uma página canônica no domínio responsável pela ação principal e links para as regras dos outros domínios. Não duplique páginas em vários diretórios nem crie categorias paralelas fora dessa hierarquia para os mesmos assuntos. Uma regra é escrita uma vez, na página canônica; as demais páginas resumem em uma frase e apontam para a seção dela. Um índice pode listar páginas de outro namespace com a indicação do domínio, como o índice de saída de chamadas faz com o tronco tarifado.

O índice geral é o `README.md` na raiz; índices de domínio ficam em `Sufficit/<domínio>/index.md`. AGENTS, planos e registros de manutenção não são páginas de domínio e ficam em seus locais próprios.

### Cabeçalho das páginas

Toda página em `Sufficit/` começa com um cabeçalho YAML (front matter). O layout mostra o namespace abaixo do título e a revisão no rodapé; não repita essas informações no texto.

```yaml
---
title: "Título igual ao da página"
namespace: Sufficit.Telephony        # igual ao caminho da pasta
area: Telefonia                      # área responsável
revised: 2026-11-30                  # data em que as regras foram conferidas
revision_note: "opcional: limites da revisão"
pending:                             # opcional
  - text: "Recurso X: planejado."
    section: "#disponibilidade"      # âncora da seção que explica o item
redirect_from:                       # endereços antigos, nunca remover
  - /Sufficit/Telephony/pagina-antiga.html
---
```

- O endereço público segue o caminho do arquivo (`Sufficit/Telephony/Reports/calls.md` → `/Sufficit/Telephony/Reports/calls.html`). Não use `permalink`.
- Ao mover ou renomear uma página, acrescente o endereço antigo em `redirect_from`. O redirecionamento (`_layouts/redirect.html`) preserva a âncora do link.
- `pending` lista o que a página declara como planejado, em validação ou limitado. A página [Pendências e recursos em validação](https://github.com/sufficit/sufficit-wiki/blob/main/pending.md) é gerada a partir desses itens; o texto completo fica na própria página. Remova o item quando o recurso for entregue e a página revisada.
- `tests/test_page_metadata.py` valida os campos, o namespace pelo caminho, a ausência de `permalink`, um único título por página e as âncoras de `pending`.
- `revised` só muda quando as regras da página forem conferidas. A verificação de documentação (`scripts/stale_pages.py`) avisa, sem bloquear, as páginas com revisão acima de 60 dias.

Planos de execução, quando solicitados ou necessários, ficam em `docs/PLAN-*.md`, nunca na raiz, e são listados com link relativo nesta seção enquanto existirem (hoje: [cobertura pelas perguntas dos clientes](docs/PLAN-WIKI-COVERAGE.md)); plano concluído vira registro em `docs/activities/` e deixa de existir. Registros de atividade seguem a convenção local em `docs/activities/`. Esses arquivos também são públicos e devem obedecer às mesmas restrições; não transforme a wiki em arquivo de tarefas internas. Confira as convenções existentes antes de criar novos documentos.

## Validação e entrega

Antes de concluir uma mudança:

- Confira precisão das regras e indicação de disponibilidade.
- Revise arquivos e diff para dados sensíveis e referências internas.
- Valide links relativos, imagens, âncoras e inclusão no índice. `python3 scripts/markdown_coverage.py` (executado também pelo CI em `.github/workflows/docs.yml`) exige que todo `.md` seja alcançável por links a partir do `README.md`, a partir do seu pai natural (índice do domínio, página relacionada ou, para documentos de contribuição, este `AGENTS.md`), e que nenhum link aponte para `.md` inexistente. Páginas publicadas não podem ter link relativo para arquivos fora do site (`exclude` do `_config.yml`, como `docs/` e `AGENTS.md`); use o endereço `https://github.com/sufficit/sufficit-wiki/blob/main/<caminho>`. Isenções, apenas para histórico, ficam em `.markdown-coverage-ignore` (hoje só `docs/activities/`).
- Execute os validadores e o build de documentação existentes, quando aplicáveis; não crie infraestrutura de testes apenas para uma edição simples.
- Preserve alterações de outras pessoas e informe o que foi validado e o que continua incerto.

O site é publicado por `.github/workflows/pages.yml`: o build Jekyll do GitHub Pages seguido do índice de busca [Pagefind](https://pagefind.app/), que roda no navegador sem servidor. Só o conteúdo dentro de `data-pagefind-body` em `_layouts/default.html` é indexado; o título de cada resultado vem do primeiro `# título` da página. Um build Jekyll local não gera o índice, e a caixa de busca fica oculta nele; para testar, rode `npx pagefind --site _site` depois do build.

Na publicação, `scripts/agent_pages.py` também gera uma versão das páginas para agentes sem navegador, dividida em partes nos títulos. Quem escreve não precisa fazer nada; títulos de seção claros ajudam o agente a achar a parte certa. Para conferir, rode `python3 scripts/agent_pages.py <pasta temporária>`. `redirect_from` não vale para esses arquivos: ao mover uma página, atualize as skills que citam o caminho dela.

### Quem depende da wiki

Outros sistemas leem a wiki. Antes de mudar algum item da coluna "Depende de", atualize o consumidor na mesma entrega ou registre a pendência no repositório dele.

| Consumidor | Onde está | Depende de |
| --- | --- | --- |
| Skill [`sufficit-wiki`](https://github.com/sufficit/sufficit-ai-skills/tree/main/skills/sufficit/sufficit-wiki) dos agentes | `sufficit-ai-skills`: `skills/sufficit/sufficit-wiki/scripts/search.mjs` e `SKILL.md` | Caminho `/pagefind/pagefind.js`, API JavaScript do Pagefind (versão em `pages.yml`), marcadores `data-pagefind-body`, `data-pagefind-meta="title"` e o filtro `namespace` do layout, domínio `wiki.sufficit.com.br`. |
| Assistente de triagem da wiki no Hermes (Fleet) | `sufficit-fleet`: `runtime/Hermes/HermesWikiAssist.cs` | Árvore do GitHub e arquivos `.md` crus deste repositório, páginas em `Sufficit/**/*.md` (sem `index.md`) e URL pública montada como `<caminho>.html`. Como o endereço público é o caminho do arquivo, sem `permalink`, as URLs montadas por ele coincidem com as publicadas. |
| Ferramentas de leitura da wiki dos agentes (Fleet) | Ferramentas HTTP cadastradas no Fleet, sem código próprio | `/agents/index.json` e `/agents/<página>/<parte>.json`, gerados por `scripts/agent_pages.py` em `pages.yml`. `<página>` é o caminho do arquivo sem `.md` (`Sufficit/Telephony/echo`). Campos `pages`, `page`, `title`, `part`, `parts`, `outline` e `text`; cada arquivo cabe no limite de 8.192 caracteres do Fleet. |
| Links nos aplicativos e no site | `sufficit-blazor` (créditos e variáveis do ramal) e `sufficit-landing-pages` (perguntas frequentes do Genius) | Caminho da página e âncoras geradas a partir dos títulos em português. |
| Links nas habilidades, nos testes e na documentação | `sufficit-ai-skills`, `sufficit-fleet`, `sufficit-ai`, `sufficit-ai-genius`, `sufficit-endpoints` e `sufficit-pabx-asterisk` | Caminhos dos arquivos Markdown, URLs públicas e âncoras. |
| Domínio | `sufficit-services-dns` | `CNAME` deste repositório e GitHub Pages com fonte "GitHub Actions". |

Ao mover, renomear ou retitular uma página:

1. Mantenha o endereço antigo com `redirect_from`.
2. Procure o caminho antigo nos repositórios acima, tanto no formato de origem (`Sufficit/Telephony/servers.md`) quanto no publicado (`Sufficit/Telephony/servers.html`). Atualize os links e confira as âncoras no HTML gerado.

Ao mudar o Pagefind, o layout ou o caminho de publicação, rode o script da skill contra o site. O job "Check search used by agents" de `pages.yml` faz isso depois de cada publicação e falha se a busca dos agentes parar de funcionar.

Este repositório é público: workflows GitHub Actions devem usar runners hospedados pelo GitHub, como `ubuntu-latest`. A frota privada self-hosted Sufficit não deve ser usada aqui.

Criar ou editar documentação não autoriza alterar produção, banco, credenciais, configuração de clientes ou executar os fluxos descritos. Publicação, push, merge e implantação seguem a autorização do usuário para a tarefa; não presuma autorização apenas porque o conteúdo é público.
