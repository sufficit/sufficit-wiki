# Organização da wiki

## Pedido

Organizar a wiki sem perder conteúdo: evitar duplicidade, reunir pendências e
ajustar namespaces, a partir da avaliação de 30/11/2026.

## Mudanças

- **Cabeçalho das páginas:** título, namespace, área, revisão e pendências
  passaram para o front matter. O layout mostra o namespace abaixo do título e a
  revisão no rodapé; o namespace também virou filtro da busca. As linhas antigas
  "Namespace" e "Última revisão" saíram do texto (só metadados; conteúdo
  conferido no diff).
- **Endereços:** o endereço público é o caminho do arquivo. Os `permalink` de AI,
  Genius e Fleet viraram `redirect_from`; o redirecionamento preserva a âncora
  (`_layouts/redirect.html`). Endereços `/ai/...`, `/AI/...` e `/Genius/...`
  continuam funcionando.
- **Namespaces:** limites dos planos e tronco individual foram para
  `Sufficit/Telephony/Outbound/` (`Sufficit.Telephony.Outbound`, conferido no
  código), com índice próprio e redirecionamento dos endereços antigos. O tronco
  tarifado continua em `Sufficit.Sales`, porque suas regras são de gestão de
  serviços, e aparece no índice de saída. Fleet passou a domínio próprio no
  README. O índice de Telefonia foi dividido por seções.
- **Duplicidades:** a janela de 72 horas fica só em limites dos planos; o tronco
  individual aponta para ela. A caixa postal da operadora aparece uma vez na
  gravação de chamadas. Foi esclarecido que o tronco individual não convive com
  Flexível/Flexível+, mas pode usar outros serviços de saída (ordem de seleção
  conferida no código). Referências curtas entre presença e filas foram mantidas
  como links, não como regra repetida.
- **Pendências:** 18 itens declarados em 8 páginas geram a página
  [Pendências e recursos em validação](https://wiki.sufficit.com.br/pendencias.html),
  fora da busca para não duplicar resultados.
- **README:** "Conteúdo previsto" virou tabela dos domínios existentes, com
  os temas ainda sem páginas listados à parte.
- **Validação contínua:** `tests/test_page_metadata.py` cobra os campos, o
  namespace pelo caminho, a ausência de `permalink`, um título por página e as
  âncoras das pendências.
- **Consumidores:** o assistente da wiki no Fleet passou a ignorar o front
  matter (commit `3a2da4f` no `sufficit-fleet`); links do Fleet, do Sufficit AI e
  do Genius foram atualizados.

## Validação

Testes e cobertura Markdown passaram. O build com a imagem do GitHub Pages
gerou os redirecionamentos esperados; a página de pendências teve 25 links e
nenhuma âncora quebrada; a busca indexou 31 páginas com o filtro de namespace;
o redirecionamento de `/ai/genius/#usar-no-linux` manteve a âncora.

## Decisões em aberto

- Nomes dos servidores de voz: o responsável decidiu mantê-los, porque cada um
  tem DNS público usado por clientes. A exceção ficou registrada no `AGENTS.md` e
  a página passou a citar os nomes completos. Na conferência do DNS (30/11),
  `voip.sufficit.com.br` tem failover principal/reserva configurado, mas sem
  verificação de saúde nos registros, então a troca automática ficou como "em
  validação" nas pendências.
- Serviços pré-pagos (06/10) e alertas Zabbix (14/10) precisam de nova
  conferência; estão listados nas pendências.
