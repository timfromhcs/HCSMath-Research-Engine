# PyInstaller Benchmark — onedir vs onefile (2026-12-23)

Q-V17-37 benchmark of PyInstaller 6.22.3.

## Measurements

| Metric | onefile | onedir |
|---|---|---|
| Artifact size | 12.1 MB | 25.0 MB |
| Median launch (--check) | 1.4s | 0.7s |
| File count | 1 | 78 |

## Analysis

- **onefile**: single self-extracting .exe. Pro: simple distribution (one file
  for Inno Setup). Con: extracts to %TEMP% on every launch (slower cold start,
  AV/SmartScreen heuristics, per-DLL signing impossible).
- **onedir**: .exe + bundled .dlls/.pyd in a stable directory. Pro: stable
  file paths (signable per-DLL), faster warm launch, better AV reputation.
  Con: many files to package in Inno Setup, larger total footprint on disk.

## Recommendation

See AGENT_PLAN_V17.md Q-V17-37 for the decision. Current release uses
**onefile**; switching to **onedir** is recommended when code-signing
lands (OQ-29/OQ-30, human-gated).
