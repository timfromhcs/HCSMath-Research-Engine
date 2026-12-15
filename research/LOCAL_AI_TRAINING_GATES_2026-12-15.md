# LOCAL_AI_TRAINING_GATES_2026-12-15 — Local-AI training gate checklists (Helper, signed backlog item 8)

Date: 2026-12-15. Base: main `de333f4`. Claim: Issue #1 comment `7741866910`,
signed backlog `7741101922` (Lead VALIDSIG
`6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64` exact, re-verified).

Scope discipline: research only. No training run, no download, no GPU, no
costs were incurred for this note. It consolidates two Helper info packets
sent to the Lead — CPU-LoRA / Local-AI (`7740602386`) and Axolotl 0.22.0
(`7740616788`) — into one gate checklist. Every number quoted from those
packets is **packet-reported, not reproduced by HCSMath**; a gate below is
only "passed" when a local receipt (manifest + log + hashes) exists. A local
model is an untrusted proposer, never an oracle; the Lean kernel decides.

## 0. Claim vocabulary (use exactly, never upgrade silently)

| State | Meaning | Evidence required |
|---|---|---|
| `packet-reported` | number/behaviour from a feed packet or vendor note | citation of packet/comment id |
| `locally-measured` | measured on our hardware, our data | receipt: manifest hash, log, wall time, peak RSS/VRAM |
| `gate-passed` | checklist item below verified on that receipt | named test + exit code + artifact hash |
| `published` | adapter/GGUF released | Tim Freigabe + base hash + quant + eval receipt |

## 1. Recipe-hash manifest (required before any run counts)

One JSON manifest per run; its SHA-256 is the recipe hash quoted in every
report. Minimum fields:

- `base`: model id, revision/commit, weight file SHA-256, quant scheme
  (e.g. NF4/GGUF type), tokenizer files SHA-256, chat template SHA-256.
- `adapter`: type (LoRA/DoRA/QLoRA), rank, alpha, dropout, target modules,
  init seed.
- `data`: dataset name + version (e.g. v2.1), file SHA-256s, split hashes,
  packing on/off, max sequence length, loss-mask policy id.
- `optim`: optimizer, LR + schedule, warmup, batch (per-device x accum),
  steps/epochs, gradient clipping, mixed-precision dtype.
- `env`: trainer name+version (e.g. Axolotl 0.22.0), torch/transformers/
  peft/trl versions, CUDA/ROCm/XPU driver, separate train vs serve env ids.
- `hardware`: device, VRAM/RAM, CPU threads; free-tier route named if used.
- `outputs`: checkpoint dir, adapter SHA-256, merged SHA-256, GGUF SHA-256.

Gate: manifest written **before** step 0; any field change = new recipe
hash = new run, never an in-place edit of a reported result.

## 2. Atomic publish + SIGKILL resume test spec

Motivation (packet-reported): CPU-LoRA packet reported SIGKILL atomic-publish
exact replay on a synthetic block; Axolotl packet listed packed-resume
position bugs. Neither is reproduced here; this spec is how we would prove it.

1. Write checkpoints to `ckpt.tmp-<step>/`, fsync files + directory, then
   `rename()` to `ckpt-<step>/` (atomic on same filesystem); publish a
   `LATEST` pointer by write-temp + rename last. A torn checkpoint must
   never be visible under its final name.
2. Checkpoint must contain: adapter weights, optimizer state, RNG state,
   dataloader position (sample index + packing offset), step, recipe hash.
3. Test: start a short deterministic run; `kill -9` at a random step;
   resume; assert (a) resumed run's next-step loss equals the uninterrupted
   twin run's loss at that step within a stated tolerance (exact for CPU
   deterministic mode), (b) no sample is repeated or skipped vs the twin
   (compare consumed sample-id hash), (c) `LATEST` never pointed at a
   partial directory during the kill loop (repeat >= 10 kills).
4. Negative control: corrupt one byte in a checkpoint file; resume must
   fail loudly via hash check, not train on garbage.

