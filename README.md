# A subsequence lower bound for pairwise coprime sumsets

This working preprint on [Erdős Problem 432](https://www.erdosproblems.com/432)
proves the existence of infinite positive-integer sets $A,B$ whose sums are
pairwise coprime for distinct ordered pairs, with

$$ \limsup_{x\to\infty}\frac{\log |(A+B)\cap[1,x]|}{\log x}=1. $$

The manuscript gives a stronger subsequence estimate with an arbitrarily
slowly diverging logarithmic power. It is a partial result about the
subsequence density. See the paper for the quantifiers.

- [English preprint](PAPER_EN.md)
- [Japanese preprint](PAPER.md)
- [Source note on the sieve argument](ERRATA.md)
- [Finite arithmetic checker](verify.py), run with `python3 verify.py`

The revised sieve argument was checked by ChatGPT and Claude Opus. The
Python verifier tests finite arithmetic examples. The analytic proof awaits
external mathematical review.

Related prior work includes [Sungchul Lee's conditional and unconditional bounds](https://github.com/lsngchl/Erdos432)
and [Davis's constructions and progress report](https://itsdavis.com/solved-conjectures/docs/research-results/straus-coprime-sumset/).
