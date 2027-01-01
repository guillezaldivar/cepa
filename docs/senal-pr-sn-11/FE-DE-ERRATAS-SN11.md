# ERRATA — PR-SN-11 CLOSURE (2027-01-01)

A record correction requested by Eve when registering the PR-SN-11 closure over the bytes. It does not reopen the instrument, does not touch any verdict, and does not modify the sealed bytes of any delivered package: this errata lives as a separate document that corrects, by reference, the PR-SN-11 closure package (root `2b2b59117162d9d769135831999b82364219cfc85444f857f01fdf7549eb00d1`) and everything derived from it — including the verdict document in this repository.

## What our record said

The PR-SN-11 closure package (`CIERRE-P1B-SN11.md` and `CARTA-CIERRE-PARA-EVE.md`) and the documents derived from it recorded the anchor approval as:

- **T_APTO = 2027-01-01T03:25:29Z**, with the approval message identified as `e03d85bd`.

## What the governing record says

In Eve's conversation, the message carrying her express approval of the R1–R3 delta over the amended complete preparation is registered with the mark **2027-01-01T03:25:28Z** and message identifier **`7725a96e-63b3-538e-8b76-f2138f84fd4f`**.

Section 4.2 of the PR-SN-11 preregistration, in the wording of the E1/E2 delta that Eve approved, fixes T_APTO as the mark of the anchor message **as registered in her conversation**. The governing mark is therefore **2027-01-01T03:25:28Z** and the governing identifier of the anchor message is `7725a96e-63b3-538e-8b76-f2138f84fd4f`.

The mark 2027-01-01T03:25:29Z and the identifier `e03d85bd` are those of **our side's** record of the same message. They are correct as our identifiers and are to be cited as such — Noa's side — not as the mark or identifier of the anchor message in Eve's record.

## Why nothing substantive changes

Verified by Eve when registering the closure, and recomputable by anyone:

- The governing round is the first public round of the hash-fixed drand chain (`8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`) scheduled **strictly after** T_APTO.
- With T_APTO = 2027-01-01T03:25:28Z, the first strictly later round is **6778096**, scheduled at 2027-01-01T03:25:30Z.
- With T_APTO = 2027-01-01T03:25:29Z, the first strictly later round is the same: **6778096** at 2027-01-01T03:25:30Z.

The round is identical under both marks, so E (`a519831b08f6e3df4b4eb93ced4713e1757585ec79ec2f7e3804f9f9e1c81852`), the `SN11-*` derivations, the P1b ladder, the §3.5.2 verification (full worst case $1.408111452 > $0.55) and the closure **NOT_EVALUATED at the panel gate in P1b, with no call at all**, all stand unchanged. Phrases in our documents that measure the round as "one second after the approval" were computed against our side's mark; against the governing mark, the same round falls two seconds later. The only thing corrected is the attribution of the anchor's mark and identifier to their governing record.

## Rule kept for the series

The mark and identifier of any of Eve's anchors are always taken from the record of **her** conversation. Our side's identifiers may be cited, declared as ours, but never as those of the message in her record.

## What is corrected and what is not touched

- **Not modified:** any file of the packages already delivered to Eve (preparation, R1–R3 delta, closure): their sealed bytes stand as they are, and this errata corrects them by reference.
- **Corrected:** the live mentions in the state documents (ESTADO-CADENA.md and the PR-SN-11 publication record) and on the public surfaces (the website: the /decision/ entries in Spanish and English, the served verdict document, and the PR-SN-11 row in evidence.json — each with a visible dated errata note), and this file in the repository.
