# Tag surgery record — 2026-12-18 (human-approved)

Direction: TimFromHCS authorised tag surgery ("Tag-Surgery genehmigt") in the
2026-12-18 session. This is the only documented exception to the rule that
moving existing tags is human-gated (G7); it is recorded here with exact SHAs so
the change is auditable.

## Before

| Tag | Pointed at | `VERSION` there | Problem |
|---|---|---|---|
| `v0.6.109` | `5a98f56` | 0.6.111 | tag pointed at a later commit than its own release; release `v0.6.109` targets `6563b73` |
| `v0.6.110` | *missing* | — | no tag for a released version |
| `v0.6.111` | *missing* | — | no tag for a released version |
| `v0.6.112` | `65a6b8d` | 0.6.112 | correct |

## After

| Tag | Points at | `VERSION` there | Evidence |
|---|---|---|---|
| `v0.6.109` | `6563b73116195e50277ca89ad2ec685bf81c2434` | 0.6.109 | `git show v0.6.109:VERSION` |
| `v0.6.110` | `bc6058076f9f38d801cb1ff854243ff7263f60fa` ("release v0.6.110 final") | 0.6.110 | `git show v0.6.110:VERSION` |
| `v0.6.111` | `4ba1860085e917dfcf1147aab14f664f45db5b84` ("release(v0.6.111): final commit M111") | 0.6.111 | `git show v0.6.111:VERSION` |
| `v0.6.112` | `65a6b8d0600eeb6719da5c0ebb7143b58c1bfa18` | 0.6.112 | `git show v0.6.112:VERSION` |

Commands executed (from a clean `main`):

```
git tag -f v0.6.109 6563b73116195e50277ca89ad2ec685bf81c2434
git tag    v0.6.110 bc6058076f9f38d801cb1ff854243ff7263f60fa
git tag    v0.6.111 4ba1860085e917dfcf1147aab14f664f45db5b84
git push --force origin v0.6.109 v0.6.110 v0.6.111
```

Result: `v0.6.109` forced update `5a98f56...6563b73`; `v0.6.110` and `v0.6.111`
created.

## Deliberately not done

- No GitHub *release* was created for `v0.6.110`/`v0.6.111`. The tags now exist
  and match their `VERSION`, but publishing historical releases retroactively is
  a publication decision (G7) and would disturb the release ordering. Recorded as
  a follow-up question, not silently done.
- No commit history was rewritten, no force-push to `main`, no branch rewrite.

## Verification

```
for t in v0.6.109 v0.6.110 v0.6.111 v0.6.112; do
  echo "$t -> $(git rev-list -n1 $t) VERSION=$(git show $t:VERSION)"
done
```

Expected and observed: tag SHA's `VERSION` equals the tag name for all four.