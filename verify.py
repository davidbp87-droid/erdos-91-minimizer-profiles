#!/usr/bin/env python3
"""Independent verifier for the Erdos #91 finite claim.

Deliberately does NOT reuse profiles.py's distance formula: points are
embedded as (a + b/2, (b/2)*sqrt(3)) and squared distances are computed
with exact Fractions as dx^2 + 3*(db/2)^2.  Subsets are enumerated by
choosing the kept points directly (not the removed ones).
"""
import itertools, collections, json, sys
from fractions import Fraction

PTS = [(a, b) for a in range(-2, 3) for b in range(-2, 3)
       if max(abs(a), abs(b), abs(a + b)) <= 2]
assert len(PTS) == 19

def dist2(p, q):
    dx = Fraction(p[0] - q[0]) + Fraction(p[1] - q[1], 2)
    dycoef = Fraction(p[1] - q[1], 2)          # y = dycoef*sqrt(3)
    d = dx * dx + 3 * dycoef * dycoef
    assert d.denominator == 1
    return int(d)

def profile(S):
    c = collections.Counter(dist2(p, q) for p, q in itertools.combinations(S, 2))
    return tuple(sorted(c.items()))

def main():
    data = json.load(open("data.json"))
    expected = {19: 1, 18: 4, 17: 22}
    for n in (19, 18, 17):
        profs = {}
        for S in itertools.combinations(PTS, n):
            profs.setdefault(profile(S), 0)
            profs[profile(S)] += 1
        assert len(profs) == expected[n], (n, len(profs))
        # every profile: exactly 8 distances, min^2=1, max^2=16, pair count
        for pr in profs:
            assert len(pr) == 8, pr
            assert pr[0][0] == 1 and pr[-1][0] == 16, pr
            assert sum(v for _, v in pr) == n * (n - 1) // 2, pr
        # data.json agrees (profiles and multiplicities)
        reps = data["sizes"][str(n)]["representatives"]
        assert data["sizes"][str(n)]["distinct_profiles"] == expected[n]
        seen = {}
        for r in reps:
            pr = tuple(tuple(x) for x in r["profile"])
            seen[pr] = r["subsets_with_this_profile"]
            S = [p for p in PTS if list(p) not in r["removed"]]
            assert len(S) == n and profile(S) == pr
        assert seen == profs, n
        print(f"n={n}: {len(profs)} profiles, all 8 distances, min2=1 max2=16 OK")
    # Negative controls
    reps17 = data["sizes"]["17"]["representatives"]
    pr = [list(x) for x in reps17[0]["profile"]]
    pr[0][1] += 1  # mutate one multiplicity
    assert tuple(tuple(x) for x in pr) not in {
        tuple(tuple(x) for x in r["profile"]) for r in reps17}
    # A 17-subset cannot have <=7 distances within this hexagon family:
    for S in itertools.combinations(PTS, 17):
        assert len(profile(S)) == 8
    # Similarity logic: scaling a representative by 2 scales squared
    # distances by 4 but keeps multiplicities; distinct profiles at the
    # SAME min/max (1 and 16) therefore cannot be similar.
    S = [p for p in PTS if list(p) not in reps17[0]["removed"]]
    scaled = [(2 * a, 2 * b) for a, b in S]
    assert [v for _, v in profile(scaled)] == [v for _, v in profile(S)]
    assert [k for k, _ in profile(scaled)] == [4 * k for k, _ in profile(S)]
    print("negative controls OK")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
