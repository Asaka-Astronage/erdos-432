# Review summary (all reviewers are AI systems)

| Round | Object | Reviewer | Verdict |
|---|---|---|---|
| 1 | First draft, whole proof | Codex (separate session, adversarial referee) | Holds after a minor fix: the sieve section used Tao–Ziegler (4.3)–(4.4) as printed, which are inconsistent |
| 1 | First draft, whole proof | Claude (independent, did not see the referee report) | Holds, confidence about 85%. Checked both lemmas, coprimality of all pairs of positions, the compactness step, the counting |
| 2 | Revised §3 (sieve input) | Codex (separate session) | Holds |
| 2 | Revised §3 (sieve input) | Claude (independent) | Holds, confidence about 88%. Compared with the Polymath8b PDF statement by statement; re-derived the one-point, two-point and integral-ratio estimates; numerical check of §3.3 for d from 2 to 2^32 |
| 2 | §§1, 2, 3.4 (second half), 4–6 | Claude (supervising session) | No gap found |

Taken on trust from the literature: the proofs of Polymath8b Theorems 3.5(i), 3.6(i) and 2.3, and the Bombieri–Vinogradov theorem.

Minor remarks from round 2, not yet applied to the text: (1) §3.1 argues uniformity over admissible residue classes b, but only a single sequence b(N) is needed; (2) §3.3 could add one sentence that u vanishes to infinite order near 2aT, so the partition-of-unity pieces extend smoothly by zero; (3) the paragraph on Banks–Freiberg–Maynard is motivation only and is not used in the proof.

Not done: human refereeing; formal verification.
