# Exact quadratic compression: alternating, projective linear, and symplectic groups

These are identities and support comparisons, not critical-line theorems. All supports below are in the open strip \(0<\Re s<1\), with multiplicities discarded unless explicitly discussed.

## Pointwise transfer lemma

Let \(L/F\) be finite Galois with group \(G\) and \(c\in G\) an involution. Assume that in a Heilbronn character \(\theta\) of \(G\), the implication \(r_\theta(c)=0\Rightarrow\theta\text{ constant}\) holds; here \(r_\theta(c)\) is the multiplicity of the nontrivial character on \(\langle c\rangle\). This implication is supplied by the prescribed-involution cubic detector for \(A_n\) (\(n\ge5\)), \(\mathrm{PSL}_d(q)\) (\(d\ge3\)), and the simple groups \(\mathrm{Sp}_{2m}(q)\) in even characteristic (see the companion `alternating-lie-detectors.md`); if \(c\) is full, its genuine \(S_3\) restriction kills \(c\), hence also the inverted cubic by normality. The cubic coefficient then detects constancy. This is pointwise, not dependent on the place of the zero, and uses subgroup-linear positivity by Artin formalism and Hecke holomorphy.

Suppose \(P\le G\), \(\lambda:P\to\{\pm1\}\) nontrivial, and the character identity
\[
\operatorname{Ind}_{\langle c\rangle}^G\operatorname{sgn}
=\frac{|P|}{2}\operatorname{Ind}_{P}^G\lambda
\tag{1}
\]
holds. Set \(E=L^P\), \(N=L^{\ker\lambda}\), so \([L:N]=|P|/2\) and \([N:E]=2\). Artin formalism gives the meromorphic identity
\[
\frac{\zeta_L}{\zeta_{L^{\langle c\rangle}}}
=\left(\frac{\zeta_N}{\zeta_E}\right)^{|P|/2}.
\]
At a point \(\rho\) of the strip at which \(\zeta_N\) is nonzero, its entire quadratic relative factor is nonzero, because \(\zeta_N=\zeta_E L_E(s,\lambda)\) and \(\zeta_E\) has no pole there. Thus (1) gives \(r_\theta(c)=0\). Constancy of \(\theta\) makes \(\operatorname{ord}_\rho\zeta_N=\langle\theta|_{\ker\lambda},1\rangle=\theta(1)=\operatorname{ord}_\rho\zeta_L\), which is therefore zero. Conversely \(L/N\) is Galois, so every strip zero of \(\zeta_N\) is a zero of \(\zeta_L\) by Aramata–Brauer. Hence the strip zero supports of \(\zeta_N\) and \(\zeta_L\) are exactly equal, including at zeros of the base zeta. The same argument identifies the quadratic Hecke zero support with the relative support of \(\zeta_L/\zeta_F\): the relative order is the average of the nonnegative cyclic deficits \(\theta(1)-\Re\theta(g)\), and that average vanishes precisely for a constant Heilbronn character.

For a real place \(v\) of \(F\) with complex conjugation \(c\), real embeddings of \(N\) above \(v\) are the fixed cosets for \(c\) on \(G/\ker\lambda\); their number and fraction are
\[
\frac{|C_G(c)|\,|\ker\lambda\cap c^G|}{|\ker\lambda|},
\qquad
\frac{|\ker\lambda\cap c^G|}{|c^G|}.
\tag{2}
\]
If \(V\le G\) is elementary abelian with every nonidentity element conjugate to \(c\), one can take \(P=V\) and any nontrivial \(\lambda\). Both induced characters in (1) vanish away from the identity and \(c^G\), both have zero scalar product with the trivial character, and their values at identity give the multiplier \(|V|/2\).

## Alternating groups: sharp exact power and unconditional arithmetic family

Take \(G=A_n\), \(n\ge5\), and let \(c\) have exactly \(k\) disjoint transpositions; \(2\le k\le n/2\) and \(k\) is even. Put \(w=2^{1+v_2(k)}\). Let the elementary abelian group \(V\) of order \(w\) act by \(2k/w\) disjoint copies of its regular action, fixing the remaining \(n-2k\) letters. Each nonidentity element is a product of \(k\) disjoint transpositions. This is one \(A_n\)-class: any \(S_n\)-conjugator can have its parity corrected by a transposition in the centralizer of \(c\). Taking \(P=V\) in (1) gives a compression by \(w/2=2^{v_2(k)}\). Its real-place count above each selected real place of \(F\) is
\[
2^{k-1} k!(n-2k)!(1-2/w),
\]
because \(|C_{A_n}(c)|=\tfrac12\,2^kk!(n-2k)!\) and \(\ker\lambda\) has \(w/2-1\) nonidentity elements. In particular the count is nonzero and, since the fraction in (2) is less than one, the signature is mixed at that place.

