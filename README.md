# Erdős Problem #91 — non-similar minimizers at the first 8-distance sizes

**Problem.** Let $n$ be large and $A\subset\mathbb R^2$, $|A|=n$, minimise the
number of distinct distances between points of $A$. Prove there are at least
two such $A$ which are non-similar. (Erdős Problem #91; open in general, no
prize claimed here. This package is a finite partial result only.)

## Result

Let $d(n)$ be the minimum number of distinct distances determined by $n$
planar points, $g(k)$ the largest number of points determining at most $k$
distinct distances, and $M(n)$ the number of similarity classes of
$n$-point minimizers.

The 19-point triangular-lattice hexagon of side 2 (axial coordinates
$(a,b)$, $\max(|a|,|b|,|a+b|)\le 2$) determines exactly the 8 squared
distances $\{1,3,4,7,9,12,13,16\}$. Enumerating all its subsets:

- every 18-point subset determines 8 distances, and the 19 subsets fall
  into exactly **4 distinct distance-multiplicity profiles**;
- every 17-point subset determines 8 distances, and the 171 subsets fall
  into exactly **22 distinct distance-multiplicity profiles**;
- in every case the minimum squared distance is 1 and the maximum is 16.

Two similar point sets with the same minimum and maximum distance are
congruent, hence have the same profile. Distinct profiles therefore give
non-similar sets. Unconditionally, there are at least 22 similarity classes
of 17-point sets and at least 4 similarity classes of 18-point sets
determining exactly 8 distances.

**Conditional corollary.** Amit (Hexagon 2610.00534, 6 Dec 2026) proves
$g(7)=16$: no 17 points determine at most 7 distances. Hence, conditional
on that result, $d(17)=d(18)=8$ — these are the first two sizes whose
minimum is 8 — and
$$M(17)\ge 22,\qquad M(18)\ge 4.$$
So at the very first sizes where 8 distances are forced, the minimizer is
already far from unique. This does not settle #91 for large $n$.

## Novelty check (24 Dec 2026)

- OEIS A186704 ($d(n)$) reaches $n=13$; A131628 gives $g(6)=13$.
- Amit, *The Largest Planar Seven-Distance Sets* (Hexagon 2610.00534,
  Dec 2026): $g(7)=16$, two extremal classes, classification of 14/15-point
  7-distance sets. It does not count 17/18-point minimizer classes.
- Bao–Yu, arXiv:2509.00880: 19 points with 8 distances (the hexagon above),
  conjecturing $g(8)=19$. Subset profiles are not tabulated there.
- erdosproblemaday: sokemk (VERIFIED, 21 Dec 2026) proves $M(n)$
  superpolynomial for a density-one set of $n$, leaving the strict-jump
  sizes $d(n+1)>d(n)$ open; $n=17$ is such a jump size (given $g(7)=16$),
  and this package gives $M(17)\ge22$ there by explicit enumeration.
- A Lean development (openagentswarms, Dec 2026) proves infinitely many
  $n$ have non-similar minimizers and density-zero uniqueness; it does not
  give the finite counts $M(17),M(18)$.
- Searches of Zenodo/DataCite and arXiv (Dec 2026 claims) found no table of
  $M(17)$ or $M(18)$ lower bounds. Novelty is claimed only for the explicit
  profile counts 22 and 4, as of the search date.

## Verification

- `profiles.py` enumerates subsets by removed points, axial distance
  formula $d^2=\Delta a^2+\Delta a\Delta b+\Delta b^2$, writes `data.json`
  with one representative per profile.
- `verify.py` is an independent implementation: Cartesian embedding
  $(a+b/2,\frac b2\sqrt3)$, exact `Fraction` arithmetic, subsets enumerated
  by kept points. It re-derives 1/4/22 profiles, checks 8 distances,
  min²=1, max²=16, pair counts $\binom n2$, agreement with `data.json`,
  and negative controls (mutated profile rejected; no 17-subset of the
  hexagon has ≤7 distances; scaling behaviour of profiles).
- `./run.sh` runs both. Clean-copy test recorded in `ADVERSARIAL.md`.

## Caveats

- $d(17)=d(18)=8$ and the $M(n)$ reading depend on Amit's $g(7)=16$,
  a computer-assisted result we did not re-verify. The profile counts
  themselves are unconditional and elementary.
- $M(17)\ge22$ is a lower bound from one hexagon family, not a
  classification of all minimizers.
- No complete solution of #91 and no prize is claimed.
