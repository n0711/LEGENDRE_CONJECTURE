# PGA-L040: divisor-split hyperbola sieve with leading constant

2026-12-07. Unconditional written derivation for review. Improves the
specific upper-bound calculation in L039; no claim of literature novelty,
formal verification, or a proof of Legendre's conjecture.

## 1. Statement

Let L=n^2, U=n^2+2n, z=floor(U^(1/3)). Retain the hyperbola-strip
notation of L039. Fix 0<alpha<1/6 and set R=floor(n^alpha).
Uniformly in n^(2/3)<=P<V<=min(2P,n), the number of prime pairs in
the strip satisfies
\[
 R_z(n;(P,V])\le
 \left(\frac{4}{\alpha^2}+O_\alpha(1/\log n)\right)
 \frac{n\log(V/P)}{\log^2 n}
 +O_\alpha(n^{1-\delta_\alpha})
\]
for some delta_alpha>0. Summing dyadic factor bands gives
\[
 \limsup_{n\to\infty}\frac{R_z(n)\log n}{n}\le48.
\]
This numerical coefficient is an asymptotic upper bound, not a
finite explicit threshold or an estimate of the actual leading constant.
In particular it is far too large to imply prime positivity.

## 2. Split the divisibility condition rather than enumerating residues

For squarefree d, the identity
\[
 \mathbf1_{d\mid uv}=
 \prod_{p\mid d}(\mathbf1_{p\mid u}+\mathbf1_{p\mid v}
                    -\mathbf1_{p\mid u}\mathbf1_{p\mid v})
 =\sum_{[a,b]=d}(-1)^{\omega((a,b))}
       \mathbf1_{a\mid u}\mathbf1_{b\mid v}
\]
has exactly 3^omega(d) terms, with a,b positive divisors of d.
For each such a,b, the number of strip pairs satisfying these
divisibilities is
\[
 C(a,b)=\sum_{\substack{P<u\le V\\a\mid u}}
    \bigl(\lfloor U/(bu)\rfloor-\lfloor L/(bu)\rfloor\bigr).
\]
Its non-fractional part is
\[
 \frac{2n}{ab}\log(V/P)+O(n/(bP)).
\]
Indeed the reciprocal sum over multiples of a is
(1/a)log(V/P)+O(1/P), by integral comparison.

For X=L or U and u=at, the phase at integer frequency r>=1
is rX/(ab t); its second derivative is comparable to
r n^2 a^2/(bP^3). There are O(P/a) terms since a<=d<=n^(1/3).
The standard van der Corput second-derivative estimate yields
\[
 |S_r|\ll\frac{n\sqrt r}{\sqrt{bP}}
              +\frac{\sqrt b P^{3/2}}{a n\sqrt r}.
\]
The Erdős–Turán discrepancy bound, followed by integration of
the distribution function to estimate fractional-part sums, gives
\[
 O\left(\frac{P}{aJ}+
 \frac{n\sqrt J}{\sqrt{bP}}+
 \frac{\sqrt b P^{3/2}}{a n}\right).
\]
Use J=floor(P b^(1/3)/(n^(2/3)a^(2/3))) when the quantity being
rounded is at least one. The first two terms are then
O(n^(2/3)/(ab)^(1/3)). If the quantity is less than one, the
trivial fractional-part error O(P/a+1) is bounded by the same
expression plus O(1). The third term is O(n^(2/3)) since b<=d<=n^(1/3),
a>=1 and P<=n. The non-fractional error is smaller.
Consequently
\[
 C(a,b)=\frac{2n}{ab}\log(V/P)+O(n^{2/3})
\]
uniformly for the stated ranges. This proof includes both endpoints,
and requires no independence or primality hypothesis.

Summing the signed divisor-split identity, the main factor is
\[
 \sum_{[a,b]=d}\frac{(-1)^{\omega((a,b))}}{ab}
 =\prod_{p\mid d}(2/p-1/p^2)=g(d).
\]
Thus with X0=2n log(V/P),
\[
 A_d=X_0g(d)+O(3^{\omega(d)}n^{2/3}),\qquad d\le n^{1/3}
\]
for squarefree d. This replaces the earlier crude d^2 error factor.

## 3. Selberg weights and improved cutoff

