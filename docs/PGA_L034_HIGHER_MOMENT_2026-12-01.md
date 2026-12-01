# PGA-L034: one-sided higher moments and a discrete correlation reduction

2026-12-01. Written derivation; no new Lean certificate, no claim of novelty,
and no proof of Legendre's conjecture. This follows the wide-kernel L033,
not the narrower L032 kernel. RH is required to transfer weighted prime
positivity to the signed zero margin, not for the moment counting argument.

## 1. Sufficient higher-moment condition

Take dyadic integer N=2^m>=32 and H=N/32, so H is an integer.
Use the L033 kernel, x_n=n(n+1), and weighted prime sum P_n.
For N<=n<2N the L033 central bound gives f_n(t)>=3/16 on
[x_n-H,x_n+H]. If any y in [x_n-H,x_n] has
theta(y+H)-theta(y)>=H/2, then
P_n>=3H/32=3N/1024>=3n/2048.
Thus whenever P_n<3n/2048, the one-sided deficit
\[
d_H(y)=\max(0,H-\vartheta(y+H)+\vartheta(y))
\]
is at least H/2 for all y in [x_n-H,x_n].
These length-H starting intervals are pairwise disjoint and contained
in [N^2,4N^2].

For any fixed real r>=2, define
\[
J_r^-(N,H)=\int_{N^2}^{4N^2}d_H(t)^r\,dt.
\]
If M_N counts the deficient weighted prime sums in this dyadic block,
integration over the disjoint starting intervals proves
\[
M_N \le 2^r J_r^-(N,H)/H^{r+1}.
\]
In particular a bound J_4^-<H^5/16 rules out every deficiency in this block.
The weaker asymptotic requirement J_4^-=o(N^5) suffices for eventual
absence of deficiencies. Any effective uniform bound of the form
J_4^-<=A N^(5-delta), with A>0 and delta>0, gives absence whenever
N^delta>16*32^5*A. Round up to a dyadic threshold, then verify the
remaining finite range separately. No such bound or numerical A is proved.

Under RH, L033 then transfers P_n>=3n/2048 and B*=o(n) to
C^*_{n,k}(T)<= (1-1/2048)n for all sufficiently large n. This would give
the missing uniform signed margin. Weighted prime positivity itself
already ensures Legendre, regardless of RH. An effective threshold and
finite certification remain necessary for a complete theorem.

## 2. Compare with what RH currently supplies in this argument

Since 0<=d_H<=H, the corrected L033 second-moment estimate implies
\[
J_r^-\le H^{r-2}J_2^-
\ll H^{r-1}N^2\log^2 N
=O(N^{r+1}\log^2 N).
\]
For r=4 this is O(N^5 log^2 N), not o(N^5).
Raising the moment order alone supplies no saving.
Even an abstract deficit function equal to H/2 on one length-H window
and zero elsewhere has second moment H^3/4, consistent with the classical
upper bound O(H N^2 log^2 N). This is a countermodel to an inference from
the bound alone, not a prime sequence or counterexample to Legendre.

A stronger Gaussian-scale fourth-moment upper bound
\[
\int_{N^2}^{4N^2}|\psi(t+H)-\psi(t)-H|^4\,dt
=O(N^2 H^2\log^2 N)
\]
would suffice: it is O(N^4 log^2 N)=o(N^5).
See Montgomery and Soundararajan, *Primes in short intervals*
(2004), https://arxiv.org/abs/math/0409258, and their
discussion of higher moments beyond pair correlation. Their Gaussian
prediction is motivation, not an RH-only theorem being imported here.
Only an upper bound with a positive saving, not a Gaussian asymptotic,
is needed. No independence of primes is assumed.

To transfer this candidate psi estimate to theta, note that for
t in [N^2,4N^2], H=N/32, at most one j-th power lies in (t,t+H] for
each integer j>=2: consecutive j-th powers at this scale have separation
greater than H. Each prime power contributes at most
log(4N^2+H)/j. Thus
\[
0\le \psi(t+H)-\psi(t)-\vartheta(t+H)+\vartheta(t)
=O(\log N\log\log N).
\]
Using (a+b)^4<=8(a^4+b^4) for nonnegative a,b, the extra integrated
fourth-moment upper bound is O(N^2 log^4 N (loglog N)^4)=o(N^5).
Hence the candidate psi bound implies the required theta deficit bound.

