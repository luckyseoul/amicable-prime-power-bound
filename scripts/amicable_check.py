"""Run with Python 3.10+ and assertions enabled. Only the standard library is used."""
from decimal import Decimal as D, getcontext, ROUND_CEILING, ROUND_FLOOR
from math import isqrt, prod
assert __debug__
getcontext().prec = 42
getcontext().rounding = ROUND_CEILING

# Decimal ln and exp round to nearest. Moving out by one ulp encloses them.
def log_hi(x):
    return D(x).ln().next_plus()
def log_lo(x):
    return D(x).ln().next_minus()
def exp_hi(x):
    return D(x).exp().next_plus()

Y = 10**34
X = 8 * 10**9
B = 9 * 10**14
Z = 10**6
L = 4 * Z
s, lam = D('0.72'), D('0.14')
ok = bytearray(b'\1') * (L+1)
for n in range(2, isqrt(L)+1):
    if ok[n]:
        ok[n*n::n] = bytes((L-n*n)//n+1)
primes = [q for q in range(3, L, 2) if ok[q]]
assert prod(primes[:1403]) > 10**5000
assert (10**5000 + 1).bit_length() == 16610
assert prod([2,3,5,7,11,13,17,19,23,29])*150000 > B

# (1-r^(-s))^(-1) = 1 + 1/(r^s - 1). Use a lower bound on r^s.
divisor_sum = D(1)
for r in primes[:1402]:
    u = (s*log_lo(r)).next_minus().exp().next_minus()
    divisor_sum *= 1 + 1/(u-1).next_minus()

def tail(p):
    a = (2*log_hi(p)/Y)/log_lo(Y)
    return divisor_sum * exp_hi(lam-1 + lam*log_hi(a)) / (2*lam)

def theta_bound(x, density, bins):
    l = log_lo(x)
    return (density*log_hi(log_hi(Y)/l)
            + D(bins)/840*(1/l + 2/l/l)) * D(x)/(x-1)

bridge = (D('1.387')*(1/log_lo(Z)+log_hi(log_hi(X)/log_lo(Z)))
          * Z/(Z-1))
assert 2*log_hi(2) + log_hi(2*Z)/Z < D('1.387')

# 1/(q-1) rounded upwards to a multiple of 10^(-14).
scale = 10**14
def weight(q):
    return (scale+q-2)//(q-1)
def eligible(p,q):
    return pow(p, (q-1)//((q-1)&(1-q)), q) == 1

def initial(p):
    if p == 131:
        return D(sum(weight(q) for q in primes if q<=Z))/scale
    if p >= 11:
        return D(sum(weight(q) for q in primes if q<=Z and eligible(p,q)))/scale
    # Allow 18,100 primes total. For p=3 allow 18,100 of residue 1
    # and, separately, 1,410 of residue 2. This overcounts harmlessly.
    caps = {1:18100, 2:1410} if p==3 else {0:18100}
    total = 0
    for q in primes:
        j = q%3 if p==3 else 0
        if caps.get(j, 0) and eligible(p,q):
            total += weight(q)
            caps[j] -= 1
        if not any(caps.values()):
            return D(total)/scale
    raise ArithmeticError('increase the prime sieve cutoff')

print('Upper bounds for the divisor sum and bridge', divisor_sum, bridge)
print('p    initial   bridge   middle   tail     total    log p  (rounded for display)')
for p in primes:
    if p>131:
        break
    small = initial(p)
    gap = bridge if p>7 else D(0)
    mid = (theta_bound(X, D(1), 2) if p==131
           else theta_bound(B if p<11 else X, D('0.5'), p-1))
    end = tail(p)
    total = small + gap + mid + end
    lower = log_lo(p).quantize(D('0.000001'), rounding=ROUND_FLOOR)
    print(f'{p:3}', *(f'{v:.6f}' for v in (small,gap,mid,end,total)), lower)
    assert total < log_lo(p)
