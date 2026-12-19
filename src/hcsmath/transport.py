"""Shared limits and JSON-RPC error envelopes for local transports."""

MAX_REQUEST_BYTES = 1_048_576


def rpc_error(request_id, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": request_id,
            "error": {"code": code, "message": message}}
