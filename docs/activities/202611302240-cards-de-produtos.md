# Product cards under every wiki page

Owner's request (2026-11-30): give the Sufficit landing pages more exposure on our public pages.

- `_includes/products.html`, included by `_layouts/default.html` after the page content and
  outside the Pagefind body: a "Conheça os produtos Sufficit" block with one card per product.
- The list comes from `GET https://landing.sufficit.com.br/api/public/showcase` (public, open
  CORS). The wiki keeps no copy; the block stays hidden until the list arrives and when it is
  empty or the service fails. Cards are built with `textContent`, only `https` addresses.
- Each card shows the product icon when the list brings one (`https` only).
- Links carry `utm_source=sufficit-wiki&utm_medium=product-card`.

Validation: `python3 -m unittest discover -s tests` (27 tests, one new for the layout contract).
