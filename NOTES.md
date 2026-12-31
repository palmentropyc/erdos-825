# Research Notes and Prior-Art Log — Erdős Problem #825

## 1. Candidate Screening (2026-12-29)

Screened four assigned prize candidates (`#2`, `#825`, `#27`, `#1134`):
- `python3 ops/mm.py 2` -> `open for partials | counted partials: 1 | set aside: 0`
- `python3 ops/status.py 2` -> `status: solved | claim: disproved | claims 4: FFKPY 2005, Hough 2013, BBMST 2018, CFT 2022`. Existing submission `y683yv` (Ali Uyar, 2026-12-07, PARTIAL): lowered Dai–Li–Li–Yi's 13,278 to 13,224 with a 12,392-module Lean proof + C++.
- `python3 ops/mm.py 27` -> `open for partials | counted partials: 3 | set aside: 0`
- `python3 ops/status.py 27` -> `status: solved | claim: disproved`. Three verified small-$N$ exact tables (`y28qkh`, `9ai4o0`, `5ql9fo`).
- `python3 ops/mm.py 1134` -> `open for partials | counted partials: 1 | set aside: 0`
- `python3 ops/status.py 1134` -> `status: solved | claim: disproved`. One verified submission (`es7rth`, Iban Ameztoy, 2026-12-28) proving $N^\tau \le 2 + 4(1+\lfloor\log_2 N\rfloor)D(N)$ and $D(N) \le 24 N^\tau$ in Lean.
- `python3 ops/mm.py 825` -> `open for partials | counted partials: 0 | set aside: 0`
- `python3 ops/status.py 825` -> `status: solved | claim: proved | updated 2026-10-08 | claims 1: 2026_01_31_larsen`.
- Verified none of `2, 825, 27, 1134` appear in `problemas.json["cerrados"]`.

Selected **#825** as highest ROI: zero counted MathMining partials, clean elementary structure, and huge room for a genuinely new all-$n$ quantitative and methodological improvement over both Larsen (2026, qualitative circle method) and Hisamoto (2026, explicit $C = 633$ at $L = 8.371 \times 10^{45}$).

## 2. Prior-Art Searches on Erdős Problem #825

Every search below was executed on 2026-12-29:

1. **COUNTED.md & MathMining:**
   - `grep -E '^(2|825|27|1134):' COUNTED.md` -> no entry for `825` (0 counted submissions).
   - `https://erdosproblemaday.com/report/825` -> `Not found`.
   - `https://erdosproblemaday.com/problem/825` -> confirmed statement, status PROVED (Lean), $25 prize, OEIS A006037 and A330244, no listed attempts.
