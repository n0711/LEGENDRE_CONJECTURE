# PGA-L036: singular-series main term and centered correlation remainder

2026-12-01. Written derivation for review. The singular-series estimate is an established external theorem, not a new prime-tuple theorem. The transfer to the earlier fourth-moment reduction uses RH. No proof of Legendre or new Lean certificate is claimed.

## 1. Exact reduction

Use L035 notation A=N^2, B=4N^2, H=N/32, N dyadic. For a set D of four distinct offsets in {1,...,H}, define
\[
K(D)=\sum_{s=A}^{B-1}\prod_{d\in D}(\mathbf1_{s+d\ {\rm prime}}\log(s+d)-1).
\]
Then D_4(N)=sum_{|D|=4} K(D), without changing start endpoints.

For a finite set T of distinct offsets, define the singular series
\[
\mathfrak S(T)=\prod_p\frac{1-\nu_p(T)/p}{(1-1/p)^{|T|}},
\qquad \nu_p(T)=|\{d\bmod p:d\in T\}|.
\]
Set S(empty)=1 and define its centered version
\[
\mathfrak S_0(D)=\sum_{T\subseteq D}(-1)^{4-|T|}\mathfrak S(T).
\]
This is the centered local arithmetic main term, not an asserted asymptotic for K(D). Introduce the exact remainder E(D)=K(D)-(B-A)S_0(D).

By Montgomery and Soundararajan, Primes in Short Intervals (2004), equation (8) and Theorem 2, printed pp.3-4 of https://arxiv.org/pdf/math/0409258, the ordered distinct-offset sum satisfies
\[
R_4(H)=3(-H\log H+cH)^2+O_\varepsilon(H^{2-1/28+\varepsilon}),
\qquad c=2-\gamma-\log(2\pi).
\]
The original theorem and normalization were visually checked. Choose any fixed 0<epsilon<1/28. Each four-element set occurs 24 times in the ordered sum. Hence exactly
\[
D_4(N)=\frac{3N^2}{24}R_4(H)+\sum_{|D|=4}E(D).
\]
The first term is O(N^4 log^2 N)=o(N^5). With the RH-conditional collision estimate of L035 we obtain
\[
J_4=24\sum_{|D|=4}E(D)+O(N^4\log^4 N).
\]
Thus a signed average E(D)=o(N) across all four-element sets (in the sense of the average, not a uniform pointwise bound) suffices for eventual absence of L034 deficiencies. A one-sided upper bound sum E(D)<=o(N^5) suffices as well because J_4>=0. A termwise error O(N log^c N) with c>=0 gives at best O(N^5 log^c N) after summation; it does not yield the required little-o. Theorem 3 of the cited paper assumes additional quantitative prime-tuple estimates and for fourth moments states the range H<=X^(1/4) in its variable X. Our scale H comparable to sqrt(X) is outside this range. Neither that theorem nor RH alone supplies the missing average here.

## 2. Finite CRT model and an unconditional truncation budget

Let Q be a squarefree product of primes p<=y, phi=phi(Q), and
\[
b_Q(t)=\frac Q\phi\mathbf1_{(t,Q)=1}-1.
\]
With S_y defined by restricting the product in S to p<=y, CRT gives
\[
\frac1Q\sum_{t=0}^{Q-1}\prod_{d\in T}\frac Q\phi\mathbf1_{(t+d,Q)=1}
=\left(\frac Q\phi\right)^{|T|}\frac{\prod_{p|Q}(p-\nu_p(T))}{Q}
=\mathfrak S_y(T).
\]
Expanding the product of b_Q therefore proves that its four-point average is exactly S_{0,y}(D). This is a reduced-residue model identity, not a prime-correlation identity.

For y>=max(8,H), each p>y has nu_p(T)=|T|, since the offsets are distinct in [1,H]. For r=|T|<=4, the logarithm of the remaining factor is O(1/p^2) uniformly. Summing over integers >y bounds the absolute logarithmic tail by O(1/y), so the remaining product is 1+O(1/y). If a local factor vanishes in the finite product, both series are zero. Otherwise S_y(T)<=(Q/phi)^r=O((log y)^r) by Mertens' product theorem. It follows uniformly that
\[
|\mathfrak S(T)-\mathfrak S_y(T)|=O((\log y)^4/y),
\quad |\mathfrak S_0(D)-\mathfrak S_{0,y}(D)|=O((\log y)^4/y).
\]
The aggregate difference in the main term is O(N^2 H^4 (log y)^4/y). Taking y=max(8,H^2) makes it O(N^4 log^4 N)=o(N^5). Thus the finite CRT arithmetic model can replace the infinite singular-series main term at the required asymptotic scale. This does not estimate the error incurred by replacing actual primes with that model. Enumerating all Q residue classes is not efficient: the primorial Q grows exponentially in y (log Q asymptotic to y by the prime number theorem). No such enumeration is proposed for large N.

## 3. Exact tests

Checked 280 configurations in the tool's JavaScript execution environment using exact BigInt arithmetic: every four-element subset of {1,...,8}, and Q=2,6,30,210. Compared the direct sum of products of integer weights Q*indicator-phi against the expanded subset expression
\[
\sum_{T\subseteq D}(-\phi)^{4-|T|}Q^{|T|}\prod_{p|Q}(p-\nu_p(T)).
\]
All 280 passed. This checks the finite CRT algebra, not the asymptotic Mertens bound or the conjectural prime remainder. A Python regression test is provided separately; it has not yet been executed in GitHub CI.

## 4. Status

L036 establishes that the local-model main term and its finite-prime truncation are both negligible at the target scale, with external analytic inputs as specified. The unresolved obligation is the signed aggregate of actual-prime minus local-model correlations. A quantitative estimate for that remainder, rather than a stronger singular-series computation, is necessary for this route. No effective cutoff, new proof of RH, or new Lean certificate is established.