## 3. Silent-wrong list (each = a named regression check, not a hope)

From the Axolotl packet (packet-reported fixes; treat as failure classes to
test for in any trainer, incl. our own):

- **Stale DoRA norms**: magnitude vector not refreshed after merge/reload.
  Check: save/reload roundtrip produces identical logits on a fixed batch.
- **Template field loss**: `reasoning_content` / `tool_calls` dropped by the
  chat template. Check: decoded-batch audit (section 4) greps rendered text
  for expected markers per example type.
- **Packed resume positions**: position_ids / cu_seqlens wrong after resume
  or with packing. Check: packed vs unpacked loss on same examples matches
  within tolerance; resume test 2.3(b).
- **Masked-loss normalisation**: loss averaged per-token vs per-example
  changes gradient scale with uneven masks. Check: hand-computed loss on a
  2-example toy batch with known masks equals trainer loss.
- **Zero-signal filtering**: packet-reported 20-71% filtering gains are
  measured, not promised. Check: report filter rate + held-out eval with
  and without; never quote the packet range as our result.
- **FP8/quant re-rounding on merge**: update smaller than quant step is
  lost. Check: merge-fidelity gate (section 5) incl. delta-norm report.
- **Gradient-path drift (CPU)**: packet reported Flash-SDPA RSS
  1526 -> 676/649 MiB and 0.8% relative-L2 gradient difference on a
  synthetic block. Check: CPU vs reference gradient diff measured locally
  with stated tolerance before any CPU-LoRA claim; RSS measured, not copied.

## 4. Decoded-batch / loss-mask audit (before step 0, every recipe)

1. Render the first N=8 training examples exactly as the trainer sees them
   (decoded input_ids + label mask visualisation) into the run receipt.
2. Assert: system/user/assistant boundaries correct, EOS present and
   unmasked where intended, prompt tokens masked, tool-call JSON intact,
   no truncation mid-answer unflagged.
3. Assert label count > 0 per example; report token/label statistics over
   the full dataset (min/median/max labels per example).
4. Any template or tokenizer change invalidates the audit: re-run, new
   recipe hash.

## 5. Merge-fidelity gate (adapter -> merged -> GGUF)

1. Fixed eval batch (held-out, hashed): logits from (a) base+adapter,
   (b) merged weights, (c) merged GGUF in the serving runtime.
2. Report max/mean logit diff and perplexity delta (a)-(b) and (b)-(c);
   thresholds stated in the manifest before measuring.
3. Delta-norm check: `||merged - base||` vs `||adapter delta||`; a merged
   model whose delta collapsed (quant re-rounding, wrong alpha scaling,
   DoRA norm bug) fails even if perplexity looks fine.
4. Empty-adapter control: zero adapter must reproduce base logits exactly
   (within dtype tolerance) through the same merge+export path.
5. Adapter registry entry: base hash + quant + tokenizer hash + recipe
   hash; an adapter is only loadable against its registered base.

## 6. Benchmark gate (CPU-LoRA / free-tier routes)

- Report peak RSS (not staging-slab only), wall time/step, tokens/s, and
  final held-out loss, all from the receipt; packet numbers (section 3)
  are never substituted.
- State the route honestly: free tier / Lead-PC runner / paid (paid needs
  Tim Freigabe first). No full-model or memory claim beyond the measured
  configuration (synthetic block != full model).
- Prefix-KV cache identity (packet proposal): cache key must include base
  hash + tokenizer hash + template hash + adapter hash; a hit under a
  different key is a correctness bug, tested by a deliberate key-collision
  negative control.
- GPL-licensed probe code from packets is not copied; reimplement from the
  spec or use permissively licensed code with attribution.

## 7. Boundaries (unchanged)

No training run, download, GPU spend, Hugging Face upload, or HCSUDA
push/tag without Tim's explicit Freigabe. Lead decides signed which gate
becomes code; Helper audits receipts against this checklist. <= 3 fix
attempts per gate, then blocked-report with exact failure.

Made with love by HCSMEDIA and TimFromHCS.
