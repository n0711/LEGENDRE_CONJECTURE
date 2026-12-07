# PGA-L039: an upper-bound sieve for residual semiprimes in hyperbola strips

2026-12-07. Unconditional written derivation for review. This specializes
classical discrepancy, second-derivative and Selberg upper-bound sieve
methods to the PGA residual graph. No novelty over the analytic-number-theory
literature, effective constants, Lean certificate or proof of Legendre is claimed.

## 1. Statement

Let L=n^2, U=n^2+2n, z=floor(U^(1/3)). As in DISCRETE_SIEVE.md, each
composite surviving the sieve up to z is uniquely pq, with z<p<=n<q,
both factors prime. Write R_z(n;I) for the number of such semiprimes
whose smaller prime factor belongs to I.

We derive the uniform bound
\[
 R_z(n;(P,V])\ll n/(\log n)^2
 \quad(n^{2/3}\le P<V\le\min(2P,n)).
\]
Here and below the asymptotic constants are absolute. Consequently,
\[
 R_z(n)\ll n/\log n
\]
by covering the possible smaller factors with O(log n) intervals.
Moreover, for every fixed C>0,
\[
 R_z(n;(n/(\log n)^C,n])\ll_C
 n\log\log n/(\log n)^2=o(n/\log n).
\]
Thus the smaller-factor band close to n on a logarithmic scale is
negligible relative to the natural prime-count scale n/log n.
The remaining range z<p<=n/(log n)^C is not shown negligible, and
the global big-O bound does not give a sufficient strict comparison
with the number of rough survivors.

## 2. Hyperbola-strip lattice counts

For fixed P,V as above use the integer pairs
\[
 \mathcal A=\{(u,v): P<u\le V,\quad L<uv\le U,\quad u,v\in\mathbb N\}.
\]
Pairs are counted with multiplicity as pairs even if two products
coincide. Here u<=n and v>n. For an integer modulus d and residues
a,b modulo d, the number with u=a mod d and v=b mod d is exactly
\[
 A_{a,b}(d)=\sum_{\substack{P<u\le V\\u\equiv a\pmod d}}
 \left(\left\lfloor\frac{U/u-b}{d}\right\rfloor-
       \left\lfloor\frac{L/u-b}{d}\right\rfloor\right).
\]
For 1<=d<=n^(1/20), we establish, uniformly in both residues,
\[
 A_{a,b}(d)=\frac{2n}{d^2}\log(V/P)+O(n^{2/3}).
\]

Indeed the non-fractional part is (2n/d) sum_{u=a mod d} 1/u.
Comparison with the integral of the decreasing function 1/u, or
partial summation of the residue-class counting error O(1), gives
(2n/d^2)log(V/P)+O(n/(dP)), uniformly including short intervals.

For either X=L or U, consider the fractional parts of
f(t)=(X/(a+dt)-b)/d on the integer t with P<a+dt<=V.
For positive integer frequency r, the phase rf has second derivative
2rXd/(a+dt)^3 comparable to r n^2 d/P^3. There are O(P/d)
terms. The classical van der Corput second-derivative estimate yields
\[
 \left|\sum_t e(rf(t))\right|
 \ll \frac{n\sqrt r}{\sqrt{Pd}}+
       \frac{P^{3/2}}{n\sqrt{rd}}
 \ll \frac{n\sqrt r}{\sqrt{Pd}},
\]
using P<=n and r>=1. A possible bounded endpoint term is absorbed
by the first bound. No primality or independence assumption is involved.
The unnormalized Erdos--Turan discrepancy inequality at frequency
cutoff J>=1 therefore bounds the discrepancy by
\[
 O(P/(dJ)+n\sqrt J/\sqrt{Pd}).
\]
The deviation of the sum of fractional parts from half the number
of terms is at most that discrepancy, by integrating the counting
function on [0,1]. For J=floor(P/(n^(2/3)d^(1/3))) when this
quantity before flooring is >=1, the bound is O(n^(2/3)d^(-2/3)).
If the quantity is below 1, use the trivial fractional-part error
O(P/d+1)=O(n^(2/3)d^(-2/3)+1) instead. These are O(n^(2/3));
the integral comparison error is smaller as P>=n^(2/3).
This proves the claimed lattice estimate for the actual half-open
endpoints, not only an equidistribution heuristic.

## 3. CRT local density

For squarefree d<=n^(1/20), let A_d be the count of pairs in A
with d|uv. The number of pairs of residues modulo a prime ell with
ell|uv is 2ell-1. By CRT,
\[
 A_d=X_0 g(d)+O(d^2 n^{2/3}),\qquad
 X_0=2n\log(V/P),\qquad
 g(d)=\prod_{\ell|d}\frac{2\ell-1}{\ell^2}.
\]
The error uses the crude bound d^2 for the number of allowed residue
pairs. The main term is nonnegative, and X_0<=2n log 2.
In particular 1-g(ell)=(1-1/ell)^2. This is a dimension-two local
density for simultaneously removing small prime factors from u and v.

## 4. Selberg square weights with explicit error accounting

Let R=floor(n^(1/40)), eventually R>=2, and D the set of squarefree
positive integers d<=R. Define the multiplicative function
\[
 h(d)=\prod_{\ell|d}\frac{g(\ell)}{1-g(\ell)},\qquad
 G(R)=\sum_{d\in D}h(d).
\]
Empty products are one. Choose
\[
 \lambda_d=\frac{\mu(d)}{g(d)G(R)}
       \sum_{\substack{r\in D\\d|r}}h(r),\qquad d\in D.
\]
Then lambda_1=1, and
\[
 |\lambda_d|\le h(d)/g(d)
 =\prod_{\ell|d}(1-g(\ell))^{-1}\le d^2.
\]
The first inequality follows by writing r=ds, (d,s)=1, and bounding
the sum by h(d)G(R). The last follows from (1-1/ell)^(-2)<=ell^2.

