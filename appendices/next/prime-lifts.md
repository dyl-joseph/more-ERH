---
title: "The two-real-embedding test for ERH"
subtitle: "Prime-discriminant lifts and zero-free rectangles"
geometry: margin=0.91in
fontsize: 11pt
colorlinks: true
linkcolor: MidnightBlue
urlcolor: MidnightBlue
header-includes:
  - \AtBeginDocument{\setcounter{page}{39}}
---

This addendum narrows the remaining tests in the preceding global reduction and distinguishes the zeros of a quadratic lift from those inherited from its base. It does not prove RH for all mixed-signature fields.

## One finite ramified prime is enough

Let \(K\) have signature \((r_1,r_2)\) with \(r_1\ge1\). By weak approximation choose \(a\in\mathcal O_K\) positive at one real place, negative at the others, a local square unit at all dyadic places, and a unit of any prescribed square class at finitely many odd places. Use a narrow ray modulus containing these congruences and all real places.

Take a degree-one prime \(\mathfrak p\) in the ray class of \((a)\), coprime to the modulus. Then \(\mathfrak p=(\pi)\), where \(\pi=au\) and \(u\) is totally positive and congruent to one at the finite modulus. Thus \(E_{\mathfrak p}=K(\sqrt\pi)\) has signature \((2,r_1-1+2r_2)\). It splits at all dyadic places and its finite relative discriminant is exactly \(\mathfrak p\): the valuation of \(\pi\) is one there and zero at every other odd prime. In particular \(|D_E|=|D_K|^2 N\mathfrak p\). The ray-class prime ideal theorem gives \(M_K(X)\sim cX/\log X\), \(c>0\), such labels with \(X<N\mathfrak p\le2X\), since non-degree-one prime ideals contribute \(O_K(\sqrt X)\). Distinct rational norms give distinct absolute discriminants. See [Milne, *Class Field Theory*](https://www.jmilne.org/math/CourseNotes/CFT.pdf).

The exact factorization \(\zeta_{E_{\mathfrak p}}=\zeta_K L_K(s,\chi_{\mathfrak p})\) has entire second factor. Every strip zero of \(\zeta_K\) therefore survives in every lift with at least its original multiplicity. Given the preceding transfer and [Axiom's totally real and CM results](https://hexagonmath.org/2611.01389v1), global ERH is equivalent to RH for the mixed fields in these prime-lift tests. It suffices, for each fixed mixed \(K\) with a real embedding and each compact rectangle inside \(1/2<\Re s<1\), to find one lift with no zero there. A bound on new zeros alone cannot supply this.

Two arithmetic fixtures are \(x^4-2x^2-127\) of signature \((2,1)\), signed field discriminant \(-8128\), and \((x^2-1)^3-65536\) of signature \((2,2)\), absolute field discriminant \(764423568\). Use respectively \(K=\mathbb Q(\sqrt2),\ \pi=1+8\sqrt2\) and \(K=\mathbb Q(\sqrt[3]2),\ \pi=1+32\sqrt[3]2\). The norms have prime absolute values \(127\) and \(65537\); Hensel's inequality gives local squareness at the dyadic primes. These are not zeta-zero assertions.

## Almost every lift has no additional zero in the rectangle

Fix \(K\) of degree \(d\), the ray class, and the local specifications. For \(1/2<\sigma<1\) let \(N_f(\sigma,T)\) count zeros with multiplicity in \(\sigma\le\Re s<1,\ |\Im s|\le T\). Put
\[
e(\sigma)=\frac{4(1-\sigma)}{3-2\sigma},\qquad b(\sigma)=1-e(\sigma).
\]
For any \(\epsilon>0\) and \(2\le T\le X^{1/d}\), the prime family satisfies
\[
\sum_{\mathfrak p}N_{L_K(s,\chi_{\mathfrak p})}(\sigma,T)
\ll_{K,\mathrm{local},\sigma,\epsilon}T X^{e(\sigma)+\epsilon}.
\]
Consequently
\[
\sum_{\mathfrak p}N_{\zeta_{E_{\mathfrak p}}}(\sigma,T)
 =M_K(X)N_{\zeta_K}(\sigma,T)+O(T X^{e(\sigma)+\epsilon}).
\]
For \(T=X^v\) with \(0<v<\min(1/d,b(\sigma))\), all but a proportion tending to zero of the lifts have *exactly* the base's zeros there, including multiplicities.

### Proof of the relative bound

Use [Goldmakher–Louvel's quadratic Hecke large sieve](https://arxiv.org/abs/1112.1642), Theorem 1.1 and §2, and include its fixed modulus in the ray modulus. On a single full narrow ray class the desired characters differ from their family by a fixed quadratic twist. In fact for a fixed reference \(\mathfrak p_0=(\pi_0)\), write \(\mathfrak p=(u)\mathfrak p_0\), with \(u\) totally positive and congruent to one. In their notation \(\mathfrak p=(x)A\mathfrak g^2\) with defining element \(xm_A\), use the same \(A,\mathfrak g\) as for \(\mathfrak p_0\), replacing \(x_0\) by \(ux_0\). Both defining elements are multiplied by \(u\). Outside the fixed modulus the twist is absorbed into column coefficients; at primes of the modulus the desired local types are fixed.

For divisor-bounded coefficients on norm-\(N\) dyadic blocks, the second moment of \(\sum_I c_I\chi_{\mathfrak p}(I)(NI)^{-it}\), over the prime rows normalized by \(1/X\), is
\[
\ll_\epsilon (XN)^\epsilon N(1+N/X).
\]
For squarefree columns this is the large sieve, restricting its rows. For arbitrary columns write \(I=J^2B\) with \(B\) squarefree away from the modulus. The factor \(\chi_{\mathfrak p}(J)^2\) is zero or one and can be removed in each individual squared norm. Apply the triangle inequality in the row \(L^2\) norm over \(J\); the sums of \(\sqrt N/NJ\) and \(N/(\sqrt X(NJ)^2)\) give the result with a logarithmic loss. Fixed-modulus primary parts are included by a finite convergent Euler product at exponent \(1/2\).

The square-root analytic conductor is \(\ll_K \sqrt X(2+|t|)^{d/2}\). Thus the preceding moment and the [uniform approximate functional equation](https://arxiv.org/abs/math/0111312) give a normalized critical-line second moment \(O_\epsilon(X^\epsilon)\) for \(L\) through \(3T\). To separate the row conductors in the smooth weights, use the Mellin integral of the symmetric completed functional equation: the gamma factors are common, the conductor power has a common absolute bound, and the translated phase is allowed in the preceding estimate. Use a positive Mellin line arbitrarily close to zero for blocks through \(X^{1+\epsilon'}\) and shift it right for rapid decay of longer blocks. Vertical translations outside \(3T\) give polynomial losses absorbed by the smoothing kernel. The inverse mollifier \(M(s)=\sum_{NI\le X}\mu_K(I)\chi_{\mathfrak p}(I)(NI)^{-s}\) satisfies the same critical-line moment bound by the large sieve.

Smooth the full product \(LM\) at length \(Z\ge X\) with weight one through \(Z\) and zero after \(2Z\), obtaining \(D\). For \(0<\delta<\sigma-1/2\), in a fixed strip neighborhood with \(\Re s\ge1/2+\delta,\ |\Im s|\le T+1\), Mellin inversion shifted to the critical line and Cauchy–Schwarz give
\[
\frac1X\sum_{\mathfrak p}|LM-D|\ll (XZ)^\epsilon Z^{-\delta}.
\]
Dirichlet convolution cancels the nonconstant coefficients through norm \(X\). The block moment gives
\[
\frac1X\sum_{\mathfrak p}|D-1|^2\ll (XZ)^\epsilon
   \bigl(X^{-2\delta}+Z^{1-2\delta}/X\bigr).
\]
At a zero one of the two displayed moduli is at least \(1/2\). Apply submean inequalities on fixed-radius disks in the strip neighborhood. Jensen's formula, the Euler product at \(2+it\), and the functional equation bound the overlap per row by \(O_K(\log(X(T+2)))\); integration over heights costs \(O(T)\). Take \(Z=X^{1/(1-\delta)}\) and \(\delta\) sufficiently close to \(\sigma-1/2\), absorbing logarithmic losses into \(\epsilon\). This proves the relative estimate.

## Whole zeta functions in unbounded degree

Take bases \(K\) to be maximal real subfields of 2-power cyclotomic fields, of unbounded even degrees \(d\). The base zetas factor into Dirichlet functions covered by the [checked Dirichlet RH result](https://math.mit.edu/~drew/shortgrh/). Thus almost all lifts above give **complete** zeta functions with zero-free rectangles for each fixed \(\sigma>1/2\) and \(T=X^v\) in the range stated. For any prescribed finite heights tending to infinity and boundaries decreasing to \(1/2\) from above, choose a new base and a sufficiently large prime at each step. Each chosen field has signature \((2,d-1)\). No uniform rate in \(d\) or \(\sigma\) is asserted.

These fields are not composita of proper subfields. If a subfield \(J\subset E\) is not contained in the totally real base, the quadratic involution does not fix \(J\) pointwise. The two real embeddings of \(E\) restrict differently to \(J\), and no complex embedding restricts to a real one, since its conjugate acts by the quadratic involution. A real embedding of \(J\) has just one lift to \(E\), forcing \(J=E\).

The field changes as the rectangles grow. This is not an all-height result in a fixed field and does not reach the critical line itself. For comparison, [Hu's rank-one project](https://github.com/Rogerhu12/hecke-seven-eighths) reports a comparator-checked blanket bound \(\Re s>7/8\), and [Liu's preprint](https://hexagonmath.org/2611.00741v1) claims a blanket boundary near \(0.87333\).

**Formal scope.** The accompanying Lean check proves local signature arithmetic and additivity of the inherited order in finite sums. It does not formalize the ray-class construction, the zeta factorization, or the analytic estimates.
