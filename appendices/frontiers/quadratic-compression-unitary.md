# Quadratic zero-support compression in even unitary rank one

Let \(L/F\) be Galois with \(G=\mathrm{PSU}_3(q)\), \(q=2^f\ge4\), and set \(z=\gcd(3,q+1)\). Let \(c\) be any involution of \(G\). Every such involution is represented by a unitary transvection; they form one conjugacy class. There is a quadratic tower \(E\subset N\subset L\) with
\[
[L:N]=q^2/4,\qquad
\zeta_L/\zeta_{L^{\langle c\rangle}}=(\zeta_N/\zeta_E)^{q^2/4}.
\]
The zeros of \(\zeta_N\) and \(\zeta_L\) in the open critical strip are identical as sets. This does not locate the zeros, and the construction of a Galois realization itself is not part of this theorem.

In the upper unipotent subgroup \(U\) on a hyperbolic basis write
\[
U=\{(a,b):a,b\in\mathbf F_{q^2},\ b+b^q=a^{q+1}\},\qquad
(a,b)(a',b')=(a+a',b+b'+a(a')^q).
\]
Then \(Z=\{(0,b):b\in\mathbf F_q\}\), all involutions of \(U\) lie in \(Z\), and \((a,b)^2=(0,a^{q+1})\). Fix \(\mu(0,b)=(-1)^{\mathrm{Tr}(kb)}\) with \(k\ne0\) in \(\mathbf F_q\). The quadratic form on the horizontal space is \(Q(a)=\mathrm{Tr}(k a^{q+1})\), with nondegenerate polarization: for \(a\ne0\) the map \(x\mapsto a^qx+ax^q\) surjects onto \(\mathbf F_q\). There is an explicit totally singular binary space \(W\) of size \(q/2\), namely \(W=\{a\in\mathbf F_q:\mathrm{Tr}(k a^2)=0\}\), since \(Q(a)=\mathrm{Tr}(k a^2)\) there. Its inverse image \(P\) in \(U\) has size \(q^2/2\); squares and commutators of \(P\) lie in \(\ker\mu\). Extend \(\mu\) to a quadratic \(\lambda\) on \(P\) by vector-space linear algebra.

The subgroup \(P\) is normal in \(U\); the character \(\mathrm{Ind}_P^U\lambda\) has value \(2q\mu\) on \(Z\), and zero elsewhere. For an element of \(P\setminus Z\), conjugation pairs opposite summands by nondegeneracy; elements outside \(P\) contribute zero by normality. Consequently \(\mathrm{Ind}_Z^U\mu=(q/2)\mathrm{Ind}_P^U\lambda\). Because the nonidentity elements of \(Z\) are all conjugate to \(c\), \(\mathrm{Ind}_{\langle c\rangle}^G\mathrm{sgn}\) and \(\mathrm{Ind}_Z^G\mu\) vanish off the identity and this involution class, and both have mean zero. Comparing degrees gives the former equal to \(q/2\) times the latter. Artin formalism proves the displayed identity for \(E=L^P, N=L^{\ker\lambda}\).

For pointwise transfer, let \(\theta\) be the Heilbronn character at a strip point. If \(\mathrm{rank}_\theta(c)=0\), the genuine dihedral restriction at the inverted split prime from the even unitary rank-one detector has only trivial cyclic weights. The detector theorem then forces \(\theta\) constant (all nonprincipal orders zero). If \(\zeta_N\) is nonzero at the point, the quadratic quotient is nonzero by holomorphy, forcing \(\mathrm{rank}_\theta(c)=0\) by the identity. Hence the constant value of \(\theta\) equals the order of \(\zeta_N\), namely zero, and \(\zeta_L\) is nonzero. The converse follows from Aramata–Brauer applied to \(L/N\), or from positivity on cyclic restrictions when \(\theta(1)=0\).

Above any real place of \(F\) with nonidentity conjugation the number of real embeddings of \(N\) is
\[
|C_G(c)|\,\frac{q/2-1}{q^2/4}=2q(q+1)(q-2)/z.
\]
Indeed the centralizer lies in the stabilizer of the unique isotropic image line of the transvection. The center \(Z\) commutes with \(U\), and the diagonal complement of the parabolic, of order \((q^2-1)/z\), acts transitively on \(Z\setminus\{1\}\) via norm scaling, giving \(|C_G(c)|=q^3(q+1)/z\). The degree of \(N/F\) is \(4q(q^3+1)(q^2-1)/z\); the real-place fraction among embeddings above the selected place is \((q-2)/(2(q^3+1)(q-1))\). For \(q=4\) the degrees are \(62400\to15600\), with \(80\) real embeddings of \(N\) above that place. For \(q=8\) the savings factor is \(16\) and the corresponding count is \(288\).

Sources for unitary conjugacy: [Simpson and Frame](https://doi.org/10.4153/CJM-1973-049-7); the split prime detector is in rank-one-prime-detectors.md. The new subgroup identity uses explicit matrices and does not depend on unitary character-table values.

## Restriction of scalars: increasing degree savings in two unbounded-rank families

Take a fixed even \(q\) and \(Q=q^j\ge4\). On the \(6j\)-dimensional \(\mathbf F_q\)-space of the standard unitary three-space over \(\mathbf F_{Q^2}\) the form \(B(x,y)=\operatorname{Tr}_{\mathbf F_{Q^2}/\mathbf F_q}h(x,y)\) is nondegenerate alternating. Alternation follows since \(h(x,x)\in\mathbf F_Q\), whose trace through the quadratic step is zero. Nondegeneracy follows because for fixed nonzero \(x\), the values of \(h(x,y)\) vary over all of \(\mathbf F_{Q^2}\). Thus the unitary group embeds in \(\mathrm{Sp}_{6j}(q)\), and thence in \(\mathrm{Sp}_{2m}(q)\) for \(m\ge3j\) by a trivial orthogonal summand, or in \(\mathrm{SL}_d(q)\) for \(d\ge6j\) by a trivial summand and the determinant-one property of symplectic matrices. On quotienting by the projective center in the linear case, the 2-subgroups employed above still embed, as the center has odd order, and the fusion relation among the nonidentity elements of \(Z\) persists.

Part 1's induced-character identity then holds in the ambient group for the image \(c\) of a unitary transvection, with multiplier \(Q^2/4\). It depends only on the local matrices in \(U\) and on the fusion of elements in \(Z\), not on uniqueness of the ambient involution class. By the prescribed-involution cubic detector for \(\mathrm{Sp}_{2m}(q)\) and \(\mathrm{PSL}_d(q)\), being full at this class forces the ambient Heilbronn character to be constant. Thus \(\zeta_N\) and \(\zeta_L\) have identical strip zero support for these families as well, now with compression factor \(Q^2/4\). For real embeddings, the formula above with \(Q\) and the ambient centralizer is valid at a place whose conjugation is in this class. At that place the real fraction equals \((Q/2-1)/|c^G|\). In the projective linear case \(c\) has rank \(r=2j\) for \(c-1\), and its \(\mathrm{GL}_d(q)\) class remains a single class in \(\mathrm{SL}_d(q)\): the centralizer determinant is surjective on the \(d-2r\ge2j\) trivial Jordan blocks. Dividing by the projective center preserves the class size, since all representative eigenvalues are \(1\), excluding fusion with a nontrivial scalar multiple.

Consequently one can choose \(j=\lfloor m/3\rfloor\) and \(j=\lfloor d/6\rfloor\), respectively, once \(Q\ge4\). The multiplicative degree savings then grow exponentially in rank even for fixed characteristic and field size. They do not constitute a zero-location theorem. For a Galois realization with a real place of different conjugation type, or without a real place, the support identity still holds, but the corresponding mixed signature is not asserted.
