#!/usr/bin/env python3
"""Static status page: STATUS.md + VERIFIED_RESULTS.md + PRIZE_TRACKER.md
-> publication/status.html. Stdlib only, deterministic (no timestamp).

Rendering only: this page restates the Markdown sources; it does not
upgrade any claim. "Formally verified" keeps the repository meaning
(Lean kernel-checked exact proposition, see VERIFIED_RESULTS.md).

Markdown subset: ATX headings, paragraphs, ``-`` lists, pipe tables,
``**bold**``, `` `code` ``, and links with http(s) or relative targets.
All source text is HTML-escaped before inline markup is applied, and
other link schemes (e.g. ``javascript:``) are rendered as plain text.

Usage: python3 scripts/status_page.py [--root DIR] [--out PATH]
Default root is the repository root (parent of scripts/); default output
is <root>/publication/status.html.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

SOURCES = (("status", "Status", "STATUS.md"),
           ("verified", "Verified results", "VERIFIED_RESULTS.md"),
           ("prize", "Prize tracker", "PRIZE_TRACKER.md"))


def _inline(text: str) -> str:
    """Escape, then apply the inline subset on the escaped text."""
    s = html.escape(text, quote=True)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)

    def link(m: re.Match) -> str:
        label, url = m.group(1), m.group(2).strip()
        safe = url.lower().startswith(("http://", "https://", "#")) or (
            re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_./-]*", url)
            and not url.startswith("//"))
        if safe:
            return f'<a href="{url}">{label}</a>'
        return label  # unsafe/unknown scheme: keep text, drop the link

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)


def _is_table_row(line: str) -> bool:
    return line.strip().startswith("|") and line.strip().endswith("|")


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def render_markdown(text: str) -> str:
    """Render the documented Markdown subset to an HTML fragment."""
    out: list[str] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        heading = re.match(r"(#{1,6})\s+(.*)", line)
        if heading:
            level = min(len(heading.group(1)) + 1, 6)  # page title is h1
            out.append(f"<h{level}>{_inline(heading.group(2))}</h{level}>")
            i += 1
            continue
        if _is_table_row(line) and i + 1 < len(lines) \
                and re.fullmatch(r"\|[\s:|-]+\|", lines[i + 1].strip()):
            head = _cells(line)
            out.append("<table><thead><tr>" + "".join(
                f"<th>{_inline(c)}</th>" for c in head) + "</tr></thead><tbody>")
            i += 2
            while i < len(lines) and _is_table_row(lines[i]):
                out.append("<tr>" + "".join(
                    f"<td>{_inline(c)}</td>" for c in _cells(lines[i])) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue
        if re.match(r"\s*[-*]\s+", line):
            out.append("<ul>")
            while i < len(lines) and re.match(r"\s*[-*]\s+", lines[i]):
                item = re.sub(r"^\s*[-*]\s+", "", lines[i]).strip()
                i += 1
                # Continuation lines of a list item (indented, non-blank).
                while i < len(lines) and lines[i].strip() \
                        and lines[i][:1] in " \t" \
                        and not re.match(r"\s*[-*]\s+", lines[i]):
                    item += " " + lines[i].strip()
                    i += 1
                out.append(f"<li>{_inline(item)}</li>")
            out.append("</ul>")
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() \
                and not re.match(r"#{1,6}\s", lines[i]) \
                and not re.match(r"\s*[-*]\s+", lines[i]) \
                and not _is_table_row(lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{_inline(' '.join(para))}</p>")
    return "\n".join(out)


def render_status_page(sections: list[tuple[str, str, str]]) -> str:
    """Full HTML page from (anchor, title, markdown) sections."""
    nav = " · ".join(f'<a href="#{a}">{html.escape(t)}</a>'
                      for a, t, _ in sections)
    body = "\n".join(
        f'<section id="{a}"><h2>{html.escape(t)}</h2>\n'
        f"{render_markdown(md)}\n</section>"
        for a, t, md in sections)
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8">
<title>HCSMath Research Engine — Status</title></head>
<body>
<h1>HCSMath Research Engine — Status</h1>
<p>Static rendering of STATUS.md, VERIFIED_RESULTS.md and
PRIZE_TRACKER.md. Rendering only: no claim is upgraded here;
&ldquo;formally verified&rdquo; means Lean kernel-checked exact
proposition as defined in VERIFIED_RESULTS.md.</p>
<nav>{nav}</nav>
{body}
</body>
</html>
"""


def build_status_page(root: Path, out: Path | None = None) -> Path:
    root = Path(root)
    sections = []
    for anchor, title, name in SOURCES:
        source = root / name
        if not source.is_file():
            raise FileNotFoundError(f"missing status source: {source}")
        sections.append((anchor, title, source.read_text(encoding="utf-8")))
    out = Path(out) if out is not None else root / "publication" / "status.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_status_page(sections), encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path,
                        default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    try:
        out = build_status_page(args.root, args.out)
    except FileNotFoundError as e:
        print(f"status_page: {e}", file=sys.stderr)
        return 2
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
