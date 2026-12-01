# PGA-L035: distinct four-point correlation reduction

2026-12-01. Written derivation for review. No new Lean certification or proof of Legendre's conjecture. The identities are unconditional; asymptotic estimates below use RH through the second-moment bound of L033.

## 1. Removing index collisions

Retain the L034 notation: N=2^m>=32, H=N/32, A=N^2, B=4N^2, and a_j=1_{j prime} log j-1. For a window (s,s+H], set
\[
p_r(s)=\sum_{j=s+1}^{s+H}a_j^r,\qquad
e_4(s)=\sum_{s<i<j<k<l\le s+H}a_i a_j a_k a_l.
\]
Newton's identities (or direct expansion by multiplicity partitions) give
\[
p_1^4=24e_4+6p_1^2p_2-3p_2^2-8p_1p_3+6p_4.
\]
Let L=1+log(B+H), so |a_j|<=L. Uniformly in s,
|p_r|<=HL^r. By the corrected L033 mean-square estimate under RH,
\[
\sum_{s=A}^{B-1}p_1(s)^2=O(N^3 L^2).
\]
Thus
\[
\sum_s|p_1^2p_2|\le HL^2\sum_s p_1^2=O(N^4L^4).
\]
Also sum_s p_2^2 and sum_s |p_1 p_3| are both O((B-A)H^2 L^4)=O(N^4 L^4), and sum_s p_4=O(N^3 L^4). Consequently, defining D_4=sum_s e_4(s),
\[
J_4=24D_4+O(N^4\log^4 N).
\]
Here the error is bounded in absolute value, including the negative terms in the Newton identity. It is o(N^5). No assumption about four-point prime correlations was used to bound collisions.

## 2. Exact shifted form, including edges

For distinct offsets 0<d1<d2<d3<H define
\[
K_{\mathbf d}(v)=a_v a_{v+d_1}a_{v+d_2}a_{v+d_3}.
\]
Reindex by the smallest member v=s+i, i=1,...,H-d3:
\[
D_4=\sum_{0<d_1<d_2<d_3<H}
\sum_{i=1}^{H-d_3}
\sum_{v=A+i}^{B-1+i} K_{\mathbf d}(v).
\]
This retains all start-dependent endpoints. Replacing the inner interval by one common range without a separate boundary estimate is not justified: a crude aggregate error O(H^5 log^4 N) is too large.

Because J_4>=0 and J_4^-=max-deficit fourth moment<=J_4, the one-sided upper bound D_4<=o(N^5) would suffice to remove all eventual L034 deficiencies. More precisely J_4=o(N^5) iff D_4=o(N^5), by the absolute collision error. The one-sided upper bound is sufficient because D_4>=-O(N^4 log^4 N). This is an equivalence with the stronger full-moment target, not a necessary condition for Legendre's conjecture.

There are binom(H,4) offset/position combinations in the outer two sums. Hence an upper bound o(N) on the signed average of the inner correlation sums over these combinations would suffice. The average is signed: individual fixed-offset centered correlations may contain arithmetic singular-series main terms. No per-offset square-root-cancellation claim is made. Neither RH nor the second moment in this argument gives the required signed average estimate.

Related literature: Montgomery and Soundararajan, Primes in short intervals, https://arxiv.org/abs/math/0409258. Their normal-distribution evidence does not establish this RH-only bound. Stronger quantitative prime-tuple hypotheses must not be silently imported.

## 3. Finite computation and complexity

The identities were checked locally with pytest in an isolated copy of python/tests/test_pga_distinct_moment.py: two tests passed, covering 19,531 integer vectors and 8,505 window/start-range configurations (28,036 total). Tests use exact integer arithmetic; they verify the algebra and boundaries, not asymptotic prime correlation cancellation.

The elementary symmetric coefficient e_4 of a supplied window can be evaluated by descending updates e_r <- e_r+a_j e_(r-1), r=4,3,2,1, starting at e_0=1 and other coefficients zero. This uses Theta(H) arithmetic operations and O(1) additional arithmetic registers. Alternatively maintain the four power sums with the rolling-window update and recover 24e_4 from Newton's identity in O(1) arithmetic operations per start. This gives Theta(B-A+H)=Theta(N^2) arithmetic work for the entire supplied block and O(1) additional registers with random-access weights, O(H) registers for a streaming buffer. Sieve generation and certified logarithm evaluation are separate; arithmetic-register counts are not bit complexity bounds. No exponential-time barrier is removed in binary input length.

## 4. Remaining obligation

The next target is a genuine bound on the signed, averaged distinct four-point correlation sum, not further expansion of the moment or numerical scans. The diagonal terms are now rigorously negligible at the required scale (conditional on RH via L033). The off-diagonal bound is unresolved. The new tests do not certify the external Selberg estimate, the conditional asymptotic argument, or a universal prime-existence theorem. No effective cutoff or new Lean certificate is claimed.
