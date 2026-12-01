---
title: "From fields with a real place to global ERH"
subtitle: "Research addendum · December 1, 2026"
geometry: margin=0.92in
fontsize: 11pt
colorlinks: true
linkcolor: MidnightBlue
urlcolor: MidnightBlue
header-includes:
  - \usepackage[dvipsnames]{xcolor}
  - \AtBeginDocument{\setcounter{page}{30}}
---

**What is proved here.** A pointwise transfer reduces global ERH for Dedekind zeta functions to ERH for fields with a real embedding together with ERH for CM fields. In particular, taking Axiom Math’s CM theorem as input, the real-embedding endpoint is equivalent to the global one. The transfer does not assume general Artin holomorphy. Its proof uses finite simple group classification and reproducible ordinary character-table checks.

**What is not proved here.** The transfer does not prove ERH for mixed-signature fields. The harder analytic premise remains open in this work. The GAP outputs check the finite tables and the Lean file checks the local Klein-four calculation; neither is a Lean formalization of the global transfer. The earlier finite-height verifications elsewhere in this manuscript remain finite-height only.
