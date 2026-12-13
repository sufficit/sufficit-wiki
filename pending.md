---
title: "Pendências e recursos em validação"
search: false
redirect_from:
  - /pendencias.html
---

# Pendências e recursos em validação

Recursos planejados, em validação ou com limitação conhecida, reunidos a partir
das páginas da wiki. O texto completo de cada item fica na página de origem;
esta lista é gerada automaticamente e não promete prazos.

{% assign pending_pages = site.pages | where_exp: "p", "p.pending" | sort: "namespace" -%}
{%- assign current = "" -%}
{%- for p in pending_pages -%}
{%- if p.namespace != current %}

## `{{ p.namespace }}`
{% assign current = p.namespace -%}
{%- endif %}

**[{{ p.title }}]({{ p.url | relative_url }})** · revisão {{ p.revised | date: "%d/%m/%Y" }}
{% for item in p.pending %}
- {% if item.section %}[{{ item.text }}]({{ p.url | relative_url }}{{ item.section }}){% else %}{{ item.text }}{% endif %}
{%- endfor %}
{% endfor %}

[Voltar à Wiki Sufficit](README.md)
