# Adaptive sinc kernel: explicit tail and positivity criterion

2026-11-30. Written mathematical derivation for review; not a Lean certificate, not a proof of Legendre's conjecture.

## External ERH audit

AxiomMath's [preprint](https://hexagonmath.org/2611.01389v1) describes a determinant comparison followed by a one-sided prime-sum estimate and a Landau theorem. The [Lean repository](https://github.com/AxiomMath/erh-totally-real) claims nonvanishing to the right of the critical line for specified Dedekind zeta and Hecke L-functions. Its [external.lean](https://github.com/AxiomMath/erh-totally-real/blob/main/external.lean) declares three literature assumptions: averaged Colmez (Yuan–Zhang), strong Brumer–Stark (Dasgupta–Kakde), and the dyadic specialization of Brumer–Stark over Z (Dasgupta–Kakde–Silliman–Wang, cited preprint version). These are not proved within that development. This audit inspected declarations and reported conclusions, not a full build, literature-adapter correctness, or the complete preprint. No uniform square-interval estimate was extracted. We retain classical RH only where stated; no new axioms imported.

## PGA-L030: uniform adaptive truncation (written proof)

Let n>=2, even k>=4, x=n(n+1), h=log(1+1/n), T>=1, and
\[
C_{n,k}(T)=2\sum_{0<\gamma\le T}\cos(\gamma\log x)\operatorname{sinc}^k(\gamma h/k).
\]
Ordinates count multiplicity. From L001_TRUNCATION.md and Trudgian [Theorem 2](https://arxiv.org/abs/1206.1844), write
\[
N(t)=M(t)+R(t),\quad M(t)=\frac{t}{2\pi}\log\frac{t}{2\pi e},\quad
|R(t)|\le a\log t+b,\quad a=0.35,\ b=9.
\]
Abel summation yields
\[
\sum_{\gamma>T}\gamma^{-k}
=\int_T^\infty t^{-k}M'(t)\,dt-R(T)T^{-k}
+k\int_T^\infty R(t)t^{-k-1}\,dt.
\]
The main integral is
\[
\frac{T^{1-k}}{2\pi}\left(\frac{\log(T/(2\pi))}{k-1}+\frac1{(k-1)^2}\right).
\]
The remaining terms are bounded in absolute value by
\(T^{-k}(2a\log T+2b+a/k)\).
Since \(|\operatorname{sinc}(u)|\le1/|u|\), an explicit tail bound is
\[
B_k(n,T)=2(k/(hT))^k\left[
\frac{T}{2\pi}\left(\frac{\log(T/(2\pi))}{k-1}+\frac1{(k-1)^2}\right)
+2a\log T+2b+a/k\right].
\]
This derivation does not assume RH. It is also valid for k=2, reproducing the relaxed L001 constants exactly. For adaptive
\(k=2\max(2,\lceil\log\log(n+1)\rceil)\), \(T=4k(n+1)\),
use \(h\ge1/(n+1)\) to obtain the factor \(4^{-k}\).
The bracket is \(O(n\log T)\) with an absolute constant because
\(T/(k-1)\le 8(n+1)\), and \(k\ge4\).
As \(4^{-k}\le (\log(n+1))^{-2\log 4}\) and \(\log T=O(\log n)\),
\(B_k(n,T)=o(n)\). No hidden k-dependent constant remains.

## PGA-L028: generalized positivity criterion (RH-CONDITIONAL)

Define \(a_0=h/k\), let \(g\) be the k-fold convolution of
\(u\mapsto(2a_0)^{-1}\mathbf1_{[-a_0,a_0]}(u)\).
It is a nonnegative probability density, positive on (-h,h), zero outside
and at the endpoints. For k>=4 it is C^2; its supremum is at most
\(k/(2h)\), by the convolution L-infinity/L1 inequality.
Define \(f(t)=t^{-1/2}g(\log(t/x))\) for t>0. Its support is
[n^2,(n+1)^2], since xe^{-h}=n^2 and xe^h=(n+1)^2.
Its Mellin transform is
\[
F(s)=x^{s-1/2}
\left(\frac{\sinh((s-1/2)h/k)}{(s-1/2)h/k}\right)^k
\]
with removable singularities filled in continuously. This follows by the
product rule for transforms of convolutions. Under RH, conjugate zeros
pair to give \(\sum_\rho F(\rho)=C_{n,k}(\infty)\).
The classical smoothed von Mangoldt explicit formula, applied to this
compactly supported C^2 function (equivalently integrate the classical
psi formula by parts), gives
\[
\sum_m\Lambda(m) f(m)=F(1)-C_{n,k}(\infty)-\sum_{j\ge1}F(-2j).
\]
All sums of transform values are absolutely convergent; on the zero strip
the transform is O(|Im s|^{-k}) for fixed n,k. The prime side is finite.
The pole contribution
\[
F(1)=\sqrt{x}\left(\frac{\sinh(h/(2k))}{h/(2k)}\right)^k\ge \sqrt{x}>n.
\]
Because g integrates to one and t>=n^2 throughout its support,
\[
0\le \sum_{j\ge1}F(-2j)\le E(n):=n^{-5}/(1-n^{-4}).
\]
Prime-power contamination: even exponents are squares and do not occur
in the open interval. For each integer j>=3, at most one j-th power
occurs: if m^j>n^2, then (m+1)^j-m^j>j m^{j-1}>2n, while the largest
distance between two interior integers is 2n-1. Let U=n^2+2n and
J=floor(log_2 U). Since f(t)<=k/(2hn) on the support and
Lambda(p^j)=log p<=log U/j, the total contamination is at most
\[
D(n,k)=\frac{k\log U}{2hn}\sum_{j=3}^J\frac1j.
\]
An empty sum is zero. This explicit conservative bound is
\(O(k\log n\log\log n)=o(n)\) for adaptive k; it retains the k dependence
rather than assuming fixed-k normalization.

Thus the weighted prime sum P satisfies
\[
P:=\sum_{n^2<p<(n+1)^2}\log(p) f(p)
\ge F(1)-C_{n,k}(T)-B_k(n,T)-E(n)-D(n,k).
\]
A positive right side certifies at least one prime, under RH. For the
adaptive parameters a uniform bound \(C_{n,k}(T)\le(1-\epsilon)n\) with
fixed epsilon>0 would give eventual positivity, since all three
remainders are o(n). An effective threshold and finite checking below it
would still be required. Moreover each prime contributes at most
\(k\log U/(2hn)\); a fixed positive linear margin would force
\(\Omega(n/(k\log n))\) primes per interval, stronger than Legendre.
No such signed margin is proved.

## Remaining research and complexity

Only the auxiliary tail and normalization/contamination obligations are
addressed. Landau's global singularity argument is not itself a
short-interval bound. A useful next result must control the signed sum
uniformly at the square centers; global nonvanishing or an absolute
bound on the tail cannot do this. The cutoff requires
Theta(n log n loglog n) ordinates by the classical zero count, excluding
generation, certification, and arithmetic precision. The bound formula
is constant-size arithmetic except the finite harmonic sum (which may
be upper-bounded by 1+log J). This is not a polynomial-bit-time solver.
No numerical or Lean validation is claimed for this note; it is a
written derivation for independent review.
