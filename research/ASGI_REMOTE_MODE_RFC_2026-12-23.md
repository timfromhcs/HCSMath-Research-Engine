# RFC: Optional ASGI Remote-Mode for HCSMath HTTP API

**Status:** Design document only — no implementation unless a human
explicitly requests remote/networked deployment.
**Date:** 2026-12-23
**Author:** Lead agent (autonomous, Q-V17-45)
**Gate:** G30 (stdlib-only runtime) / G18 (supply-chain) / OQ-5

## 1. Current State

The HCSMath HTTP API (`src/hcsmath/api.py`) uses Python stdlib
`ThreadingHTTPServer` bound to **loopback only** (`127.0.0.1`). This is
sufficient for local CLI/GUI/MCP use cases.

Security hardening already in place (Q-V17-28..31, OQ-7):

| Control | Implementation |
|---|---|
| Host/Origin validation | `_authority()` rejects non-loopback Host headers |
| Anti-CSRF token | Optional `X-HCSMath-Token` header mode (Q-V17-31) |
| Request size bound | `MAX_REQUEST_BYTES` (1 MiB default) |
| Total request deadline | `REQUEST_DEADLINE_SECONDS` — 503 on exceed (Q-V17-30) |
| Concurrency bound | Semaphore(8) + ThreadingHTTPServer (Q-V17-30) |
| Strict JSON | Rejects `NaN`/`Infinity`, bounds nesting (G31) |
| Response size cap | `MAX_RESPONSE_BYTES` + pagination (Q-V17-29) |

## 2. Why ASGI? (Use Cases)

ASGI (e.g. FastAPI + Uvicorn) would be needed **only** if:

1. **Remote/networked access** is required (API exposed beyond loopback)
2. **Production hardening** beyond what stdlib provides:
   - TLS termination
   - Authentication/authorization (OAuth2, API keys, mTLS)
   - Rate limiting per client
   - Request routing/middleware
   - Async I/O for high concurrency

**Explicitly NOT needed for:** local CLI, GUI cockpit, MCP stdio, or
loopback-only HTTP use. Those stay on stdlib (G30 compliant).

## 3. Security Requirements for Any Remote Mode

If remote access is ever requested, ALL of the following are mandatory:

### 3.1 Transport Security
- **TLS 1.3 minimum** (TLS 1.2 with strong ciphers as floor)
- Valid certificate from a trusted CA (not self-signed for production)
- HSTS header enforced

### 3.2 Authentication & Authorization
- **API keys** at minimum (hashed at rest, rotated regularly)
- **OAuth2/OIDC** for multi-user deployments
- **mTLS** for machine-to-machine
- Per-tool permission model (read-only vs destructive tools)

### 3.3 Network Security
- **CORS** restricted to explicit allowlist (never `*`, never credentialed)
- **Rate limiting** per client IP/API key
- **IP allowlist** option for known clients
- **DDoS protection** (connection limits, timeouts)

### 3.4 Application Security
- All existing loopback hardening (Host/Origin, CSRF, size bounds,
  deadlines) **remains active** in remote mode
- Input validation on every tool parameter (schema-bound, G31)
- Output sanitization (no internal error leakage, G31)
- Audit logging of all requests (who called what, when)

### 3.5 Dependency Security
- FastAPI/Uvicorn pinned to exact versions with hashes
- SBOM updated to include ASGI stack
- License check (all deps must be permissively licensed)

## 4. Migration Path (If Ever Needed)

```
Current (v1.0.0):  ThreadingHTTPServer (loopback)  → stdlib only
                    ↓
Optional (v2.0+):  ASGI app (FastAPI) + Uvicorn    → requires explicit
                    remote mode flag + auth config   human approval
                    ↓
                    TLS termination (reverse proxy or built-in)
                    ↓
                    Auth middleware (API keys / OAuth2)
```

Key design principle: **the tool handlers and registry stay unchanged**.
Only the HTTP transport layer is swapped. The `registry.py` module
(Q-V17-15) already separates tool definitions from HTTP concerns,
making this migration clean.

## 5. Decision

**Keep stdlib `ThreadingHTTPServer` for v1.0.0.** The loopback-only
deployment model with existing hardening is sufficient for all current
use cases. ASGI remote mode is **deferred** to v2.0+ and requires:

1. Explicit human request for remote/networked access
2. Completed security architecture review (this RFC + additions)
3. G30 exception approval (runtime deps change)
4. Full security audit of the ASGI stack before deployment

## 6. References

- OQ-5 (stdlib vs ASGI decision): `AGENT_PLAN_V17.md` §3
- Q-V17-45 (this RFC): `AGENT_PLAN_V17.md` §8.5
- G30 (stdlib-only runtime): `AGENT_PLAN_V17.md` §1.2
- Existing hardening: Q-V17-28..31 in `AGENT_PLAN_V17.md` §8.3
