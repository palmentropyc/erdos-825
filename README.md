# Erdős Problem #825 — Explicit Constant $C = 24$ and Elementary Polynomial $(2+\varepsilon)$ Rough Semiperfectness

Erdős Problem #825 (Benkoski–Erdős 1974) was settled qualitatively by Daniel Larsen (2026) and given the explicit constant $C = 633$ by Kei Hisamoto (2026, arXiv:2607.25278v1). This package proves three new results:

1. **Theorem 1 (by hand):** Every set of $\lceil \frac{18}{5} x^{2/3} \rceil$ primes in $[x, 2x)$ ($x \ge 216{,}000$) has subset sums containing a contiguous interval of length $\lceil 4 x \rceil$ below $2 x^2$.
2. **Theorem 2 & Corollary 1 (by hand):** Completely elementary proof of Larsen's $(2+\varepsilon)$ rough-number theorem with explicit polynomial threshold $L(\varepsilon) = \max(216{,}000, \lceil (42/\varepsilon)^3 \rceil)$, via an 8-line Backwards Block-Descent Lemma.
3. **Theorem 3 (by hand + exact finite Euler product for $p < 512{,}000$):** Every positive integer $n$ with $\sigma(n)/n > 23.30$ (in particular $\sigma(n) > 24 n$) is semiperfect, improving $C = 633$ by more than $26\times$.

## Reproducing the verification
```sh
sh run_all.sh
```
Requires only Python 3 (pure standard library, zero external packages, zero `assert` statements) and finishes in under 1 second. `PROOF.md` contains the complete self-contained proof; `verify_all.py` and `verify_independent.py` perform two independent verifications with positive and negative controls; `NOTES.md` records prior-art searches and proof development notes.

## Use of AI
This mathematical note, proof, and verification code were written by Google Gemini in Antigravity at Daniel Seijo's request, and self-checked with two independent pure-Python verification scripts (`verify_all.py` and `verify_independent.py`). On 31 December 2026, after a review asked for it, Claude Opus 5.6 in Claude Code checked Steps (I)–(V) of the proof of Theorem 2 by hand and wrote the paragraph "Accounting" there; no statement changed. No human mathematician has reviewed this work.
