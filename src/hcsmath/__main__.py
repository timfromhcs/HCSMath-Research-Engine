"""CLI: python -m hcsmath {audit FILE...|translate TEXT|loop-once|serve|mcp}"""
import json, sys
from .agents import LoopRunner
from .audit import audit_lean_file, trust_boundary_report
from .translator import parse_natural_language, to_lean

def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__); return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "audit" and rest:
        reports = [audit_lean_file(p) for p in rest]
        print(json.dumps(trust_boundary_report(reports), indent=2))
        return 0 if all(r.ok for r in reports) else 1
    if cmd == "translate" and rest:
        print(to_lean(parse_natural_language(" ".join(rest)))); return 0
    if cmd == "serve":
        from .api import run_server
        run_server(port=int(rest[0]) if rest else 8765)  # pragma: no cover
        return 0  # pragma: no cover
    if cmd == "mcp":
        from .mcp_server import serve_stdio
        serve_stdio()  # pragma: no cover
        return 0  # pragma: no cover
    if cmd == "loop-once":
        report = LoopRunner().loop_once()
        for r in report.records:
            print(f"{r.stage}: {r.status} {r.detail or r.error or ''}".rstrip())
        return 1 if report.failures else 0
    print(__doc__); return 2

if __name__ == "__main__":
    raise SystemExit(main())
