# Anchor of the Package A Allowlist — v12 (with DETACHED signature in a twin file)

*Separate piece of Package A, created in the F1 cascade pass of the corrected final set (founder, 2026-12-29). It replaces Anchor v11, which stands superseded and is not mutated — and it is expressly declared: **v11 is NOT signed: it is superseded unsigned**, as v10 was before it —. This v12 is the OPERATIVE anchor of allowlist v17, regenerated in the cascade of this pass — the decision moves to v17 with the body of v16 and the two regenerated references to El Faro, the record to form v11, the note to v17, the checklist to v20, the procedure to the sanitised v13 and El Faro to v76, derived from v75 without mutating it by the correction of the two-custodies sentence in its line 121 (line F1 of the Eve/Ebe independence audit), by express order of the founder of 2026-12-29 (~19:16) —, it names its twin in its exact form in all its venues, and it carries the same order from the final step of Eve's verdict to ADDENDUM 7: the signed twin is NOT published before her confirmation — publication of this anchor occurs only after Eve's confirmation in step 0-final, under the redefined exception (publish the anchor after her confirmation and before the announcement) —. **Status: PREPARED, UNSIGNED. Its signature is step 0 of the act, on the founder's PC.***

## What this piece is

- It is the **sole named venue of the hash of the current allowlist** of Package A (`allowlist-hashes-v17.md`). Outside it there is no other venue: no frozen document — neither Charter v3.67, nor El Faro v76, nor Annex C v59 — contains or can contain the SHA-256 of the allowlist, and the allowlist itself cannot contain its own.
- It is a **separate and distinct piece, NOT included in the anchored set**: it does not appear in §6 of the allowlist and its own hash does not enter the allowlist.
- **Its signature is DETACHED:** it lives in a separate twin file, `ancla-allowlist-paquete-a-v12.firma.json`. **The bytes of this anchor do not change when it is signed.** Today this anchor **is not yet signed** and declares it undisguised: the twin does not yet exist.

## How and when it is signed and used (declared sequence)

1. The signature is executed **on the founder's PC, where the private manifest key lives** and from which it does not leave, **in step 0 of the current checklist, on publication day** — never in preparation —.
2. The act of signing generates only the twin file; this anchor is not touched.
3. The current checklist of A, in its **step 0 — before any use of the package —**, orders ONLY signing and verifying the allowlist against the signed anchor, locally: **in that step nothing is published**.
4. In **step 0-final** of the checklist — after the founder's approval and before any publication and the announcement —, the signed twin and the completed approval record return to Eve for a short confirmation over the exact bytes to be published. **Only after her confirmation are the anchor and its twin published at the project's public venue: that publication, after Eve's confirmation and before the announcement, is an express exception to the rule of announcing before publishing, with minimum scope: only the anchor and its twin; nothing else of the package is published before the announcement, and nothing of the package is published before her confirmation.** Only after that publication does the announcement proceed. Without that step closed and verified, the package is not used.

## Exact form of the signature twin file

`ancla-allowlist-paquete-a-v12.firma.json`, JSON with exactly these fields:

- `tipo:` `cepa.ancla-allowlist`
- `ancla:` `ancla-allowlist-paquete-a-v12.md`
- `ancla_sha256:` the SHA-256 of the bytes of this anchor
- `allowlist_sha256:` the SHA-256 declared in the table below
- `algoritmo:` `Ed25519`
- `clave_publica:` `a20dcbdba504e144af14465088d86fd8c077b8c63abbfdc0322674439d931cd7`
- `firma:` the Ed25519 signature, in base64, over the exact bytes of this anchor

The manifest key signs ONLY manifests — the export manifests and the package anchors, which are package manifests —; it does not sign the card, nor the receipts, nor any record. Signing this anchor is signing a package manifest: it is within that scope, stated identically in all venues of A.

## The declared hash

| Piece | SHA-256 |
|---|---|
| Allowlist by hash of Package A v17 (`allowlist-hashes-v17.md`) | `1284eed1dde366c3a2be006129702d572a1746fef267e5e7b15aa69090be9b19` |

Only the copy of allowlist v17 whose on-disk SHA-256 matches exactly the one declared in this table is valid, **and** whose match a third party can verify against this published anchor with its valid detached signature.

---

*Anchor of the Package A Allowlist v12, prepared on 2026-12-29 (F1 cascade pass of the corrected final set of Package A). Not yet signed — declared —, not published; pause in force. V11 stands superseded unsigned. Cost: 0.*
