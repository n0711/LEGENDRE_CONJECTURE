import pytest


def box_forward(a, h):
    m = len(a)
    assert 1 <= h <= m
    value = sum(a[j % m] for j in range(1, h + 1))
    out = []
    for s in range(m):
        out.append(value)
        value += a[(s+h+1) % m] - a[(s+1) % m]
    return out


@pytest.mark.parametrize('n', [32, 64, 128])
def test_coherent_deficit_countermodel(n):
    h, m, x = n//32, 8*n*n, n*(n+1)
    a = [0]*m
    t = x-2*h
    a[t:t+6*h] = [-1]*(6*h)
    a[t+6*h:t+12*h] = [1]*(6*h)
    assert sum(a) == 0
    assert sum(abs(v) for v in a) == 12*h
    for length in sorted({1, h, 2*h, 6*h, n, 4*n, m//2, m}):
        r = box_forward(a, length)
        assert sum(v*v for v in r) <= length*(12*h)**2
    z = a
    for _ in range(4):
        z = box_forward(z, h)
    # z is the integer numerator of Z; Z=z/h**3.
    assert all(z[s] == -h**4 for s in range(x-2*h, x-h))
    assert sum(v**4 for v in z) >= h**17