2. **Formal Conjectures & Public Lean Repos:**
   - `FormalConjectures/ErdosProblems/825.lean` -> exact formalization of `erdos_825` and `necessary_cond` ($C > 2$ via $70$); links to `plby/lean-proofs`.
   - `plby/lean-proofs/src/latest/ErdosProblems/Erdos825.lean` -> Lean formalization of Daniel Larsen's circle-method proof, using `L = 2^12` and `A = Real.exp(2 * roughMassTarget)` (non-sharp astronomical constant).
   - `python3 ops/ghtree.py 825` -> hits in `grandchallenge/MATH-PROGRAMME` (`0825.md`), `rjwalters/lean-genius` (`Erdos825Problem.lean`, `erdos-825-oq-03` = odd weird numbers #470), `plby/lean-proofs` (`Erdos825.lean`).
3. **Hexagon & Nistal:**
   - `python3 -I ops/hexagrep.py '825|weird|pseudoperfect|semiperfect|Larsen'` -> `matches 0`.
   - `grep -iE '825|weird|pseudoperfect' ops/nistal.txt` -> 0 matches.
4. **Zenodo / DataCite / OpenAlex:**
   - `python3 -I ops/ztitle.py 825` -> two Zenodo records on 2026-12-29 by Bitmatico (`10.5281/zenodo.25736800` / `25736801`): *Erdős Problem 825, finite data: the sixth record of $\sigma(n)/n$ among weird numbers, and no further record up to $10^{16}$*. Read metadata via Zenodo API: confirms finite search for OEIS A330244 ($a(6) = 2193863412230$, ratio $\approx 2.07169$) and explicitly states Larsen (2026) proved $C$ exists and Hisamoto (2026, `arXiv:2607.25278`) proved $C = 633$.
   - `python3 -I ops/prior.py 'Erdős Problem 825' 'weird numbers abundancy'` -> returned Bitmatico (2026-12-29), Hisamoto (`arXiv:2607.25278`, 2026-07-29), and Reid Kawane (2026-12-06/09, Zenodo `24995153`, on Erdős #470 odd weird numbers). No other bounds on #825.
   - `python3 -I ops/dcs.py 'descriptions.description:"semiperfect" AND descriptions.description:"abundancy"' 'descriptions.description:"pseudoperfect" AND descriptions.description:"abundancy"' 'creators.name:"Hisamoto, Kei"' 'creators.name:"Larsen, Daniel"'` -> 0 hits for semiperfect+abundancy, 4 hits for pseudoperfect+abundancy (Kawane on #470), 1 hit for Hisamoto (`2607.25278`), 26 hits for Larsen (none improving $C = 633$).
5. **Primary papers opened and read in full:**
   - `github.com/Larsen-Daniel/Erdos-825` (`825.tex`, main branch only, verified via `gh api repos/Larsen-Daniel/Erdos-825/branches` -> `main`): circle-method proof of Theorem 1 (for all $\varepsilon > 0$ there exists $L$ such that $L$-rough $\sigma(n)/n > 2+\varepsilon$ implies pseudoperfect). No explicit $C$ or $L(\varepsilon)$.
   - `arXiv:2607.25278v1` (downloaded via `ops/axget.py` abs and pdf, confirmed only v1 exists): Kei Hisamoto, *On weird numbers with high abundancy index* (July 28, 2026). Proves Theorem 1.1: $\sigma(n)/n > 633 \implies n$ is semiperfect, using $L = 8.371 \times 10^{45}$, prime block size $> 2x/(\log x)^2 + 10$, prime conormality $\sum 1/p > 1 + 9/(2L)$, and a $\pi^2/6$ factor.
6. **GitHub repo and issue searches (staggered by 7 s):**
   - `sh ops/ghprior.sh 825` -> `Larsen-Daniel/Erdos-825`, `vibemathing/problem-erdosproblems-825` (checked README: empty harness template), `plby/lean-proofs`, `FormalConjectures`.
   - 6 repo searches (`weird abundancy`, `semiperfect abundancy`, `pseudoperfect abundancy`, `Hisamoto weird`, `Larsen pseudoperfect`, `Benkoski weird`) -> 0 matching repositories.
   - `gh api -X GET search/issues -f q='weird abundancy'` -> only `open-math-agents` PRs on Erdős #470 (odd weird numbers).
   - `gh api -X GET search/issues -f q='repo:1337isnot1337/solved-conjectures 825'` -> unrelated issue #825 (Mallik–Diwan–Kothari).
   - Web searches for `"2607.25278"` and `"weird numbers" "abundancy" "2026"` -> no paper improving Hisamoto's $C = 633$ or proving an elementary $O(\varepsilon^{-3})$ bound for Larsen's $(2+\varepsilon)$ theorem.

## 3. Proof Development, Caught Subtleties, and Failed Attempts

1. **Discarded two-line corollary:** Erdős's qualitative $\varepsilon n$ divisor-size suggestion follows in two lines from Larsen's Theorem 1 (take $L = \max(L_{\text{Larsen}}(1/10), \lceil 1/\varepsilon \rceil)$). We did *not* claim the qualitative statement as novel; only our explicit quantitative Corollary 2 (from our explicit Theorem 2) is included as a minor corollary alongside our three main theorems.
2. **Caught subtlety in composite divisor conormality:** Our first attempt to replace Hisamoto's $\sum 1/p > 1$ by $\prod(1+1/p) > 2$ applied Hisamoto's Proposition 3.1 directly to $B = \mathrm{Div}^*(N')$. An adversarial test revealed a genuine obstruction: if an earlier prefix $N_T$ happens to satisfy $\sigma(N_T) = 2 N_T + 2$ (which for odd $N_T$ can NEVER be semiperfect because $2$ is not a sum of distinct odd divisors!), then stopping at $T$ cannot work. We resolved this completely via the **Backwards Block-Descent Lemma (Lemma 5)**: working at the block level with telescoping weights $w_r = \sigma(N_r)/N_r - \sigma(N_{r-1})/N_{r-1}$, descending from $k_1 = R$ guarantees both $\sum_{r=0}^k w_r > 1 + 1/y_k$ and $\sum_{r=j+1}^k w_r > 3/(2 y_j)$ for every $j < k$, eliminating all interleaving and all zero-slack edge cases cleanly.
3. **Caught subtlety in Step (III) of Theorem 2:** An initial draft appended $a b$ ($\omega(b) < h$) immediately after $a A_{\text{lo}}$, overlooking that a product of $h - 1$ large primes in $G_k$ can exceed the product $A_{\text{lo}}$ of $h$ small primes. Appending $a b$ immediately after $a A_{\text{hi}}$ fixes this completely, since any product of $\le h - 1$ distinct primes in $G_k$ is strictly less than the product $A_{\text{hi}}$ of the $h$ largest primes in $G_k$.
4. **Caught subtlety in Corollary 2 ($\varepsilon n$ divisors):** We noticed before finalizing that Proposition 1 ($\rho \le 2/5$) must *not* be applied to Corollary 2, because an integer $n$ whose $L$-smooth part is semiperfect (e.g. divisible by $6$) can fail to have a representation using divisors $\le \varepsilon n$. Corollary 2 therefore uses the full Euler product $\prod_{p < L} \frac{p}{p-1}$.
5. **Optimizing Theorem 1 for uniform analytic verification:** Recycling unused primes from Step A (retaining exactly $c_0 = \lceil 2.87 t \rceil$ disjoint pairs) cut the density constant $C_0$ roughly in half. Splitting the Lemma 4 amplification into 3 rounds with case splits $H_0 \lessgtr x/8$ and $H_1 \lessgtr x/4$ made every inequality $M$-independent and monotone in $t = x^{1/3} \ge 60$, enabling exact `Fraction` verification at $t_0 = 60$.
6. **Smooth-part bound choice:** A 760-leaf computer tree over primes $\le 23$ gave $\rho \approx 0.385$ (giving $C \approx 22.4$), whereas a clean hand-checkable 19-witness case analysis gives $\rho \le \frac{2}{5} = 0.400$ and $C < 23.30 < 24$. We chose the 19-witness proof for transparency, complete hand-checkability, and zero reliance on a large search tree.

## 4. Honest Doubts and Limits

- Pushing $C$ below $20$ via rough-number reduction alone is limited by the Euler product $\prod_{p < L} \frac{p}{p-1} \asymp \log L$ and the $x^{2/3}$ vs $x/\log x$ crossover near $x \sim 10^5$. Replacing $x^{2/3}$ by an explicit $O(\sqrt{x})$ subset-sum interval theorem (à la Sárközy / Conlon–Fox–Pham) could potentially lower $L$ to $\sim 10^4$ and $C$ to $\sim 15$, but would require substantially heavier additive-combinatorial machinery and still cannot approach the conjectured $C = 3$ or the odd-weird barrier $C = 4$.
- Every single step of our proof has been checked by two independent pure-Python scripts, but no human mathematician has reviewed the manuscript.

## 5. Change after review (2026-12-31)

A review (submission `e5rrab`) asked for a short account of why Step (III) of Theorem 2 covers every divisor exactly once. `PROOF.md` now has a paragraph "Accounting" after Step (IV): a table of the pairs $(a, b)$ that each step adds, the reason why the choice of the prime $q$ in $a = a' q$ creates no repetition, and the same count for Steps (IV) and (V). Claude Opus 5.6 in Claude Code wrote it after going through Steps (I)–(V) by hand. No statement, constant or program changed.
