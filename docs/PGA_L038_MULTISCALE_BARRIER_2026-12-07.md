# PGA-L038: multiscale Fourier localization and a mean-square barrier

2026-12-07. Written derivation for review. RH-conditional for actual prime weights, unconditional for the abstract countermodel. No new Lean certification or proof of Legendre's conjecture.

## 1. Multiscale spectral estimate

Retain the notation of L037: dyadic N>=32, M=8N^2, A=N^2, B=4N^2, H=N/32. The centered prime weights a_j=1_{j prime} log j-1 are supported on [A+1,B+4H] and zero elsewhere on Z/MZ. Use normalized Fourier coefficients a_hat(k)=M^(-1)sum_j a_j exp(-2pi i kj/M). Write |k|_M=min(k,M-k). The smoothing multiplier is W(k)=H^(-3)B_H(k)^4, B_h(k)=sum_{d=1}^h exp(2pi i kd/M), and z_k=a_hat(k)W(k).

For every integer 1<=h<=2N, put R_h(s)=sum_{d=1}^h a_(s+d). The corrected additive Selberg estimate used in L033, under RH, gives
\[
\sum_{s\bmod M}|R_h(s)|^2=O(N^2 h\log^2 N)
\]
uniformly in h. Indeed full windows have starts in [A,8A), and can be bounded by summing the estimates on [A,2A], [2A,4A], [4A,8A]. Since h is integral, each integral equals its sum over integer starts. Here h<=2N<=A/6. The O(h) partial windows contribute at most O(h^3 log^2 N)=O(N^2 h log^2 N); other starts give zero. No wraparound window meets the support. All constants are absolute and independent of h.

For real N<=Q<=M/4 choose h=floor(M/(4Q)), so h>=M/(8Q), h<=2N. When |k|_M<=Q, the geometric sum and sin(pi u)>=2u for 0<=u<=1/2 give |B_h(k)|>=2h/pi (also at k=0). Parseval then implies
\[
\sum_{|k|_M\le Q}|\widehat a(k)|^2
\ll \frac{N^2h\log^2N}{Mh^2}
\ll \frac{Q}{N^2}\log^2N.
\]
For M/4<Q<=M/2 the same bound follows directly from Parseval and |a_j|=O(log N). In particular this is a low-band mean-square bound, not a bound for individual prime exponential sums.

For background, see Languasco and Zaccagnini, Explicit relations between primes in short intervals and exponential sums over primes, https://arxiv.org/abs/1212.5704 (abstract inspected). This corrects the attribution of that particular arXiv identifier in L037: its authors are Languasco and Zaccagnini, not Languasco and Perelli. The finite-group derivation above uses the L033 additive Selberg estimate, not the hypothetical asymptotic error terms of that paper.

## 2. Dyadic band estimates and improved cutoff

For N<=Q<M/2, let I_Q be Q<|k|_M<=min(2Q,M/2). From L037, |W(k)|<=H min(1,M/(2H|k|_M))^4, hence on I_Q it is O(N^5/Q^4). Consequently,
\[
\sum_{k\in I_Q}|z_k|^2
\ll N^8 Q^{-7}\log^2N,\qquad
\sum_{k\in I_Q}|z_k|
\ll N^4 Q^{-3}\log N.
\]
The second inequality is Cauchy-Schwarz, with O(Q) frequencies. On the core |k|_M<=N, the corresponding bounds are O(N log^2 N) and O(N log N). Summing dyadically from Q=N gives
\[
\sum_k |z_k|^2=O(N\log^2 N),\qquad
\sum_k |z_k|=O(N\log N).
\]
For any cutoff N<=K<M/2, summing dyadically from Q=K proves
\[
\|Z_{\rm hi}\|_\infty\ll N^4 K^{-3}\log N,\quad
M^{-1}\sum_s|Z_{\rm hi}(s)|^2\ll N^8 K^{-7}\log^2 N.
\]
Thus
\[
\sum_s|Z_{\rm hi}(s)|^4
\ll N^5(N/K)^{13}\log^4 N.
\]
In particular K=floor(N log N) gives
\[
\|Z_{\rm hi}\|_\infty=O(N/(\log N)^2)=o(H),\qquad
\sum_s|Z_{\rm hi}(s)|^4=O(N^5/(\log N)^9)=o(N^5).
\]
These improve the retained-frequency count from O(N^(5/4)) to O(N log N), conditional on RH. By the same argument the tail fourth-moment bound works for K comparable to N(log N)^c with c>4/13, and the pointwise tail bound is o(H) for c>1/3.

