# PGA-L033: wide-support adaptive kernel and sharper exceptional-set bound

2026-12-01. RH-CONDITIONAL for prime and signed zero conclusions. Written
proof for review, not Lean-certified, not a proof of Legendre's conjecture.
This modifies the kernel, not the estimate for the original L032 kernel.

## 1. Source correction: additive Selberg estimate

The scanned Saffari–Vaughan (1977), equation (6.20), printed p.24,
actually shows H^2 X, not H X. The stronger estimate needed in L032
and below follows from their equations (6.4), p.20, and (6.21), p.25.
See https://www.numdam.org/article/AIF_1977__27_2_1_0.pdf.
For X>=4 and 1<=H<=X/6, under RH, put
\(J(X,H)=\int_X^{2X}|\vartheta(t+H)-\vartheta(t)-H|^2\,dt\).
Equation (6.21) gives
\[
J(X,H)\ll {X\over H}
\int_{H/(3X)}^{3H/X}\int_X^{3X}
|\vartheta(t+\eta t)-\vartheta(t)-\eta t|^2\,dt\,d\eta .
\]
Apply (6.4) on [X,2X] and [2X,4X], with 0<eta<=1.
The inner integral is
\(O(\eta X^2\log^2(2/\eta))\), hence uniformly
\(O(HX\log^2(6X/H))\) in the displayed eta range.
The outer interval has length O(H/X), so
\[
J(X,H)\ll HX\log^2(6X/H).
\]
Since H<=X/6, replacing 6 by 2 inside the logarithm changes only an
absolute constant. This is an independent deduction from the displayed
source equations, not a literal transcription of (6.20). The H used in
L032 satisfies the narrower range for sufficiently large N.

## 2. Kernel construction (unconditional)

Set \(x=n(n+1), h=\log(1+1/n)\), n>=2, and
\(k=2\max(2,\lceil\log\log(n+1)\rceil)\).
Let \(b_a(u)=(2a)^{-1}\mathbf1_{[-a,a]}(u)\) for a>0.
Instead of convolving k boxes of width parameter h/k, define
\[
g=b_{h/3}*b_{h/3}*(b_{h/(3k)})^{*k}.
\]
It is an even nonnegative probability density supported on [-h,h],
positive inside, vanishing at the endpoints, and at least C^2
(the convolution of k+2 interval densities is a piecewise polynomial
spline of degree k+1 with at least k continuous derivatives).
The first two boxes give the triangular density
\[
q(u)=\frac{(2h/3-|u|)_+}{4h^2/9}.
\]
The remaining convolution has mass one supported in [-h/3,h/3].
If |u|<=h/6 then |u-v|<=h/2 throughout that support, so
q(u-v)>=3/(8h). Consequently
\[
g(u)\ge 3/(8h)\quad(|u|\le h/6),\qquad
\|g\|_\infty\le 3/(2h).
\]
These constants are independent of k. The central width is order h,
rather than h/sqrt(k).

Define \(f(t)=t^{-1/2}g(\log(t/x))\).
Its support is [n^2,(n+1)^2]; its Mellin transform is
\[
F(s)=x^{s-1/2}
\left(\frac{\sinh((s-1/2)h/3)}{(s-1/2)h/3}\right)^2
\left(\frac{\sinh((s-1/2)h/(3k))}{(s-1/2)h/(3k)}\right)^k .
\]
Singularities in the fractions are removable. Under RH the zero sum is
\[
C^*_{n,k}(T)=2\sum_{0<\gamma\le T}\cos(\gamma\log x)
\operatorname{sinc}^2(\gamma h/3)
\operatorname{sinc}^k(\gamma h/(3k)).
\]
Both powers are even. No assumption of independence of zero phases occurs.

## 3. Uniform tail (unconditional)

