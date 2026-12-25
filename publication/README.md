# publication/

Timestamped publication artifacts for the HCSMath Research Engine.
Index: [../PUBLICATION_INDEX.md](../PUBLICATION_INDEX.md).
Template: [TEMPLATE.md](TEMPLATE.md).

## manifest.json — current schema

`manifest.json` is a machine-readable SHA-256 manifest of publication
artifacts and their dependency files. It uses the compact `files`-map schema:

```json
{
  "algorithm": "sha256",
  "files": {
    "publication/example.md": "<sha256>",
    "lean/HCSMath/Basic.lean": "<sha256>"
  },
  "generated_utc": "YYYY-MM-DDTHH:MM:SSZ"
}
```

The `files` map covers the dependency set selected at generation time; it is
not necessarily a whole-repository inventory. The current set includes the
proof-paper generator, manifest tooling, and their regression tests. Paths
use POSIX `/` separators.
Hashes are computed after normalizing CRLF to LF, so the general manifest can
be verified from a clean checkout on any platform. This normalization applies
to the general manifest; bundle manifests may declare a different raw-byte
convention in their own note. Bundle manifests such as
`manifest-q-v17-53-p24-p25.json` use the same `files`-map shape plus explicit
metadata fields. The older `artifacts[]` example is not the current general
manifest schema.

## Generation procedure

Run from the repository root and record the exact command and UTC timestamp:

```bash
# Compute hashes for the selected dependency paths with repository tooling:
python scripts/manifest.py --lf-normalize PATH [PATH ...] > files.json
```

Wrap the resulting map as `files` together with `algorithm: "sha256"` and the
current `generated_utc`, then write `publication/manifest.json`. Do not type
hashes from memory and do not hand-edit an existing hash. After any artifact
change, regenerate the affected manifest. A changed hash after external
publication means a new artifact ID, not a silent edit.

External publication itself requires human approval — see
[../AGENTS.md](../AGENTS.md).
