**Status note:** The printed question of Erdős Problem #825 was already settled qualitatively by Daniel Larsen (January 2026), and an explicit constant $C = 633$ was proved by Kei Hisamoto (July 2026, arXiv:2607.25278v1). This partial contribution proves a new elementary $x^{2/3}$ prime subset-sum interval theorem, gives an elementary proof of Larsen's $(2+\varepsilon)$ rough-number theorem with explicit polynomial $L(\varepsilon) = O(\varepsilon^{-3})$, and lowers the explicit constant in #825 from $C = 633$ to $C = 24$ (certified $< 23.30$).

Repository: https://github.com/palmentropyc/erdos-825

### Statement
Erdős Problem #825 (Benkoski and Erdős, 1974; Guy Problem B2, $25 prize) asks whether there exists an absolute constant $C > 0$ such that every positive integer $n$ with $\sigma(n) > C n$ is semiperfect (a sum of distinct proper divisors of $n$), i.e., whether $\sigma(n)/n$ is bounded above on weird numbers. Erdős also suggested that as $C \to \infty$ only proper divisors at most $\varepsilon n$ need to be used.

### Known
- Benkoski and Erdős (1974) posed the problem and showed $C > 2$ ($n = 70$, $\sigma(70)/70 = 144/70$).
- Daniel Larsen (2026, `github.com/Larsen-Daniel/Erdos-825`; Lean formalization in `plby/lean-proofs`) proved via the circle method that for every $\varepsilon > 0$ there exists $L(\varepsilon)$ such that every $L(\varepsilon)$-rough integer $m$ with $\sigma(m)/m > 2 + \varepsilon$ is semiperfect, settling #825 qualitatively without an explicit $C$ or $L(\varepsilon)$.
- Kei Hisamoto (2026, `arXiv:2607.25278v1`) proved $C = 633$ via an elementary slowly-growing-sequence (SGS) method, requiring prime block size $> 2x/(\log x)^2 + 10$, $x > 2592(\log x)^{21}$ ($L = 8.371 \times 10^{45}$), and prime-reciprocal sum $> 1 + 9/(2L)$ (factor $e$ rather than $2$).
- Bitmatico (December 2026, Zenodo `10.5281/zenodo.25736801`) published finite record data for OEIS A330244 up to $10^{16}$. There are zero counted MathMining submissions on #825 as of 29 December 2026.

### Result
1. **Theorem 1 (Elementary $x^{2/3}$ Subset-Sum Interval Theorem — proved by hand):** For every real $x \ge 216{,}000$ and every set $P \subset [x, 2x)$ of primes with $|P| \ge m := \lceil \frac{18}{5} x^{2/3} \rceil$, there exist integers $E, F \ge 1$ with $E < 2 m x < 2 x^2$ and $F \ge \lceil 4 x \rceil$ such that $E + \{0, 1, \dots, F\} \subseteq \Sigma(P)$.
2. **Theorem 2 & Corollary 1 (Sharp Elementary $L$-Rough Semiperfectness — proved by hand):** For every integer $L \ge 216{,}000$, every $L$-rough integer $m$ with
   $$\frac{\sigma(m)}{m} > \Lambda(L) := \left(2 + \frac{4}{L}\right) \exp\!\left(\frac{1}{L-1} + \frac{2}{L} + \frac{18/5}{1 - 2^{-1/3}} L^{-1/3}\right)$$
   is semiperfect. In particular, for every $\varepsilon \in (0, 1]$, taking $L(\varepsilon) := \max(216{,}000, \lceil (42/\varepsilon)^3 \rceil)$ makes every $L(\varepsilon)$-rough integer with $\sigma(m)/m > 2 + \varepsilon$ semiperfect (elementary proof of Larsen's $(2+\varepsilon)$ theorem with $L(\varepsilon) = O(\varepsilon^{-3})$).
3. **Theorem 3 (Explicit Bound $C = 24$ for #825 — proved by hand plus exact finite Euler product for $p < 512{,}000$):** Every positive integer $n$ with $\sigma(n)/n > 23.30$ (in particular $\sigma(n) > 24 n$) is semiperfect, improving Hisamoto's $C = 633$ by more than $26\times$.
4. **Corollary 2 (Small-Divisor Bound — proved by hand):** For $\varepsilon \in (0, 1)$ and $L = \max(216{,}000, \lceil 1/\varepsilon \rceil)$, every $n$ with $\sigma(n)/n > \Lambda(L) \prod_{p < L} \frac{p}{p-1}$ is a sum of distinct proper divisors all $\le \varepsilon n$.

### Method
1. **Path matching + 3-round residue-class pairing + residue covering (Theorem 1):** Pigeonhole over even gaps $M < B$ and path matching yield $c_0 \ge 2.87 x^{1/3}$ disjoint pairs of difference $M$; recycling unused primes into three rounds of top-bottom residue-class pairing amplifies the arithmetic progression past $2(M-1)x + 4x$; $M-1$ primes coprime to $M$ cover $\mathbb{Z}/M\mathbb{Z}$. This drops the block-density threshold from $x/(\log x)^2$ at $L = 8.37 \times 10^{45}$ to $3.6 x^{2/3}$ at $L = 216{,}000$ (40 orders of magnitude in $L$).
2. **Backwards Block Descent (Theorem 2):** An 8-line descending induction on telescoping block weights $w_r = \sigma(N_r)/N_r - \sigma(N_{r-1})/N_{r-1}$ replaces prime conormality ($\sum 1/p > 1$, factor $e$) by the sharp threshold $\prod(1+1/p) > 2 + 4/L$.
3. **Smooth-part reduction (Theorem 3):** Factoring $n = n_{\text{sm}} n_{\text{rg}}$ avoids the $\pi^2/6$ prime-power loss, and 19 explicit small semiperfect witnesses ($6$ to $26{,}565$) force $\sigma(n_{\text{sm}})/n_{\text{sm}} \le \frac{2}{5} \prod_{p < L} \frac{p}{p-1}$ for every non-semiperfect $n$. At $L = 512{,}000$, $\prod_{p < L} \frac{p}{p-1} \approx 23.4165$ gives $C < 23.30 < 24$.

### How to check
Run `sh run_all.sh` ($< 1\text{ s}$, pure Python 3 stdlib, zero `assert`). It executes `verify_all.py` (sieve + scaled `Fraction` intervals + bitset DP) and `verify_independent.py` (deterministic Miller–Rabin + 50-digit `Decimal` + backtracking + per-$M$ integer checks), with positive and negative controls.

### What is not ours
The qualitative solution of #825 and $(2+\varepsilon)$ rough-number theorem are due to Larsen (2026); the SGS single-block framework is due to Hisamoto (2026); the problem and $C > 2$ are due to Benkoski and Erdős (1974). Written by Google Gemini in Antigravity at Daniel Seijo's request and self-checked with pure-Python scripts; the paragraph "Accounting" in the proof of Theorem 2 was added by Claude Opus 5.6 after a review; no human mathematician has reviewed this work.

### Status
Partial result (all-$n$ quantitative improvement and elementary polynomial-$(2+\varepsilon)$ proof on a settled problem).
