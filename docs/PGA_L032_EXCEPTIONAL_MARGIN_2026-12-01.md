# PGA-L032: a sparse exceptional set for the adaptive signed zero margin

2026-12-01. RH-CONDITIONAL written derivation for review. Not a proof of
Legendre's conjecture, not a Lean certificate, and no novelty claim.

## Statement

Use the adaptive k=k(n), T=T(n), h, x, f and C from
[PGA-L028/L030](PGA_ADAPTIVE_KERNEL_ERH_AUDIT_2026-11-30.md).
Assuming classical RH, there exists an absolute N0 such that, for integer
N>=N0,
\[
\#\{N\le n<2N:C_{n,k(n)}(T(n))>(1-1/16384)n\}
\ll (\log\log N)(\log N)^2.
\]
The implied constant and N0 are not evaluated here. This is a bound on
failure of a sufficient analytic certificate, not a list of actual
prime-free intervals. We use only RH and the external classical theorems
cited below, not ERH, pair correlation or independence of zero phases.

## External input

Saffari and Vaughan, *On the fractional parts of x/n and related
sequences II*, Ann. Inst. Fourier 27(2), 1-30 (1977), Lemma 6, (6.20),
printed pages 20, 24–25, [DOI](https://doi.org/10.5802/aif.649),
[original PDF](https://www.numdam.org/article/AIF_1977__27_2_1_0.pdf).
Source correction (2026-12-01): the scanned (6.20) prints H^2 X, not H X. The stronger bound used below follows from (6.4) and (6.21), as detailed in PGA_L033_WIDE_KERNEL_2026-12-01.md. Under RH, for 1<=H<=X/6 and X>=4,
\[
\int_X^{2X}|\vartheta(t+H)-\vartheta(t)-H|^2\,dt
\ll HX\log^2(2X/H),\qquad
\vartheta(t)=\sum_{p\le t}\log p.
\]
Related prior work: Bazzanella, *Primes between consecutive squares*,
Arch. Math. 75 (2000), [record](https://hdl.handle.net/11583/1397858).
The exceptional-set method is classical. Our scope is adapting it to the
specific PGA normalized sinc kernel and signed zero certificate.

## Step 1: a uniform lower bound for the central kernel

Let S be the sum of k independent continuous uniforms on [-h/k,h/k].
The density g of S is the k-fold convolution in L028. Put
\(\sigma^2=\mathbb E S^2=h^2/(3k)\).
The fourth moment is
\(\mathbb E S^4=(3-6/(5k))\sigma^4\le3\sigma^4\),
by expanding the fourth power and using the second and fourth moments of
a single uniform. These random variables merely represent a convolution;
no randomness or independence assumption is imposed on the primes or zeros.

By Cauchy-Schwarz, with A={|S|>=sigma/2},
\[
(3/4)\sigma^2\le\mathbb E[S^2\mathbf1_A]
\le(\mathbb E S^4)^{1/2}\Pr(A)^{1/2},
\]
so \(\Pr(A)\ge3/16\). Markov's inequality for S^2 gives
\(\Pr(|S|>4\sigma)\le1/16\). Therefore the shell
\(\sigma/2\le |S|\le4\sigma\) has mass at least 1/8.
The density g is even and nonincreasing on [0,infinity): induction on
the box convolutions proves this, since convolution with a symmetric
box has derivative proportional to g_old(u+a)-g_old(u-a), nonpositive
for u>=0 (almost everywhere suffices).
By symmetry,
\[
1/16\le \int_{\sigma/2}^{4\sigma}g(u)\,du
\le (7\sigma/2)g(\sigma/2).
\]
In particular \(g(u)\ge1/(64\sigma)\) for |u|<=sigma/2.
This bound holds also if the shell extends beyond the support, with g
extended by zero.

## Step 2: fixed-length windows inside each kernel

Partition integers N<=n<2N by their value of k(n).
There are at most two such values: loglog(2N+1)-loglog(N+1)<log 2<1.
For one group let \(H=N/(16\sqrt{3k})\), the same for all members.
For \(x_n=n(n+1)\), the interval [x_n-H,x_n+H] is strictly within
(n^2,(n+1)^2), and
\[
|\log(t/x_n)|\le H/n^2\le1/(16N\sqrt{3k})
\le h/(2\sqrt{3k})=\sigma/2
\]
there, using \(h\ge1/(n+1)\).
Since sqrt(t)<=n+1, on this interval
\(f(t)\ge1/(64\sigma(n+1))\).
If any y in [x_n-H,x_n] has
\(\vartheta(y+H)-\vartheta(y)\ge H/2\), the weighted prime sum P_n
obeys
\[
P_n\ge H/(128\sigma(n+1))\ge n/8192,
\]
because \(h(n+1)\le2\) and \(N\ge n/2\).
Consequently P_n<n/8192 implies the mean-square integrand is at least
H^2/4 throughout that length-H interval of starting points.

## Step 3: count bad windows

These intervals of starting points for different n are disjoint and lie
inside [N^2,4N^2]. Apply the external estimate with X=N^2 and X=2N^2,
and sum. If M_k is the number of deficient P_n in this group,
\[
M_k H^3/4\ll H N^2\log^2(8N^2/H).
\]
Hence \(M_k\ll k\log^2 N\). Summing at most two groups and using
\(k=O(\log\log N)\) proves the stated order for deficient weighted prime
sums. All estimates are uniform across the groups; H<=N^2.

## Step 4: transfer to the signed zero sum

By the exact smoothed explicit formula in L028, prime powers and trivial
zero terms are nonnegative, so
\[
C_{n,k}(T)\le F(1)-P_n+B_k(n,T).
\]
The principal term satisfies
\(F(1)=\sqrt{x_n}\mathbb E e^{S/2}\le\sqrt{x_n}e^{h/2}=n+1\).
L030 proves B_k=o(n) for the adaptive parameters.
For all sufficiently large n outside the deficient weighted-prime set,
\[
C_{n,k}(T)\le n+1-n/8192+o(n)\le (1-1/16384)n.
\]
This proves the claimed exceptional-set bound.

## Consequences and limits

- RH-conditional: the existing sufficient signed margin holds for all
  sufficiently large n in each dyadic block except a polylogarithmic
  number of possible failures. Summing dyadic blocks gives
  O((log M)^3 loglog M) exceptions up to M, plus finitely many small n.
- Independently, the same classical mean-square argument directly bounds
  prime-free square intervals by O(log^2 N) per dyadic n-block: use H=N/2
  and all y in [n^2,n^2+H], then the interval (y,y+H] lies within the
  open square interval; each such bad n contributes H^3 to the integral.
  That simpler classical consequence does not imply the stronger
  weighted certificate. We do not present it as a new literature result.
- Density zero is not emptiness. The bound cannot exclude even one
  exception per dyadic block. A finite segmented-sieve scan cannot
  enumerate an infinite exceptional set, and no effective cutoff is
  established here.
- Eliminating all exceptions would follow from a uniform mean-square
  improvement o(H^3) on the union of the relevant starting windows at
  the adaptive scale (or another pointwise estimate). The classical
  bound is larger by order k log^2 N; a global nonvanishing conclusion
  from ERH does not supply that improvement.
- This is a mathematical written derivation, not a measured zero list,
  new algorithmic complexity bound, formal Lean proof, or a new result
  of the AxiomMath paper. Independent review is required.
