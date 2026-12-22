#!/usr/bin/env python3
"""Purpose: publish the wiki as small JSON files that agents without a browser can read.
Usage:   python3 scripts/agent_pages.py <output directory>   (pages.yml writes to _site/agents)
Output:  index.json                 every page: path, title and, while it fits, the start of its text
         <page>/<part>.json         one part of a page, split at its headings; parts start at 1
<page> is the page address without domain and ".html", e.g. Sufficit/Telephony/echo.
Consumers: the read tools registered in Fleet. See "Quem depende da wiki" in AGENTS.md.
"""
from __future__ import annotations

import json
import posixpath
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://wiki.sufficit.com.br/"
# Fleet returns at most 8,192 characters of a response, after escaping it again.
LIMIT = 7800
FENCE = re.compile(r"^\s*(```|~~~)")
TARGET = r"\(([^()\s]+)(?:\s+\"[^\"]*\")?\)"
IMAGE = re.compile(r"!\[([^\[\]]*)\]" + TARGET)
LINK = re.compile(r"\[((?:[^\[\]]|\[[^\[\]]*\])*)\]" + TARGET)


def size(value: object) -> int:
    """Length after the consumer escapes it: non-ASCII and HTML-sensitive characters become \\uXXXX."""
    text = json.dumps(value, ensure_ascii=True, separators=(",", ":"))
    return len(text) + 4 * text.count('\\"') + 5 * sum(text.count(c) for c in "&'+<>`")


def absolute(page: str, href: str) -> str:
    if re.match(r"[a-z][a-z0-9+.-]*:", href, re.I):
        return href
    path, _, anchor = href.partition("#")
    if path.startswith("/"):
        target = path.lstrip("/")
    else:
        target = posixpath.normpath(posixpath.join(posixpath.dirname(page), path)) if path else page + ".html"
    target = re.sub(r"(^|/)(README|index)\.md$", r"\1", re.sub(r"^\.$", "", target))
    return SITE + re.sub(r"\.md$", ".html", target) + ("#" + anchor if anchor else "")


def clean(page: str, body: str) -> str:
    """Markdown with absolute links and without images, layout tags and Liquid markers. Code blocks stay as written."""
    lines, fenced = [], False
    for line in body.splitlines():
        line = re.sub(r"{%-?\s*(end)?raw\s*-?%}", "", line)
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            line = re.sub(r"</?span[^>]*>", "", line)
            line = IMAGE.sub(lambda m: f"(imagem: {m[1]})", line)
            line = LINK.sub(lambda m: m[1] if m[1].startswith("(imagem:") else f"[{m[1]}]({absolute(page, m[2])})", line)
        lines.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def sections(text: str) -> list[str]:
    """Text cut before every level 2 or 3 heading, ignoring code blocks."""
    parts, fenced = [[]], False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and re.match(r"#{2,3} ", line) and any(x.strip() for x in parts[-1]):
            parts.append([])
        parts[-1].append(line)
    return ["\n".join(p).strip() for p in parts]


def halves(text: str) -> list[str]:
    """A section too big for one part: cut at the blank line, or else the line, nearest to the middle."""
    for separator in ("\n\n", "\n", " "):
        cuts = [m.start() for m in re.finditer(re.escape(separator), text)]
        if cuts:
            cut = min(cuts, key=lambda c: abs(c - len(text) // 2))
            if text[:cut].strip() and text[cut:].strip():
                return [text[:cut].strip(), text[cut:].strip()]
    raise ValueError("Text without a place to cut.")


def split(text: str, fits) -> list[str]:
    queue, parts = sections(text), []
    while queue:
        piece = queue.pop(0)
        if parts and fits(parts[-1] + "\n\n" + piece):
            parts[-1] += "\n\n" + piece
        elif fits(piece):
            parts.append(piece)
        else:
            queue[:0] = halves(piece)
    return parts


def headings(text: str) -> list[str]:
    return [m[1].strip() for m in re.finditer(r"^#{2,3} (.+)$", re.sub(r"(?ms)^\s*```.*?^\s*```", "", text), re.M)]


def render(page: str, meta: dict, body: str) -> list[dict]:
    title = meta["title"]
    address = SITE + (page[: -len("index")] if page.endswith("/index") else page + ".html")
    text = re.sub(r"\A# .+\n+", "", clean(page, body))
    base = {"page": page, "title": title, "url": address, "revised": str(meta.get("revised", ""))}
    # The outline tells which part holds each subject; level 3 headings go first when it is too big.
    outline = [h[:70] for h in headings(text)]
    if size(outline) > 1500:
        outline = [m[1].strip()[:70] for m in re.finditer(r"^## (.+)$", text, re.M)]
    room = LIMIT - size(base) - size(outline) - 200
    parts = split(text, lambda t: size(t) <= room)
    result = []
    for number, part in enumerate(parts, 1):
        row = {**base, "part": number, "parts": len(parts)}
        if len(parts) > 1:
            row["outline"] = {str(i): [h[:70] for h in headings(p) if h[:70] in outline] for i, p in enumerate(parts, 1)}
        row["text"] = part
        result.append(row)
    return result


def summary(text: str) -> str:
    """First prose sentence, used to choose a page."""
    for block in re.split(r"\n\s*\n", text):
        if not re.match(r"\s*([#|<>`*-]|\d+\.|\(imagem)", block):
            plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", " ".join(block.split())).replace("**", "").replace("`", "")
            return re.split(r"(?<=[.!?]) ", plain)[0]
    return ""


def shorten(text: str, length: int) -> str:
    return text if len(text) <= length else text[:length].rsplit(" ", 1)[0] + "…"


def index(rows: list[dict]) -> dict:
    """Summaries shrink as the wiki grows, so the index always fits; titles never leave it."""
    for length in range(160, -1, -10):
        pages = [{"page": r["page"], "title": r["title"], **({"about": shorten(r["about"], length)} if length and r["about"] else {})} for r in rows]
        result = {"pages": pages}
        if size(result) <= LIMIT:
            return result
    raise ValueError("The page index no longer fits in one response; split it by area.")


def pages(root: Path) -> list[tuple[str, dict, str]]:
    found = []
    for path in sorted((root / "Sufficit").rglob("*.md")):
        # A domain index only lists its pages, unless it is the only page of the domain.
        if path.name == "index.md" and any(p.name != "index.md" for p in path.parent.rglob("*.md")):
            continue
        _, front, body = path.read_text(encoding="utf-8").split("---\n", 2)
        found.append((path.relative_to(root).with_suffix("").as_posix(), yaml.safe_load(front), body))
    return found


def build(root: Path) -> dict[str, dict]:
    files, rows = {}, []
    for page, meta, body in pages(root):
        parts = render(page, meta, body)
        rows.append({"page": page, "title": meta["title"], "about": summary(parts[0]["text"])})
        files.update({f"{page}/{p['part']}.json": p for p in parts})
    files["index.json"] = index(rows)
    return files


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    output = Path(sys.argv[1])
    files = build(ROOT)
    for name, value in files.items():
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    print(f"{len(files['index.json']['pages'])} pages, {len(files) - 1} parts, index {size(files['index.json'])} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
