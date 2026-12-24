# Q-V17-59 — independent clean-room audit (2026-12-24)

**Status: INDEPENDENT CLEAN-ROOM EVIDENCE RECORDED / HUMAN DISPOSITION PENDING.**

This receipt records an independent coordinator-child audit. It is not a SHWTY
attestation, not a packaging redesign, and not a release or external publication.
The main repository was left untouched.

## Baseline and independence

- Exact commit: `3d87f7d7ee03eea2d53095af0d2250ee385b93cb`.
- Three independent `git archive` exports of that commit were used. The export
  tarballs were byte-identical with SHA-256
  `57520c9c9a7c2666b55d2f9b824a2d422bde9a4e3abcd2a46dcfd1600261b17c`.
- `SOURCE_DATE_EPOCH=1798133049`, derived from the exact commit.
- The auditor used temporary exports under
  `C:\Users\hcsme\AppData\Local\Temp\qv1759-audit\` and WSL
  `/home/tim/qv1759-audit/exportC`. It did not access
  `E:/HCSMATHNEW/hcsmath-spike437` or `/home/tim/hcsmath-current`.
- No edits, commits, pushes, tags, releases, publications, credentials, or
  packaging redesign were performed by the auditor.

## Environment recorded by the auditor

- Child-recorded Windows environment: `10.0.26300.10251`; Git
  `2.54.0.windows.1`; isolated Python `3.13.13`; `build 1.6.1`; pinned
  `setuptools 84.2.1`; PyInstaller `6.22.3`; Inno Setup `6.7.3`; UPX absent.
- WSL Ubuntu `26.04.1 LTS`; Lean `4.36.0` (commit
  `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`); Lake
  `5.0.0-src+611c117`; pinned toolchain and Mathlib manifest revision verified.
- The machine had default Python `3.13.13` and a separate Python `3.14.6`
  installation; the audit used its own isolated Python 3.13.13 venv. This
  distinction is intentional and disclosed.

## Commands and results

The auditor recorded exit codes for the builds and checks. Key results:

- `git archive <SHA>` three times: all succeeded; identical export tarballs.
- Wheel and sdist builds in exports A/B: succeeded with `build==1.6.1` and the
  repository-pinned backend. `scripts/normalize_sdist.py` succeeded with the
  exact epoch. SBOM and strict checksum verification succeeded in both exports.
- PyInstaller onefile builds and EXE smoke tests succeeded. Inno Setup builds
  succeeded. `PYTHONHASHSEED=0` confirmation builds were also run.
- WSL Ubuntu: elan installation succeeded; the project sorry/admit scan was
  clean; core Lean checks passed; `lake exe cache get` eventually succeeded;
  `lake build HCSMath` completed **18,380 jobs**; `HCSMath/AxiomAudit.lean`
  passed; `scripts/axiom_sweep.py` reported **OK (523 declarations)**; the
  recorded leanchecker replay passed for Basic, Wave5–15, and Erdos406.
- The first `lake exe cache get` failed because the WSL `/tmp` tmpfs filled up.
  The export was moved to `/home/tim/qv1759-audit` on real disk and the check
  was rerun successfully. No check was skipped because of that failure.
- The CI module-loop `sed` pattern matched only one module because of CRLF
  input, so the loop fell through to a root `lake build HCSMath`; the complete
  corpus was built and verified regardless. Observed memory was about 3.4 GB
  of 12 GB, with no OOM.
- Python unit tests, web/Pyodide smoke, REPL smoke, SLSA attestation, publishing,
  and UPX compression were not run and are not claimed. Lean was never built
  natively on Windows.

## Original independent-build comparison

The original A/B hash files are retained in the audit temp directory. The
coordinator independently re-read those files and confirmed the following
values:

| Artifact | Export A SHA-256 | Export B SHA-256 | Result |
|---|---|---|---|
| `hcsmath-2.1.0-py3-none-any.whl` | `34f819681957f6ecd276c02e6ebea0bdbe52323c362d28d1712c639d1add3f83` | identical | **MATCH** |
| normalized `hcsmath-2.1.0.tar.gz` | `8e4f227035e3605fb794bf69c47ba31251ec185258944c137869bb2afa361dc0` | identical | **MATCH** |
| `HCSMath.exe` | `2b5796622f1d8d07f1261d0c1db28d78199d421f86638b240d9075275979b562` | `c461e0b05bc4f3e8c01a395f4e53dcd4e0d403adc02a17b71682f1107dd8d172` | **MISMATCH** |
| `HCSMath-Setup.exe` | `e9390c4b78ac8f2475f6324f7809ced55a804b86eca92dfb369b685ba38e1031` | `b7ee36d9012b73da2ae226fa160b772125f1f8aad49cbb20a5d8647c881f7ce5` | **MISMATCH** |

The raw, unnormalized sdist differed from the normalized sdist, confirming that
`normalize_sdist.py` is load-bearing.

## Confirmation builds and remaining cause

- With `PYTHONHASHSEED=0`, two confirmation EXE builds were byte-identical:
  `585ff993ee52de85f36bc1d1e358910fd242516c50090e49c8ead555fe524f08`.
  The coordinator independently re-read the retained confirmation artifacts and
  confirmed this hash. The original A/B EXE files were overwritten by these
  confirmation builds; the original mismatch values above are preserved in the
  audit `.sha` files and are not represented by the current retained EXE files.
- CArchive inspection found identical member ordering (76/76), with only
  `base_library.zip` differing in the original builds. Its 154 entries had
  identical contents, CRCs, and fixed timestamps but different order, consistent
  with hash-randomized set iteration.
- Inno Setup was byte-reproducible for identical inputs in the same directory.
  Installers built from the same EXE bytes in different directories still
  differed (`fb1798e49da21fbbe62a2dade816dc3c6eaefb8ab43693944f5278fe6014d940`
  versus `43350fa0bd2af6c2f8432faac195d6e9d338e6badaf4d7a708efb259a4d40d85`),
  consistent with compressed build-path embedding. The installer mismatch is
  therefore not attributed solely to the EXE mismatch.

## Remaining human decision

The audit supports two distinct choices; neither has been implemented:

1. authorize a separately reviewed packaging change to pin `PYTHONHASHSEED=0`
   and make the Inno build path independent/fixed, followed by new clean-room
   verification; or
2. accept Windows binaries with explicitly non-byte-reproducible provenance,
   while retaining the wheel/sdist and Lean evidence and the honest mismatch
   labels.

Q-V17-59 remains open pending that human disposition and any required
independent sign-off. No release, tag, publication, or packaging redesign was
performed by this audit.
