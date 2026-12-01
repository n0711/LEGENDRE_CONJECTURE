from itertools import combinations, product
from math import prod


def test_newton_fourth_moment_exhaustive():
    count = 0
    for length in range(7):
        for a in product(range(-2, 3), repeat=length):
            p1, p2, p3, p4 = (sum(x**r for x in a) for r in range(1, 5))
            e4 = sum(prod(t) for t in combinations(a, 4))
            assert p1**4 == 24*e4 + 6*p1*p1*p2 - 3*p2*p2 - 8*p1*p3 + 6*p4
            count += 1
    assert count == 19531


def test_distinct_shift_boundaries_exhaustive():
    count = 0
    for a in product((-1, 0, 1), repeat=5):
        for h in range(1, 6):
            for A in range(6-h):
                for B in range(A+1, 7-h):
                    direct = sum(prod(t) for s in range(A, B)
                                 for t in combinations(a[s:s+h], 4))
                    shifted = sum(a[u]*a[u+d1]*a[u+d2]*a[u+d3]
                                  for d1, d2, d3 in combinations(range(1, h), 3)
                                  for i in range(h-d3)
                                  for u in range(A+i, B+i))
                    assert direct == shifted
                    count += 1
    assert count == 8505
