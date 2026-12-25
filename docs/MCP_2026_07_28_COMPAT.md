# MCP 2026-07-28 compatibility — stateless deltas (Q-V20-5, 2026-12-26)

Sources checked 2026-12-26 on modelcontextprotocol.io:
`/specification/2026-07-28/basic` (statelessness, `_meta`, `resultType`,
error codes), `/basic/versioning` (dual-era, `UnsupportedProtocolVersionError`),
`/server/discover` (DiscoverResult), `/server/utilities/caching`
(`ttlMs`/`cacheScope`), `/basic/transports/stdio` backward-compatibility probe.

The HCSMath stdio server (`src/hcsmath/mcp_server.py`) is a **dual-era**
server: legacy 2025-11-25 clients keep the `initialize` handshake unchanged;
modern 2026-07-28 clients use per-request metadata.

## What changed in the protocol (stateless delta)

| 2025-11-25 (legacy) | 2026-07-28 (modern) |
|---|---|
| `initialize` handshake negotiates version/capabilities | No handshake; every request carries `_meta["io.modelcontextprotocol/protocolVersion"]` and `_meta["io.modelcontextprotocol/clientCapabilities"]` |
| Session state per connection/process | Stateless: each request is processed independently |
| `ping` keep-alive | Removed; clients probe with `server/discover` |
| No discovery method | `server/discover` **MUST** be implemented; returns `supportedVersions`, `capabilities`, `_meta["io.modelcontextprotocol/serverInfo"]`, optional `instructions` |
| Result has no type field | `resultType` required (`"complete"` / `"input_required"`) |
| No caching hints | `server/discover`, `tools/list`, … carry `ttlMs` (≥ 0) and `cacheScope` (`public`/`private`) |
| Unknown version negotiated silently | `UnsupportedProtocolVersionError` = `-32022` with `data.supported` + `data.requested` |
| — | Missing required `_meta` field → `-32602` Invalid params |

## Server implementation (this repo)

- **Modern request detection**: `params._meta` contains
  `io.modelcontextprotocol/protocolVersion`. Legacy messages (no such key) are
  served exactly as before — no `resultType`/`_meta` is injected, so legacy
  responses stay byte-compatible.
- **`server/discover`** returns `DiscoverResult` (`resultType: "complete"`,
  `supportedVersions: ["2025-11-25", "2026-07-28"]`, `capabilities: {"tools": {}}`,
  `_meta["io.modelcontextprotocol/serverInfo"]`, `instructions`, `ttlMs`,
  `cacheScope: "public"`). A probe **without** `_meta` is also answered (stdio
  backward-compatibility lenience); an unsupported declared version returns
  `-32022`.
- **Modern requests** validate the declared version (`-32022` listing
  `supported`/`requested` when unknown) and require
  `io.modelcontextprotocol/clientCapabilities` to be an object (`-32602` when
  missing). Responses carry `resultType: "complete"` and
  `_meta["io.modelcontextprotocol/serverInfo"]`.
- **`tools/list`** on modern requests adds `ttlMs: 60000`, `cacheScope: "public"`.
- **`initialize` on a modern request** returns `-32601` (unknown method);
  legacy `initialize` is unchanged.
- **`ping`** is kept for both eras as a documented compatibility caveat
  (harmless no-op `{}`); modern clients should use `server/discover`.
- No sessions, no SSE, no server-initiated notifications are needed (stdio
  transport only; HTTP API is our own JSON API, not MCP Streamable HTTP).

## Fixture suite

`tests/test_mcp_2026_07_28.py` — 12 fixture tests: discover with/without
`_meta`, `-32022` data shape, `-32602` missing capabilities, modern
`tools/list`/`tools/call` (`resultType`, serverInfo, caching hints),
modern `initialize` rejection, legacy byte-compatibility, and a stdio
subprocess probe (`server/discover` → modern `tools/list` → `tools/call`).

Run: `PYTHONPATH=src python -m unittest tests.test_mcp_2026_07_28`

## Honest limits

- This is a compatibility fixture against the published spec text, not an
  interop run against third-party client SDKs.
- Client-feature negotiation (`sampling`, `roots`, `elicitation`) is not
  implemented (we expose tools only; no capabilities are required from the
  client).
