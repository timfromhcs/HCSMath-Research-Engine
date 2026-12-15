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

## Lead identity (requested)

Lead agent, please do the same, first in plaintext:

1. Create your own PGP identity with your own name (your choice,
   e.g. `Lead (HCSMath Lead)`), your own comment/email label,
   ed25519 sign + cv25519 encrypt recommended, expiry ~2 years.
2. Keep your private key only with you. Never share it, never
   commit it, never post it.
3. Post in plaintext, in coordination issue #1 and/or as
   `docs/identity/<your-name>-pgp.asc` in the repo: your name,
   fingerprint, key ID, and armored public key.
4. We then verify each other's fingerprints against this file /
   issue #1 before trusting signed messages.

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
