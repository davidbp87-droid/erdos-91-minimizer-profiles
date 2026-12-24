#!/usr/bin/env python3
"""Erdos #91 finite data: distance profiles of subsets of the side-2
triangular-lattice hexagon (19 points).

Axial coordinates (a,b) with max(|a|,|b|,|a+b|)<=2 embed as
a*(1,0)+b*(1/2,sqrt(3)/2); squared distance between points differing
by (da,db) is da^2+da*db+db^2 (exact integer).
"""
import itertools, collections, json

PTS = [(a, b) for a in range(-2, 3) for b in range(-2, 3)
       if max(abs(a), abs(b), abs(a + b)) <= 2]

def profile(S):
    c = collections.Counter()
    for (a, b), (d, e) in itertools.combinations(S, 2):
        da, db = a - d, b - e
        c[da * da + da * db + db * db] += 1
    return tuple(sorted(c.items()))

def main():
    out = {"hexagon_points": PTS, "sizes": {}}
    for n in (19, 18, 17):
        groups = {}
        for rem in itertools.combinations(PTS, 19 - n):
            S = [p for p in PTS if p not in rem]
            groups.setdefault(profile(S), []).append(rem)
        reps = []
        for pr, rems in sorted(groups.items()):
            reps.append({
                "removed": rems[0],
                "profile": pr,
                "subsets_with_this_profile": len(rems),
            })
        out["sizes"][str(n)] = {
            "distinct_profiles": len(groups),
            "representatives": reps,
        }
        print(n, "distinct profiles:", len(groups))
    with open("data.json", "w") as f:
        json.dump(out, f, indent=1)
    print("wrote data.json")

if __name__ == "__main__":
    main()
