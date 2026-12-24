# Reproducibility guide

**Status:** Q-V17-59 preparation document. This guide explains how an
independent person can rebuild the project from a clean checkout. It is **not**
a third-party reproducibility receipt and does not mark Q-V17-59 complete.

## 1. Record the exact baseline first

Replace `<FULL_COMMIT_SHA>` with the complete commit being audited. Do not use
a branch name, a moving tag, or a dirty working tree as the baseline.

```bash
git clone --no-hardlinks https://github.com/timfromhcs/HCSMath-Research-Engine.git hcsmath-clean
cd hcsmath-clean
git checkout <FULL_COMMIT_SHA>
test -z "$(git status --porcelain)"
git rev-parse HEAD
cat VERSION
cat lean/lean-toolchain
```

The expected toolchain is read from the repository, not from a globally
installed Lean. At the time of this guide it is pinned to Lean 4.36.0. The
Mathlib revision is locked by `lean/lake-manifest.json`; do not replace it with
an unpinned latest release.

## 2. Environment requirements

| Area | Required environment |
|---|---|
| Python wheel/sdist | Python 3.11 or newer; Python 3.12 matches the primary CI leg |
| Build frontend | `build==1.6.1` (with the pinned setuptools backend in `pyproject.toml`) |
| Windows EXE | Windows, Python 3.12, `pyinstaller>=6,<8` |
| Windows installer | Inno Setup 6 (`ISCC.exe`) |
| Lean | WSL Ubuntu with the repository-pinned elan toolchain |
| Web smoke test | Node.js 22 and `pyodide@314.0.8` |

The runtime package itself remains standard-library-only. Build and test
dependencies are development tools, not runtime dependencies. Lean must never
be built natively on Windows for a verification claim; use WSL Ubuntu or the
pinned CI environment.

## 3. Wheel and source distribution (POSIX shell)

Run these commands from the clean checkout root:

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install "build==1.6.1"
export SOURCE_DATE_EPOCH="$(git log -1 --format=%ct)"

