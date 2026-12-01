# PGA-L037: smooth Fourier reduction of the exceptional-interval problem

2026-12-01. Written derivation for review. No new proof of Legendre's conjecture, no Lean certification, and no claim that RH supplies the remaining Fourier estimate.

## 1. Smoothing with a positivity witness

Take dyadic N>=32, H=N/32, A=N^2, B=4N^2, M=8N^2. Use the L033 kernel and weighted prime sum P_n. On the cyclic group Z/MZ let a_j=1_{j prime} log j-1 for A+1<=j<=B+4H and zero elsewhere. Put b(d)=1_{1<=d<=H} and let w=H^(-3)b*b*b*b, with ordinary discrete convolution (no wrapping in its support). Then 0<=w<=1, sum w=H, and its support is [4,4H]. The upper bound follows by fixing three of the four summands, which leaves at most one choice for the fourth.

Define Z(s)=sum_d w(d)a_(s+d), using cyclic indices. For N<=n<2N let x=n(n+1). For integer s in [x-2H,x-H), every s+d in the support lies in [x-2H,x+3H], strictly inside (n^2,(n+1)^2) and in [A+1,B+4H]. Its logarithmic distance from x is at most 3H/n^2<=3/(32n)<=h/6, where h=log(1+1/n)>=1/(n+1). The L033 kernel f_n is therefore at least 3/16 at these integers. If Z(s)>=-H/2, then the weighted theta count is >=H/2, and because w<=1,
P_n>=3H/32>=3n/2048.

Thus every deficient P_n<3n/2048 gives H distinct starts s with Z(s)<-H/2. Their start sets are disjoint across n. This implies M_bad<=16 sum_s |Z(s)|^4/H^5. A full fourth moment o(N^5) of this modified smooth window suffices. This is a new sufficient criterion, not an asserted estimate for the original rectangular L034 moment.

## 2. Unconditional high-frequency removal

Use e(t)=exp(2*pi*i*t), normalized a_hat(k)=M^(-1)sum_j a_j e(-kj/M), and B_H(k)=sum_{d=1}^H e(kd/M). Fourier inversion gives
\[
Z(s)=\sum_{k\bmod M} z_k e(ks/M),
\qquad z_k=\widehat a(k)H^{-3}B_H(k)^4.
\]
Write |k|_M=min(k,M-k) for canonical representatives 0<=k<M. For nonzero k, the geometric sum gives |B_H(k)|<=min(H,M/(2|k|_M)); use sin(pi t)>=2t for 0<=t<=1/2. Consequently the window multiplier satisfies
\[
|W(k)|\le H\min(1,M/(2H|k|_M))^4.
\]
Set K=floor(N^(5/4)), keep |k|_M<=K in Z_lo, and put Z_hi=Z-Z_lo. Parseval and the pointwise bound |a_j|<=L=1+log(B+4H) give sum_k |a_hat(k)|^2<=L^2. By Cauchy-Schwarz and sum_{k>K}k^(-8)<=K^(-7)/7,
\[
\|Z_{\rm hi}\|_\infty
\le L\left(\sum_{|k|_M>K}|W(k)|^2\right)^{1/2}
=O(LH(M/H)^4 K^{-7/2})
=O(N^{5/8}\log N).
\]
The bound is unconditional. In particular it is o(H) and
\[
\sum_{s\bmod M}|Z_{\rm hi}(s)|^4=O(N^{9/2}\log^4 N)=o(N^5).
\]
Therefore the high band cannot prevent a fourth-moment saving for the smoothed window if the low band has that saving. For sufficiently large N every deficient square interval gives H starts with |Z_lo(s)|>=H/4.

## 3. Low-band additive energy

Set z'_k=z_k for |k|_M<=K and zero otherwise. Exact Fourier orthogonality yields
\[
\sum_{s\bmod M}|Z_{\rm lo}(s)|^4
=M\sum_{r\bmod M}\left|\sum_{k+l\equiv r\bmod M}z'_k z'_l\right|^2.
\]
Hence the sufficient spectral estimate is
\[
\mathcal E_N:=\sum_r\left|\sum_{k+l\equiv r\bmod M}z'_k z'_l\right|^2=o(N^3).
\]
If proved with an effective threshold, this would remove every large deficient interval. Under RH, L033 then transfers prime positivity to the signed zero margin. Finite verification below the threshold is still necessary. In this formula the coefficients are actual centered prime exponential sums, not independent random phases or the CRT model of L036.

For comparison, RH and L033 give a global second moment for Z. Let R(s)=sum_{d=1}^H a_(s+d). For windows fully inside the support, the Selberg estimate on [A,2A], [2A,4A], [4A,8A] bounds sum |R|^2 by O(N^3 log^2 N). The at most 2H partly intersecting windows have |R|<=HL, hence add O(H^3 L^2); all other windows vanish. No wrapping intersects the support. Since Z averages H^3 translated copies of R, Jensen gives sum |Z|^2<=sum |R|^2=O(N^3 log^2 N). Thus sum |z'|^2=O(N log^2 N).

The diagonal pairings (k,l)=(u,v) or (k,l)=(v,u) in the expanded energy contribute at most 2(sum |z'|^2)^2=O(N^2 log^4 N)=o(N^3). But naive Cauchy-Schwarz across pairs with the same sum yields only
\[
\mathcal E_N\le(2K+1)(\sum_k |z'_k|^2)^2=O(N^{13/4}\log^4 N).
\]
This is insufficient. The signed off-diagonal terms with k+l=u+v mod M remain the obstacle. Classical RH mean-square information alone does not establish the needed energy estimate by this argument.

For background on the relationship between Selberg integrals and prime exponential sums under RH, see Languasco and Perelli, Explicit relations between primes in short intervals and exponential sums over primes, https://arxiv.org/abs/1212.5704 (abstract inspected); their quantitative relations concern mean-square estimates, not the fourth-moment bound proposed here. No GRH or extra prime-correlation conjecture is imported.

## 4. Finite tests and costs

Executed 2,187 exact finite-field configurations (243 length-five vectors over {-1,0,1}, zero padded to length 16; H=1,2,3; K=1,2,3) modulo 97 with primitive 16th root 8. Tested direct smoothing against inverse transform and the low-band fourth-power identity against the convolution identity. All passed. These tests use signed fourth powers (the real even-power identity); over the finite field the right side is the product of Fourier coefficients at opposite frequencies rather than complex absolute squares. They establish indexing/algebra on the tested finite instances, not real asymptotic bounds.

With supplied weights, a real or complex FFT can evaluate all smoothed sums in O(M log M)=O(N^2 log N) arithmetic operations and O(M) storage, while four sequential rolling-box sums evaluate the full smoothed sequence in O(M) operations and O(H) streaming buffer space. The FFT is useful here to inspect spectral energy, not to improve rolling-window complexity. Sieve generation, rounding/precision, and certification are separate. No polynomial-bit-time solver results.

## 5. Remaining obligation

The high-frequency removal and pairing bounds are genuine reductions but do not prove the low-frequency energy saving. Prove an upper bound o(N^3) on the spectral energy (or directly on its signed nontrivial pairings), or a weaker one-sided estimate restricted to square-start windows. Until then the exceptional set is not eliminated. No full CI run, independent proof review, or effective threshold is claimed.
