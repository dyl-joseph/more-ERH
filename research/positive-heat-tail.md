# Effective high-ordinate zeros for positive heat, not for the original L-function

Let (F(w)=P(w)Q^wprod_jGamma(kappa_j w+eta_j)L(1/2+w)) be a fixed entire completion, real on the real axis, with (F(-w)=pm F(w)), (Q>0), (kappa_j,eta_j>0), and (alpha=sum_jkappa_j>0). Here (P) is a fixed real polynomial, (L) has an absolutely convergent Dirichlet series on (Re s>1) with first coefficient 1, and (L(sigma+iT)) has an effective polynomial bound on (1/2lesigmale5/2) away from bounded (T). Assume the initial centered zeros satisfy (|Re w|leDelta). These hypotheses include a fixed pole-removed Dedekind zeta completion and the level-23 Hecke completion. Use the **unscaled** height (T=Im s), and let (F_lambda) be the heat deformation multiplying its centered Fourier kernel by (e^{lambda u^2}). Dobner's convention uses twice the height and time (4lambda).

**Claim.** Given (0<lambda_{max}le1), there is an effective field-dependent constant (C) such that all zeros of (F_lambda) at (Tgeexp(C/lambda)), (0<lambdalelambda_{max}), are on the axis (Re w=0) and simple. The corresponding negative-height statement follows by symmetry. This is a positive-time tail, not a bound on the zeros at (lambda=0).

