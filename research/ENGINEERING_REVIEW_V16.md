# Engineering review V16

Checked 2026-12-19 UTC against main at beca929c3a90407cc23b211aa2036c4cb7c6afc9.

## Research coverage

The public documentation review fetched 77 URLs, including up to 24 discovered
same-host links. 72 returned content, three were disallowed by robots rules and
two failed. Requests were rate-limited per host and response reads capped at
512001 bytes. The inventory records titles, final URLs and hashes of the bytes
read. Some responses were truncated. A successful fetch does not imply a full
review of every page. The inventory is a record of research, not a dependency
or an application feature. Selected pages were read in more detail below.

## Decisions

| Area | Finding and application |
|---|---|
| CI | [GitHub cache guidance](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching) describes key matching and cache trust. Measure restore and build time separately. Keep untrusted branches away from privileged cache writes. |
| Releases | [GitHub attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations) establish provenance that consumers must verify. Preserve exact-commit gates, checksums and draft publication. Automate preflight, not approval of failed builds. |
| Lean | [Lake documentation](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/) describes incremental traces and caches. Keep pinned toolchains and full kernel sweeps. Benchmark warm and cold builds before changing parallelism. |
| MCP | [Tool schemas](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) and [security guidance](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) motivate bounded inputs, clear capabilities and least privilege. Retain the current negotiated protocol version until interoperability is tested. |
| HTTP | [Python's HTTP server documentation](https://docs.python.org/3/library/http.server.html) warns that it provides basic security checks. Keep the local server loopback-oriented and bound request bodies. A public deployment needs a separate security design. |
| Storage | [SQLite WAL](https://www.sqlite.org/wal.html) can improve reader/writer overlap with operational tradeoffs. Measure contention first and retain compatibility with existing databases. |
| GUI | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) provides accessibility criteria. Keep keyboard navigation, visible focus, labels and textual status alongside visual indicators. |
| Tooling | [Ruff](https://docs.astral.sh/ruff/linter/) and [uv caching](https://docs.astral.sh/uv/concepts/cache/) offer options for faster feedback. Keep existing pinned checks until measured migration benefits justify a change. |

The review also inspected the newer [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic),
[FastAPI deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/)
and [Python subprocess documentation](https://docs.python.org/3/library/subprocess.html).
No framework migration is required for the local-first slices. Public service
authentication, process isolation and deployment remain separate design work.

## Baseline

On the local Windows workspace at the SHA above, warm in-process medians were
0.0573 ms for parsing and rendering a simple quantified statement, 0.0027 ms
for tool definitions and 0.0792 ms for a bound-20 counterexample search.
The first two used 100 samples and search used 30. Each operation was warmed
once. These tiny timings do not characterize cold startup, large inputs or CI.
Measure those separately before claiming an end-to-end speedup.

The new agent doctor startup was measured before and after lazy imports on
the same Windows machine. The initial median was 150.9241 ms over three
processes and the later median was 81.5569 ms over five. This small sample is
indicative. Use the benchmark command with more repetitions on the target
machine for a comparable measurement. The CI cache strategy has not yet
been timed on a warm GitHub run.
