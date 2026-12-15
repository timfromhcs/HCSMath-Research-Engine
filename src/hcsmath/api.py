"""API foundation/stub (honestly labelled): stdlib ``http.server`` routes
plus a pure JSON-RPC/MCP-style ``handle_request(dict) -> dict`` that is
testable without network. This is a foundation stub, not a production
service: no auth, no TLS, in-memory DB by default. ``verify_statement``
checks statement fidelity/parseability only -- it never proves anything
and never marks a statement formally verified."""
from __future__ import annotations
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .audit import audit_lean_source, trust_boundary_report
from .ast_nodes import proposition_hash
from .db import TheoremDB
from .fidelity import check_fidelity
from .translator import parse_lean, parse_natural_language, to_lean

TOOLS = ("list_theorems", "verify_statement", "audit_lean", "search_problems")

def _verify_statement(params: dict) -> dict:
    text = params.get("statement", "")
    fmt = params.get("format", "natural_language")
    parser = {"natural_language": parse_natural_language, "lean": parse_lean}.get(fmt)
    if parser is None:
        raise ValueError(f"unsupported format {fmt!r}")
    ast = parser(text)
    lean = to_lean(ast)
    fid = check_fidelity(ast, lean)
    return {"parsed": True, "lean_statement": lean,
            "proposition_hash": proposition_hash(ast),
            "fidelity_ok": fid.ok, "formally_verified": False,
            "note": "Parse/fidelity check only; not a proof, not kernel-checked."}

def handle_request(request: dict, db: TheoremDB | None = None) -> dict:
    """JSON-RPC 2.0 style dispatch. Methods: the tool names in TOOLS,
    ``tools/list``, and ``tools/call`` with params {name, arguments}."""
    db = db or TheoremDB()
    rid = request.get("id")
    try:
        method, params = request.get("method", ""), request.get("params") or {}
        if method == "tools/list":
            result = {"tools": [{"name": t} for t in TOOLS]}
        else:
            if method == "tools/call":
                method, params = params.get("name", ""), params.get("arguments") or {}
            if method == "list_theorems":
                result = {"theorems": [r.to_dict() for r in db.list()]}
            elif method == "search_problems":
                result = {"theorems": [r.to_dict() for r in db.search(params.get("query", ""))]}
            elif method == "verify_statement":
                result = _verify_statement(params)
            elif method == "audit_lean":
                report = audit_lean_source(params.get("source", ""))
                result = {"ok": report.ok, "summary": report.summary(),
                          "trust_boundary": trust_boundary_report([report])}
            else:
                return {"jsonrpc": "2.0", "id": rid,
                        "error": {"code": -32601, "message": f"unknown method {method!r}"}}
        return {"jsonrpc": "2.0", "id": rid, "result": result}
    except (ValueError, KeyError) as e:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32602, "message": str(e)}}

def make_handler(db: TheoremDB | None = None):
    db = db or TheoremDB()
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code: int, obj: dict):
            body = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            if self.path == "/health":
                self._send(200, {"status": "ok", "service": "hcsmath-api-stub"})
            elif self.path == "/theorems":
                self._send(200, {"theorems": [r.to_dict() for r in db.list()]})
            else:
                self._send(404, {"error": "not found"})
        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            try:
                payload = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError as e:
                return self._send(400, {"error": str(e)})
            routes = {"/verify_statement": "verify_statement",
                      "/audit_lean": "audit_lean"}
            if self.path not in routes:
                return self._send(404, {"error": "not found"})
            resp = handle_request({"method": routes[self.path], "params": payload}, db)
            self._send(400 if "error" in resp else 200, resp.get("result", resp))
        def log_message(self, *args):  # keep stub quiet
            pass
    return Handler

def run_server(host: str = "127.0.0.1", port: int = 8765) -> None:  # pragma: no cover
    HTTPServer((host, port), make_handler()).serve_forever()
