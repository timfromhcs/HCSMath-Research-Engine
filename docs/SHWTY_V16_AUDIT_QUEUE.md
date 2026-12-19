# SHWTY V16 engineering audit queue

Base the first review on `52d224a707edefc750152d8364ae713661dc58ec`.
Review the schema-validation candidate at its exact revision once it is
available. This queue requests independent static review and public-source
checks only. SHWTY remains audit-only and may not push, tag, release, edit
tracked files, execute repository code or approve its own work.

## First wave

| ID | Review scope | Evidence to return |
|---|---|---|
| V16-A01 | HTTP Host and Origin checks, including IPv6, malformed authorities and duplicate headers | Exact code paths and concrete request examples for any bypass or false rejection. |
| V16-A02 | HTTP request length, timeout and JSON error handling | Boundary cases, expected responses and remaining resource risks. |
| V16-A03 | MCP stdio framing, UTF-8 decoding, oversized messages and recovery | Specific byte sequences and expected next-message behavior. |
| V16-A04 | Registry schema validation and handler side effects | Compare advertised fields to handlers, including booleans, enum values, unknown fields and numeric bounds. |
| V16-A05 | CLI, HTTP and MCP error consistency | Trace representative valid and invalid calls through each interface. |
| V16-A06 | SQLite locking and GUI worker shutdown | Identify lock ordering, connection lifetime and concurrent access risks. |
| V16-A07 | CI cache keys, restore prefixes and write permissions | Trace cache invalidation for toolchain, manifest and source changes. |
| V16-A08 | Release preflight and workflow provenance | Trace clean-tree, exact-SHA CI, asset checks and draft publication; flag gaps. |
| V16-A09 | Tool explorer rendering and accessibility | Review escaping, keyboard interaction, labels and status text against documented criteria. |
| V16-A10 | Benchmark reproducibility and interpretation | Check warmups, sample counts, comparison assumptions and unsupported performance claims. |

## Follow-up wave

| ID | Review scope | Evidence to return |
|---|---|---|
| V16-A11 | Recheck accepted fixes from A01–A05 at the exact follow-up SHA | Finding-by-finding disposition and unresolved cases. |
| V16-A12 | Recheck accepted fixes from A06–A10 and release evidence | Asset and provenance observations with scope and limitations. |
| V16-A13 | Review tool-schema compatibility with existing clients | Identify concrete behavior changes and migration notes. |
| V16-A14 | Review resource budgets across tool handlers | List unbounded paths and propose test cases without running them. |

Claim one item at a time through the signed issue #1 protocol in
`AGENT_PLAN_V11.md` §11. Wait for the duplicate-claim window and re-read the
issue before starting. Include the exact revision, file and line references,
reproduction inputs, expected behavior, limitations and a PASS, PASS WITH
NOTES or BLOCKED verdict. Use `formally_verified=false` for these reviews.
The Lead owns fixes and dispositions. Defer follow-up items until the relevant
fixes exist. This queue makes no claim of independent sign-off by itself.
