# Research guide

The question is whether every nontrivial zero of every Dedekind zeta function is on the critical line. The working frontier here is **mixed signature**, especially the cubic defined by (x^3-x-1). Read “all heights” carefully: an equality of zero sets or an equivalent test does not prove the zeros lie on the line. For the baseline scope see [Axiom, §6.4](https://hexagonmath.org/pdf/2611.01389v1#page=68) and [Lean's ordinary RH verification](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

| Track | Result in this archive | Proof obligation remaining |
|---|---|---|
| Algebraic reduction | [Real-place transfer](appendices/real-place/real-cm-transfer.md), [exactly two real embeddings](appendices/real-place/exact-two-real-places.md), and [prime-discriminant lifts](appendices/next/prime-lifts.md). These concern the fields sufficient for a proof, under the specified baseline when used. | Prove the necessary analytic statement for the remaining family. |
| Large-degree compression | [Independent compression proofs](research/quadratic-compression-referee.md), [unitary cases](research/quadratic-compression-unitary.md), [rank-one detectors](research/rank-one-prime-detectors.md). In a concrete example degree 40,320 and degree 10,080 fields share the same strip-zero set. | Locate the shared zeros; multiplicities need not agree. |
| Fixed-field prime criterion | [Riesz sign](research/fixed-prime-first-riesz-sign.md), [sparse grids](research/sparse-prime-sign.md), [moving Gaussian](research/moving-gaussian.md), [sliding variance](research/sliding-variance.md). The exact eventual sign is equivalent to RH in the specified field. | An estimate giving the sign at arbitrarily large scales, not a finite certificate or field average. |
| Theta and cocycles | [Oriented local/global pairing](research/theta-orientation.md). Local trace frames and the seven-place tensor trace are exact. [Unconditional determinant bounds](research/global-determinant-bounds.md) now give an integral normal basis, exact global frame volumes, and a codimension estimate for metric transport on the same rows. | Construct the actual coupled row map, identify its full ambient metric, and prove its norm, denominator, and Frobenius-divisibility bounds with matching main terms. |
| Falsification | [Hankel negative inertia](research/hankel-inertia.md), [Li via cumulants](research/li-cumulants.md). A rigorously negative form for the actual factor or field would disprove RH. | No negative witness for an actual field is known here. Synthetic Euler factors only delimit possible proofs. |
| Finite certification and deformation | [Full cubic through height 512.9375](research/height-513-cubic.md), [positive heat bound](research/level23-heat-contraction.md), [conductor-descent obstruction](research/level23-conductor-limit.md), [finite prime estimate](research/fixed-prime-650-decades.md). | Neither a finite height nor positive heat establishes the unheated result at every height. |

## Global determinant continuation: 1 December 2026

The [integrated determinant note](research/global-determinant-bounds.md) separates three objects: the determinant-one global frame, the squared volume of a specified growing row family, and an ideal-inclusion determinant whose logarithm is exactly the target prime sum. Its proofs use no RH hypothesis or target prime-cancellation estimate.

- [Integral frame and exact spectrum](research/global-frame-determinants.md): the relative normal basis is integral and trace-self-dual; the positive Gram determinant is one, with uniform bounds at every embedding.
- [Metric transport](research/global-metric-transport.md): the log-volume change is bounded by the smaller of rank and codimension times the log spectral bound. Near-full rank must refer to the actual determinant-one ambient metric, not an arbitrary proper theta subspace.
- [Prime-sensitive determinant and scale gap](research/global-determinant-prime-gap.md): an unconditional size estimate has the correct leading term, but its error does not determine the eventual sign. The exact prime-square contribution is separated from the unresolved prime-ideal error.

These results bound an isolated geometric part of the proposed argument. They do not construct the mixed-cubic theta determinant or prove the remaining prime inequality. The new notes contain written proofs and exact symbolic checks; no new Lean formalization is claimed.

## Navigation and provenance

- `manuscripts/` contains offline PDFs. The main 52-page manuscript supersedes earlier packaged PDF revisions, which remain historical references.
- `appendices/` preserves source layouts, Lean modules, and certificate instructions from earlier passes. The Lean packages include attribution and upstream licensing. New written analytic arguments are not represented as formalized.
- `research/` contains deeper formula-first notes, independent checks, discarded shortcuts, and the directly related scripts. Some notes are exploratory and explicitly flag hypotheses.
- Original public background: [Axiom preprint and source](https://github.com/AxiomMath/erh-totally-real), [Jaswal](https://hexagonmath.org/2611.01307v1), [Kings–Sprang](https://annals.math.princeton.edu/2025/202-1/p01), [Flórez](https://arxiv.org/abs/2412.11332), [Grenié–Molteni](https://arxiv.org/abs/1312.4465), [Bombieri–Lagarias](https://websites.umich.edu/lagarias/doc/bombieri.pdf). External papers remain attributed to their authors; the archive does not suggest endorsement or joint authorship. This repository preserves a research snapshot; ongoing passes can be added separately.

