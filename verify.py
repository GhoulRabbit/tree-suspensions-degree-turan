"""Exact arithmetic for the finite counterexamples in Section 4.1.
Run with Python 3.10 or later. No external libraries or file I/O are required.
This checks the numerical certificates, not the asymptotic arguments.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial

def exp_bounds(x, n=54):
    """Rational lower and upper bounds for exp(x) with x positive."""
    assert Q(0) < x < n + 2
    term = total = Q(1)
    for i in range(1, n + 1):
        term *= x / i
        total += term
    return total, total + term * x / (n + 1) / (1 - x / (n + 2))

def poly(n=11):
    """Expand the generating polynomials by first fixing the DOUBLE marks.
    This is independent of the support-first enumeration in the paper.
    """
    V = set(range(n))
    C = [{(i + a) % n for a in (0, 1, 2, 4, 7, 10)} for i in range(n)]
    # A double mark forbids all further marks from its set. Thus the
    # remaining marks form an arbitrary subset of the available positions.
    def coefficients(B, root=None):
        ans = [0] * (2 * n + 1)
        for d in range(len(B) + 1):
            for D in combinations(B, d):
                if any(root in C[i] or (C[i] & set(D)) != {i} for i in D):
                    continue
                free = B - set().union(*(C[i] for i in D))
                for l in range(len(free) + 1):
                    ans[2*d+l] += Q(8 * comb(len(free), l), 2**d)
        assert all(Q(u).denominator == 1 for u in ans)
        return tuple(map(int, ans))
    def check(p, expected):
        assert p == tuple(expected) + (0,) * (2*n+1-len(expected)), p
    whole = coefficients(V)
    check(whole, [8, 88, 484, 1540, 3124, 4246, 4015, 2717, 1320, 440, 88, 8])
    misses = [coefficients(set(B)) for B in combinations(V, 5)]
    assert len(misses) == 462
    max_miss = tuple(map(max, zip(*misses)))
    check(max_miss, [8, 40, 100, 144, 130, 74, 25, 4])
    assert max_miss in misses
    same = coefficients(V - C[0], 0)
    check(same, [8, 40, 96, 120, 78, 22])
    assert all(coefficients(V-C[i], i) == same for i in V)
    print("masks and coefficient bounds OK")
    return whole, max_miss, same

def check():
    a, b, c = poly()
    s, y, r = 1200, Q(17,10), Q(23,192)
    mu = 11*r
    assert 12 + 692*y + mu < s
    # Ternary and binary replacements starting at one leaf.
    assert 1 + 230*2 + 1 == 462
    assert 230 + 1 + 462 - 1 == 692
    def low(x):
        return 1 / exp_bounds(x)[1]
    def high(x):
        return 1 / exp_bounds(x)[0]
    loss = high(Q(12)) + Q((s+2)**2,s**4)
    assert loss < Q(7,10**6)
    branch = 1-3*high(y)+3*low(2*y+(2*y)**2/(2*(s-2*y)))-high(3*y)-33*r**3
    other = 1-2*r-11*r**2/2
    assert branch > Q(488,1000)
    assert other > Q(68,100)
    assert s/(2*(s-mu)) <= Q(501,1000)
    assert Q(s,2*(s-10)) <= Q(505,1000)
    values = []
    p = tuple(u-v for u,v in zip(a,b))
    for label, coeff in (('leaf',p), ('common',c)):
        assert not any(coeff[12:]) and min(coeff) >= 0
        basic = linear = direct = Q(0)
        falling = 1
        for d,t in enumerate(coeff[:12]):
            w = Q(t,8)*r**d
            h = d*mu-Q(501,1000)*mu**2-Q(505,1000)*d*(d-1)
            assert 1+h/s > 0
            basic += w
            linear += w*h
            direct += w*Q(falling,s**d)*(1-mu/s)**(s-d)
            falling *= s-d
        basic *= low(mu)
        linear *= (low(mu) if linear >= 0 else high(mu))
        assert basic > Q(48168,100000)
        assert linear > -Q(127,1000)
        assert direct >= basic+linear/s
        print(label, 'base, correction, exact at 1200',*[round(float(t),11)
              for t in (basic,linear,direct)])
        values.append(basic+min(Q(0),linear/s))
    lower = min(*values,branch,other)-loss
    assert lower > Q(4815,10000)
    z = Q(73205,100000)
    assert z+z**2/2 < 1
    upper = high(z-z**2/(2*s))
    assert upper < Q(48104,100000)
    print('branch, other, common loss, lower, conjecture upper')
    print(*(round(float(t),11) for t in (branch,other,loss,lower,upper)))
    print('All bounds hold for every s >= 1200 by monotonicity.')

if __name__ == "__main__":
    check()