This multiplier is optimal for extracting an integral character power from \(\operatorname{Ind}_{\langle c\rangle}^{A_n}\operatorname{sgn}\), even if an entirely different construction is used. Any such multiplier divides the multiplicity of \(\operatorname{sgn}\) on \(c\) in every exterior power of the natural \(n\)-dimensional permutation module. These multiplicities are the coefficients of
\[
(1+t)^{n-k}\sum_{j\ \mathrm{odd}}\binom{k}{j}t^j:
\]
choose odd \(j\) from the \(k\) negative eigenspaces and an arbitrary set from the \(n-k\) positive eigenspaces. The factor \((1+t)^{n-k}\) has integral power-series inverse, so the gcd of these coefficients equals the gcd of the odd-indexed binomial coefficients. That gcd is \(2^{v_2(k)}\). The index \(j=1\) bounds the 2-valuation by \(v_2(k)\), and odd \(j\) all have that divisibility by \(j\binom{k}{j}=k\binom{k-1}{j-1}\). An odd prime \(p\mid k\) is excluded by the coefficient at \(j=p^{v_p(k)}\), which is nonzero modulo \(p\) by the binomial identity \((1+t)^k=(1+t^{p^{v_p(k)}})^{k/p^{v_p(k)}}\pmod p\). This proves equality with the gcd of the irreducible multiplicities, not a lower bound for all same-support subfield degrees.

There is an unconditional arithmetic example for every admissible pair \((n,k)\). Pick three distinct primes \(>n\). Impose squarefree monic degree-\(n\) reductions with factor-degree patterns \((n),(n-1,1),(2,1^{n-2})\) respectively. Those reductions exist over the finite fields, and the Chinese remainder theorem prescribes a residue class for each coefficient. Choose a monic real polynomial \(g(x)\) with simple roots and exactly \(n-2k\) real roots. With \(T\to\infty\), choose the integer coefficient of \(x^j\) in \(f_T\) in its prescribed residue class within a bounded error of \(T^{n-j}g_j\); then \(T^{-n}f_T(Tx)\to g(x)\) coefficientwise. By continuous dependence of simple roots and conjugation, the scaled polynomial has the same real-root count for all sufficiently large \(T\). The modulo-prime patterns ensure irreducibility and a transitive Galois group containing an \((n-1)\)-cycle and a transposition. The \((n-1)\)-cycle makes one point stabilizer transitive on the other points, giving 2-transitivity; all transpositions are then conjugates of the one present, so the group is \(S_n\). The splitting field \(L\) thus has \(L^{A_n}\) real quadratic, since \(c\in A_n\). At both real places of \(F=L^{A_n}\) the involution lies in the same \(A_n\)-class, again because the \(S_n\)-class does not split. The field \(N/\mathbf Q\) has degree \(n!/(w/2)\), exact strip support of \(L\), and
\[
r_1(N)=2^kk!(n-2k)!(1-2/w).
\]
Choosing \(n=2^a+1,\ k=2^{a-1}\) or \(n=2^a,\ k=2^{a-1}\) gives unbounded compression factors \(2^{a-1}\) (with \(n\ge5\)).

An explicit small-coefficient example is \(x^8+x+2\), which is strictly positive on \(\mathbf R\): for \(x\le-1\) use \(x^8+x\ge0\), and for \(x\ge-1\) use \(x+2\ge1\). Modulo \(17,23,641\) its squarefree factor patterns are respectively \((8),(7,1),(2,1^6)\), checked by exact finite-field arithmetic. Its splitting field has degree \(40{,}320\); \(N\) has degree \(10{,}080\), \(r_1=288\), \(r_2=4{,}896\). A larger exact instance uses \(T=204\) and
\[
f(x)=x^{16}+T^{16}+\sum_{j=0}^{15} d_j x^j,\quad
(d_j)=(51,43,9,14,12,-12,-15,12,12,-6,48,18,-12,30,-12,-6).
\]
The reductions modulo \(2,3,17\) are respectively \(x^{16}+x^6+x^2+x+1\) (irreducible), \(x(x^{15}-x^2+1)\) (degree-15 factor irreducible), and \((x^2-3)\prod_{j=0}^{13}(x-j)\). They are squarefree and give the same three patterns. Writing \(x=Ty\), the magnitude of the scaled lower-term perturbation is at most \(\frac{51}{T-1}\max(1,|y|^{16})\), so this polynomial has no real roots. Here the same-support degree is \(2{,}615{,}348{,}736{,}000=16!/8\), with \(9{,}031{,}680\) real embeddings.

