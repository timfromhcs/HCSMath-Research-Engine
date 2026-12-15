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

Made with love by HCSMEDIA and TimFromHCS.