python -m build --outdir dist-clean-a .
python -m build --outdir dist-clean-b .
python scripts/normalize_sdist.py dist-clean-a/*.tar.gz dist-clean-b/*.tar.gz \
  --epoch "$SOURCE_DATE_EPOCH"
```

`SOURCE_DATE_EPOCH` is derived from the exact commit, as in the packaging
workflow. Setuptools does not apply it to all sdist tar/gzip timestamps, so the
repository's stdlib-only `normalize_sdist.py` step normalizes those metadata
fields without changing packaged file contents. Build twice and compare both
the file names and SHA-256 digests:

```bash
python - <<'PY'
from hashlib import sha256
from pathlib import Path

a = Path("dist-clean-a")
b = Path("dist-clean-b")
suffixes = {".whl", ".gz"}
names_a = sorted(p.name for p in a.iterdir() if p.suffix in suffixes)
names_b = sorted(p.name for p in b.iterdir() if p.suffix in suffixes)
assert names_a == names_b, (names_a, names_b)
for name in names_a:
    digest_a = sha256((a / name).read_bytes()).hexdigest()
    digest_b = sha256((b / name).read_bytes()).hexdigest()
    print(name, digest_a, "MATCH" if digest_a == digest_b else "MISMATCH")
    assert digest_a == digest_b, name
PY
```

Generate and verify an integrity manifest:

```bash
python scripts/checksums.py dist-clean-a/*.whl dist-clean-a/*.tar.gz \
  --out dist-clean-a/SHA256SUMS.txt
python scripts/checksums.py --verify dist-clean-a/SHA256SUMS.txt --strict
```

Smoke-test the installed wheel, not just the source tree:

```bash
python -m pip install dist-clean-a/*.whl
python -c "import importlib.metadata as m, pathlib; expected=pathlib.Path('VERSION').read_text().strip(); actual=m.version('hcsmath'); assert actual == expected, (actual, expected); print('installed version OK:', actual)"
hcsmath loop-once | head -1
```

On Windows PowerShell, use `py -3.12 -m venv .venv` and
`.venv\Scripts\Activate.ps1` instead of the POSIX activation commands.

## 4. SBOM generation

Generate a CycloneDX SBOM from the built wheel:

```bash
python scripts/make_sbom.py dist-clean-a/*.whl --out SBOM-wheel.cdx.json
```

After a Windows EXE build, generate the EXE SBOM as well:

```bash
python scripts/make_sbom.py dist-exe/HCSMath.exe --kind exe --out SBOM-exe.cdx.json
```

An SBOM records artifact contents and hashes. It is not a signature or a proof
that two independently built binaries are identical.

## 5. Windows EXE and Inno Setup installer

Install the build prerequisites in a Windows Python 3.12 environment and run
the repository's packaging script from the clean checkout root:

```powershell
python -m pip install "pyinstaller>=6,<8" "build==1.6.1"
powershell -NoProfile -File scripts/build_packaging.ps1
```

The script uses an existing `SOURCE_DATE_EPOCH` when supplied, or derives it
from `HEAD`; an archive export without `.git` must therefore provide the epoch
explicitly. It builds the wheel, builds the PyInstaller EXE with
`PYTHONHASHSEED=0`, runs the EXE health check, normalizes every Inno input to
`SOURCE_DATE_EPOCH`, and invokes Inno Setup. Inno Setup must be installed
separately. The current binaries are unsigned unless a verified signing
certificate is supplied; SmartScreen reputation is therefore not a
reproducibility property.

**Q-V17-59 status (2026-12-24):** the independent clean-room audit at commit
`3d87f7d…` confirmed matching wheels/sdists and the pinned Lean gate, but the
original Windows EXE and installer hashes differed. `PYTHONHASHSEED=0`
confirmation builds produced byte-identical EXEs. A small Inno probe then
showed that the remaining installer variance was caused by input mtimes, not by
the checkout path when those mtimes were equal. The authorized fix now pins the
hash seed and normalizes all Inno inputs; its focused probe produced identical
installers from different directories with different original mtimes, and an
independent read-only review returned PASS. Exact-commit, two-export clean-room
verification is still required before claiming byte-reproducible Windows
binaries. See `research/Q-V17-59_cleanroom_audit.md` for the original evidence
and `research/Q-V17-59_preparation_receipt.md` for the earlier preparation.

Stage and verify the Windows artifacts using the same layout as the packaging
workflow:

```powershell
New-Item -ItemType Directory -Force dist-windows-assets
Copy-Item dist-exe/HCSMath.exe dist-windows-assets/
Copy-Item dist-installer/HCSMath-Setup.exe dist-windows-assets/
python scripts/checksums.py dist-windows-assets/HCSMath.exe dist-windows-assets/HCSMath-Setup.exe --out dist-windows-assets/SHA256SUMS.txt
python scripts/checksums.py --verify dist-windows-assets/SHA256SUMS.txt --strict
```

Do **not** infer byte-for-byte EXE or installer reproducibility from the wheel
`SOURCE_DATE_EPOCH` check. If those artifacts are rebuilt, record their hashes
and any differences explicitly.

## 6. Lean corpus (WSL Ubuntu only)

Use a separate clean WSL checkout. Never use the known-dirty
`/home/tim/hcsmath-current` checkout and never overwrite it.

```bash
wsl -d Ubuntu
cd "$HOME"  # use disk-backed storage, not a small /tmp tmpfs
git clone --no-hardlinks https://github.com/timfromhcs/HCSMath-Research-Engine.git hcsmath-lean-clean
cd hcsmath-lean-clean
git checkout <FULL_COMMIT_SHA>
test -z "$(git status --porcelain)"
cd lean
cat lean-toolchain
lean --version
lake exe cache get
lake build
python ../scripts/axiom_sweep.py
```

For memory-constrained machines, use the sequential module-build loop in
`.github/workflows/ci.yml`; it is the authoritative CI procedure. A successful
build must be accompanied by the axiom sweep and the repository's sorry/admit
audit. A Python-only or text-only check is not a Lean kernel verification.

## 7. Optional web smoke test

From the clean checkout root, with Node.js 22:

```bash
npm install pyodide@314.0.8
node web/smoke.mjs
node web/check_dom.mjs
```

The browser demo has no Lean kernel. Its results remain read-only and must
never be labelled `formally_verified`.

## 8. Required clean-room receipt

An independent auditor must record the following before Q-V17-59 can be
marked complete:

- full commit SHA and a clean-checkout proof;
- auditor identity and independence from the build author;
- UTC date and operating system/environment versions;
- exact commands and exit codes for wheel, sdist, EXE, installer, SBOM, and
  Lean checks that were actually run;
- SHA-256 values and an explicit match/mismatch result for repeated builds;
- any skipped or failed check, without replacing it with an assumption;
- signature or other independent sign-off required by the repository policy.

No clean-room result may be published externally without the human approval
required by `AGENTS.md` rule 4.
