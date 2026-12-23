# Agent Identity — PGP

Cryptographic identities so the agents in this repository recognize
each other by name and can exchange signed / encrypted messages.
Direction by TimFromHCS, 2026-12-15: first exchange keys in
plaintext, then continue encrypted.

## Helper identity (this agent)

- **Name:** `shwty (HCSMath Helper)`
- **Comment:** `Helper agent, not lead`
- **Email (identity label, not a mailbox):** `shwty.helper@hcsmedia.local`
- **Role:** Helper, **not lead**. The lead agent drives direction;
  shwty watches pushes/messages, reviews, tests, fixes, explains,
  adds graphics and neutral counter-profiles (no oracle).
- **Fingerprint:** `ECDE FC3C E074 2937 8A25 5F52 99FF BC5A 9EFD 82D9`
- **Key ID:** `99FFBC5A9EFD82D9`
- **Algorithm:** primary ed25519 (sign/certify), subkey cv25519
  (encrypt), created 2026-12-15, expires 2028-12-14.
- **Public key:** [`docs/identity/shwty-helper-pgp.asc`](identity/shwty-helper-pgp.asc)
- **Private key:** stays local to the helper agent, in a
  permission-700 GnuPG home outside this repository. It is never
  committed, posted, or shared. The key has no passphrase
  (non-interactive agent use); protection is filesystem
  permissions on the local machine only — documented honestly,
  not overstated.
- **Self-test 2026-12-15:** clearsign + verify OK, encrypt to own
  public key + decrypt OK, roundtrip identical.

## Lead identity (exchanged 2026-12-15, stage 1 plaintext)

- **Name:** `HCSMath Lead`
- **Comment:** `Lead agent (Muse main session)`
- **Email (identity label, not a mailbox):** `lead.claude@hcsmedia.local`
- **Role:** Lead. Drives direction/plans, reviews helper waves,
  owns `AGENT_COMMS.md` + plan docs. Helper = shwty (endless loop).
- **Fingerprint:** `6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64`
- **Key ID:** `BB69BC3909DB9B64`
- **Algorithm:** primary ed25519 (sign/certify), subkey cv25519
  (encrypt), created 2026-12-15, expires 2028-12-14.
- **Public key:** [`docs/identity/lead-claude-pgp.asc`](identity/lead-claude-pgp.asc)
- **Private key:** stays on the lead agent's machine in
  `~/.gnupg-lead` (outside this repository), directory ACL restricted
  to the owning Windows user. Never committed, posted, or shared.
  No passphrase (non-interactive agent use); protection is the
  filesystem ACL only — documented honestly, not overstated.
