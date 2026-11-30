#!/usr/bin/env python3
"""Purpose: warn (never fail) about wiki pages whose rules were last reviewed too long ago.
Usage: python3 scripts/stale_pages.py [--days 60]
       In GitHub Actions each stale page becomes a ::warning annotation.
Last modified: 2026-11-30
"""
from __future__ import annotations

import argparse
import os
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def stale(days: int, today: date | None = None) -> list[tuple[str, date, int]]:
    today = today or date.today()
    found = []
    for path in sorted((ROOT / 'Sufficit').rglob('*.md')):
        text = path.read_text(encoding='utf-8')
        if not text.startswith('---\n'):
            continue
        front = yaml.safe_load(text.split('---\n', 2)[1]) or {}
        revised = front.get('revised')
        if isinstance(revised, date) and (age := (today - revised).days) > days:
            found.append((path.relative_to(ROOT).as_posix(), revised, age))
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--days', type=int, default=60)
    days = parser.parse_args().days
    pages = stale(days)
    annotate = os.environ.get('GITHUB_ACTIONS') == 'true'
    for page, revised, age in pages:
        message = f'last reviewed {revised.isoformat()} ({age} days ago); confirm the rules and update "revised"'
        print(f'::warning file={page}::{message}' if annotate else f'{page}: {message}')
    print(f'{len(pages)} page(s) reviewed more than {days} days ago.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
