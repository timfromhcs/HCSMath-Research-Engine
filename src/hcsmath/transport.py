"""Shared limits and JSON-RPC error envelopes for local transports."""

MAX_REQUEST_BYTES = 1_048_576
#: Q-V17-29: hard cap on serialized JSON responses from the local HTTP
#: server; oversized payloads degrade to a small 413 envelope instead
#: of an unbounded body. List routes additionally paginate (see api.py).
MAX_RESPONSE_BYTES = 1_048_576

ERROR_CODES = {
    -32700: "parse_error",
    -32600: "invalid_request",
    -32601: "not_found",
    -32602: "invalid_input",
    -32603: "internal_error",
}


def classify_rpc_code(code: int) -> str:
    """Map a JSON-RPC error integer to the shared machine error_code enum."""
    return ERROR_CODES.get(code, "internal_error")


def rpc_error(request_id, code: int, message: str, *,
              include_data: bool = True) -> dict:
    err: dict = {"code": code, "message": message}
    if include_data:
        err["data"] = {"error_code": classify_rpc_code(code)}
    return {"jsonrpc": "2.0", "id": request_id, "error": err}
