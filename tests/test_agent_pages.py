"""JSON pages for agents: limits, completeness, links and splitting."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import agent_pages


class PublishedPagesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = agent_pages.build(ROOT)

    def test_every_file_fits_in_one_fleet_response(self):
        for name, value in self.files.items():
            self.assertLessEqual(agent_pages.size(value), agent_pages.LIMIT, name)

    def test_every_listed_page_has_all_its_parts(self):
        for row in self.files['index.json']['pages']:
            first = self.files[f"{row['page']}/1.json"]
            for number in range(1, first['parts'] + 1):
                self.assertTrue(self.files[f"{row['page']}/{number}.json"]['text'])

    def test_no_word_is_lost_by_the_split(self):
        for page, _, body in agent_pages.pages(ROOT):
            expected = agent_pages.re.sub(r'\A# .+\n+', '', agent_pages.clean(page, body)).split()
            total = self.files[f'{page}/1.json']['parts']
            actual = ' '.join(self.files[f'{page}/{n}.json']['text'] for n in range(1, total + 1)).split()
            self.assertEqual(expected, actual, page)

    def test_pages_have_no_relative_links_or_layout_markup(self):
        for name, value in self.files.items():
            text = agent_pages.re.sub(r'(?ms)^\s*```.*?^\s*```', '', value.get('text', ''))
            self.assertNotRegex(text, r'\]\((?![a-z]+:)[^)\s]+\)', name)
            self.assertNotIn('{%', text, name)
            self.assertNotIn('<span', text, name)


class HelperTests(unittest.TestCase):
    def test_links_become_public_addresses(self):
        page = 'Sufficit/Telephony/echo'
        for href, expected in {
            'servers.md#x': 'Sufficit/Telephony/servers.html#x', 'index.md': 'Sufficit/Telephony/',
            '../Sales/trunks.md': 'Sufficit/Sales/trunks.html', '#passo': 'Sufficit/Telephony/echo.html#passo',
            '../../README.md': '', 'Reports/index.md': 'Sufficit/Telephony/Reports/',
        }.items():
            self.assertEqual(agent_pages.absolute(page, href), agent_pages.SITE + expected)
        self.assertEqual(agent_pages.absolute(page, 'https://example.com/a.md'), 'https://example.com/a.md')

    def test_linked_image_keeps_only_its_description(self):
        self.assertEqual(agent_pages.clean('Sufficit/A/b', '[![Tela (nova)](i/a.png)](i/a.png)'), '(imagem: Tela (nova))')

    def test_headings_inside_code_do_not_split(self):
        self.assertEqual(len(agent_pages.sections('## A\n```\n## not a heading\n```\n## B')), 2)

    def test_size_counts_what_the_consumer_escapes(self):
        self.assertEqual(agent_pages.size('é&"'), 2 + 6 + 6 + 6)

    def test_index_drops_summaries_before_pages(self):
        rows = [{'page': f'Sufficit/X/{n}', 'title': 'T' * 40, 'about': 'a ' * 80} for n in range(80)]
        result = agent_pages.index(rows)
        self.assertEqual(len(result['pages']), 80)
        self.assertLessEqual(agent_pages.size(result), agent_pages.LIMIT)


if __name__ == '__main__':
    unittest.main()
