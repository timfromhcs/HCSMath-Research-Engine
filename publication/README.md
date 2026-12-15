# publication/

Timestamped publication artifacts for the HCSMath Research Engine.
Index: [../PUBLICATION_INDEX.md](../PUBLICATION_INDEX.md).
Template: [TEMPLATE.md](TEMPLATE.md).

## manifest.json — generation note

`manifest.json` (in this directory) is a machine-readable manifest of
publication artifacts and their file hashes. It does not exist yet
because the first artifact is still `pending_integration`; generate
it at integration time — do not hand-write hashes.

Generation procedure (run from the repository root, record the exact
command + UTC timestamp in the artifact):

```bash
# Hash every file an artifact depends on, e.g.:
sha256sum publication/2026-12-15-discovery-note.md \
          lean/HCSMath/Basic.lean \
          research/OPEN_PROBLEMS_DATA.md \
          research/PRIZE_TRACKER_DATA.md
```

Then write `publication/manifest.json` with this shape:

```json
{
  "generated_utc": "YYYY-MM-DDTHH:MM:SSZ",
  "git_commit": "<full SHA or uncommitted>",
  "artifacts": [
    {
      "id": "HCSMATH-2026-0001",
      "file": "publication/2026-12-15-discovery-note.md",
      "sha256": "<hash>",
      "verification_status": "pending_integration",
      "depends_on": [
        {"file": "lean/HCSMath/Basic.lean", "sha256": "<hash>"}
      ]
    }
  ]
}
```

Rules: hashes come from `sha256sum` output only, never typed from
memory; regenerate (don't edit) after any artifact change; a changed
hash after external publication means a new artifact ID, not a silent
edit. External publication itself requires human approval — see
[../AGENTS.md](../AGENTS.md).