## Even projective linear groups: sharp transvection power

Let \(G=\mathrm{PSL}_d(q)\), \(d\ge3\), \(q\) even. On the natural module write \(W=\operatorname{span}(e_1,\ldots,e_{d-1})\) and take the image of
\[
V=\{I+u e_d^*:u\in W\}.
\]
It is elementary abelian of order \(q^{d-1}\), embeds projectively since it is a 2-group and the scalar center has odd order, and every nonidentity element is a transvection. These all lie in one class in \(\mathrm{SL}_d(q)\): the common Jordan form gives one \(\mathrm{GL}_d(q)\)-class and the determinant map on the centralizer is surjective by scaling a spare 1-dimensional Jordan block. This remains a single class projectively. The transfer lemma gives same support with \([L:N]=q^{d-1}/2\). The factor is optimal for an integral character power of \(\operatorname{Ind}_{\langle c\rangle}^G\operatorname{sgn}\): the permutation action on projective points moves exactly \(q^{d-1}\) points, since the only fixed projective points are in the fixed hyperplane, so that the multiplicity of the negative eigenvalue is \(q^{d-1}/2\). The real fraction at a place whose conjugation is a transvection is \((q^{d-1}/2-1)/|c^G|\); it is positive already at \(q=2,d=3\). Here \(|c^G|=(q^d-1)(q^{d-1}-1)/(q-1)\), from writing the rank-one square-zero part as \(u\ell\) with \(\ell(u)=0\), modulo rescaling the two nonzero factors. No Galois realization or prescribed real place is claimed for this family.

## Even symplectic groups: a larger direct quadratic compression

