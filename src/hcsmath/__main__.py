"""CLI: python -m hcsmath {audit FILE...|translate TEXT|loop-once|serve|mcp|agent}"""
import sys

_CLI_REPLACEMENTS = {
    "→": "->", "⇒": "=>", "≤": "<=", "≥": ">=", "≠": "!=",
    "∀": "forall", "∃": "exists", "∧": "and", "∨": "or",
    "¬": "not", "↔": "<->", "∞": "inf", "Σ": "sum",
}


def _cli_safe(text: str, encoding: str | None = None) -> str:
    """Return text encodable in the active console codec, else ASCII fallback.

    Windows cp1252 cannot encode the translator's Unicode arrows/operators
    (e.g. '→'); without this, `hcsmath translate` crashes with
    UnicodeEncodeError. Library/API output keeps canonical Unicode.
    """
    encoding = encoding or (getattr(sys.stdout, "encoding", None) or "utf-8")
    try:
        text.encode(encoding)
        return text
    except UnicodeEncodeError:
        for old, new in _CLI_REPLACEMENTS.items():
            text = text.replace(old, new)
        return text


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(_cli_safe(__doc__)); return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "agent":
        from .agent_cli import main as agent_main
        return agent_main(rest)
    if cmd == "audit" and rest:
        import json

        from .audit import audit_lean_file, trust_boundary_report
        reports = [audit_lean_file(p) for p in rest]
        print(_cli_safe(json.dumps(trust_boundary_report(reports), indent=2)))
        return 0 if all(r.ok for r in reports) else 1
    if cmd == "translate" and rest:
        from .translator import parse_natural_language, to_lean
        print(_cli_safe(to_lean(parse_natural_language(" ".join(rest))))); return 0
    if cmd == "serve":
        from .api import run_server
        run_server(port=int(rest[0]) if rest else 8765)  # pragma: no cover
        return 0  # pragma: no cover
    if cmd == "mcp":
        from .mcp_server import serve_stdio
        serve_stdio()  # pragma: no cover
        return 0  # pragma: no cover
    if cmd == "loop-once":
        import json

        from .agents import LoopRunner
        attempt_log = "attempts.jsonl"
        if rest:
            if len(rest) == 2 and rest[0] == "--attempt-log":
                attempt_log = rest[1]
            else:
                print(_cli_safe(__doc__)); return 2
        report = LoopRunner(attempt_log=attempt_log).loop_once()
        for r in report.records:
            print(f"{r.stage}: {r.status} {r.detail or r.error or ''}".rstrip())
        if report.so_rsi:
            print(_cli_safe(json.dumps({"so_rsi": report.so_rsi}, indent=2)))
        return 1 if report.failures else 0
    print(__doc__); return 2

if __name__ == "__main__":
    raise SystemExit(main())
