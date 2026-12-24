# Adversarial verification — Erdős #91 package

Date: 24 Dec 2026. Note on independence: this package was produced by a
single AI agent (Muse Spark 1.3) at depth 2/2, so no independent
subagent reviewer was available. The checks below are a second
implementation and negative controls written to attack the claim, not a
human review. No human mathematician has reviewed this package.

## Second implementation
`verify.py` shares no code path with `profiles.py`:
- `profiles.py`: axial coordinates, $d^2=\Delta a^2+\Delta a\Delta b+\Delta b^2$,
  subsets enumerated by removed points.
- `verify.py`: Cartesian embedding $(a+b/2,\frac b2\sqrt3)$ with exact
  `Fraction` arithmetic (squared distances are rational), subsets
  enumerated by kept points.
Both derive: 19 points → 1 profile; 18 points → 4 profiles;
17 points → 22 profiles; every subset has exactly 8 distinct distances,
$\min^2=1$, $\max^2=16$, and profile multiplicities sum to $\binom n2$.

## Negative controls (in `verify.py`)
- A mutated profile (one multiplicity changed) is rejected against the
  recomputed profile set.
- No 17-point subset of the hexagon has $\le7$ distances (so the count 22
  is not an artefact of including lower-distance sets).
- Scaling check: profiles of a scaled copy agree after the expected
  rescaling, confirming the min/max normalisation argument used to pass
  from distinct profiles to non-similarity.

## Clean-copy test
Copied `publish-91/` to a fresh directory, deleted the generated
`data.json` and `run.log`, ran `./run.sh`:
exit 0, output ends `ALL CHECKS PASSED`, `data.json` regenerated.
The in-place `./run.sh` run is recorded in `run.log` (exit 0).

## What was NOT checked
- Amit's $g(7)=16$ (Hexagon 2610.00534) was not re-verified; the
  $d(17)=d(18)=8$ and $M(17)\ge22$, $M(18)\ge4$ reading is conditional
  on it. The 22/4 profile counts are unconditional.
- Novelty searches (OEIS, Zenodo/DataCite, arXiv Dec 2026,
  erdosproblemaday) are web searches as of 24 Dec 2026, not a proof of
  priority.
