# Erdős Problem #21 (Erdős–Lovász) — 30 lines in PG(2,7) with covering number 8: m(8) ≤ 30

**Outcome class: finite partial result only.** This is not a complete solution
of Erdős Problem #21, not an emerald/diamond, and not eligible for the
original $500 prize (the qualitative linear-bound question was already
answered affirmatively by Kahn, 1994).

## Claim

Let m(r) be as defined by Barát–Wanless (2021, §7): the minimum number of
lines in the projective plane PG(2, r−1) that cannot be covered by r−1
points, i.e. whose covering (transversal) number is r.

We exhibit an explicit set of **30 lines in PG(2,7)** with covering number
exactly 8. Hence

    m(8) ≤ 30.

Barát–Wanless determined m(3)=6, m(4)=10, m(5)=14, m(6)=18, left m(8)
open (their exhaustive deletion search in PG(2,7) only reached 57−13=44
lines), and quoted the oval construction giving (r²+r)/2 = 36 lines for
r=8. The witness here improves that quoted bound by 6. (Their final
sentence prints "(7²+7)/2 = 28", which counts only the secant lines of an
oval; those 28 lines alone do have a 7-cover, as we checked directly, so
28 was not a valid upper bound from that construction.)

This also gives an 8-uniform pairwise intersecting family of 30 sets with
transversal number 8, i.e. g(8) ≤ 30 for the general Erdős–Lovász function
g — but we do **not** claim this improves the best known bound for g(8)
itself, since non-plane constructions may do better. The claim is about
the projective-plane quantity m(8).

## Witness

`witness.json`: points of PG(2,7) are the 57 normalised nonzero triples
over F₇ (first nonzero coordinate scaled to 1), listed in `points`;
`lines` are indices into the same list used as line coefficient triples;
`line_points` gives the 8 points on each of the 30 chosen lines.
Chosen line indices:

    [0, 1, 3, 5, 6, 9, 10, 12, 13, 14, 19, 23, 24, 25, 27, 28, 29, 31,
     32, 35, 36, 37, 43, 45, 48, 51, 52, 53, 54, 55]

Every two lines meet in exactly one point (as in any projective plane),
and no 7 points meet all 30 lines, while any single line is an 8-cover;
so τ = 8.

## Verification (two independent implementations)

- `verify.py` (pure Python): checks 8-uniformity, pairwise intersection,
  and τ=8 by a memoised DFS cover search; includes negative controls
  (10-line subfamily has a 7-cover; disjoint pair rejected; star family
  has a 1-cover). Output ends `PASS tau=8, m = 30`.
- `verify2.c` (C, independent): brute force over **all** C(57,7) =
  264,385,836 seven-point subsets; none meets all 30 lines. Also checks
  all pairwise intersections are exactly 1 and a negative control.
  Compile: `gcc -O2 -o verify2 verify2.c && ./verify2`.

Both were run on a clean copy and passed (2026-12-28).

## How it was found

`search.py`: CEGAR loop. CP-SAT (OR-Tools) chooses 30 of the 57 lines
(point degrees between 2 and 6, line 0 fixed) subject to blocking
constraints from previously found 7-covers S (some chosen line must be
disjoint from S); a DFS cover finder then either produces new 7-covers to
block or proves none exists. It terminated with the witness above after
31 iterations (97 blocking covers). Attempts at 29 lines (CEGAR, and
local search from the 30-line witness, whose 29-line subfamilies have
3–8 seven-covers each) did not find a 29-line example in the time spent;
m(8) ∈ {?, …, 30} remains open below 30. No lower bound beyond the
literature is claimed.

## Novelty check (2026-12-28, before computing and before publishing)

- OEIS A391599 (g(r) values): terms 1,3,6,9,13 only; b-file n=1..5;
  Links: Barát–Wanless, Bloom #21, Kahn, Sivashankar, Tripathi. No m(8)
  value.
- Barát–Wanless, arXiv:2011.04444 §7: m(8) open, oval bound 36 (see the
  28 misprint note above).
- Sivashankar, arXiv:2606.24878: g(r) ≥ 3r−4; no m(8) upper bound.
- Concurrent unreviewed claims found: Osman209/g6-equals-17 (claims
  g(6)=17, 19≤g(7)≤21; no m(8)); RedBeansNotRice/erdos-lovasz-3r-3
  (claims g(r)≥3r−3, g(7)≤23; no m(8)). Neither witness was copied; the
  present witness was found independently by the search above.
- Zenodo/DataCite and web/GitHub searches for m(8)/PG(2,7) covering
  configurations on 2026-12-28 located no smaller configuration.
  A negative search is not proof of priority; no priority is claimed
  beyond this explicit witness.

## References

- P. Erdős, L. Lovász, Problems and results on 3-chromatic hypergraphs,
  1975.
- J. Kahn, On a problem of Erdős and Lovász II: n(r)=O(r), JAMS 7 (1994).
- J. Barát, I. M. Wanless, Intersecting and 2-intersecting hypergraphs
  with maximal covering number, arXiv:2011.04444; J. Combin. Des. 29
  (2021), 193–209. (§7 defines m(r).)
- T. F. Bloom, Erdős Problem #21, erdosproblems.com/21.
- V. Sivashankar, An improved lower bound for the Erdős–Lovász cover
  number problem, arXiv:2606.24878.

## Authorship and disclosure

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes. This work was
produced with Muse (Meta) Spark 1.3. David authorised the work but did
not personally check it. No peer review.