**Gaussian heat transform.** In our convention (F_lambda(w)=(4pilambda)^{-1/2}int_{mathbb R} e^{-v^2/(4lambda)}F(w+v),dv). This follows by the Gaussian integral and interchange with the rapidly decaying Fourier kernel (for these completions see [Dobner, §2 and Theorem 3](https://arxiv.org/abs/2005.05142)). Write (w=a+iT), make the real substitution (x=v+a), and set
[
 I(a)=int_0^infty e^{-(x-a)^2/(4lambda)}F(x+iT),dx .
]
For real (a), the complementary half equals (pmoverline{I(-a)}) by reality and the centered functional equation. The auxiliary (I(a)) is holomorphic also for complex (a).

**Uniform asymptotic.** Let (B=log Q+sum_jkappa_jlog(ikappa_j T)), so (b=Re B=alphalog T+O(1)) and (Im B) is constant. Write (G_T=P(iT)Q^{iT}prod_jGamma(kappa_j iT+eta_j)
e0) at large (T). For (|Re a|leDelta+1), (|Im a|lesqrtlambda), one has
[
 I(a)=G_Tsqrt{4pilambda}exp(aB+lambda B^2)(1+R(a)),qquad
 |R(a)|ll (log T)^2/T+exp(-clambda b)+T^{-2},
]
provided (lambda b) exceeds a sufficiently large effective constant. Here (c>0) and all implied constants can be chosen for the fixed completion, (Delta) and (lambda_{max}). Details:

1. In (0le xle Mlog T), fixed large (M), integrate the right-half-plane digamma asymptotic in the real direction and use the polynomial ratio to get (F(x+iT)/G_T=e^{xB}(1+O((1+x)^2/T))L(1/2+x+iT)). See [DLMF §5.11](https://dlmf.nist.gov/5.11). For (xge2), absolute convergence gives (L(1/2+x+iT)-1=O(2^{-x})). The ratio of the absolute Gaussian envelope integral to the complex Gaussian main term is at most (exp((Im a)^2/(4lambda)+lambda(Im B)^2+|Im a,Im B|)=O(1)). The weight on that envelope, divided by its mass, has mean (Re a+2lambda b) and variance (2lambda). Consequently the relative (2^{-x}) error is (O(exp(-2log(2)lambda b))).
2. For (0le xle2), use the polynomial upper bound (T^{B_0}) and a Gaussian left-tail bound. The mean is (Re a+2lambda b); taking (lambda b) large guarantees that the distance from 2 to the mean is at least (lambda b). The relative error is bounded by (O(T^{B_0}e^{-lambda b^2/4})), which is (O(T^{-2})) once (lambda b) exceeds a suitable constant. The extension of the pure Gaussian to (x<0) is controlled by the same left tail without (T^{B_0}).
3. For (xge Mlog T), integrated digamma bounds give the absolute ratio of the gamma and conductor terms ( leexp(alpha xlog(T+x+C_1)+C_2 x)); the fixed polynomial ratio costs at most (C_3(1+x/T)^{deg P}). As (log(T+x+C_1)lelog T+O(1)+(x+C_1)/T), choose (M) large enough in terms of (lambda_{max}) and take (T) large. The Gaussian dominates these by a bound (C_4e^{-x^2/(16lambda)}). Both this tail and the corresponding main-term tail are (O(T^{-2})) relative to the stated leading term, whose modulus apart from (G_Tsqrt{4pilambda}) is at least (T^{-O(1)}).

**Zero exclusion.** Take (C) sufficiently large so the displayed relative error has supremum at most (1/4). Cauchy's derivative estimate on disks of radius (sqrtlambda/2) about real (|a|leDelta) gives an error in (partial_alog I(a)) of (O(lambda^{-1/2})=O(sqrt b)), since (1/lambdall b) in this range. The ratio of the two half-integral moduli therefore satisfies
[
 rac{d}{da}log |I(a)/I(-a)|=2b+O(sqrt b)>0 .
]
The ratio is one at (a=0). Cancellation between the two halves is impossible for (a
e0). At an axis zero the strictly nonzero derivative of the modulus difference also implies that the derivative of the total in the real direction cannot vanish, so the zero is simple. Finally de Bruijn strip contraction keeps all positive-heat zeros in (|a|leDelta). This finishes the tail estimate.

This is a transfer of the leading-term mechanism in [Polymath15, Proposition 9.1 and Theorem 1.5](https://arxiv.org/abs/1904.12438), proved directly for these fixed self-dual completions. No priority claim. It does not rule out escape to heights (Tgg exp(C/lambda)) while (lambdadownarrow0). To improve a concrete level-23 Newman upper bound, constants in the tail estimate would have to be made numerically small, and a moving barrier would need to connect the finite height-500 initial certificate to that tail throughout the relevant heat interval.

**Axis spacing and quantization.** At (a=0), integration by parts also gives
[
 partial_T I(0)=i,partial_a I(0)-iF(iT).
]
The ratio (F(iT)/I(0)) is (O(lambda^{-1/2}T^{B_0}e^{-lambda b^2+O(1)})=O(T^{-1})) after increasing (C), because (lambda^{-1/2}llsqrt b). Hence a continuous phase of (I(0)) is strictly increasing, with derivative (b+O(sqrt b)). At fixed positive time its phase satisfies
[
 arg I(0)=arg G_T+2lambda bIm B+O((log T)^2/T+e^{-clambda b})
]
on a consistently chosen branch. The axis zeros are the crossings of half-integer multiples of (pi) for the even sign and integer multiples for the odd sign. The model phase (arg G_T+2lambda bIm B) also has derivative (b+O(1/T)) by Stirling. This gives a one-to-one match at sufficiently high ordinate to the model crossings for fixed (lambda>0), and an error in the positions of (O((log T)/T+e^{-clambda b}/log T)). The error need not tend to zero as a fraction of the gap when (lambdalog T) is merely bounded.

For the level-23 example at (T=500,lambda=9/128) (the unscaled contraction time associated to the separate (7/8) initial strip), the approximate positive peak at (a=0) is only (2lambdalog(sqrt{23},T/(2pi))approx0.84). Thus its corresponding (Re s) is about (1.34), and is smaller at the negative boundary (a=-3/8). An argument keeping only the Dirichlet leading term on the entire half strip cannot yet be obtained at those parameters by the absolute tail estimates above. Bridging this gap needs a better finite vertical continuation or non-absolute arithmetic control (and the quoted initial strip is a separate input).
