from itertools import combinations
from math import prod


def test_centered_crt_four_point_identity():
    count = 0
    primes = (2, 3, 5, 7)
    for z in range(1, 5):
        ps = primes[:z]
        q = prod(ps)
        phi = prod(p - 1 for p in ps)
        for offsets in combinations(range(1, 9), 4):
            actual = sum(
                prod(q * int(all((t+d) % p for p in ps)) - phi
                     for d in offsets)
                for t in range(q)
            )
            expected = sum(
                (-phi)**(4-r) * q**r *
                prod(p - len({d % p for d in subset}) for p in ps)
                for r in range(5)
                for subset in combinations(offsets, r)
            )
            assert actual == expected
            count += 1
    assert count == 280