## 3. Exact discrete fourth-moment identity (unconditional)

Set A=N^2, B=4N^2, and a_j=1_{j prime} log j-1.
Since H is integer, for t in [s,s+1) with integer s,
theta(t+H)-theta(t)-H=sum_{j=s+1}^{s+H} a_j.
Except for a measure-zero endpoint, the full fourth moment is exactly
\[
J_4=\sum_{s=A}^{B-1}\left(\sum_{j=s+1}^{s+H}a_j\right)^4.
\]
Also J_4^- is the sum of max(0,-sum a_j)^4 over the same starts.
Expanding the full fourth moment gives the exact finite identity
\[
J_4=\sum_{i_1,i_2,i_3,i_4=A+1}^{B+H-1}
W(i_1,i_2,i_3,i_4)\prod_{r=1}^4 a_{i_r},
\]
where the nonnegative integer multiplicity is
\[
W=\max(0,\min(B-1,\min_r i_r-1)
-\max(A,\max_r i_r-H)+1).
\]
Indeed each tuple contributes once for every start s that contains
all four indices, so the coefficient counts exactly those starts.
Repeated indices are allowed and boundaries are included.
This expands the full fourth moment, NOT the negative-part moment;
the latter is bounded above by it. The exact expansion is not a bound
on the signed correlations. Taking absolute values term by term loses
the cancellation that is needed.

An equivalent efficient finite evaluator maintains
S_s=sum_{j=s+1}^{s+H} a_j and updates
S_{s+1}=S_s-a_{s+1}+a_{s+H+1}. Add S_s^4 and
max(0,-S_s)^4 to separate accumulators. With supplied weights this
requires Theta(H+B-A) arithmetic operations and O(1) additional
space with random access to the supplied array, or O(H) space
for a streamed rolling buffer. Sieve generation and certified logarithm
arithmetic are additional costs. For this range, the direct evaluator
uses Theta(N^2) operations, exponential in binary input size log N.
It does not certify the infinite moment estimate.

## 4. Finite exact identity check

The ordered-tuple expansion, rolling-window equality and inequality
J_4^-<=J_4 were checked with exact small integer arithmetic on all 243
vectors of length five over {-1,0,1}, all five valid window lengths,
and all nonempty contiguous sets of valid starts: 8,505 configurations.
All passed. This checks indexing and finite algebra, not the conjectural
bound for prime weights. For reproducibility, the test logic (Python)
is:

    from itertools import product
    count = 0
    for a in product((-1, 0, 1), repeat=5):
        for h in range(1, 6):
            for A in range(6-h):
                for B in range(A+1, 7-h):
                    sums = [sum(a[s:s+h]) for s in range(A, B)]
                    direct = sum(s**4 for s in sums)
                    rolling = 0
                    s = sum(a[A:A+h])
                    for j in range(A, B):
                        assert s == sums[j-A]
                        rolling += s**4
                        if j+1 < B:
                            s += a[j+h]-a[j]
                    expanded = 0
                    for i in product(range(5), repeat=4):
                        w = max(0, min(B-1, min(i))
                                -max(A, max(i)-h+1)+1)
                        expanded += w*a[i[0]]*a[i[1]]*a[i[2]]*a[i[3]]
                    assert direct == rolling == expanded
                    assert sum(max(0,-s)**4 for s in sums) <= direct
                    count += 1
    assert count == 8505

This pseudocode uses zero-based array indices and half-open windows,
hence the shifted multiplicity convention. The actual executed test
was an equivalent JavaScript loop over the same cases.

## 5. Remaining obligation

Prove a saving over the second-moment-derived O(N^5 log^2 N) bound
for the negative fourth moment at H=N/32, or exploit the restricted
square-start windows directly. The four-point correlation reduction
identifies the missing signed arithmetic estimate; it does not supply
it. This note does not assume the Hardy-Littlewood prime-tuple
conjecture, Montgomery's pair correlation conjecture or a Gaussian
distribution as a theorem. No effective cutoff, full CI run, or Lean
certificate is claimed by this note.
