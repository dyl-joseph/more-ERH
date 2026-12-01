# A fixed quadratic Hecke detector for even-characteristic symplectic groups

Suppose (L/k) is a finite Galois extension of number fields with group (G=operatorname{Sp}(2m,mathbf F_{2^a})). Fix one nonidentity symplectic transvection (u); set (K=L^{langle u
angle}) and let (epsilon) be the nontrivial character of (L/K). Then (zeta_L/zeta_k) and (L_K(s,epsilon)) have exactly the same zero set in the open critical strip, with potentially different multiplicities. At every point (
ho) in the strip unconditionally,
[
 left(sum_{chi
e 1}|operatorname{ord}_
ho L_k(s,chi)|^2
ight)^{1/2}
 le 2(m+1)operatorname{ord}_
ho L_K(s,epsilon).
]
Thus the one fixed quadratic factor detects every zero or pole of every nontrivial Artin factor, without assuming Artin holomorphy. The degree of its base over (k) is (|G|/2).

Let (	heta) be the Heilbronn virtual character at (
ho), (d=	heta(1)), and (b=operatorname{ord}_
ho L_K(s,epsilon)). On any abelian or dihedral subgroup it is genuine (all irreducibles are induced from linear characters). Write (r(g)) for the codimension of the fixed vectors in the cyclic restriction. Hence (r(u)=b). Every nonidentity symplectic transvection is conjugate to (u): the group is transitive on nonzero vectors and every nonzero scalar in (mathbf F_{2^a}) is a square.

For any involution (g=1+N), (N^2=0). Its symplectic relation shows (U=operatorname{im}N) is totally isotropic: insert (Ny) into (langle Nx,y
angle+langle x,Ny
angle+langle Nx,Ny
angle=0). Consequently (N) is self-adjoint and (ker N=U^perp). In a basis of (U), write (N=UMU^*), with (U^*) denoting the adjoint row of pairings against that basis. The coefficient matrix (M) is symmetric and invertible, of size (r=dim Ule m).

A symmetric nondegenerate form in characteristic two is the orthogonal sum of some diagonal lines and a possibly empty nondegenerate alternating part, by successively splitting off any line of nonzero self-pairing until the remainder is alternating. An alternating part of dimension (s>0) is isometric to the sum-zero hyperplane with the dot product in dimension (s+1): the form there is alternating because (sum x_i^2=(sum x_i)^2), and it is nondegenerate because (s) is even and the all-ones line is not in that hyperplane. This realizes the alternating block as a sum of (s+1) symmetric rank-one outer products. The diagonal part takes one rank-one term per line; scalars have square roots. After transporting by congruence, (M) is the sum of at most (r+1) symmetric rank-one terms. The resulting transvections all have directions in (U), so they commute and their product is (1+N) (all cross-compositions vanish). They lie in an elementary abelian subgroup. Genuine rank subadditivity there gives (r(g)le (m+1)b).

By [Gow, *Products of two involutions in classical groups of characteristic 2*](https://doi.org/10.1016/0021-8693(81)90198-8), an arbitrary element of (G) is a product of two involutions. Their subgroup is dihedral, so (r(g)le 2(m+1)b). This property also makes every element conjugate to its inverse, thus (	heta(g)) is real. Cyclic positivity and the rank bound imply (0le d-	heta(g)le4(m+1)b). Subtract the constant (d-2(m+1)b); the remaining class function has uniform modulus (le2(m+1)b), and thus the stated bound follows by character orthogonality.

The order of (zeta_L/zeta_k) at any point is (d-|G|^{-1}sum_{gin G}	heta(g)), the average of nonnegative deficits. If this vanishes then the deficit at (u) vanishes, so (b=0). Conversely if (b=0), the rank bounds force constant (	heta) and hence zero order for the quotient. The quotient is entire by Brauer's Galois zeta divisibility. No statement on the location of the detector's zeros is supplied. A stronger family would replace this quadratic transvection detector by one fixed odd-order Hecke factor without losing the all-height equivalence.

## One fixed odd-order detector when the prime divides \(q-1\)

Write \(q=2^a\), choose an odd prime \(\ell\mid q-1\), and fix \(t\) of order \(\ell\) in the split torus of the \(\operatorname{SL}_2(q)\) on one hyperbolic plane. It acts as the identity on its orthogonal complement. For any fixed nontrivial character \(\xi\) of \(\langle t\rangle\), **the same exact zero-support equivalence holds for \(L_{L^{\langle t\rangle}}(s,\xi)\)**, with the simultaneous bound
\[
 \left(\sum_{\chi\ne1}|\operatorname{ord}_\rho L_k(s,\chi)|^2\right)^{1/2}
 \le (m+1)\frac{\ell q}{q-1}\operatorname{ord}_\rho L_{L^{\langle t\rangle}}(s,\xi).
\]
In particular \(\ell=3\) works for every \(q=4^a\), with coefficient at most \(4(m+1)\).

Indeed, the plane Borel is \(B=(\mathbf F_q,+)\rtimes\mathbf F_q^\times\), acting by the squares of the torus scalars on the translations. Its irreducibles are linear characters from the torus and a single induced character \(\pi\) of degree \(q-1\), induced from a nontrivial character of the translation subgroup. Conjugation acts freely and transitively on the \(q-1\) nontrivial translation characters, because scalar multiplication is transitive on the nonzero additive trace parameters; this also verifies the full character list by the degree-squared sum. Thus this Borel is monomial and the restricted virtual character \(\theta\) is genuine. If \(z\) is the multiplicity of \(\pi\), the nontrivial involution character at a nonidentity translation \(u\) occurs exactly \(qz/2\) times: among the \(q-1\) nontrivial translation characters, precisely \(q/2\) take value \(-1\) at \(u\). Every character of \(\langle t\rangle\), including \(\xi\), occurs \((q-1)/\ell\) times in \(\pi\), since on the induced basis each nonidentity torus element fixes no translation character and its trace is zero. Hence, with \(b_\xi=\operatorname{ord}_\rho L_{L^{\langle t\rangle}}(s,\xi)\), one has \(qz/2=b\le\ell q\,b_\xi/[2(q-1)]\). Apply the quadratic bound. If the relative zeta order vanishes, the nonnegative deficit at \(t\) is zero, so every nontrivial cyclic character there has multiplicity zero, including \(\xi\). The bound gives the converse. No assumption is needed about the ground-field embedding, and no zero location is asserted.
