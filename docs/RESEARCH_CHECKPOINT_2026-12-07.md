# Research checkpoint — 2026-12-07

Legendre's conjecture remains open in this project, including under RH.
This checkpoint consolidates the branch's written results and records a
scope correction in the finite graph. It does not assert independent
peer review, novelty, or new Lean certification.

## Actual graph versus generic graph

Both cpp/prime_graph.cpp and python/prime_graph.py generate primes only
through n. Their residual edges join surviving m in (n²,n²+2n] to prime
divisors z<p<=n, where z=floor((n²+2n)^(1/3)).

Every composite survivor has exactly two prime factors counted with
multiplicity: three factors greater than z would give a product greater
than n²+2n. It is not a square, and writing m=pq with p<q forces
p<=n<q. Indeed p<=sqrt(m)<n+1; if q<=n then m<=n².
Therefore its residual graph degree is exactly one, while a prime has
degree zero. In the implemented graph W=H=0, E=degree_one=R_z(n),
and L=R-E. The general identities for bounded-degree graphs remain
correct but their degree-two and degree-three terms vanish here.
The older example n=3,m=15=3*5 is degree two only in the alternative
graph that includes both factors, not the implemented graph. In
particular G=3L in the implemented graph, so positivity of G is exactly
prime positivity, not an easier independent sufficient bound.

An independent finite integer sieve and factor-enumeration check was
executed in JavaScript for n=1,...,500: all 500 intervals passed, with
36,020 rough survivors, 13,905 residual composites and 22,115 primes
in aggregate. These are finite checks; the general classification follows
from the elementary argument above. The existing Python regression has
been strengthened to test the actual graph separately from the
all-factor example.

## Research inventory

| Results | Scope |
|---|---|
| Discrete sieve, cube-root split, graph classification | Exact elementary arguments; only previously listed Lean declarations are certified |
| L028–L031 | Written adaptive kernel, positivity criterion under RH, unconditional absolute zero-tail estimate |
| L032–L033 | RH-conditional exceptional-set bounds, not absence of exceptions |
| L034–L036 | Fourth-moment reduction, collision and singular-series bounds; actual prime correlations unresolved |
| L037–L038 | Frequency localization and a countermodel to a generic second-moment inference |
| L039–L040 | Written unconditional semiprime upper bounds; no positive rough-survivor lower bound |

Detailed notes:
- [Adaptive kernel](PGA_ADAPTIVE_KERNEL_ERH_AUDIT_2026-11-30.md)
- [Wide kernel and corrected source deduction](PGA_L033_WIDE_KERNEL_2026-12-01.md)
- [Fourth-moment reduction](PGA_L034_HIGHER_MOMENT_2026-12-01.md)
- [Distinct correlations](PGA_L035_DISTINCT_CORRELATIONS_2026-12-01.md)
- [Singular series](PGA_L036_SINGULAR_SERIES_2026-12-01.md)
- [Fourier reduction](PGA_L037_FOURIER_REDUCTION_2026-12-01.md)
- [Multiscale barrier](PGA_L038_MULTISCALE_BARRIER_2026-12-07.md)
- [Hyperbola sieve](PGA_L039_HYPERBOLA_SIEVE_2026-12-07.md)
- [Divisor-split sieve](PGA_L040_DIVISOR_SPLIT_2026-12-07.md)

## Decision gates

1. Stop iterating on algebraic reformulations of the same open inequality
   or stronger generic second moments. L038 shows why those alone fail.
2. Do not spend further effort optimizing the semiprime upper constant
   without a credible lower-bound or parity-breaking argument.
3. Prioritize a reproducibility pass, independent mathematical review and
   literature comparison. Keep the existing manuscript's conservative
   scope; the new analytical notes are not yet independently reviewed.
4. Resume the proof search only when a specific new arithmetic theorem,
   genuinely stronger hypothesis explicitly labeled as such, or
   rigorously justified new estimate addresses the missing pointwise
   positivity. Do not assume a breakthrough follows from the count of
   completed auxiliary lemmas.

The main research target remains the strict inequality S_z(n)>R_z(n)
for every n, or another valid prime-existence criterion with an
effective threshold and finite verification. The existing finite
algorithms, formal discrete lemmas and negative results are suitable
for a preliminary reproducible research report after review. Publication
in a mathematics journal is not guaranteed.
