# Web rounds D — hosting limits (Helper shwty, 2026-12-15)

Status: dated research notes, claimed/unverified beyond the cited
sources. All sources accessed 2026-12-15. No deployment, account, or
spending decision is made here; that stays with Lead/Tim.

## 1. Vercel limits (Hobby, free)

- Hobby includes 100 GB Fast Data Transfer/month, 1M CDN requests,
  1M function invocations, 4 Active CPU hours, 360 GB-hours
  provisioned memory, 10 GB Fast Origin Transfer. Hobby is
  personal/non-commercial and cannot buy overage; hitting a cap
  pauses the feature. Source: https://vercel.com/pricing
  (accessed 2026-12-15).
- Function duration: Hobby default = maximum = 300 s (Fluid
  compute); standard instance 1 vCPU / 2 GB. Source:
  https://vercel.com/changelog/higher-defaults-and-limits-for-vercel-functions-running-fluid-compute
  (updated 2026-07-06, accessed 2026-12-15).
- Implication for HCSMath: a static site + client-side compute fits
  Hobby easily; a server-side Lean check inside a function is the
  wrong shape (toolchain + Mathlib oleans far exceed a sane
  function bundle, and 4 CPU-hours/month is the real cap, not the
  300 s). Keep verification in GitHub CI, serve results statically.

## 2. Pyodide hosting / size

- Official deployment options: jsDelivr CDN
  (`https://cdn.jsdelivr.net/pyodide/v<version>/full/`) or
  self-hosted static files; any static host with correct WASM MIME
  type and CORS works, e.g. GitHub Pages. The full distribution
  with all vendored packages is 200+ MB, but only the core files
  are needed to start. Source:
  https://pyodide.org/en/0.24.4/usage/downloading-and-deploying.html
  (accessed 2026-12-15; version in URL is the docs version found,
  pin an exact current version before use).
- Measured sizes (third-party, Pyodide 314.0.7, 2026-10-14):
  installed package 13.24 MiB (`pyodide.asm.wasm` 9.154 MiB,
  `python_stdlib.zip` 2.428 MiB); roughly 6–7.5 MB on the wire
  compressed for a first load, then browser-cached. Sources:
  https://ahmadmhmdsy.github.io/smolagents-ts/docs/research/2026-10-14-pyodide-recon.html
  and https://devtoolry.com/blog/python-in-the-browser-pyodide
  (both accessed 2026-12-15).
- Implication: self-hosting Pyodide on Vercel Hobby costs about
  7 MB × first-time visitors against the 100 GB cap (order of
  10k first loads/month); loading from jsDelivr moves that
  transfer off our quota at the price of a third-party dependency
  and CSP allowances (`wasm-unsafe-eval`). For the HCSMath Python
  translator/auditor demo, CDN + pinned version + SRI-style
  discipline is the pragmatic start; self-host if privacy/offline
  becomes a requirement. Run it in a Web Worker so the UI thread
  never blocks.

## 3. Lean WASM maturity

- Browser Lean exists but is not official/stable: a self-hosted
  third-party WASM fork checks single-file core-library proofs in
  the browser after a ~75 MB initial download, with no full
  Mathlib imports and no live LSP autocomplete (first-party checks
  2026-11-25). Source: https://leanproofs.com/guides/lean-4-in-browser
  (accessed 2026-12-15).
- A more ambitious browser IDE claims Lean 4.36.0 + real LSP in a
  Web Worker, core `Init` ~102 MiB first download (wasm32), full
  Mathlib only via experimental wasm64 on-demand packs, requiring
  COOP/COEP + SharedArrayBuffer, Chromium-first. Source:
  https://github.com/Qedium/lean-init-ide (accessed 2026-12-15;
  project claims, not independently verified by us).
- Implication: do not plan a public "check your proof in the
  browser with Mathlib" feature on this yet. The download alone
  (~75–102 MB) would burn the Vercel Hobby transfer cap after
  roughly 1k first loads if self-hosted. Near-term web story stays:
  static verified-results pages + Pyodide for the Python side +
  CI as the only kernel authority. Revisit Lean WASM when an
  official or clearly maintained Mathlib-capable build with
  on-demand module loading exists.

Made with love by HCSMEDIA and TimFromHCS.
