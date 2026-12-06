# Mixed-signature ERH: research checkpoint, 6 December 2026

**Later update:** [Final December checkpoint](../2026-12-06-final/README.md), with the revised paper and an exact list of the fields and finite windows.

**Status: no new mixed-signature number field has been proved to satisfy Dedekind RH at all heights. There is no verified counterexample.** An exact reduction, an estimate on part of a sum, and a finite-height certificate are not interchangeable with an all-height theorem.

The target is every number field with **at least one real embedding**, including fields that also have complex embeddings. “Fix a field” means pick an arbitrary field and hold it fixed while the height or prime scale goes to infinity. Field-dependent constants are allowed. An average over fields or a different field at each finite cutoff would not meet this target.

| Track | What this checkpoint adds | What is not proved |
|---|---|---|
| [Conditional transfer and benchmarks](transfer.md) | Primitive local normalization, prescribed-point order-character reduction, cases and assumptions, and two exact descriptions of a mixed quartic factor. | All-height nonvanishing of the marked mixed Hecke factors; the full component proof needs independent review. |
| [Fixed-field analytic criteria](fixed-field.md) | One-sided and smoothed prime tests, short-cofactor and composite arithmetic, and the exact inverse-approximation error exponent. | A full bound for the original signed count or the unpaired inverse coefficients. |
| [Arithmetic of the inverse residual](inverse-blocks.md) | Unconditional tail bounds; an actual complete thin shell with native coefficients; near-full deletion with explicit costs; exterior-power treatment of repeated primes. | Subpower error on the sparse complement. Its unsigned bound alone is much too large. |
| [Mixed theta and determinant comparison](theta-transfer.md) | Liu audit: stable prime counts, a positive relative frame, a positive algebraic completion and a restricted local coefficient estimate. | A matching global polarized family, prescribed-column determinant comparison, and uniform treatment of the remaining primes. |
| [Limits, source and verification ledger](frontier.md) | Finite windows, unsuccessful shortcuts, provenance, and exact next inequalities. | No new full numerical certification, formalization or claimed proof. |

[Technical supplement](technical-supplement.md) gives further derivations of the sharp doubling test, the detached additive detector, the balanced inverse expansion, and the conditional all-real-to-global transfer.

Start with [the existing research guide](../../RESEARCH.md) for earlier prime-sensitive theta rows, finite certificates, formal files and the 52-page manuscript. This continuation does not replace previously published files or change their verification status. [BibTeX](sources.bib) is supplied for the new notes. Bounds attributed to an external preprint are flagged as such.
