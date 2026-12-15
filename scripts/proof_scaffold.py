#!/usr/bin/env python3
"""Generate a proof-file scaffold from templates/ProofTemplate.lean.

Self-improving by construction: the generated Implementation notes
include live tactic-frequency hints recomputed from the verified
corpus under lean/HCSMath/ on every run, plus the count of recorded
failed approaches in FAILED_APPROACHES.md (a reminder to log new
failures there). As the corpus grows, the hints evolve with it -
nothing is hand-copied into the template.

Usage:
  python3 scripts/proof_scaffold.py --name MyTopic --theorem my_theorem \
      --title "My Theorem" --summary "..." --statement-plain "..." \
      --args "{x : Nat}" --type "x = x" --docstring "..." \
      --proof-idea "..." --proof-body "trivial" \
      --source-url https://example.org --tags "tag1, tag2" \
      [--out-dir lean/HCSMath] [--root .]

Writes <out-dir>/<Name>.lean and prints a RESEARCH_LOG.md entry
snippet to stdout (paste it there after filling the source quote).
The generated file is NOT imported by lean/HCSMath.lean automatically.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TACTICS = ("nlinarith", "linarith", "field_simp", "linear_combination",
           "positivity", "omega", "grind", "aesop", "norm_num", "ring",
           "decide", "simp", "exact", "rw", "induction")


def tactic_frequencies(lean_dir: Path) -> list[tuple[str, int]]:
    """Count tactic-ish tokens across the corpus, most frequent first."""
    counts: Counter[str] = Counter()
    pattern = re.compile(r"\b(" + "|".join(TACTICS) + r")\b")
    for f in sorted(Path(lean_dir).glob("*.lean")):
        text = f.read_text(encoding="utf-8")
        for m in pattern.finditer(text):
            counts[m.group(1)] += 1
    return counts.most_common()


def failed_approaches_count(root: Path) -> int:
    p = Path(root) / "FAILED_APPROACHES.md"
    if not p.is_file():
        return 0
    return len(re.findall(r"^## ", p.read_text(encoding="utf-8"), re.M))


def tactic_hints(lean_dir: Path, root: Path) -> str:
    freq = tactic_frequencies(lean_dir)
    top = ", ".join(f"{name} ({n})" for name, n in freq[:8])
    fails = failed_approaches_count(root)
    return (
        "Corpus tactic frequencies (auto-computed by proof_scaffold.py): "
        f"{top}. Recorded failed approaches in FAILED_APPROACHES.md: {fails} "
        "- log new failures there before changing approach."
    )


def render(template: str, values: dict[str, str]) -> str:
    out = template
    for key, value in values.items():
        out = out.replace(f"%%{key}%%", value)
    leftovers = re.findall(r"%%[A-Z_]+%%", out)
    if leftovers:
        raise ValueError(f"unfilled template tokens: {sorted(set(leftovers))}")
    return out


def scaffold(root: Path, out_dir: Path, values: dict[str, str]) -> Path:
    template = (Path(root) / "templates/ProofTemplate.lean").read_text(
        encoding="utf-8")
    values = dict(values)
    values.setdefault("TACTIC_HINTS", tactic_hints(Path(root) / "lean/HCSMath", root))
    text = render(template, values)
    path = Path(out_dir) / f"{values['NAME']}.lean"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def log_snippet(values: dict[str, str]) -> str:
    record = (ROOT / "templates/statement_record.md").read_text(encoding="utf-8")
    return (record
            .replace("YYYY-MM-DD", values.get("DATE", "YYYY-MM-DD"), 2)
            .replace("<target name>", values.get("TITLE", values.get("NAME", "")))
            .replace("<primary URL or bibliographic reference, accessed DATE>",
                     values.get("SOURCE_URL", "")))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--name", required=True, help="PascalCase file stem, e.g. MyTopic")
    ap.add_argument("--theorem", required=True, help="snake_case theorem name")
    ap.add_argument("--title", required=True)
    ap.add_argument("--summary", default="TODO: summarize this file.")
    ap.add_argument("--statement-plain", default="TODO: plain-language statement.")
    ap.add_argument("--args", default="{x : Nat}", help="theorem binders, e.g. {x : Nat}")
    ap.add_argument("--type", dest="type_", required=True, help="theorem type/proposition")
    ap.add_argument("--docstring", default="TODO: one-sentence docstring.")
    ap.add_argument("--proof-idea", default="TODO: proof idea in 1-3 sentences.")
    ap.add_argument("--proof-body", default="TODO: proof body (replace placeholder)")
    ap.add_argument("--source-url", default="TODO: source URL")
    ap.add_argument("--date", default="2026-12-15")
    ap.add_argument("--tags", default="TODO")
    a = ap.parse_args(argv)
    values = {
        "NAME": a.name, "TITLE": a.title, "SUMMARY": a.summary,
        "THEOREM_NAME": a.theorem, "STATEMENT_PLAIN": a.statement_plain,
        "STATEMENT_ARGS": a.args, "STATEMENT_TYPE": a.type_,
        "DOCSTRING": a.docstring, "PROOF_IDEA": a.proof_idea,
        "PROOF_BODY": a.proof_body, "SOURCE_URL": a.source_url,
        "DATE": a.date, "TAGS": a.tags,
    }
    out_dir = a.out_dir or (a.root / "lean/HCSMath")
    path = scaffold(a.root, out_dir, values)
    print(path)
    print("--- RESEARCH_LOG.md entry snippet (fill verbatim quote) ---")
    print(log_snippet(values))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