Let \(G=\mathrm{Sp}_{2m}(q)\), \(m\ge3\), \(q\) even. Choose a symplectic decomposition \(E_0\oplus X\oplus F_0\) with dual isotropic 2-spaces \(E_0,F_0\) and alternating nondegenerate form \(B\) on the \(2(m-2)\)-dimensional space \(X\). Write \(Q_X\) for a split quadratic form with polar form \(B\) (e.g. \(Q_X(x,y)=x\cdot y\) in a symplectic basis). The upper-block unipotent symplectic matrices of shape
\[
g(A,b)=
\begin{pmatrix}I_2&A^*&b\\0&I&A\\0&0&I_2\end{pmatrix},
\qquad b+b^T=A^*A,
\]
use \(A:F_0\to X\), \(A^*:X\to E_0\) defined by \(B\), and \(b:F_0\to E_0\). Put \(A=(u,v)\) and impose
\[
b_{11}=Q_X(u),\quad b_{22}=Q_X(v),\quad b_{12}=t,\quad b_{21}=t+B(u,v).
\]
These make a subgroup \(U\) with the law
\[
(u,v,t)(u',v',t')=(u+u',v+v',t+t'+B(u,v')).
\]
Indeed multiplication gives cross term \(A^*A'\); its two diagonal entries are the polar corrections for \(Q_X\), its upper off-diagonal entry is \(B(u,v')\), and its lower one is compatible with the required symmetry relation. The center \(Z=\{(0,0,t)\}\) has order \(q\). Its nonidentity elements all have rank two for \(g-I\), and \(\langle w,(g-I)w\rangle=0\) for all \(w\); they are conjugate. To see this classification, put \(Y=\operatorname{im}(g-I)\) for any involution. As \((g-I)^2=0\), preservation of the symplectic form implies the image is isotropic and the map is self-adjoint. It thereby gives an invertible symmetric map \(Y^*\to Y\). The vanishing self-pairing means this map is alternating. Nondegenerate alternating forms in dimension two are congruent, and the stabilizer of \(Y\) induces all changes of basis of \(Y\). Write \(c\) for this involution class.

Use \(P=\{(u,0,t)\}\) of order \(q^{2m-3}\) and \(\lambda(u,0,t)=(-1)^{\operatorname{Tr}_{\mathbf F_q/\mathbf F_2}(k t)}\), \(k\ne0\). This is the extension of \(\mu=\lambda|_Z\). The subgroup \(P\) is normal in \(U\); induction to \(U\) vanishes outside \(P\) and vanishes on \(P\setminus Z\), because conjugating \(u\ne0\) by a varying \(v\) translates \(t\) by all \(B(u,v)\) and every nontrivial central character has zero sum. At \(Z\) the induced character is \([U:P]\mu\), so
\[
\operatorname{Ind}_Z^U\mu=[P:Z]\operatorname{Ind}_P^U\lambda.
\]
Induce again to \(G\); the fused-involution identity on \(Z\) gives \(\operatorname{Ind}_{\langle c\rangle}^G\operatorname{sgn}=(|P|/2)\operatorname{Ind}_P^G\lambda\). Thus the power is \(q^{2m-3}/2\) and the same-support comparison is unconditional for any such Galois realization. No optimality for this symplectic power is claimed.

At a real place having complex conjugation in this rank-two alternating class, the real signature is mixed. For \(g=(u,0,t)\), when \(u\ne0\) the rank of \(g-I\) is exactly two: the image of \(A^*\) is the first isotropic coordinate, \(b\)'s second column lies in that line, and the first input from \(F_0\) supplies the other independent image with \(X\)-component \(u\). When \(u=0,t\ne0\), \(b\) itself has rank two. In all cases \(\langle w,(g-I)w\rangle=z^T b z=Q_X(u)z_1^2\), with \(z\) the \(F_0\)-component; the terms involving \(A\) cancel. Hence an element of \(K=\ker\lambda\) is in the class precisely when \(Q_X(u)=0\) and the element is not the identity. There are \(|K\cap c^G|=(q/2)S-1\) such elements, where
\[
S=\#\{u:Q_X(u)=0\}=q^{2(m-2)-1}+(q-1)q^{m-3}.
\]
For the count write the split form as \(x\cdot y\) in dimension \(m-2\) per variable, so \(x=0\) admits all \(y\) while each other \(x\) admits a hyperplane. The conjugacy class has size
\[
|c^G|=\frac{(q^{2m}-1)(q^{2m-2}-1)}{q^2-1}.
\]
Indeed the image can be any isotropic 2-space; count its ordered bases by choosing a nonzero vector, then an independent vector in its perpendicular, and divide by the number of ordered bases of a 2-space. Multiply by \(q-1\) for the nonzero alternating forms on its dual. Formula (2) now gives the real count or fraction. It is nonzero even for \(q=2,m=3\); in that case the relative degree is \(362{,}880\) and exactly \(2{,}304\) embeddings above the selected place are real. This is a conditional example in the sense that no actual symplectic Galois realization with that real-place type is presumed, not an assumption for the support comparison.

## Check of the unitary compression and extension to larger unitary subgroups

The companion `quadratic-compression-unitary.md` induction and signature are correct. The center of the unipotent radical of an isotropic line of \(\mathrm{SU}_3(Q)\) in even characteristic consists of rank-one transvections; the projective center is odd, every nontrivial unitary involution lifts to an involution, and in dimension three the square-zero part has rank one. The ambient restriction-of-scalars embeddings preserve fusion; the absolute trace of the Hermitian form is alternating because its diagonal lies in \(\mathbf F_Q\), and nondegenerate by surjectivity of the Hermitian linear functional and of the finite-field trace.

More generally inside \(\mathrm{SU}_a(Q)\), \(a\ge3\), use the hyperbolic basis \(e,X,f\) with unitary \(\dim X=a-2\). Its unipotent radical has horizontal coordinate \(v\in X\), central coordinate \(b\) satisfying \(b+b^Q=h_X(v,v)\), and square \((0,h_X(v,v))\). The binary trace quadratic \(\operatorname{Tr}_{\mathbf F_Q/\mathbf F_2}(k h_X(v,v))\) has nondegenerate polar form, because for \(v\ne0\), \(h_X(v,w)\) ranges over \(\mathbf F_{Q^2}\). A totally singular binary subgroup \(W\) is obtained by taking one full isotropic \(\mathbf F_{Q^2}\)-line from each hyperbolic plane of \(X\). In odd dimension add the trace-zero \(\mathbf F_Q\)-hyperplane in the remaining anisotropic line, after scaling its Hermitian coefficient. Thus \(|W|=Q^{a-2}\) for even \(a\) and \(Q^{a-2}/2\) for odd \(a\). In the preimage \(P\) of \(W\) the nontrivial additive central character extends to a quadratic character. The same cancellation gives the power \(Q|W|/2\). All nontrivial central elements are fused by norm scaling. Every \(g\in U\setminus Z\) has rank two for \(g-I\) over \(\mathbf F_{Q^2}\), whereas nonidentity central elements have rank one. Thus after embedding \(\mathrm{SU}_a(q^j)\) into the larger even symplectic and projective linear groups by the trace form of dimension \(2aj\), the real fraction for the prescribed image class remains \((Q/2-1)/|c^G|\) with \(Q=q^j\). This also checks the absence of noncentral contributions to the earlier unitary signature formula. In these two ambient families the direct constructions above give greater savings in their own chosen involution classes.
