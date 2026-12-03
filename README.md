# A partial result on Erdős Problem #432 (Straus's coprime sumset question)

**Status: unrefereed. Proved by AI, checked only by AI. No human expert has read it. No formal (Lean) verification. Not a resolution of the problem.**

## Statement

For any function ω(x) → ∞ there are infinite sets A, B ⊂ ℕ such that

- gcd(a+b, a′+b′) = 1 whenever (a,b) ≠ (a′,b′) in A × B, and
- |(A+B) ∩ [1,x]| ≥ x/(log x)^{ω(x)} for arbitrarily large x.

In particular one pair (A,B) has limsup log S(x)/log x = 1, where S(x) = |(A+B) ∩ [1,x]|. B can be taken inside the odd squares and as sparse as desired. The proof is unconditional.

## Scope and prior work

- [Problem #432](https://www.erdosproblems.com/432) asks how dense A+B can be. The trivial upper bound is S(x) ≤ π(x). **This note gives a lower bound along a subsequence only.** It says nothing about lower bounds valid for all large x, and it does not determine the optimal density.
- Previously: [S. Lee](https://github.com/lsngchl/Erdos432) (June 2026) obtained the same x/(log x)^{ω(x)} bound for prime grids **assuming a quantitative Hardy–Littlewood conjecture**, and x^{o(1)} unconditionally along a subsequence. [C. Davis](https://itsdavis.com/solved-conjectures/docs/research-results/straus-coprime-sumset/) (November 2026) obtained any prescribed x^{o(1)} bound at all large scales. We are not aware of an earlier unconditional bound of this strength, but our search was limited (see below) and we make no priority claim.
- Method: the grouped Maynard sieve of Tao–Ziegler (*Infinite partial sumsets in the primes*), a compactness argument to choose columns, and a congruence condition (−n a quadratic non-residue at all small primes, columns odd squares) that keeps later columns coprime to earlier rows.

## A remark on Tao–Ziegler, formulas (4.3)–(4.4)

While checking the sieve input we found that formulas (4.3) and (4.4) of Tao–Ziegler, as printed in both arXiv v4 and the published version, are not mutually consistent (doubling F multiplies the weight sum by 4 but the stated main term by 2; and with (4.3) as printed the weight vanishes when n+h is prime). This looks like a normalization slip and does not affect their theorems as far as we can tell. §3 of the paper therefore derives the needed estimates directly from Polymath8b, Theorems 3.5(i) and 3.6(i). [Revision note in Japanese](ERRATA.md).

## Files

| File | Content |
|---|---|
| `PAPER_EN.md` | The paper (English) |
| `PAPER.md` | The paper (Japanese) |
| `verify.py` | Finite check of the congruence conditions and of a small explicit grid (18 sums, all 153 pairs coprime). It does **not** check the sieve estimates or the limiting argument |
| [ERRATA.md](ERRATA.md) | Revision log: what changed from the first draft and the comparison with the sources |
| [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md) | What was checked, by which system, and what was not |

Reproduce the finite check with `python3 -B verify.py` (standard library only).

## How this was produced

- The proof and the write-up were produced by OpenAI's Codex.
- Refereeing was done by separate Codex sessions and, independently, by Anthropic's Claude. See [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md).
- A human set up and supervised the runs but did not verify the mathematics.

## Known limits of the prior-art search

Searched: arXiv, GitHub (problem-number searches), the repositories of Lee and Davis, google-deepmind/formal-conjectures, teorth/erdosproblems, erdosproblemaday.com, the first page of conjectures.io/results, and the #432 forum thread on erdosproblems.com (one post, June 2026). Not searched or only partly searched: later pages of conjectures.io, vibemathed.com in full, MathOverflow, X.

If you find an error or earlier work, please open an issue.

[Working manuscripts, proofs, certificates, prior work and verification status](WORKING-NOTES.md)
