"""Independent recomputation of the amicable prime-power bound (mpmath, 60 digits; margins reported)."""
from mpmath import mp, mpf, log, exp
import numpy as np
from math import isqrt
mp.dps = 60
def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0].tolist()
PR = primes_upto(5_000_000)
odd = [q for q in PR if q > 2]
# 1403 odd primes vs 10^5000
s = sum(log(mpf(q), 10) for q in odd[:1403]); s2 = sum(log(mpf(q), 10) for q in odd[:1402])
print("log10 prod first 1402 / 1403 odd primes:", float(s2), float(s))
print("10^5000+1 < 2^16610:", 10**5000 + 1 < 2**16610, " v2 bound:", 3 + 16609 - 1)
def eligible(p, q):
    if q == p or q == 2: return False
    m = q - 1
    while m % 2 == 0: m //= 2
    return pow(p, m, q) == 1
Y, X, B, Z = mpf(10)**34, mpf(8)*10**9, mpf(9)*10**14, mpf(10)**6
print("B < 150000*prod(q<=29):", 150000*2*3*5*7*11*13*17*19*23*29, ">", int(B))
def H(x, delta, b):
    return x/(x-1)*(delta*log(log(Y)/log(x)) + mpf(b)/840*(1/log(x) + 2/log(x)**2))
lam = mpf('0.14'); s_ = 1 - 2*lam
prodr = mpf(1)
for r in odd[:1402]: prodr *= 1/(1 - mpf(r)**(-s_))
def Tp(p): return exp(lam - 1)/(2*lam) * (2*log(p)/(Y*log(Y)))**lam * prodr
G = mpf('1.387')*Z/(Z-1)*(1/log(Z) + log(log(X)/log(Z)))
print("G =", float(G))
rows = []
for p in [q for q in odd if q <= 131]:
    if p in (3, 5, 7):
        if p == 3:
            e1 = [q for q in odd if q % 3 == 1 and eligible(3, q)][:18100]
            e2 = [q for q in odd if q % 3 == 2 and eligible(3, q)][:1410]
            assert len(e1) == 18100 and len(e2) == 1410
            init = sum(mpf(1)/(q-1) for q in e1 + e2); last = max(e1[-1], e2[-1])
        else:
            e = [q for q in odd if eligible(p, q)][:18100]; assert len(e) == 18100
            init = sum(mpf(1)/(q-1) for q in e); last = e[-1]
        mid = H(B, mpf(1)/2, p - 1); g = 0
    else:
        last = None
        if p < 131:
            init = sum(mpf(1)/(q-1) for q in odd if q <= Z and eligible(p, q)); mid = H(X, mpf(1)/2, p - 1)
        else:
            init = sum(mpf(1)/(q-1) for q in odd if q <= Z); mid = H(X, 1, 2)
        g = G
    tot = init + g + mid + Tp(p)
    rows.append((p, float(init), float(g), float(mid), float(Tp(p)), float(tot), float(log(p)), float(log(p) - tot), last))
for r in rows: print("p=%3d init=%.4f G=%.4f mid=%.4f tail=%.5f total=%.4f logp=%.4f margin=%.4f %s" % r)
print("min margin:", min(r[7] for r in rows))
