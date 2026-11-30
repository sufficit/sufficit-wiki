"""The stale-page report flags only pages reviewed longer ago than the threshold."""
from datetime import date, timedelta
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('stale_pages', ROOT / 'scripts/stale_pages.py')
stale_pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(stale_pages)


class StalePagesTests(unittest.TestCase):
    def test_threshold_is_exclusive(self):
        oldest = min(revised for _, revised, _ in stale_pages.stale(-1))
        self.assertEqual(stale_pages.stale(0, today=oldest), [])
        flagged = stale_pages.stale(0, today=oldest + timedelta(days=1))
        self.assertTrue(all(revised == oldest for _, revised, _ in flagged))
        self.assertTrue(flagged)

    def test_reports_every_page_for_a_far_future_date(self):
        pages = list((ROOT / 'Sufficit').rglob('*.md'))
        self.assertEqual(len(stale_pages.stale(30, today=date(2100, 1, 1))), len(pages))


if __name__ == '__main__':
    unittest.main()