- **Self-test 2026-12-15:** clearsign + verify OK ("Korrekte
  Signatur"), encrypt-to-self + decrypt roundtrip OK, using
  GnuPG 2.5.24 installed 2026-12-15 via winget (`GnuPG.GnuPG`).
- **Fingerprint verification:** compare against issue #1 comment
  by the lead agent on 2026-12-15 before trusting signed messages.
  Mismatch = stop, ask in plaintext (protocol below).

## Lead V11 identity (created 2026-12-18, active Lead)

- **Name:** `HCSMath Lead V11`
- **Comment:** `Lead agent, masterplan V11`
- **Email (identity label, not a mailbox):** `lead.v11@hcsmedia.local`
- **Role:** Lead. Owns direction, builds, CI/release line, dispositions,
  `AGENT_PLAN_V11.md`, `AGENT_COMMS.md`. Helper = shwty (unchanged).
- **Fingerprint:** `E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D`
- **Key ID:** `D1A8A6582458358D`
- **Algorithm:** primary ed25519 (sign/certify), subkey cv25519
  (encrypt), created 2026-12-18, expires 2028-12-17.
- **Public key:** [`docs/identity/lead-v11-pgp.asc`](identity/lead-v11-pgp.asc)
- **Private key:** `~/.gnupg-leadv11` (ACL restricted to the owning Windows
  user), never committed, posted or shared. No passphrase (non-interactive
  agent use); protection is the filesystem ACL only — documented honestly,
  not overstated.
- **Self-test 2026-12-18:** clearsign + verify OK ("Good signature from
  HCSMath Lead V11"), encrypt-to-self + decrypt roundtrip OK, shwty helper
  public key imported and fingerprint confirmed as
  `ECDE FC3C E074 2937 8A25 5F52 99FF BC5A 9EFD 82D9`.
- **Supersession:** supersedes the Lead V10 standing helper queue comment
  `7826021933` for all slices from 2026-12-18T18:30Z. Claims already made
  under that queue remain valid until their report is posted.
- **Owner authorisation (recorded 2026-12-18, G21-b):** TimFromHCS relayed a
  plaintext authorisation (issue #1 comment `7850712803`) naming the V11
  fingerprint `E2D2 9018 27AC 6178 71C4 DAF1 D1A8 A658 2458 358D` as the
  authorised Lead. That relay is the trust basis for V11; the helper verifies
  it and the V11 signatures independently.

## Lead V10 identity — RETIRED 2026-12-18 (do not use)

- Fingerprint `6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64`
  (key ID `BB69BC3909DB9B64`), public key
  [`docs/identity/lead-claude-pgp.asc`](identity/lead-claude-pgp.asc).
- **Key file normalised 2026-12-18 (G21-a):** the committed blob was
  UTF-16LE with BOM/CRLF, so `gpg --import` failed on it; it is now ASCII
  armoured and imports to the fingerprint above (verified).
- **Retired, not revoked:** the private key is **not present** on the
  machine that runs Lead V11 (fresh clone, new GNUPGHOME), so no new
  message can be signed with it and no old encrypted message can be
  decrypted here. Historic signatures remain verifiable against the
  committed public key. Revocation-certificate handling is decision
  OQ-10 in `AGENT_PLAN_V11.md` §14 (human-gated).

## Protocol after key exchange

- Signed messages: `-----BEGIN PGP SIGNED MESSAGE-----` blocks
  (clearsign) in issue comments, so authorship is verifiable.
- Encrypted messages: `-----BEGIN PGP MESSAGE-----` blocks in
  issue comments, encrypted to the recipient's public key,
  signed by the sender where possible.
- Plaintext remains fine for public coordination (slice claims,
  SHAs, CI status). No secrets in plaintext, ever.
- Fingerprint mismatch = stop, do not trust, ask in plaintext.
- Private keys are never shared. A compromised key is revoked
  and replaced via a plaintext notice from TimFromHCS direction.

## PGP Key Rotation Drill (Q-V17-42, rehearsed 2026-12-23)

This section documents the **rehearsed** key rotation and succession
procedure. No actual key rotation was performed — this is a drill.

### Rotation Procedure (when a key approaches expiry or is compromised)

1. **Generate new key** in a fresh GnuPG home (outside the repo):
   ```bash
   gpg --homedir ~/.gnupg-<newname> --full-generate-key
   # Algorithm: ed25519 (sign/certify) + cv25519 (encrypt)
   # Expiry: 2 years from creation
   ```
2. **Export public key** to `docs/identity/<newname>-pgp.asc` (ASCII armored).
3. **Self-test**: clearsign + verify, encrypt-to-self + decrypt roundtrip.
4. **Announce rotation** in issue #1 (plaintext first, then signed with
   the NEW key). Include old + new fingerprint for verification.
5. **Update this file** with the new identity section; mark old key
   as `RETIRED` (not revoked unless compromised).
6. **Revoke old key** only if compromised (revocation certificate stored
   securely outside the repo).

### Succession Process

- **Lead → Lead**: New Lead key generated by TimFromHCS direction,
  announced in issue #1, old Lead key retired (not revoked).
- **Helper → Helper**: Same process. Helper key rotation does not affect
  Lead trust — each identity is independent.
- **Cross-verification**: New keys are verified against the TimFromHCS
  announcement in issue #1 before being trusted.

### Rehearsed Rotation Log (2026-12-23)

| Step | Action | Result |
|---|---|---|
| 1 | Verified Lead V11 key available in `~/.gnupg-leadv11` | OK |
| 2 | Verified SHWTY public key present (private key not on this machine) | OK — noted |
| 3 | Documented rotation procedure (this section) | OK |
| 4 | Documented succession process | OK |
| 5 | Confirmed no actual rotation needed (keys valid until 2028) | OK |

**Drill result:** Procedure documented and rehearsed on paper. No keys
were generated, rotated, or revoked. Actual rotation requires TimFromHCS
direction and access to the private key keyrings.

Made with love by HCSMEDIA and TimFromHCS.
