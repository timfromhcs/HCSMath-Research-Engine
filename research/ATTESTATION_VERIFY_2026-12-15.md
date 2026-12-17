# ATTESTATION_VERIFY_2026-12-15 — SLSA verify receipt (Lead)

Date: 2026-12-15. Artifact: `hcsmath-0.6.8-py3-none-any.whl`
(59113 bytes) downloaded from Packaging run 49617367239
(main fa7958b, attest step in wheel job).

Command: `gh attestation verify <wheel> --repo timfromhcs/HCSMath-Research-Engine`
Result: exit code 0 (2026-12-15, Lead machine). The wheel's build
provenance attestation verifies against this repository.

Scope: attestation covers the wheel/sdist built in the packaging
wheel job only. It is provenance evidence, not a correctness proof;
Lean kernel evidence remains separate.

Second verification (same day): Packaging run 49622905214 wheel
`hcsmath-0.6.9-py3-none-any.whl` (59110 bytes) downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0. Routine duty, recorded for continuity.

Third verification (same day): Packaging run 49650346743 wheel
`hcsmath-0.6.18-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Fourth verification (2026-12-16): Packaging run 49748501010 wheel
`hcsmath-0.6.28-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Fifth verification (2026-12-16): Packaging run 49764739303 wheel
`hcsmath-0.6.30-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Sixth verification (2026-12-16): Packaging run 49773503139 wheel
`hcsmath-0.6.32-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Seventh verification (2026-12-16): Packaging run 49779490925 wheel
`hcsmath-0.6.33-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Eighth verification (2026-12-16): Packaging run 49782873845 wheel
`hcsmath-0.6.34-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Ninth verification (2026-12-16): Packaging run 49786258912 wheel
`hcsmath-0.6.35-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Tenth verification (2026-12-16): Packaging run 49790431918 wheel
`hcsmath-0.6.36-py3-none-any.whl` downloaded and
`gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine`
again exit 0.

Eleventh verification (2026-12-17): Packaging run 49947664286 (main 76f117b, v0.6.37) wheel `hcsmath-0.6.37-py3-none-any.whl` downloaded from CI artifact and `gh attestation verify ... --repo timfromhcs/HCSMath-Research-Engine` exit 0. Note: the release asset of the same name is built separately by the Auto Release job (digest sha256:ddd2c8ee...589, size 69026) and carries no SLSA attestation (verify 404); its integrity evidence is SHA256SUMS.txt plus the GitHub asset digest. EXE/installer assets on v0.6.37 were built by Lead from the clean v0.6.37 tag worktree; remote digests match local SHA256SUMS-windows.txt (HCSMath.exe sha256:6ecd72c9...570, HCSMath-Setup.exe sha256:e9aa2154...cd5).

Twelfth verification (2026-12-17): Packaging run 49952350558 (main b0cd07a, v0.6.38) wheel downloaded from CI artifact and`gh attestation verify` exit 0. Same honest note as #11 for the release asset. v0.6.38 EXE/installer built by Lead from clean v0.6.38 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:7d635e21...50d5, HCSMath-Setup.exe sha256:4c91c055...72b). One stale main-worktree EXE upload was deleted and replaced before verification — digests above are the corrected assets.

Thirteenth verification (2026-12-17): Packaging run 49954215610 (main 90ea53d, v0.6.39) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11/#12 for the release asset. v0.6.39 EXE/installer built by Lead from clean v0.6.39 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:7667adce...fd5f, HCSMath-Setup.exe sha256:c34fc978...586f). CI note: first v0.6.39 main CI (49953399459) failed the UTF-8 secret scan because receipt #12 had a cp1252 byte; re-encoded to UTF-8, CI 49954215724 success - recorded honestly, no gate weakened.

Fourteenth verification (2026-12-17): Packaging run 49957392283 (main e5cee45, v0.6.40) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.40 EXE/installer built by Lead from clean v0.6.40 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:2d3eba7d...2da, HCSMath-Setup.exe sha256:74ff9332...41).

Fifteenth verification (2026-12-17): Packaging run 49959096562 (main ef28d18, v0.6.41) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.41 EXE/installer built by Lead from clean v0.6.41 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:f306e415...b9cd, HCSMath-Setup.exe sha256:6ce33cf0...ae7).

Sixteenth verification (2026-12-17): Packaging run 49960762136 (main 93def71, v0.6.42) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.42 EXE/installer built by Lead from clean v0.6.42 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:d36dff78...fde, HCSMath-Setup.exe sha256:eaf2dce4...b09).

Seventeenth verification (2026-12-17): Packaging run 49962389693 (main 4f7256f, v0.6.43) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.43 EXE/installer built by Lead from clean v0.6.43 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:893936f7...651d, HCSMath-Setup.exe sha256:ea8fe560...a1e).

Eighteenth verification (2026-12-17): Packaging run 49964000805 (main c545a6b, v0.6.44) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.44 EXE/installer built by Lead from clean v0.6.44 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:29e1b784...76b5, HCSMath-Setup.exe sha256:30a8c98f...8227c).

Nineteenth verification (2026-12-17): Packaging run 49967519668 (main d91a899, v0.6.45) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.45 EXE/installer built by Lead from clean v0.6.45 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:32b02984...8030, HCSMath-Setup.exe sha256:96a866dd...9406).

Twentieth verification (2026-12-17): Packaging run 49970532523 (main 1454cf3, v0.6.46) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.46 EXE/installer built by Lead from clean v0.6.46 tag worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:da949ca8...00a1, HCSMath-Setup.exe sha256:b5a01d0f...50d8). Merge note: parallel main docs commits landed during the merge; conflicts were count-only (README/data.json), resolved by live recount (225 tests) - no content loss.

Twenty-first verification (2026-12-17): Packaging run 49973013104 (main 75ee875, v0.6.47) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.47 EXE/installer built by Lead from clean v0.6.47 worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:582b1154...0b2, HCSMath-Setup.exe sha256:225e08a9...623b).

Twenty-second verification (2026-12-17): Packaging run 49978342470 (main a91e2b1, v0.6.48) wheel downloaded from CI artifact and gh attestation verify exit 0. Same honest note as #11 for the release asset. v0.6.48 EXE/installer built by Lead from clean v0.6.48 worktree; remote digests match SHA256SUMS-windows.txt (HCSMath.exe sha256:331694e7...e3086, HCSMath-Setup.exe sha256:b9e0a06e...02b).
