# A bound for an amicable prime power

**Claim.** If a prime power \(p^a\) belongs to an amicable pair, then \(a>10^{5000}\).

This is a proposed bound, subject to independent review. It uses the published finite search of Dorais and Klyve [2]. The accompanying verifier checks the new finite inequalities. It does not repeat that search. Whether such pairs exist and whether there are infinitely many amicable pairs in general are separate questions, both left unresolved here.

## 1. Divisors of the partner

Write \(\sigma(n)\) for the sum of all positive divisors of \(n\). Amicability gives

\[
M=\sigma(p^a)-p^a=\frac{p^a-1}{p-1},\qquad
S=\sigma(M)=\sigma(p^a)=pM+1.
\]

In particular \(p\nmid M\). Kanold's result as reported in [1, §3.3] implies that \(p,M,a\) are odd. Suppose \(a\le 10^{5000}\). Then \(a\) has at most 1,402 distinct prime factors, since the product of the first 1,403 odd primes exceeds this bound.

Every prime \(q\mid M\) is odd and has odd order \(d=\operatorname{ord}_q(p)\) dividing \(a\). Call such an odd-order prime *eligible* for \(p\). Eligibility can be tested by raising \(p\) modulo \(q\) to the odd part of \(q-1\). We will contradict

\[
\log p<\log\frac{\sigma(M)}{M}
 <\sum_{q\mid M}\frac1{q-1}.
\tag{1}
\]

Indeed each factor of \(\sigma(M)/M\) is less than \(q/(q-1)\). All logarithms are natural.

## 2. Primes above \(Y=10^{34}\)

For fixed \(d\mid a\), list the \(r\) primes \(q_i>Y\) of order \(d\) dividing \(M\), in increasing order. Their product divides \(p^d-1\), so \(r\log Y\le d\log p\). Each is 1 modulo \(2d\), hence \(q_i-1\ge\max(Y,2di)\). The integrand below is nonincreasing, giving

\[
\sum_{i=1}^r\frac1{q_i-1}
\le \int_0^r\frac{dt}{\max(Y,2dt)}
=\frac{g(2dr/Y)}{2d},
\quad
g(u)=\begin{cases}u &0\le u\le1,\\1+\log u&u>1.\end{cases}
\]

For \(0<\lambda<1\), the maximum of \(g(u)/u^\lambda\) for positive \(u\) occurs at \(u=\exp(1/\lambda-1)\) and equals \(e^{\lambda-1}/\lambda\). Take \(\lambda=0.14\), \(s=1-2\lambda=0.72\). Summing over \(d\mid a\), the contribution above \(Y\) is at most

\[
T(p)=\frac{e^{\lambda-1}}{2\lambda}
\left(\frac{2\log p}{Y\log Y}\right)^\lambda
\prod_{j=1}^{1402}(1-r_j^{-s})^{-1},
\tag{2}
\]

where \(r_j\) is the \(j\)-th odd prime. This product bounds \(\sum_{d\mid a}d^{-s}\) by extending each geometric series and replacing each prime divisor by the corresponding smallest possible odd prime.

## 3. Primes between \(x\) and \(Y\)

Set \(X=8\cdot10^9\), \(B=9\cdot10^{14}\). For \(X\le x\le Y\), consider \(b\) reduced residue classes modulo \(h\), \(3\le h\le10^4\), of combined density \(\delta=b/\varphi(h)\). By Bennett, Martin, O'Bryant and Rechnitzer [3, Thm. 1.2], their sum of prime logarithms up to \(t\ge x\) equals \(\delta t+E(t)\) with \(|E(t)|\le bt/(840\log t)\). Therefore the sum of \(1/(q-1)\) in these classes over \(x<q\le Y\) is at most

\[
H(x,\delta,b)=\frac{x}{x-1}\left[
\delta\log\frac{\log Y}{\log x}
+\frac{b}{840}\left(\frac1{\log x}+\frac{2}{\log^2x}\right)\right].
\]

To see this, apply partial summation with \(f(t)=1/(t\log t)\) to bound the sum of \(1/q\). After removing the factor \(b/840\), the error from the two endpoints and the integral is at most

\[
\frac{1}{\log^2 x}+\frac{1}{\log^2 Y}
+\int_{\log x}^{\log Y}(u^{-2}+u^{-3})\,du
\le \frac1{\log x}+\frac2{\log^2 x}.
\]

Finally \(q/(q-1)\le x/(x-1)\). For \(p<131\) use \(h=4p\) and \(b=p-1\). Indeed eligibility implies \((p/q)=1\) by Euler's criterion, and by quadratic reciprocity exactly half the reduced classes modulo \(4p\) meet this condition. For \(p\ge131\), take all primes in the two reduced classes modulo 3.

