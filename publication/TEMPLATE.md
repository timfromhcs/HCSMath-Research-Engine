# Publication artifact template

Copy this file to `publication/YYYY-MM-DD-<slug>.md`, fill every
field, add a row to [../PUBLICATION_INDEX.md](../PUBLICATION_INDEX.md),
and generate/refresh `manifest.json` (see
[README.md](README.md) in this directory). Fields marked *required*
must never be left blank or guessed — write `unverified` /
`pending_verification` / `none` honestly instead.

---

# <Title>

- **Stable ID** *(required)*: `HCSMATH-YYYY-NNNN` (never reused)
- **Timestamp (UTC, ISO 8601)** *(required)*: `YYYY-MM-DDTHH:MM:SSZ`
- **Git commit** *(required)*: `<full SHA>` or `uncommitted` +
  SHA256 of each source file below
- **Source** *(required)*: where the statement/problem comes from,
  verbatim statement, source link, date checked
- **Statement** *(required)*: exact mathematical statement; if
  formalized, the exact Lean proposition as written in the file
- **Verification status** *(required)*: one of
  `formally_verified` (kernel-checked exact proposition only),
  `pending_verification`, `claimed / unverified`, `conjecture`
- **Lean version** *(required if Lean involved)*: full
  `lean --version` output
- **Mathlib version** *(required if Mathlib involved)*: pinned
  `rev` from `lean/lakefile.toml` + resolved commit if known
- **Evidence** *(required for `formally_verified`)*: exact commands,
  exit codes, output, `#print axioms` result (must contain no
  `sorryAx`), sorry/admit grep result
- **Novelty** *(required)*: literature search performed (sources,
  date) or `unverified — no novelty claimed`
- **Provenance** *(required)*: author role/agent, wave, prior
  artifacts referenced, human approvals obtained
- **SHA256 manifest** *(required)*: hashes of all files this artifact
  depends on (also in `manifest.json`)

## Body

<The mathematical content: statement, proof idea or formalization
notes, limitations. Distinguish clearly between what is proved,
what is computed, and what is conjectured.>

## Limitations

<What this artifact does NOT show.>