For completeness the exact main quadratic-form identity is
\[
 \sum_{d,e\in D}\lambda_d\lambda_e g([d,e])
 =\sum_{r\in D}\frac1{h(r)}
       \left(\sum_{\substack{d\in D\\r|d}}\lambda_d g(d)\right)^2
 =1/G(R).
\]
The first equality uses g([d,e])=g(d)g(e)/g((d,e)) and
1/g(m)=sum_{r|m}1/h(r) for squarefree m. Substituting lambda and
using Mobius inversion on the divisor-closed set D gives the inner
sum mu(r)h(r)/G(R), proving the second equality.

Every prime pair counted by R_z(n;(P,V]) has u,v>R for sufficiently
large n, so the divisor sum sum_{d in D,d|uv} lambda_d is exactly
one. Its square is nonnegative on all other pairs. Therefore
\[
 R_z(n;(P,V])
 \le\sum_{(u,v)\in\mathcal A}\left(\sum_{\substack{d\in D\\d|uv}}
       \lambda_d\right)^2
 \le X_0/G(R)+O(R^{10}n^{2/3}).
\]
Indeed [d,e]<=R^2<=n^(1/20), each |lambda_d lambda_e|<=R^4,
each modulus-squared error factor <=R^4, and there are <=R^2
ordered weight pairs. With the chosen R the remainder is O(n^(11/12)).

## 5. Lower bound on the sieve denominator

For y=R^eta with a fixed sufficiently small eta>0, normalize the
positive weights h(r) over divisors of the product of primes <=y.
Their total mass is
\[
 \prod_{\ell\le y}(1+h(\ell))
 =\prod_{\ell\le y}(1-1/\ell)^{-2}\gg(\log y)^2
\]
by Mertens' product theorem. In the normalized finite probability
distribution, the inclusion probability of ell is h(ell)/(1+h(ell))
=g(ell)<=2/ell. Thus
\[
 \mathbb E[\log r]=\sum_{\ell\le y}g(\ell)\log\ell
 \ll \log y,
\]
by the classical Chebyshev estimate and partial summation. Choose
eta so that this is at most (log R)/2 for all sufficiently large R.
Markov's inequality then puts at least half the total mass on r<=R.
All such r are squarefree, so their weights contribute to G(R).
Consequently G(R)>> (log R)^2, and
\[
 R_z(n;(P,V])\ll n/(\log n)^2+n^{11/12}
 \ll n/(\log n)^2.
\]
The uniformity in P,V is inherited from the lattice and sieve estimates.
Covering (n^(2/3),n] by at most O(log n) multiplicative intervals proves
the global bound, and covering (n/(log n)^C,n] by O_C(log log n)
such intervals proves the negligible upper-band estimate in Section 1.

## 6. Verification and implementation boundary

The accompanying regression file was executed locally with pytest:
21 tests passed. It tests exact floor formulas over five finite strips
and eight moduli, CRT densities over ten squarefree moduli, and six
Selberg weight systems with rational arithmetic, checking lambda_1=1,
the coefficient bound, exact main quadratic-form identity, and
nonnegative-square majorization. These are finite algebra and indexing
checks, not a proof of the analytic discrepancy estimates.

The exact pair enumeration for the balanced range P comparable to n
uses O(n) word operations with O(1) additional registers when streamed,
because each u has O(1) candidate cofactors. More generally one dyadic
band in the stated range has O(n) pairs, from the elementary
O(P+n sum_{P<u<=2P}1/u) count. The full rough-factor range has
O(n log n) such lattice pairs; the existing segmented sieve is a
different, generally preferable finite prime-counting algorithm.
A naive exact weight construction/majorant is not asserted faster than
PGA. These are word-operation bounds, not polynomial-time bounds in
the binary input length. No full CI run or new Lean theorem claimed.

## 7. Literature and scope

Classical tools used:
- Graham and Kolesnik, *Van der Corput's Method of Exponential Sums*,
  second-derivative estimate (Cambridge University Press, 1991).
- Erdos--Turan discrepancy inequality; standard unnormalized form.
- Kiran Kedlaya, *Notes on analytic number theory*, Selberg sieve,
  https://kskedlaya.org/ant/chap-selberg.html ; the algebra and
  coefficient/error estimates in this note are given explicitly.
- Mertens' product theorem and Chebyshev's bound.

Relevant contemporary benchmark: Peter J. Campbell, *On the Existence
of Integers with at Most 3 Prime Factors Between Every Pair of
Consecutive Squares*, https://arxiv.org/abs/2603.10356 ;
published DOI 10.1016/j.jnt.2026.07.014. The theorem concerns at most
three prime factors counted with multiplicity. It is not a prime
existence theorem, and does not imply survival past our cube-root
cutoff. The present bound is not asserted to improve that result.

This is an upper bound on the semiprime correction, not a lower bound
on S_z(n). The still unresolved requirement is S_z(n)>R_z(n)
pointwise. In particular it would be incorrect to infer Legendre from
the global O(n/log n) estimate: the expected prime-count scale is
itself n/log n and constants/sign matter. The lower smaller-factor
range needs sharper estimates or another genuinely prime-specific
argument. RH is not needed for this partial result, nor does it
automatically close the remaining gap.