## 4. Small primes when \(p=3,5,7\)

Among odd primes \(q\le B\), at most six for each such \(p\) satisfy \(p^{q-1}\equiv1\pmod{q^2}\) by [2, §4.1]. For an eligible \(q\mid M\) outside this exceptional set with \(q\nmid a\), we have \(v_q(p^d-1)=1\) since \(d\mid q-1\). The lifting-the-exponent identity then gives \(v_q(p^a-1)=1\), hence \(v_q(M)=1\).

Each such prime contributes the even factor \(q+1\) to \(S=\sigma(M)\). There are at most

\[
v_2(S)=v_2(p+1)+v_2(a+1)-1\le16611
\]

of them, again by lifting the exponent and \(10^{5000}+1<2^{16610}\). Adding at most 1,402 primes dividing \(a\) and six exceptions gives fewer than 18,100 primes. If \(p=3\) and \(q\equiv2\pmod3\), the factor \(q+1\) would contradict \(S\equiv1\pmod3\). Thus at most 1,410 such primes can occur.

For \(p=5,7\), sum \(1/(q-1)\) over the first 18,100 eligible primes. For \(p=3\), take the first 18,100 eligible primes congruent to 1 modulo 3 and the first 1,410 congruent to 2. These sums overestimate the contribution through \(B\) by monotonicity. All lists end below four million. Use \(H(B,1/2,p-1)\) for the next range.

## 5. Small primes when \(p\ge11\)

Up to \(Z=10^6\), sum over every eligible prime for \(11\le p<131\) and all odd primes for \(p\ge131\). The contribution from \(Z<q\le X\) is at most

\[
G=1.387\frac{Z}{Z-1}\left(\frac1{\log Z}+\log\frac{\log X}{\log Z}\right)<0.796.
\]

Indeed, \(\vartheta(t)=\sum_{q\le t}\log q\le1.387t\) for \(t\ge Z\). Every prime in \((\lceil n/2\rceil,n]\) divides the central binomial coefficient, giving \(\vartheta(n)\le\vartheta(\lceil n/2\rceil)+n\log 2\). Iteration from \(n=\lfloor t\rfloor\) yields \(\vartheta(t)\le2t\log 2+\log(2t)\). Apply partial summation with the same \(f\) as above, dropping the negative lower endpoint. Above \(X\) use \(H(X,1/2,p-1)\) for \(p<131\), or \(H(X,1,2)\) otherwise.

## 6. Verification

The companion Python program checks every prime through 131. The following entries are rounded outwards. The middle column covers the interval from \(B\) or \(X\) through \(Y\).

| Base | Initial sum | Extra interval \(G\) | Middle | Tail | Total upper bound | Lower bound for \(\log p\) |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 0.610 | 0 | 0.411 | 0.043 | 1.064 | 1.098 |
| 5 | 0.604 | 0 | 0.411 | 0.045 | 1.060 | 1.609 |
| 7 | 1.050 | 0 | 0.411 | 0.046 | 1.507 | 1.945 |
| 11 | 0.888 | 0.796 | 0.618 | 0.048 | 2.350 | 2.397 |
| 13 | 0.992 | 0.796 | 0.618 | 0.048 | 2.454 | 2.564 |
| 131 | 2.661 | 0.796 | 1.234 | 0.052 | 4.743 | 4.875 |

For \(p\ge131\), the initial sum, \(G\), and middle bound are independent of \(p\), while \(T(p)\) is proportional to \((\log p)^{0.14}\). Thus the total divided by \(\log p\) decreases, and the check at 131 covers all larger primes. This contradicts (1).

Run the checker with Python 3.10 or newer, using its standard library and assertions enabled. The prime sums use integer ceilings. For the real inequalities, the checker uses directed decimal arithmetic and rounds correctly rounded logarithms and exponentials outwards by one additional representable step. Assertions use the underlying bounds before formatting for display.

## References

1. M. García, J. M. Pedersen and H. te Riele, [Amicable Pairs, a Survey](https://ir.cwi.nl/pub/10756/10756D.pdf), §3.3, summarizing Kanold's result.
2. F. G. Dorais and D. Klyve, [A Wieferich Prime Search up to 6.7 × 10¹⁵](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.pdf), Journal of Integer Sequences 14 (2011), Article 11.9.2, §4.1 for bases 3, 5 and 7.
3. M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer, [Explicit bounds for primes in arithmetic progressions](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf), Illinois Journal of Mathematics 62 (2018), Theorem 1.2.
