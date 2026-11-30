# Busca global com Pagefind

A wiki passou a ter busca por texto em todas as páginas, sem servidor: o
índice [Pagefind](https://pagefind.app/) é gerado no build e consultado no
navegador. Commits `3dcc818` e `6ff0792`.

- Publicação movida do build clássico do GitHub Pages para o workflow
  `.github/workflows/pages.yml` (imagem Jekyll oficial do Pages, depois
  Pagefind 1.6.0); a fonte do Pages foi trocada para "GitHub Actions".
- `_layouts/default.html` copia o layout do tema primer, adiciona a caixa
  "Buscar na wiki" e limita o índice ao conteúdo da página
  (`data-pagefind-body`). O título dos resultados vem do primeiro título da
  página; páginas de redirecionamento ficam fora do índice.
- `tests/test_search_setup.py` cobre o layout e a ordem do workflow.

Validação: os 19 testes e o validador Markdown passaram; build local com a
mesma imagem do Pages indexou 30 páginas em pt-BR. A primeira publicação
falhou porque o container Jekyll grava `_site` como root; corrigido com
`chown` antes do Pagefind. A [publicação](https://github.com/sufficit/sufficit-wiki/actions/runs/46428826306)
passou e, no domínio público, a busca por "caixa postal" retornou 9
resultados com títulos corretos; busca sem acento ("renovacao") também
funciona. Atalhos antigos (`/Genius/`) continuam respondendo.

## Consumidores e sincronização

O `AGENTS.md` ganhou a seção "Quem depende da wiki", que lista os consumidores
(skill `sufficit-wiki`, assistente de triagem do Hermes no Fleet, links em skills,
Blazor e documentos internos, DNS), o que cada um usa e o que fazer ao mover ou
renomear páginas. O layout e o `pages.yml` apontam para essa seção. O novo job
"Check search used by agents" roda o script da skill contra o site publicado
depois de cada publicação.

Na mesma revisão apareceu uma limitação no Fleet: o assistente do Hermes monta
URLs `<caminho>.html` e ignora `permalink:`. As 9 páginas de AI, Genius e Fleet
geram endereço 404 quando citadas. A limitação ficou anotada no código e no
`AGENTS.md` do Fleet; a correção não foi feita.
