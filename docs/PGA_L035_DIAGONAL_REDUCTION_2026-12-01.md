# PGA-L035: fourth-moment diagonal reduction

2026-12-01. Exact finite algebra is unconditional. The asymptotic
diagonal bound uses RH through the corrected additive Selberg estimate
in L033. No novelty or universal prime-existence claim.

## 1. Scope and definitions

Continue [L034](PGA_L034_HIGHER_MOMENT_2026-12-01.md) with dyadic
N>=32, H=N/32, A=N^2, B=4N^2. For integer starts A<=s<B set
a_j=1_{j prime} log j-1 and
\[
S_r(s)=\sum_{j=s+1}^{s+H}a_j^r,\quad r=1,2,3,4.
\]
Write D_4(s) for the ordered sum of a_i a_j a_k a_l over four
pairwise distinct indices in this window. It is a signed sum.
Let \(\mathcal D_4(N)=\sum_{s=A}^{B-1}D_4(s)\).
The full fourth moment in L034 is
\(J_4(N,H)=\sum_{s=A}^{B-1}S_1(s)^4\).

## 2. Exact diagonal elimination (unconditional)

Newton's identities for elementary symmetric polynomials give
\[
D_4=24e_4=S_1^4-6S_1^2S_2+3S_2^2+8S_1S_3-6S_4.
\]
This holds even when H<4, with D_4=0. One derivation uses the
recurrence r e_r=sum_{j=1}^r (-1)^(j-1)e_(r-j) S_j,
starting with e_0=1, through r=4. Equivalently, group ordered
tuples by equality partitions of the four positions. In particular
the net sum of repeated-index contributions is exactly
\[
R(s)=6S_1^2S_2-3S_2^2-8S_1S_3+6S_4.
\]
This identity does not assert that every term in the original repeated
tuple sum is nonnegative, or that its absolute term-by-term sum is small.

## 3. Bound the grouped correction (RH-CONDITIONAL)

Put L=1+log(4N^2+H). For every weight in these windows, |a_j|<=L.
The following bounds hold pointwise:
\[
0\le S_2\le HL^2,\quad |S_3|\le HL^3,\quad
0\le S_4\le HL^4,\quad |S_1|\le HL.
\]
The corrected L033 additive Selberg estimate, applied to the two
dyadic blocks [N^2,2N^2] and [2N^2,4N^2], gives
\[
J_2=\sum_{s=A}^{B-1} S_1(s)^2
=O(HN^2\log^2 N).
\]
Here the conversion from integral to sum is exact since H is integer.
Thus
\[
\begin{aligned}
\sum_s S_1^2S_2&\le HL^2 J_2=O(N^4\log^4 N),\\
\sum_s S_2^2&\le (B-A)H^2L^4=O(N^4\log^4 N),\\
\sum_s|S_1S_3|&\le (B-A)H^2L^4=O(N^4\log^4 N),\\
\sum_s S_4&\le (B-A)HL^4=O(N^3\log^4 N).
\end{aligned}
\]
All implied constants are independent of N, because H=N/32.
Therefore
\[
\sum_s |R(s)|=O(N^4\log^4 N)=o(N^5)
\]
and
\[
J_4(N,H)=\mathcal D_4(N)+O(N^4\log^4 N).
\]
This establishes that repeated-index terms are negligible at the L034
exception-elimination scale after regrouping.

## 4. Exact remaining signed correlation

Writing the least of the four indices as s+u, the distinct term is
\[
\mathcal D_4(N)=24\sum_{1\le d_1<d_2<d_3<H}
\sum_{u=1}^{H-d_3}\sum_{s=A}^{B-1}
a_{s+u}a_{s+u+d_1}a_{s+u+d_2}a_{s+u+d_3}.
\]
This retains the exact finite endpoints. For H<4 the sum is empty.
There is no assumed independence among the prime indicators.

**CONJECTURAL:** a sufficient remaining target is
\(\limsup_{N\to\infty}\mathcal D_4(N)/N^5\le0\)
along dyadic N. Under RH, nonnegativity of J_4 and the established
correction imply liminf of the same normalized signed correlation
is >=0. The proposed upper bound is therefore equivalent to
J_4=o(N^5) under RH and suffices for J_4^-=o(N^5).
It is not asserted equivalent to the one-sided deficit bound itself.
An effective upper bound and effective constants in the correction
would be necessary for a finite completion threshold.

No new upper bound of that strength is obtained here. Absolute values
on each distinct product do not provide the needed signed cancellation.
The second moment does not control these four distinct centered factors.
An estimate on the uncentered four-prime count alone also does not
control the alternating lower-order terms from expanding the centered
product. For context, Montgomery and Soundararajan's Gaussian-moment
analysis uses stronger prime-tuple information than RH alone:
https://arxiv.org/abs/math/0409258.
Tsz Ho Chan's RH-conditional equivalence of higher moments
(https://arxiv.org/abs/math/0409530) is an equivalence result, not a
proof of the required fourth-moment upper bound.
These references were checked at the abstract/search-result level,
not an independent replay of their proofs.

## 5. Exact finite checks

Executed JavaScript enumeration of all 3,125 vectors of length five
over {-2,-1,0,1,2}, window lengths 1 through 5, and all valid starts.
For each window, independently evaluated 24 times the sum over strictly
increasing index quadruples and compared with the Newton identity.
Also checked the aggregate identity over every nonempty contiguous
subrange of starts, including windows shorter than four.

Results: 46,875 individual windows and 109,375 contiguous-start blocks
passed, with exact integer arithmetic (all intermediates within the
safe integer range). Reproduction in Python:

    from itertools import product, combinations
    windows = blocks = 0
    for a in product(range(-2,3), repeat=5):
        for h in range(1,6):
            rows = []
            for s in range(6-h):
                b = a[s:s+h]
                p,q,r,t = (sum(x**k for x in b) for k in range(1,5))
                d = 24*sum(b[i]*b[j]*b[k]*b[l]
                           for i,j,k,l in combinations(range(h),4))
                e = 6*p*p*q-3*q*q-8*p*r+6*t
                assert p**4 == d+e
                rows.append((p**4,d,e))
                windows += 1
            for i in range(len(rows)):
                for j in range(i+1,len(rows)+1):
                    m,d,e = map(sum,zip(*rows[i:j]))
                    assert m == d+e
                    blocks += 1
    assert (windows,blocks) == (46875,109375)

These finite checks verify the algebra and indexing, not the RH input
or a prime correlation estimate.

## 6. Evaluation complexity

Given the supplied weights, maintain four power sums with the same
rolling-window update as L034. Each shift removes the departing
weight's four powers and adds the entering weight's four powers.
The per-start distinct correlation is then computed by the polynomial
above, without enumerating quadruples. This takes Theta(H+B-A)
arithmetic operations, O(1) auxiliary space with random-access input
or O(H) with a streamed rolling buffer. At H=N/32 the total cost is
Theta(N^2), exponential in the binary input length log N. This
does not include generation of prime weights or certified real
arithmetic. It is an evaluator, not a proof of the limiting bound.

## 7. Next proof obligation

Find a quantitative upper bound for the signed, distinct centered
four-point sum at the square-root interval scale, or bypass the full
fourth moment by restricting to negative deficits. Neither an
effective cutoff nor a new Lean certificate is claimed. Full CI
has not been verified for this update. No Hardy-Littlewood conjecture
is added as an assumption.
