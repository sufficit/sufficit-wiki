"""Global Pagefind search: layout markers and the Pages publishing workflow."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = (ROOT / '_layouts/default.html').read_text(encoding='utf-8')
SEARCH_BOX = (ROOT / '_includes/search-box.html').read_text(encoding='utf-8')
WORKFLOW = (ROOT / '.github/workflows/pages.yml').read_text(encoding='utf-8')


class LayoutTests(unittest.TestCase):
    def test_only_page_content_is_indexed(self):
        self.assertEqual(LAYOUT.count(' data-pagefind-body{% endunless %}>'), 1)
        body = LAYOUT.index(' data-pagefind-body{% endunless %}>')
        self.assertLess(LAYOUT.index('{{ site.title }}'), body)
        self.assertLess(LAYOUT.index('search-box.html'), body)
        self.assertGreater(LAYOUT.index('{{ content }}'), body)

    def test_product_cards_stay_out_of_the_index_and_come_from_the_landing_service(self):
        products = (ROOT / '_includes/products.html').read_text(encoding='utf-8')
        body = LAYOUT.index(' data-pagefind-body{% endunless %}>')
        include = LAYOUT.index('{% include products.html %}')
        self.assertGreater(include, LAYOUT.index('wiki-revision'))
        self.assertGreater(include, body)
        self.assertNotIn('data-pagefind-body', products)
        self.assertIn('https://landing.sufficit.com.br/api/public/showcase', products)
        self.assertIn(' hidden>', products)
        self.assertIn('textContent', products)
        self.assertNotIn('innerHTML', products)

    def test_results_use_the_page_heading_as_title(self):
        self.assertIn('data-pagefind-meta="title"', LAYOUT)
        self.assertLess(LAYOUT.index('data-pagefind-meta="title"'), LAYOUT.index(' data-pagefind-body{% endunless %}>'))

    def test_search_box_loads_pagefind_ui_with_relative_urls(self):
        self.assertIn('"/pagefind/pagefind-ui.js" | relative_url', SEARCH_BOX)
        self.assertIn('new PagefindUI', SEARCH_BOX)


class WorkflowTests(unittest.TestCase):
    def test_public_repository_uses_github_hosted_runners(self):
        self.assertNotIn('self-hosted', WORKFLOW)
        self.assertEqual(WORKFLOW.count('runs-on: ubuntu-latest'), WORKFLOW.count('runs-on:'))

    def test_agent_search_is_checked_after_deploy(self):
        smoke = WORKFLOW[WORKFLOW.index('  smoke:'):]
        self.assertIn('needs: deploy', smoke)
        self.assertIn('skills/sufficit/sufficit-wiki/scripts/search.mjs', smoke)

    def test_index_is_built_after_jekyll_and_before_upload(self):
        jekyll = WORKFLOW.index('actions/jekyll-build-pages')
        pagefind = WORKFLOW.index('pagefind@${PAGEFIND_VERSION}" --site _site')
        upload = WORKFLOW.index('actions/upload-pages-artifact')
        self.assertLess(jekyll, pagefind)
        self.assertLess(pagefind, upload)
        self.assertIn('PAGEFIND_VERSION: 1.', WORKFLOW)


if __name__ == '__main__':
    unittest.main()