## 3. Additive energy bound, and why it is insufficient

For the retained coefficients z'_k use Young's convolution inequality on the cyclic group (counting measure), or Parseval and the Fourier triangle inequality:
\[
\mathcal E_N=\|z'*z'\|_2^2
\le \|z'\|_1^2\|z'\|_2^2
=O(N^3\log^4N).
\]
This removes the polynomial loss in the L037 Cauchy-Schwarz estimate O(N^(13/4) log^4 N). It still does not establish o(N^3). A classical additive large sieve on the equally spaced Fourier grid, without further arithmetic input, controls second moments; even strengthened second-moment estimates cannot force the necessary fourth-moment bound in the class of general centered sequences, as the following countermodel shows. This is not a statement of impossibility for actual prime weights or for RH.

## 4. Explicit coherent-deficit countermodel

On the same cyclic group set x=N(N+1), t=x-2H, and let a_j=-1 for t<=j<t+6H, +1 for t+6H<=j<t+12H, and zero otherwise. The support lies inside [A+1,B+4H]. This is NOT a sequence of centered prime weights. It has sum zero, |a_j|<=1, and l1 norm 12H. For every integer 1<=h<=M, discrete Young gives
\[
\sum_s |R_h(s)|^2\le h(12H)^2=O(hN^2),
\]
stronger than the multiscale upper bound in Section 1. Alternatively this follows by the triangle inequality in l2 applied to translates of the length-h indicator. All constants are uniform in h.

Nevertheless, for each of the H starts x-2H<=s<x-H, all s+d with w_H(d)>0 lie in the negative block, so Z(s)=-H exactly. Thus
\[
\sum_s|Z(s)|^4\ge H^5=\Omega(N^5).
\]
The derivation of the high-frequency tail applies to this sequence too, since its mean-square bounds and pointwise bound are stronger. At K=floor(N log N) the high part is o(H) uniformly, so the low part is at least H/2 in absolute value at each of those H starts, eventually. Its additive energy is therefore >=H^5/(16M)=Omega(N^3). This demonstrates that centeredness, bounded weights, all the multiscale second-moment upper bounds, and the smoothing alone cannot imply the desired little-o energy estimate for general sequences. In particular removing logarithms from those generic second-moment estimates is not enough. Any successful proof must exploit additional arithmetic information about actual primes, or use a different argument. This is not a counterexample to RH or Legendre.

## 5. Verification and costs

Executed the companion regression file in isolated local Python using pytest: 3 passed (N=32,64,128). Checked zero mean, exact l1 norm, the Young bound at representative window lengths, exact four-fold smoothing numerator, and the lower fourth-moment bound using integers. These tests are checks of the abstract construction and implementation, not a proof of the RH-dependent estimates. The mathematical countermodel works symbolically for every dyadic N>=32.

Each forward rolling-box evaluation takes Theta(M) arithmetic operations and O(M) storage for its materialized output; four such passes also take Theta(M)=Theta(N^2) arithmetic work and O(M) storage. A streaming version for smoothing with H-sized buffers uses O(H) auxiliary storage. Bit complexity and sieve generation are separate. No efficient universal Legendre decision procedure follows.

## 6. Next decision

The large-sieve/mean-square route has reached an identifiable limitation. Do not equate removing a polynomial loss with proving a signed cancellation theorem. The remaining task is genuinely arithmetic: obtain a fourth-moment or one-sided large-deviation saving using prime-specific information, or abandon the fourth-moment sufficiency route in favor of a direct square-interval estimate. No new effective cutoff, independent mathematical review or formal Lean certificate is claimed.