Choose T=12k(n+1). The broad sinc-squared factor has absolute value
at most one. Repeating the Abel-summation bound of L030 with k/h
replaced by 3k/h gives
\[
B^*(n,T)=2\left(\frac{3k}{hT}\right)^k
\left[\frac{T}{2\pi}\left(\frac{\log(T/(2\pi))}{k-1}
+\frac{1}{(k-1)^2}\right)+0.7\log T+18+\frac{0.35}{k}\right].
\]
This bounds |C^*(infinity)-C^*(T)|. Since h>=1/(n+1),
the prefactor base is <=1/4 and the bracket is O(n log T) uniformly.
Therefore B*=O(n log T 4^(-k))=o(n).
The complete zero count at T is Theta(n log n loglog n), as for L030.
This increases the cutoff by a constant factor of three but does not
change asymptotic ordinate-processing cost. Generation, completeness
and certified precision remain separate costs.

## 4. Prime positivity (RH-CONDITIONAL)

The smoothed explicit formula is as in L028, now for F above:
\[
P_n=F(1)-C^*_{n,k}(\infty)-E_{\rm actual}-D_{\rm actual}.
\]
Here P_n is the weighted sum over primes, E_actual is the sum over
trivial-zero transforms and D_actual the weighted prime-power sum.
Both remainders are nonnegative. By support and mass one,
n<=F(1)<=n+1 (indeed F(1)>=sqrt(x) by evenness).
The previous trivial-zero bound \(E(n)=n^{-5}/(1-n^{-4})\) still holds.
Using \(\sup f\le 3/(2hn)\) instead of k/(2hn) and the at-most-one
power per exponent argument of L028 gives the sharper uniform bound
\[
D^*(n)=\frac{3\log(n^2+2n)}{2hn}
\sum_{j=3}^{\lfloor\log_2(n^2+2n)\rfloor}1/j
=O(\log n\log\log n)=o(n).
\]
The sum is zero when empty. Even powers are squares and contribute zero.
A positive lower bound F(1)-C^*(T)-B^*-E-D^* certifies an interior prime.

## 5. PGA-L033: exceptional margin (RH-CONDITIONAL)

For integer N sufficiently large, put H=N/32, independent of k.
For every N<=n<2N the interval [x_n-H,x_n+H] is strictly inside the
square interval, and for t therein
\[
|\log(t/x_n)|\le H/n^2\le 1/(32N)\le h/6.
\]
Thus f(t)>=3/(8h(n+1))>=3/16, using h(n+1)<=2.
If some y in [x_n-H,x_n] has theta(y+H)-theta(y)>=H/2,
then P_n>=3H/32>=3n/2048. Conversely if P_n<3n/2048,
the integrand of J is >=H^2/4 throughout that length-H
interval of starting points. These intervals are disjoint across n and
contained in [N^2,4N^2]. Apply the estimate of Section 1 with X=N^2
and X=2N^2. The count M of deficient weighted sums satisfies
\[
MH^3/4\ll H N^2\log^2(12N^2/H),
\qquad M\ll\log^2 N.
\]
Outside this set, nonnegativity of the other explicit-formula terms implies
\[
C^*(T)\le n+1-3n/2048+B^*(n,T)
\le (1-1/2048)n
\]
for sufficiently large n, because B*=o(n). Hence
\[
\#\{N\le n<2N:C^*_{n,k(n)}(12k(n)(n+1))>(1-1/2048)n\}
=O(\log^2 N).
\]
The same exceptional-set count also gives a quantitative prime-count
lower bound outside the set: since each prime contributes at most
3 log(n^2+2n)/(2hn)=O(log n), P_n>=3n/2048 implies
Omega(n/log n) primes per good interval. Summing dyadic blocks gives
O(log^3 M) possible certificate failures for n<=M.

## 6. Status and remaining obstacle

Compared with L032, the wide kernel removes the loglog N loss from
the bound on exceptional signed margins, and removes the adaptive
k factor in the upper bound on prime-power contamination. These are
improvements to this project's particular sufficient certificate,
not claimed improvements over the best published exceptional-set
theorems for primes. For related literature see Bazzanella,
https://iris.polito.it/handle/11583/1397858.

The proof still permits exceptional n in infinitely many blocks.
A bound o(H^3) on the mean-square integral restricted to the union
of the tested start windows would exclude every deficient window for
all sufficiently large N, but no such estimate is proved. In
particular, global nonvanishing, the discrete survivor identity, or
an improved absolute tail alone cannot establish that bound.
The uniform signed margin remains open. Constants in the external
mean-square estimate have not been made effective in this note.
No new Lean or numerical verification has been performed.
