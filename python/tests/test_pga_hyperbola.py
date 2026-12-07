from fractions import Fraction
from math import gcd, lcm, prod

import pytest


def pairs(n, lo, hi):
    L, U = n*n, n*n+2*n
    return [(u, v) for u in range(lo+1, hi+1)
            for v in range(L//u+1, U//u+1)]


def residue_count(n, lo, hi, d, a, b):
    L, U = n*n, n*n+2*n
    first = lo+1+(a-lo-1)%d
    return sum((U-b*u)//(d*u)-(L-b*u)//(d*u)
               for u in range(first, hi+1, d))


@pytest.mark.parametrize('n', [8, 16, 31, 64, 127])
def test_residue_floor_formula(n):
    lo, hi = n//2, n
    values = pairs(n, lo, hi)
    for d in (1, 2, 3, 5, 6, 10, 15, 30):
        direct = {(a,b): 0 for a in range(d) for b in range(d)}
        for u,v in values:
            direct[u%d,v%d] += 1
        for a,b in direct:
            assert direct[a,b] == residue_count(n,lo,hi,d,a,b)
        assert sum(count for (a,b),count in direct.items() if a*b%d==0) == sum(u*v%d==0 for u,v in values)


def factor(n):
    ps=[]
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0:
                return None
            ps.append(p)
        p+=1
    if n>1:
        ps.append(n)
    return ps


def density(d):
    return prod((Fraction(2*p-1,p*p) for p in factor(d)), start=Fraction(1))


@pytest.mark.parametrize('d', [1,2,3,5,6,10,15,30,42,210])
def test_crt_density(d):
    assert Fraction(sum(a*b%d==0 for a in range(d) for b in range(d)),d*d)==density(d)


@pytest.mark.parametrize('R', [2,3,5,10,16,24])
def test_selberg_weights(R):
    D=[d for d in range(1,R+1) if factor(d) is not None]
    h={d:prod((Fraction(2*p-1,(p-1)**2) for p in factor(d)),start=Fraction(1)) for d in D}
    G=sum(h.values())
    lam={d: (-1)**len(factor(d))*sum(h[r] for r in D if r%d==0)/(G*density(d)) for d in D}
    assert lam[1]==1
    assert all(abs(lam[d])<=d*d for d in D)
    assert sum(lam[d]*lam[e]*density(lcm(d,e)) for d in D for e in D)==1/G
    for n in (16,32,64):
        values=pairs(n,n//2,n)
        sifted=sum(all(gcd(u*v,d)==1 for d in D) for u,v in values)
        weight=sum(sum(lam[d] for d in D if u*v%d==0)**2 for u,v in values)
        assert weight>=sifted