Use the same weights and exact quadratic form as L039:
h(d)=product_{p|d}(g(p)/(1-g(p))) on squarefree d, zero otherwise;
G(R)=sum_{d<=R} h(d).
The coefficients lambda_d satisfy lambda_1=1 and
\[
 |\lambda_d|\le\prod_{p\mid d}(1-1/p)^{-2}
 \ll (\log(2R))^2
\]
by Mertens' product theorem. Each prime pair contributes one to
the squared divisor-sum majorant, since both coordinates exceed R.
The error on expanding the square is bounded by
\[
 O\left(n^{2/3}\log^4(2R)
        \sum_{d,e\le R}3^{\omega([d,e])}\right).
\]
For every fixed eta>0, 3^omega(m)<<_eta m^eta, by separating the
finitely many primes less than 3^(1/eta). Since [d,e]<=R^2,
the error is O_eta(n^(2/3)R^(2+2eta)log^4(2R)).
For fixed alpha<1/6, choose eta>0 so that
2/3+(2+2eta)alpha<1, and absorb the logarithms in a smaller
positive saving delta_alpha. Also R^2<=n^(1/3).
It follows that the sieve majorant is X0/G(R)+O_alpha(n^(1-delta_alpha)).

## 4. Evaluate the denominator and sum the bands

At a prime p, h(p)=(2p-1)/(p-1)^2=2/p+O(p^-2).
Let c be the multiplicative sequence defined by the Euler factors
\[
 \sum_{j\ge0}c(p^j)t^j=(1+h(p)t)(1-t/p)^2.
\]
Then h=c*(tau/id), where tau(m) is the divisor count and id(m)=m.
Indeed the local power series for tau/id is (1-t/p)^(-2).
The coefficients at p, p^2, p^3 are O(p^-2), O(p^-2), O(p^-3)
respectively, and higher coefficients vanish. Hence for any
fixed 0<sigma<1/2, sum_m |c(m)|m^sigma<infinity by the absolute
Euler product. Moreover
\[
 \sum_m c(m)=\prod_p(1+h(p))(1-1/p)^2=1.
\]
Elementary harmonic summation gives
sum_{m<=x}tau(m)/m = (1/2)log^2 x+O(log(2x)):
expand tau as a divisor sum and use the harmonic estimate followed
by integral comparison for sum_{a<=x} log(x/a)/a.
Convolving with c gives
\[
 G(R)=\tfrac12\log^2 R+O(\log(2R)).
\]
The tail and the first two logarithmic moments of c are controlled
by its absolute weighted summability. Substitution proves the
claimed per-band bound.

For the total residual count cover (n^(2/3),n] by adjacent bands
with ratios at most two. The smaller factor p>z is indeed
>n^(2/3). The sum of log(V/P) across these bands is
(1/3)log n. The number of bands is O(log n), so the total power-saving
remainder is o(n/log n). For every fixed alpha<1/6 the resulting
limsup is at most 4/(3alpha^2). Taking the infimum over these fixed
alpha gives 48; no interchange with a varying alpha is needed.

## 5. Why this does not yield Legendre

The standard dimension-one lower linear sieve applied to the
2n consecutive integers has counting remainders bounded by one
per modulus. The usual absolute-error budget supports a level
D=n^(1-epsilon), for fixed epsilon>0. Its lower-bound function
f(s) vanishes for s<=2, where s=log D/log z. At z~n^(2/3),
s tends to (3/2)(1-epsilon)<2. Therefore that lower-bound main
term is zero; it cannot provide the positive lower bound on
S_z required to compare against R_z. Merely strengthening the
semiprime upper bound is not enough. This limitation of the
standard sieve does not rule out more refined prime-specific methods.
See Terry Tao, 'The linear sieve and Chen's theorem', 2015,
https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/comment-page-1/
and the classical second-derivative and discrepancy estimates
used in L039.

There is also an exact parity identity: if T_z is the sum of
Liouville's lambda over the rough survivors, then
S(n)=(S_z(n)-T_z(n))/2, because the only surviving integers are
primes or products of two distinct primes. Obtaining the strict
inequality T_z<S_z is equivalent to Legendre, not a new proof.
It clarifies why an arithmetic estimate distinguishing odd from even
numbers of prime factors is needed by this route.

## 6. Verification and limits

The companion test file was executed locally via pytest; all 36
parameterized tests passed. They verify the exact divisor-split
identity and local density on finite strips, and the Euler-factor
convolution using rational arithmetic. They do not verify van der
Corput asymptotics, the limiting coefficient, the sieve parity
barrier, or the universal conjecture. The branch CI has not yet
been checked for this commit. No new Lean certification or independent
proof review is claimed.

The split identity has 3^omega(d) terms; direct evaluation of
C(a,b) visits O(P/a+1) integer arguments and uses constant many
additional registers. Computing this majorant is an analytic
bounding technique, not an asserted improvement to PGA's exact
finite prime-counting implementation. These counts are word-operation
bounds, not polynomial-time bounds in log n.

Research decision: do not report a breakthrough on Legendre.
A stronger upper-bound sieve and explicit asymptotic coefficient
are genuine partial progress, but the missing positive prime-specific
lower bound is still the core mathematical problem.
