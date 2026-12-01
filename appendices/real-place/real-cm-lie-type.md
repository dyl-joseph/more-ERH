# Tori and unipotent subgroups

## The assertion

Let \(K\) be a nonabelian finite simple group of Lie type, including the Tits group. Let \(\theta\) be a virtual complex character of \(K\) of degree \(d>0\). Assume that for every \(H\le K\) and every linear character \(\lambda\) of \(H\), the integer \(\langle\theta|_H,\lambda\rangle_H\) is nonnegative. Assume also that \(\theta(t)=d\) whenever the order of \(t\) is a power of two. Then
\[
                  \langle\theta,1_K\rangle_K>0 .
\]
This is a finite-group assertion. Its application to orders of Artin \(L\)-functions uses the usual Heilbronn character. The proof below treats simple groups and their ordinary simply connected fixed-point models.

## Local character arguments

Call an element \(x\) full when \(\theta(x)=d\). On a monomial subgroup the restriction is an ordinary character. Indeed, each irreducible is induced from a linear character of a subgroup, so Frobenius reciprocity makes its multiplicity nonnegative. In particular this holds on finite \(p\)-groups and on abelian-by-cyclic groups. For the latter fact, restrict an irreducible to its normal abelian subgroup, take an occurring weight, and consider its inertia group. The weight extends to the inertia group because the quotient is cyclic (choose a suitable complex root for the value on a lifting generator). The resulting weight-space representation is linear by the cyclic quotient, and induction gives the irreducible. [Ginsberg, Lemma 2.1](https://doi.org/10.1016/j.jalgebra.2010.09.043)

For an ordinary character of degree \(d\), trace \(d\) means the representing matrix is the identity, by equality in the triangle inequality for its eigenvalues. Consequently the full elements of any monomial subgroup form a normal subgroup there. We use three consequences.

1. If \(x\) is full and \(xy=yx\), then \(\theta(xy)=\theta(y)\), by restriction to \(\langle x,y\rangle\).
2. Every odd-order element \(x\) conjugate to \(x^{-1}\) is full. The \(2\)-part \(t\) of an inverting conjugator still inverts \(x\), since its action on \(\langle x\rangle\) has order two. The full element \(t\) is in the ordinary kernel on \(\langle x,t\rangle\), and its commutator with \(x\) generates \(\langle x\rangle\).
3. Suppose a full \(h\) normalizes an additive root group \(X\) and acts there by a scalar different from one in its parameter field. Then \(X=[X,h]\) lies in the ordinary kernel on \(X\langle h\rangle\). If two full involutions have product \(z\), their dihedral subgroup likewise shows that \(z\) is full.

Inflation through a surjection preserves all the hypotheses and the group average. To check local positivity upstairs, take any subgroup and a linear character on it. If the linear character is nontrivial on its intersection with the kernel, averaging there gives zero. Otherwise the inner product equals the corresponding inner product in the image subgroup. We may therefore work with the ordinary simply connected fixed-point group \(G=\mathbf G^F\) surjecting onto \(K\). The small simple derived groups are listed below.

## Averaging over rational tori

Let \(p\) be the defining characteristic. Suppose every element of a Sylow \(p\)-subgroup is full. By conjugacy every unipotent is full. The Jordan decomposition \(g=su=us\), with \(s\) semisimple and \(u\) unipotent, and consequence 1 give \(\theta(g)=\theta(s)\).

Let \(W\) be the absolute Weyl group. For each \(F\)-conjugacy class \(C\) of \(W\), let \(T_C=\mathbf T_C^F\), where \(\mathbf T_C\) represents the corresponding \(G\)-conjugacy class of \(F\)-stable maximal algebraic tori. The index is that of algebraic tori, with multiplicities retained even when two finite point groups coincide. Applying the torus-counting formula to each of the finitely many level sets of \(\theta\) gives
\[
  \frac1{|G|}\sum_{g\in G}\theta(g)
  =\sum_C\frac{|C|}{|W|}\frac1{|T_C|}\sum_{t\in T_C}\theta(t).
\]
Each nonempty level set is conjugation-invariant and membership depends only on the semisimple part, exactly the hypotheses of that formula. This linear extension works for complex values. Every torus average is a nonnegative integer by restriction to an abelian group. A torus that consists entirely of full elements therefore contributes at least \(d|C|/|W|>0\) to the group average. [Niemeyer and Praeger, Theorem 1.3 and Lemma 2.2](https://doi.org/10.1016/j.jalgebra.2010.03.018)

We use the standard root subgroup description: all positive relative root groups together generate a Sylow \(p\)-subgroup \(U\). In a reduced irreducible relative root system the relative Weyl group conjugates every root to a simple root of its length. Fullness passes to conjugates. Thus, once the required root groups are full, the ordinary kernel on \(U\) contains their generated subgroup. These arguments use all positive root groups, including in bad characteristic. For an \(F\)-stable maximal algebraic torus, Lang's theorem on the torus lifts an \(F\)-fixed Weyl group element to the rational normalizer. [Steinberg, chapters 6, 9 and 11](https://doi.org/10.1090/ulect/066), [Malle and Testerman, chapters 23–25](https://doi.org/10.1017/CBO9780511994777.029)

## Split groups

In a simply connected group, the simple coroots form a basis of the cocharacter lattice. Their images \(\alpha^\vee(\mathbb F_q^\times)\) generate the split rational maximal torus. The reflection \(s_\alpha\) inverts its own coroot image. Hence every odd-order element of each factor is full by consequence 2, and its \(2\)-elements are full by hypothesis. Since the entire torus is abelian, all its elements are full.

For odd \(q>3\), in each root \(\mathrm{SL}_2(q)\) or its image, the full diagonal element \(h_\alpha(a)\) acts on \(X_\alpha\) by \(a^2\). Choose \(a^2\ne1\). Consequence 3 gives fullness of every root group. For even \(q\), the Sylow \(p\)-subgroup is already full.

For \(q=3\), any root \(\alpha\) with an odd Cartan pairing \(\langle\alpha,\beta^\vee\rangle\) is inverted on \(X_\alpha\) by \(h_\beta(-1)\). In simply laced irreducible diagrams of rank at least two, take a neighboring simple root. In type \(B_n\) for \(n\ge3\), the middle long node next to the double edge has another long neighbor, and the short end node pairs to \(-1\) with its long neighbor. Every node in \(F_4\) has a single-edge neighbor. In \(G_2\) both off-diagonal pairings are odd. In \(C_n\) the short root groups are inverted by changing one sign in the split symplectic torus. For the long roots the Chevalley commutator formula gives
\[
             [X_{e_1-e_2},X_{e_1+e_2}]=X_{2e_1}.
\]
The coefficient is \(\pm2\), which is invertible in characteristic three. Both groups on the left lie in a common positive Sylow subgroup, where the restriction is genuine. This covers the long root \(2e_1\) and all its conjugates, as well as the rank-two identification \(B_2=C_2\). The group of type \(A_1(3)\) has no nonabelian simple quotient. [Steinberg, chapters 1, 3 and 6](https://doi.org/10.1090/ulect/066)

## Graph twists of types \(D\) and \(E\)

For \({}^2D_n,{}^2E_6,{}^3D_4\), write \(F\) as the \(q\)-power map followed by the pinned diagram symmetry \(\sigma\). In the simply connected group the rational torus in the standard Borel has one factor per orbit \(O\) on simple roots. With \(\alpha\in O\) and \(e=|O|\), this factor is parametrized by
\[
  H_O(a)=\prod_{j=0}^{e-1}(\sigma^j\alpha)^\vee(a^{q^j}),
              \qquad a\in\mathbb F_{q^e}^{\times}.
\]
This follows by imposing \(F\)-fixedness on the simple-coroot coordinates. All roots within an orbit are mutually orthogonal in these diagrams. The commuting reflections \(\prod_{\beta\in O}s_\beta\) give a rational Weyl element inverting the entire factor. Consequence 2 on its odd elements, the hypothesis on \(2\)-elements and abelian restriction make the whole torus full.

Take \(q\) odd, as even \(q\) already gives the Sylow assertion. For a nonsingleton orbit the commuting absolute rank-one groups have a diagonal fixed-point rank-one group given by \(\mathrm{SL}_2(q^e)\) or its image. Its additive root group is forced by the square-scaling argument since \(q^e>3\). For a singleton \(\alpha\), choose a neighboring node \(\beta\). Every node in \(O(\beta)\) neighbors \(\alpha\) and the absolute diagram is simply laced. Therefore \(H_{O(\beta)}(a)\) acts on \(X_\alpha(\mathbb F_q)\) by the inverse of the field norm of \(a\). The norm is surjective, so a scalar \(-1\) is available, including for \(q=3\). The relative systems are \(B_{n-1},F_4,G_2\), respectively, and are reduced. This proves fullness of \(U\). [Steinberg, chapter 11, construction of twisted root groups](https://doi.org/10.1090/ulect/066)

## Unitary groups

Work in \(\mathrm{SU}_n(q)\), \(n\ge3\). For an orthonormal basis, the rational points of the diagonal maximal algebraic torus are all determinant-one diagonal matrices with norm-one entries in \(\mathbb F_{q^2}\). They are generated by two-coordinate factors \(\operatorname{diag}(a,a^{-1})\). Each factor is inverted by the determinant-one unitary matrix with block \(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). Consequence 2 and abelian restriction give a full rational maximal torus.

Suppose \(q\) is odd. The disjoint two-node simple orbits give root groups in a diagonal \(\mathrm{SL}_2(q^2)\). A Weyl representative in this rank-one group inverts its split torus. Thus that split torus is full by consequence 2 and the hypothesis on 2-elements. An element with nonidentity square now forces its additive root group by consequence 3. The remaining rank-one computations occur on a hyperbolic plane or on a unitary three-space. In an isotropic basis for the three-space, the upper unipotent group can be written
\[
 u(a,b)=\begin{pmatrix}1&-\bar a&b\\0&1&a\\0&0&1\end{pmatrix},
 \qquad b+\bar b=-a\bar a,\qquad
 \bar a=a^q.
\]
The unitary involution \(\operatorname{diag}(-1,1,-1)\) inverts \(u(a,-a\bar a/2)\). These elements have odd order and hence are full. Their first coordinates run through the entire quotient by the center. Their commutators give the central parameters \(\bar a'a-\bar a a'\), which run through the trace-zero line as \(a,a'\) vary. The entire unipotent group is consequently full, using the ordinary character on this \(p\)-group. A fixed-root \(\mathrm{SU}_2(q)\) on a hyperbolic plane fits in such a three-space by adjoining a nonisotropic perpendicular line. Its upper root subgroup is the center just computed. In odd dimension the adjacent two-node orbit is the three-dimensional case itself, including the doubled relative root subgroup. Conjugation covers the other positive relative root subgroups of the same types. This treats the nonreduced system \(BC_m\) as well as the reduced case. Even \(q\) needs only the torus argument. [Steinberg, chapter 11, unitary case](https://doi.org/10.1090/ulect/066)

## Suzuki and Ree groups

For \({}^2B_2,{}^2F_4,{}^2G_2\), the absolute Weyl group contains scalar \(-I\). For every \(F\)-stable maximal algebraic torus this element of its Weyl group is \(F\)-fixed and has a rational normalizer lift by Lang's theorem. Every semisimple element belongs to a rational maximal torus. Consequence 2 therefore makes its odd part full, and its \(2\)-part is full by hypothesis. Its commuting factors make the element full. For the characteristic-two families the unipotents are already full. Thus every element is full in those fixed-point groups.

For \({}^2G_2(q)\), write \(q=3^{2m+1}\ge27\) and \(r=3^{m+1}\). In the standard Sylow subgroup \(U=\{x(t,u,v):t,u,v\in\mathbb F_q\}\), the first coordinate is additive and \(x(0,u,v)\) is an additive subgroup. The rational Borel torus acts by
\[
 h(w)x(t,u,v)h(w)^{-1}
     =x(w^{2-r}t,w^{r-1}u,wv),\qquad w\in\mathbb F_q^\times .
\]
The two axes of \(x(0,u,v)\) are each scaled nontrivially by a generator of this full torus since \(0<r-1<q-1\). Consequence 3 gives fullness of both axes. The involution \(h(-1)\) acts as \(-1\) on the first-coordinate quotient. For \(y=x(t,0,0)\), the product \(h(-1)h(-1)^y\) lies in \(U\), is full by dihedral restriction, and projects to \(2t\) up to sign. These products and the two full axes generate \(U\). Genuine restriction to \(U\) gives fullness of all its elements. The Jordan decomposition now gives \(\theta(g)=d\) throughout the group. [Brough and Schwabrow, §2, displayed Sylow multiplication and torus conjugation laws](https://doi.org/10.1016/j.jalgebra.2017.09.001)

## Small derived groups

The simple group \(B_2(2)'\cong A_6\cong\mathrm{PSL}_2(9)\) is covered in the split family. Likewise \(G_2(2)'\cong\mathrm{PSU}_3(3)\) and \({}^2G_2(3)'\cong\mathrm{PSL}_2(8)\) have already been covered. The low-parameter solvable groups introduce no simple case. [Hiss, Husen and Magaard, chapter 5, Tables 1–2](https://doi.org/10.1090/memo/1104)

For the Tits group \({}^2F_4(2)'\), the ATLAS list has odd orders \(1,3,5,13\), with single classes of orders \(3\) and \(5\). They are real. The Sylow \(13\)-subgroup is cyclic of order \(13\), and its twelve generators fall in two classes. Fusion between its generators is controlled by its normalizer, so the image of the normalizer in \(\operatorname{Aut}(C_{13})\) has order six and contains inversion. Every odd element is therefore full. Every element is the product of its commuting odd and \(2\)-parts, and both are full. This completes the proof. [ATLAS, Tits group, order and conjugacy-class table](https://brauer.maths.qmul.ac.uk/Atlas/v3/group/TF42/)
