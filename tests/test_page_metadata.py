"""Product pages carry their metadata in front matter, matching the namespace hierarchy."""
from datetime import date
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted((ROOT / 'Sufficit').rglob('*.md'))
REQUIRED = {'title', 'namespace', 'area', 'revised'}
ALLOWED = REQUIRED | {'pending', 'redirect_from', 'revision_note'}


def split(path):
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        return None, text
    _, front, body = text.split('---\n', 2)
    return yaml.safe_load(front) or {}, body


def anchor(heading):
    """Kramdown auto id: lowercase, punctuation dropped, spaces to hyphens."""
    heading = re.sub(r'[^\w\s-]', '', heading.lower())
    return re.sub(r'\s', '-', heading.strip())


class FrontMatterTests(unittest.TestCase):
    def test_every_page_declares_its_metadata(self):
        self.assertTrue(PAGES)
        for path in PAGES:
            with self.subTest(page=path.relative_to(ROOT).as_posix()):
                front, _ = split(path)
                self.assertIsNotNone(front, 'missing front matter')
                self.assertEqual(REQUIRED - front.keys(), set())
                self.assertEqual(front.keys() - ALLOWED, set(), 'unknown keys (permalink is not allowed: URL = path)')
                self.assertIsInstance(front['revised'], date)
                self.assertLessEqual(front['revised'], date.today())

    def test_namespace_matches_directory(self):
        for path in PAGES:
            relative = path.relative_to(ROOT)
            with self.subTest(page=relative.as_posix()):
                front, _ = split(path)
                self.assertEqual(front['namespace'], '.'.join(relative.parent.parts))

    def test_metadata_is_not_repeated_in_the_body(self):
        for path in PAGES:
            with self.subTest(page=path.relative_to(ROOT).as_posix()):
                _, body = split(path)
                self.assertEqual(len(re.findall(r'^# ', body, re.M)), 1, 'exactly one H1')
                self.assertNotRegex(body, r'(?m)^Namespace:? `')
                self.assertNotRegex(body, r'(?m)^(Última revisão|Revisão|Revisado em)\b')

    def test_pending_items_point_to_existing_sections(self):
        for path in PAGES:
            front, body = split(path)
            headings = {anchor(h) for h in re.findall(r'^#{1,6} (.+?)\s*$', body, re.M)}
            for item in front.get('pending') or []:
                with self.subTest(page=path.relative_to(ROOT).as_posix(), item=item.get('text')):
                    self.assertTrue(item.get('text'))
                    section = item.get('section')
                    if section:
                        self.assertIn(section.lstrip('#'), headings)


if __name__ == '__main__':
    unittest.main()
