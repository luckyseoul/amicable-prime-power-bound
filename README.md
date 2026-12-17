# A bound for an amicable prime power

Research note, 16 December 2026 · [PDF](amicable-prime-power-bound.pdf) · [LaTeX source](amicable-prime-power-bound.tex)

DOI: [10.5281/zenodo.25310054](https://doi.org/10.5281/zenodo.25310054)

**Draft. The argument has not been peer reviewed.**

## Credit

H.-J. Kanold showed in 1953 that a prime power p^a in an amicable pair needs a > 1400 (as reported in the survey of García, Pedersen and te Riele). The proof here relies on the Wieferich-prime search of F. G. Dorais and D. Klyve and on the explicit prime counts in arithmetic progressions of M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer. In December 2026 Yi Yu posted two preprints that exclude odd exponents of special shapes at every size, including every odd exponent with at most three distinct prime factors. This note builds on all of them.

## The question in plain words

Two numbers are *amicable* if each equals the sum of the other's proper divisors, like 220 and 284. Could one of the two be a power of a prime, such as 3^a? Nobody knows. Kanold showed the exponent would have to be bigger than 1400. This note shows it would have to be bigger than 10^5000, a number with 5,001 digits.

![Kanold's bound and the new bound, by number of digits](figures/fig2_bounds.png)

## What was found

- **The bound.** If a prime power p^a belongs to an amicable pair, then a > 10^5000.
- **Why.** The partner of p^a is M = (p^a − 1)/(p − 1), and amicability forces the divisor sum of M to be large: log(σ(M)/M) would have to exceed log p. Every prime q dividing M is tied to a divisor of a, so if a is not huge there are too few possible q, and their total contribution falls short.
- **Where the numbers come from.** Large primes are bounded by their product, the middle range by the Bennett–Martin–O'Bryant–Rechnitzer counts, and for p = 3, 5, 7 the small primes by the Dorais–Klyve Wieferich search. A verifier with outward rounding checks every prime p up to 131, and the check at 131 covers all larger p.
- **Scope.** Whether such pairs exist, and whether there are infinitely many amicable pairs, are not addressed. Yu's exclusions and this bound cover different sets of exponents.

![For each p the possible divisor sum falls short of log p](figures/fig1_margins.png)

The tightest case is p = 3, where the upper bound 1.064 falls short of log 3 ≈ 1.098.

### How the argument runs

```mermaid
flowchart LR
  A["suppose p^a is amicable<br/>and a ≤ 10^5000"] --> B["partner M = (p^a − 1)/(p − 1)<br/>must have log σ(M)/M > log p"]
  B --> C["each prime q | M has an odd<br/>order of p dividing a"]
  C --> D["bound the sum of 1/(q − 1)<br/>over small, middle and large q"]
  D --> E["total < log p:<br/>contradiction"]
```

## Files

| Path | Contents |
|---|---|
| `amicable-prime-power-bound.pdf` / `.tex` | the note |
| `figures/` | the two figures and `make_figures.py` |
| `scripts/amicable_check.py`, `scripts/check.txt` | the verifier with outward rounding, and its output |
| `scripts/proof.md` | the proof in Markdown |
| `scripts/independent/amicable_check_indep.py` | separate check with 50-digit arithmetic (`mpmath`, `numpy`), with output |
| `CHANGES.md` | changes from the first draft |

## Running the checks

Python 3.10 or later.

```
cd scripts && python3 amicable_check.py
pip install mpmath numpy && python3 independent/amicable_check_indep.py
```

## Cite

Nicholas Perry, *A bound for an amicable prime power*, research note, Zenodo, 2026. doi:[10.5281/zenodo.25310054](https://doi.org/10.5281/zenodo.25310054)
