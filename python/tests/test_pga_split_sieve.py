from itertools import product
from math import prod
from fractions import Fraction

import pytest


def split_terms(primes):
    for choices in product(range(3), repeat=len(primes)):
        a = prod(p for p, c in zip(primes, choices) if c in (0, 2))
        b = prod(p for p, c in zip(primes, choices) if c in (1, 2))
        sign = (-1)**choices.count(2)
        yield a, b, sign


def split_count(n, P, V, a, b):
    L, U = n*n, n*n+2*n
    return sum(U//(b*u)-L//(b*u)
               for u in range((P//a+1)*a, V+1, a))


@pytest.mark.parametrize('n', [8, 31, 64, 127, 256])
@pytest.mark.parametrize('primes', [(), (2,), (3,), (2,3), (2,3,5), (2,3,5,7)])
def test_divisor_split(n, primes):
    d = prod(primes)
    terms = list(split_terms(primes))
    assert len(terms) == 3**len(primes)
    assert sum((Fraction(sign,a*b) for a,b,sign in terms), Fraction(0)) == prod(
        (Fraction(2*p-1,p*p) for p in primes), start=Fraction(1))
    for P,V in [(n//2,n), (max(1,n//3),n//2), (n-1,n)]:
        direct = sum(u*v%d==0 for u in range(P+1,V+1)
                     for v in range(n*n//u+1,(n*n+2*n)//u+1))
        assert direct == sum(sign*split_count(n,P,V,a,b) for a,b,sign in terms)


@pytest.mark.parametrize('p', [2,3,5,7,11,101])
def test_euler_factor(p):
    h = Fraction(2*p-1,(p-1)**2)
    c1 = h-Fraction(2,p)
    c2 = Fraction(1,p*p)-2*h/p
    c3 = h/(p*p)
    assert 1+c1+c2+c3 == 1
    for k in range(8):
        c = [Fraction(1),c1,c2,c3]
        got = sum(c[j]*Fraction(k-j+1,p**(k-j)) for j in range(min(k,3)+1))
        assert got == (1 if k==0 else h if k==1 else 0)
