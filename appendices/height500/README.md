# A finite critical-line certificate for the discriminant −23 cubic

Two independent pieces establish completeness for the relative factor: interval
quadrature locates 787 distinct sign changes below height 500, and Booker's
Turing method gives a strict upper bound of 787.347 on the number of zeros in
the strip up to that height. The check does not assume GRH for this factor.

Run `node level23-height500.js` with Node.js supporting BigInt. No packages are
needed. Inspect `level23-height500.md` for the analytic bounds and citations.
`verified-relative.json` contains the verified isolating cells (denominator 16)
and summary statistics.

In addition, `node level23-height500-cubic.js` checks noncoincidence with the 269
ordinary zeta zeros from the published Odlyzko enclosures. Together with the
published sign-change/Turing completeness for ordinary zeta this yields 1,056
positive-ordinate simple zeros, all on the critical line through height 500,
for the full Dedekind zeta function of the cubic field. This verification is
finite and independent of the separate algebraic reduction to two real places.
