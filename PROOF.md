# Elementary $x^{2/3}$ Subset-Sum Intervals, Polynomial $(2+\varepsilon)$ Rough Semiperfectness, and an Explicit Constant $C = 24$ for Erdős Problem #825

## 1. Problem Statement and Background

A positive integer $n$ is called **pseudoperfect** (or **semiperfect**) if $n$ can be written as a sum of distinct proper divisors of $n$. Its **abundancy index** is $\sigma(n)/n$, where $\sigma(n) = \sum_{d \mid n} d$. An abundant number ($\sigma(n)/n > 2$) that is not semiperfect is called a **weird number** (the smallest being $70$, with $\sigma(70)/70 = 144/70 \approx 2.057$).

**Erdős Problem #825** (Benkoski and Erdős, 1974; Guy's Problem B2, \$25 prize) asks:

> Is there an absolute constant $C > 0$ such that every positive integer $n$ with $\sigma(n) > C n$ is a sum of distinct proper divisors of $n$?

Equivalently, is $\sigma(n)/n$ bounded above over all weird numbers? A related suggestion of Erdős asks whether, as $C \to \infty$, one needs only proper divisors of size at most $\varepsilon n$ (with $\varepsilon \to 0$).

### Prior work (what is already known, and not ours)

- **Main question settled qualitatively:** Daniel Larsen (January 2026, `github.com/Larsen-Daniel/Erdos-825`; formalized in Lean in `plby/lean-proofs`) answered Erdős Problem #825 in the affirmative via a rough-number reduction, a greedy pullback, and a weighted unit-fraction circle method. Specifically, Larsen proved that for every $\varepsilon > 0$ there exists $`L(\varepsilon)`$ such that every $`L(\varepsilon)`$-rough integer $m$ (all prime factors $`\ge L(\varepsilon)`$) with $\sigma(m)/m > 2 + \varepsilon$ is semiperfect. Neither an explicit constant $C$ nor an explicit dependence of $`L(\varepsilon)`$ on $\varepsilon$ was given in Larsen's paper.
- **First explicit constant $C = 633$:** Kei Hisamoto (July 2026, `arXiv:2607.25278v1`, *On weird numbers with high abundancy index*) gave an elementary slowly-growing-sequence (SGS) proof showing that every $n$ with $\sigma(n)/n > 633$ is semiperfect. Hisamoto's argument requires dyadic prime blocks $[x, 2x)$ of density $> 2x/(\log x)^2 + 10$ with $x > 2592(\log x)^{21}$ (forcing $L = 8.371 \times 10^{45}$), a conormality condition on individual primes requiring $\sum_{p \in P_{\text{good}}} 1/p > 1 + 9/(2L)$ (corresponding to $\prod (1+1/p) > e \approx 2.718$ rather than $2$), and a separate factor $\pi^2/6$ when passing from $\sigma(n)/n$ to $\prod(1+1/p)$.
- **Finite data on records:** Bitmatico (December 2026, `doi:10.5281/zenodo.25736801`) computed the sixth record of $\sigma(n)/n$ among weird numbers (OEIS A330244: $a(6) = 2193863412230$, ratio $\approx 2.07169$) and verified no further record up to $10^{16}$. As of 29 December 2026, there are zero counted partial submissions on MathMining for Problem #825.
- **Lower bound and conjectured value:** Since $70$ is weird, any valid constant satisfies $C > 2$. It is conjectured that $C = 3$ suffices; Desmond Weisenberg observed that any weird number with $\sigma(n)/n \ge 4$ must be divisible by an odd weird number (whose existence is Erdős Problem #470).

---

## 2. Main Results

For any finite set $`S \subset \mathbb{Z}_{\ge 0}`$, write $\Sigma(S) := \left\lbrace\sum_{a \in A} a : A \subseteq S\right\rbrace$ for its set of subset sums, and for $`F \in \mathbb{Z}_{\ge 0}`$ write $I(F) := \lbrace0, 1, \dots, F\rbrace$. We say $m \ge 1$ is **$`L`$-rough** if every prime factor of $m$ is at least $L$.

### Theorem 1 (Elementary $x^{2/3}$ Subset-Sum Interval Theorem for Primes)
*Proved by hand (all inequalities monotone in $`t = x^{1/3} \ge 60`$, verified in exact rational arithmetic).*
Let $x \ge 216{,}000$ be a real number, and let $P \subset [x, 2x)$ be a set of primes with $|P| \ge m := \lceil \frac{18}{5} x^{2/3} \rceil$. Then there exist integers $E, F \ge 1$ with $E < 2 m x < 2 x^2$ and $F \ge \lceil 4 x \rceil$ such that
$$E + I(F) \subseteq \Sigma(P).$$

### Theorem 2 (Sharp Elementary $`L`$-Rough Semiperfectness via Backwards Block Descent)
*Proved by hand.*
Let $L \ge 216{,}000$ be an integer, and define
$$\Lambda(L) := \left(2 + \frac{4}{L}\right) \exp\negthinspace\left(\frac{1}{L - 1} + \frac{2}{L} + \frac{18/5}{1 - 2^{-1/3}}\thinspace L^{-1/3}\right).$$
Then every $`L`$-rough integer $m \ge 1$ with $\sigma(m)/m > \Lambda(L)$ is semiperfect.

### Corollary 1 (Elementary Proof of Larsen's $(2+\varepsilon)$ Theorem with Polynomial $`L(\varepsilon)`$)
*Proved by hand from Theorem 2.*
For every $\varepsilon \in (0, 1]$, setting
$$L(\varepsilon) := \max\negthinspace\left(216{,}000,\thickspace \left\lceil \left(\frac{42}{\varepsilon}\right)^3 \right\rceil\right),$$
every $`L(\varepsilon)`$-rough integer $m \ge 1$ with $\sigma(m)/m > 2 + \varepsilon$ is semiperfect.

### Theorem 3 (Explicit Bound $C = 24$ for Erdős Problem #825)
*Proved by hand up to one exact finite Euler product over the $`42{,}445`$ primes below $`512{,}000`$, verified by two independent pure-Python programs (scaled integer interval arithmetic and 50-digit Decimal arithmetic).*
Every positive integer $n$ satisfying
$$\frac{\sigma(n)}{n} > 23.30$$
(in particular, every $n$ with $\sigma(n) > 24 n$) is semiperfect. Equivalently, every weird number $n$ satisfies $\sigma(n)/n \le 23.30 < 24$. This improves Hisamoto's explicit constant $C = 633$ by more than a factor of $26$.

### Corollary 2 (Explicit Quantitative Small-Divisor Bound)
*Proved by hand from Theorem 2.*
For every $\varepsilon \in (0, 1)$, let $L := \max(216{,}000, \lceil 1/\varepsilon \rceil)$. Then every positive integer $n$ with
$$\frac{\sigma(n)}{n} > \Lambda(L) \prod_{p < L} \frac{p}{p - 1}$$
can be written as a sum of distinct proper divisors of $n$, every one of which is at most $\varepsilon n$.

---

## 3. Preliminary Lemmas

Recall two elementary facts about semiperfect numbers and subset sums:
- **Inheritance:** If $d \mid n$ and $d$ is semiperfect ($d = \sum_{a \in S} a$ with $`S \subseteq \mathrm{ProperDiv}(d)`$), then $n = \sum_{a \in S} a (n/d)$ expresses $n$ as a sum of distinct proper divisors of $n$, so $n$ is semiperfect.
- **Slowly Growing Sequences (SGS):** If $F \ge 1$ and $d_1, d_2, \dots, d_k$ are positive integers satisfying $d_i \le F + \sum_{j < i} d_j + 1$ for every $1 \le i \le k$, then by induction on $k$,
$$I(F) + \sum_{i=1}^k \lbrace0, d_i\rbrace = I\negthinspace\left(F + \sum_{i=1}^k d_i\right).$$
In particular, if $d_1 \le F + 1$ and $d_i \le 2 d_{i-1}$ for $i \ge 2$, or if $d_i \le F + \sum_{j < i} d_j$, the interval property is preserved with no gaps.

### Lemma 1 (Residue-Class Covering)
Let $M \ge 2$ be an integer, and let $q_1, \dots, q_{M-1}$ be $M - 1$ distinct integers with $\gcd(q_i, M) = 1$ for every $1 \le i \le M - 1$. Then $\Sigma(\lbrace q_1, \dots, q_{M-1}\rbrace)$ contains at least one element in every residue class modulo $M$.

*Proof.* Define $S_0 := \lbrace0\rbrace \subseteq \mathbb{Z}/M\mathbb{Z}$ and $S_k := S_{k-1} \cup (S_{k-1} + q_k \bmod M)$ for $1 \le k \le M - 1$. If $S_{k-1} \neq \mathbb{Z}/M\mathbb{Z}$, we cannot have $S_{k-1} + q_k = S_{k-1}$ in $\mathbb{Z}/M\mathbb{Z}$, because then $S_{k-1}$ would be invariant under adding $q_k$, and since $\gcd(q_k, M) = 1$, $q_k$ generates $\mathbb{Z}/M\mathbb{Z}$, forcing $S_{k-1} = \mathbb{Z}/M\mathbb{Z}$. Hence $|S_k| \ge |S_{k-1}| + 1$ whenever $|S_{k-1}| < M$. By induction, $|S_{M-1}| = M$, so $S_{M-1} = \mathbb{Z}/M\mathbb{Z}$. $\square$

### Lemma 2 (Arithmetic Progression plus Complete Residue System)
Suppose $`A, R \subset \mathbb{Z}_{\ge 0}`$ are finite sets such that:
1. $E_0 + M \cdot I(s) \subseteq A$ for integers $E_0 \ge 0$, $M \ge 1$, $s \ge 0$;
2. $R$ meets every residue class modulo $M$, and every $r \in R$ satisfies $0 \le r \le U$ for an integer $U \ge 0$;
3. $M s \ge U + F$ for an integer $F \ge 0$.

Then $(E_0 + U) + I(F) \subseteq A + R$.

*Proof.* Let $z = E_0 + U + v$ with $0 \le v \le F$. Choose $r \in R$ with $r \equiv z - E_0 \pmod M$, so $z - E_0 - r = j M$ for an integer $j$. Since $r \le U$ and $v \ge 0$, we have $j M = U + v - r \ge 0$, hence $j \ge 0$. Since $r \ge 0$ and $v \le F$, we have $j M = U + v - r \le U + F \le M s$, hence $j \le s$. Thus $E_0 + j M \in A$ and $r \in R$, giving $z = (E_0 + j M) + r \in A + R$. $\square$

### Lemma 3 (Frequent Even Difference via Path Matching)
Let $x \ge 2$ be a real number, let $P' \subset [x, 2x)$ be a set of $m$ odd integers, and let $B \ge 4$ be an even integer. Set $K := \lceil x / B \rceil$, and assume $m > K$. Then there exist an even integer $M \in \lbrace2, 4, \dots, B - 2\rbrace$ and $c$ pairwise disjoint pairs $\lbrace a_i, a_i + M\rbrace \subset P'$ with
$$c \ge \left\lceil \frac{m(m - K)}{2 K (B - 2)} \right\rceil.$$

*Proof.* Cover $[x, 2x)$ by the $K$ disjoint half-open intervals $J_j = [x + (j-1)B, x + jB)$ ($1 \le j \le K$), and let $n_j = |P' \cap J_j|$, so $\sum_{j=1}^K n_j = m$. Any two distinct elements $a < b$ in the same $P' \cap J_j$ satisfy $0 < b - a < B$; since $a, b$ are odd and $B$ is even, $b - a \in \lbrace2, 4, \dots, B - 2\rbrace$, a set of size $(B - 2)/2$. By Cauchy–Schwarz, the total number of unordered pairs in the same interval is
$$\sum_{j=1}^K \binom{n_j}{2} = \frac{1}{2}\negthinspace\left(\sum_{j=1}^K n_j^2 - m\right) \ge \frac{1}{2}\negthinspace\left(\frac{m^2}{K} - m\right) = \frac{m(m - K)}{2 K}.$$
By the pigeonhole principle, some even $M \in \lbrace2, 4, \dots, B - 2\rbrace$ occurs as $b - a$ for at least
$$e \ge \frac{m(m - K)}{2 K \cdot (B - 2)/2} = \frac{m(m - K)}{K(B - 2)}$$
pairs $\lbrace a, a + M\rbrace \subset P'$. Consider the graph $G$ on vertex set $P'$ with edge set equal to these $e$ pairs. Every vertex $a \in P'$ has degree at most $2$ (only $a - M$ and $a + M$ can be adjacent to $a$), and $G$ is acyclic (orienting each edge $a \to a + M$ strictly increases the integer value). Thus $G$ is a vertex-disjoint union of paths. A path with $e_\alpha$ edges contains a matching of size $\lceil e_\alpha / 2 \rceil \ge e_\alpha / 2$ (take every second edge). Summing over all components gives a matching of size $c \ge \lceil e / 2 \rceil \ge \lceil m(m - K)/(2 K (B - 2)) \rceil$. $\square$

### Lemma 4 (Span Amplification by Residue-Class Pairing)
Let $M \ge 2$ be an even integer, let $x > M$ be a real number, and let $U \subset [x, 2x)$ be a set of $u = |U|$ primes. Suppose $`A \subset \mathbb{Z}_{\ge 0}`$ satisfies $E_0 + M \cdot I(s) \subseteq A$ with $H := s M \ge M$. Set $q := \lceil x / H \rceil$ and let $N_{\text{ub}} \ge q \cdot (M / 2)$ be any positive real upper bound on $q \cdot \phi(M)$. Then there exists a collection of pairwise disjoint pairs $(a_1, b_1), \dots, (a_t, b_t)$ in $U$ ($a_k < b_k$) such that, setting $E' := \sum_{k=1}^t a_k$,
$$(E_0 + E') + M \cdot I(s') \subseteq A + \Sigma(U)$$
with
$$H' := s' M \ge H + \frac{M}{4}\negthinspace\left(\frac{u^2}{N_{\text{ub}}} - N_{\text{ub}}\right).$$

*Proof.* Partition $[x, 2x)$ into $q = \lceil x / H \rceil$ half-open subintervals $I_1, \dots, I_q$ of length $H$. Since every $p \in U$ is a prime with $p \ge x > M$, we have $\gcd(p, M) = 1$, so $p \bmod M \in (\mathbb{Z}/M\mathbb{Z})^\times$, which has size $\phi(M) \le M/2$ (as $M$ is even, all even residues are excluded). This partitions $U$ into $N_{\text{bins}} := q \cdot \phi(M) \le N_{\text{ub}}$ disjoint bins $U_{j, w} = \lbrace p \in U \cap I_j : p \equiv w \pmod M\rbrace$.

In each bin $U_{j, w}$ of size $r$, list its elements as $u_1 < u_2 < \dots < u_r$ and form the $\lfloor r / 2 \rfloor$ disjoint pairs $(u_i, u_{r+1-i})$ for $1 \le i \le \lfloor r/2 \rfloor$. For every pair:
1. $u_{r+1-i} - u_i$ is a positive multiple of $M$;
2. since both lie in $I_j$ of length $H$, we have $u_{r+1-i} - u_i < H = s M$;
3. since $u_1 < \dots < u_r$ are congruent modulo $M$, $u_{r+1-i} - u_i \ge (r + 1 - 2i) M$.

Summing over $1 \le i \le \lfloor r/2 \rfloor$ yields
$$\sum_{i=1}^{\lfloor r/2 \rfloor} (u_{r+1-i} - u_i) \ge M \sum_{i=1}^{\lfloor r/2 \rfloor} (r + 1 - 2i) = M \left\lfloor \frac{r}{2} \right\rfloor \left\lceil \frac{r}{2} \right\rceil \ge \frac{r^2 - 1}{4} M$$
(exact equality $r^2/4$ for even $r$, $(r^2 - 1)/4$ for odd $r$, and valid for $r = 0$).

Collect all pairs across all $N_{\text{bins}}$ bins as $(a_1, b_1), \dots, (a_t, b_t)$. Because each pair satisfies $\Sigma(\lbrace a_k, b_k\rbrace) \supseteq a_k + \lbrace0, b_k - a_k\rbrace$ with $b_k - a_k = d_k M$ and $1 \le d_k \le s$, sequentially adding $\lbrace0, d_k M\rbrace$ to $M \cdot I(s_{k-1})$ (where $s_{k-1} \ge s \ge d_k$) produces $M \cdot I(s_{k-1} + d_k)$ without gaps. Thus $(E_0 + E') + M \cdot I(s') \subseteq A + \Sigma(U)$ with $H' = H + \sum_{k=1}^t (b_k - a_k)$. Summing the bin bound over all $N_{\text{bins}}$ bins and applying Cauchy–Schwarz ($\sum r_\nu^2 \ge u^2 / N_{\text{bins}}$) gives
$$\sum_{k=1}^t (b_k - a_k) \ge \frac{M}{4}\negthinspace\left(\frac{u^2}{N_{\text{bins}}} - N_{\text{bins}}\right) \ge \frac{M}{4}\negthinspace\left(\frac{u^2}{N_{\text{ub}}} - N_{\text{ub}}\right),$$
where the final inequality holds because $N \mapsto u^2/N - N$ is strictly decreasing for $N > 0$ and $0 < N_{\text{bins}} \le N_{\text{ub}}$. $\square$

### Lemma 5 (Backwards Block Descent)
Let $L \le y_0 < y_1 < \dots < y_R$ be positive integers with $y_{r+1} \ge 2 y_r$ for all $0 \le r < R$, and let $w_0, w_1, \dots, w_R > 0$ be positive real numbers satisfying
$$\sum_{r=0}^R w_r > 1 + \frac{4}{L}.$$
Then there exists an index $k \in \lbrace0, 1, \dots, R\rbrace$ such that:
1. $\sum_{r=0}^k w_r > 1 + \frac{1}{L} \ge 1 + \frac{1}{y_k}$; and
2. for every $j \in \lbrace0, 1, \dots, k - 1\rbrace$, $\sum_{r=j+1}^k w_r > \frac{3}{2 y_j}$.

*Proof.* Set $k_1 := R$. Inductively, if there exists $j \in \lbrace0, 1, \dots, k_i - 1\rbrace$ with $\sum_{r=j+1}^{k_i} w_r \le \frac{3}{2 y_j}$, choose any such $j$ and set $k_{i+1} := j$. Since $R = k_1 > k_2 > \dots \ge 0$ is strictly decreasing in $`\mathbb{Z}_{\ge 0}`$, this process terminates at some $k_m \ge 0$, which by definition satisfies (2) (vacuously if $k_m = 0$).

To check (1), telescope the dropped tails:
$$\sum_{r=0}^{k_m} w_r = \sum_{r=0}^R w_r - \sum_{i=1}^{m-1} \sum_{r=k_{i+1}+1}^{k_i} w_r \ge \sum_{r=0}^R w_r - \sum_{i=1}^{m-1} \frac{3}{2 y_{k_{i+1}}}.$$
Because $k_m < k_{m-1} < \dots < k_2$ and $y_{r+1} \ge 2 y_r$, we have $y_{k_{m-t}} \ge 2^t y_{k_m}$ for $t = 0, 1, \dots, m - 2$, so
$$\sum_{i=1}^{m-1} \frac{3}{2 y_{k_{i+1}}} = \sum_{t=0}^{m-2} \frac{3}{2 y_{k_{m-t}}} \le \frac{3}{2 y_{k_m}} \sum_{t=0}^{\infty} 2^{-t} = \frac{3}{y_{k_m}} \le \frac{3}{L}.$$
Hence $\sum_{r=0}^{k_m} w_r > (1 + 4/L) - 3/L = 1 + 1/L \ge 1 + 1/y_{k_m}$. $\square$

---

## 4. Proof of Theorem 1

Let $x \ge 216{,}000$, and write $t := x^{1/3} \ge t_0 := 60$, so $x = t^3$. Set $C_0 := \frac{18}{5} = 3.6$ and $b := \frac{9}{5} = 1.8$ (note $b/C_0 = \frac{1}{2}$). Replace $P$ by an arbitrary subset $P' \subseteq P$ of exact size $m := \lceil C_0 t^2 \rceil$, so $C_0 t^2 \le m < C_0 t^2 + 1$.

**Step A (Initial arithmetic progression via Lemma 3).**
Define the even integer $B := 2 \lceil \frac{b t^3}{2 m} \rceil$. Since $m < C_0 t^2 + 1$ and $t \ge 60$, we have $\frac{b t^3}{2 m} > \frac{1.8 t}{7.2 + 2/3600} > 14.99$, so $B \ge 30 \ge 4$. On the upper side, since $m \ge C_0 t^2$,
$$B < \frac{b t^3}{m} + 2 \le \frac{b}{C_0} t + 2 = \frac{t}{2} + 2, \qquad\text{so}\qquad B - 2 < \frac{t}{2}.$$
In particular, $B - 2 < t/2 < t^3 = x$. Set $K := \lceil t^3 / B \rceil$. Since $B \ge b t^3 / m$, we have $t^3 / B \le m / b$, so $K < m/b + 1$, giving
$$\frac{m}{K} > \frac{b}{1 + b/m} \ge \frac{9/5}{1 + \frac{9/5}{(18/5) \cdot 60^2}} = \frac{12960}{7201} > 1,$$
and $m/K - 1 > \frac{5759}{7201}$. By Lemma 3, there exist an even integer $M \in \lbrace2, 4, \dots, B - 2\rbrace$ and $c$ pairwise disjoint pairs $\lbrace a_i, a_i + M\rbrace \subset P'$ with
$$c \ge \frac{m(m/K - 1)}{2(B - 2)} > \frac{(18/5) t^2 \cdot (5759/7201)}{2 \cdot (t/2)} = \frac{103662}{36005} t > 2.879 t.$$
Set $\alpha_c := \frac{287}{100}$ and $c_0 := \lceil \alpha_c t \rceil$. Since $c$ is an integer exceeding $\alpha_c t$, we have $c \ge c_0$, and we retain **exactly** $c_0$ disjoint pairs (consuming $2 c_0 < 2 \alpha_c t + 2 = 5.74 t + 2$ primes of $P'$). Calling this set $P_1$, we obtain
$$\Sigma(P_1) \supseteq E_1 + M \cdot I(c_0), \qquad H_0 := c_0 M \ge \alpha_c t M.$$

**Step B (Reserving $P_3$ and splitting $U = U_1 \sqcup U_2 \sqcup U_3$).**
From $P' \setminus P_1$, select an arbitrary subset $P_3$ of size $M - 1 \le B - 3 < \frac{t}{2} - 1$. Since every $q \in P_3$ is a prime $\ge x > M$, we have $\gcd(q, M) = 1$, so by Lemma 1, $\Sigma(P_3)$ meets every residue class modulo $M$, and every $r \in \Sigma(P_3)$ satisfies $0 \le r \le U_{\text{sum}} := \sum_{q \in P_3} q < 2(M - 1) x$.

Let $U := P' \setminus (P_1 \cup P_3)$. Its cardinality satisfies
$$|U| = m - 2 c_0 - (M - 1) > C_0 t^2 - (5.74 t + 2) - \left(\frac{t}{2} - 1\right) = t^2\negthinspace\left(\frac{18}{5} - \frac{6.24}{t} - \frac{1}{t^2}\right) \ge \gamma_{\text{rem}} t^2$$
for all $t \ge t_0 = 60$, where $\gamma_{\text{rem}} := \frac{18}{5} - \frac{6.24}{60} - \frac{1}{3600} = \frac{125846}{36000} > 3.4957$.
Partition $U = U_1 \sqcup U_2 \sqcup U_3$ with sizes $u_1 := \lfloor \beta_1 t^2 \rfloor$, $u_2 := \lfloor \beta_2 t^2 \rfloor$, and $u_3 := |U| - u_1 - u_2$, choosing $\beta_1 := \frac{32}{100} \gamma_{\text{rem}}$, $\beta_2 := \frac{26}{100} \gamma_{\text{rem}}$, and $\beta_3 := \gamma_{\text{rem}} - \beta_1 - \beta_2 = \frac{42}{100} \gamma_{\text{rem}}$. Then for all $t \ge 60$:
$$u_1 \ge \beta_1' t^2 \quad (\beta_1' := \beta_1 - 60^{-2} > 1.1183), \qquad u_2 \ge \beta_2' t^2 \quad (\beta_2' := \beta_2 - 60^{-2} > 0.9086), \qquad u_3 \ge \beta_3 t^2 \quad (\beta_3 > 1.4682).$$

**Step C (Three applications of Lemma 4).**
Apply Lemma 4 successively with $U_1$, $U_2$, $U_3$, producing spans $H_0 \le H_1 \le H_2 \le H_3$ (all integer multiples of $M$):

1. **Round 1 ($U_1$):**
   - *Case 1a ($`H_0 \ge x/8`$):* Then $q_1 = \lceil x/H_0 \rceil \le 8$, so $q_1 (M/2) \le 4 M =: N_{\text{ub}}$. Lemma 4 gives
     $$H_1 \ge \frac{u_1^2}{16} - M^2 \ge \left(\frac{(\beta_1')^2}{16} t - \frac{1}{4 t}\right) t^3 \ge \left(\frac{1.1183^2}{16} \cdot 60 - \frac{1}{240}\right) t^3 > 4.68\thinspace t^3 > x.$$
   - *Case 1b ($`H_0 < x/8`$):* Then $x/H_0 > 8$, so $q_1 = \lceil x/H_0 \rceil < \frac{9}{8}\frac{x}{H_0}$, hence $q_1 (M/2) < \frac{9}{16} \frac{x}{c_0} \le \frac{9}{16 \alpha_c} t^2 =: N_{\text{ub}}$. Lemma 4 gives $H_1 \ge M \cdot c_1$ with $c_1 := \gamma_1 t^2$, where
     $$\gamma_1 := \frac{4 \alpha_c (\beta_1')^2}{9} - \frac{9}{64 \alpha_c} > 1.5463 > 0.$$
   Thus after Round 1, either $H_1 \ge x$ already, or $H_1 \ge \gamma_1 t^2 M$.

2. **Round 2 ($U_2$):**
   - *Case 2a ($`H_1 \ge x/4`$):* Then $q_2 = \lceil x/H_1 \rceil \le 4$, so $q_2 (M/2) \le 2 M =: N_{\text{ub}}$. Lemma 4 gives
     $$H_2 \ge \frac{u_2^2}{8} - \frac{M^2}{2} \ge \left(\frac{(\beta_2')^2}{8} \cdot 60 - \frac{1}{480}\right) t^3 > 6.18\thinspace t^3 > x.$$
   - *Case 2b ($`H_1 < x/4`$):* (So Case 1b held, giving $H_1 \ge \gamma_1 t^2 M$.) Then $q_2 < \frac{5}{4}\frac{x}{H_1}$, so $q_2 (M/2) < \frac{5}{8 \gamma_1} t =: N_{\text{ub}}$. Lemma 4 gives $H_2 \ge M \cdot c_2$ with $c_2 := \gamma_2 t^3$, where for all $t \ge 60$,
     $$\gamma_2 := \frac{2 \gamma_1 (\beta_2')^2}{5} - \frac{5}{32 \gamma_1 \cdot 60^2} > 0.5106 > \frac{1}{2}.$$
     Since $M \ge 2$, we obtain $H_2 \ge M \gamma_2 t^3 \ge 2 \cdot \frac{1}{2} t^3 = t^3 = x$.
   Hence **in every case**, $H_2 \ge x$!

3. **Round 3 ($U_3$):**
   Because $H_2 \ge x$, we have $q_3 = \lceil x/H_2 \rceil = 1$, so $N_{\text{ub}} := M/2$ applies in Lemma 4, giving
   $$H_3 \ge \frac{u_3^2}{2} - \frac{M^2}{8} \ge \left(\frac{\beta_3^2}{2} - \frac{1}{32 \cdot 60^2}\right) t^4 > 1.0778\thinspace t^4.$$
   Meanwhile, for $F := \lceil 4 x \rceil < 4 t^3 + 1$ and $U_{\text{sum}} < 2(M - 1) x \le 2(B - 3) t^3 < (t - 2) t^3$:
   $$U_{\text{sum}} + F < t^4 + 2 t^3 + 1 \le \left(1 + \frac{2}{60} + \frac{1}{60^4}\right) t^4 < 1.0334\thinspace t^4 < H_3.$$

**Step D (Applying Lemma 2).**
By Lemma 2 applied to $A = \Sigma(P_1 \cup U)$ and $R = \Sigma(P_3)$, we obtain $E + I(F) \subseteq \Sigma(P') \subseteq \Sigma(P)$ with $F = \lceil 4 x \rceil$ and $E = E_0 + U_{\text{sum}}$, where $E_0$ is the sum of the smaller elements of at most $(m - (M-1))/2$ disjoint pairs in $[x, 2x)$, so $E_0 < (m - M + 1) x$. Therefore
$$E = E_0 + U_{\text{sum}} < (m - M + 1) x + 2(M - 1) x = (m + M - 1) x < 2 m x < 2 x^2,$$
since $M - 1 < t/2 < 3.6 t^2 \le m < t^3 = x$ for $t \ge 60$. Every inequality above is verified in exact rational arithmetic in `verify_all.py`. $\square$

---

## 5. Proof of Theorem 2 and Corollary 1

### Proof of Theorem 2
Let $L \ge 216{,}000$ be an integer, and let $m \ge 1$ be an $`L`$-rough integer with $\sigma(m)/m > \Lambda(L)$. Let $P(m)$ be the set of distinct prime factors of $m$, and $m_{\text{sf}} := \prod_{p \in P(m)} p$.

1. **Passage to squarefree part:** Comparing $\sigma(m)/m$ and $\prod_{p \in P(m)} (1 + 1/p)$:
   $$\frac{\sigma(m)/m}{\prod_{p \in P(m)} (1 + 1/p)} < \prod_{p \in P(m)} \frac{p^2}{p^2 - 1} \le \prod_{n=L}^{\infty} \left(1 + \frac{1}{n^2 - 1}\right) \le \exp\negthinspace\left(\sum_{n=L}^{\infty} \frac{1}{n^2 - 1}\right).$$
   By telescoping, $\sum_{n=L}^{\infty} \frac{1}{n^2 - 1} = \frac{1}{2}\sum_{n=L}^{\infty}\left(\frac{1}{n-1} - \frac{1}{n+1}\right) = \frac{1}{2}\left(\frac{1}{L-1} + \frac{1}{L}\right) < \frac{1}{L - 1}$. Hence
   $$\prod_{p \in P(m)} \left(1 + \frac{1}{p}\right) > \frac{\sigma(m)}{m} \exp\negthinspace\left(-\frac{1}{L - 1}\right).$$

2. **Omitting thin dyadic blocks:** Partition $P(m)$ into $P_j := P(m) \cap [2^j L, 2^{j+1} L)$ for $j \ge 0$, setting $L_j := 2^j L$. Call $P_j$ **thin** if $|P_j| \le \lceil \frac{18}{5} L_j^{2/3} \rceil$, and **good** if $|P_j| \ge \lceil \frac{18}{5} L_j^{2/3} \rceil + 1$. Let $P_{\text{omit}}$ be the union of all thin blocks and $P_{\text{good}} := P(m) \setminus P_{\text{omit}}$. For each thin block $j$,
   $$\sum_{p \in P_j} \frac{1}{p} \le \frac{|P_j|}{L_j} < \frac{18}{5} L_j^{-1/3} + \frac{1}{L_j}.$$
   Summing over $j \ge 0$ gives
   $$\sum_{p \in P_{\text{omit}}} \frac{1}{p} < \frac{18/5}{1 - 2^{-1/3}}\thinspace L^{-1/3} + \frac{2}{L},$$
   and since $\prod_{p \in P_{\text{omit}}} (1 + 1/p) \le \exp(\sum_{p \in P_{\text{omit}}} 1/p)$, the hypothesis $\sigma(m)/m > \Lambda(L)$ yields
   $$\prod_{p \in P_{\text{good}}} \left(1 + \frac{1}{p}\right) > 2 + \frac{4}{L}.$$

3. **Backwards block descent:** List the nonempty good blocks in increasing order as $G_0, G_1, \dots, G_R$, where $G_r \subset [y_r, 2 y_r)$ with $L \le y_0 < y_1 < \dots < y_R$ and $y_{r+1} \ge 2 y_r$. Set $M_r := \prod_{p \in G_r} p$, $N_r := \prod_{j=0}^r M_j$, $Q_r := \prod_{j=0}^{r-1} M_j$ ($Q_0 := 1$, $N_{-1} := 1$), and
   $$w_r := \frac{\sigma(N_r)}{N_r} - \frac{\sigma(N_{r-1})}{N_{r-1}} = \frac{\sigma(Q_r)}{Q_r}\negthinspace\left(\frac{\sigma(M_r)}{M_r} - 1\right) > 0.$$
   Then $\sum_{r=0}^R w_r = \prod_{p \in P_{\text{good}}}(1 + 1/p) - 1 > 1 + \frac{4}{L}$. By Lemma 5, there exists $k \in \lbrace0, 1, \dots, R\rbrace$ such that $\sum_{r=0}^k w_r > 1 + \frac{1}{y_k}$ and $\sum_{r=j+1}^k w_r > \frac{3}{2 y_j}$ for all $0 \le j < k$.

4. **Building an SGS of all proper divisors of $N_k = Q_k M_k$:** We prove $N_k$ is semiperfect (which implies $m$ is semiperfect since $N_k \mid m_{\text{sf}} \mid m$). Write $G_k = \lbrace p_1 < p_2 < \dots < p_l\rbrace \subset [y_k, 2 y_k)$ with $l \ge m_k + 1$, where $m_k := \lceil \frac{18}{5} y_k^{2/3} \rceil \ge 12{,}960$. Let $D_0 := G_k \cup \lbrace p_1 p_i : 2 \le i \le l\rbrace$ (two disjoint sets of proper divisors of $N_k$).

   - **Step (I):** Applying Theorem 1 to $G_k$ and to $G_k \setminus \lbrace p_1\rbrace$ (both of size $\ge m_k$) gives $\Sigma(G_k) \supseteq E_1 + I(F_1)$ and $\Sigma(G_k \setminus \lbrace p_1\rbrace) \supseteq E_2 + I(F_2)$ with $E_1, E_2 < 2 m_k y_k$ and $F_1, F_2 \ge 4 y_k$. Since $F_1 \ge 4 y_k > 2 y_k > p_1$, we have $I(F_1) + p_1 I(F_2) = I(p_1 F_2 + F_1)$, so
     $$\Sigma(D_0) = \Sigma(G_k) + p_1 \Sigma(G_k \setminus \lbrace p_1\rbrace) \supseteq E + I(F),$$
     with $E := E_1 + p_1 E_2 < 5 m_k y_k^2 < 5 y_k^3$ and $F := p_1 F_2 + F_1 \ge 4 y_k^2 + 4 y_k > p_{l-1} p_l$.

   - **Step (II):** Write $`\binom{G_k}{s}_\Pi`$ for products of $s$ distinct primes in $G_k$. Every element of $`\binom{G_k \setminus \lbrace p_1\rbrace}{2}_\Pi`$ is $< 4 y_k^2 < F$, so we append all of them to our SGS; their sum alone is $\ge \binom{l-1}{2} y_k^2 \ge \frac{m_k(m_k-1)}{2} y_k^2 > 8 y_k^3 > p_1 p_2 p_3$ (as $y_k \ge 216{,}000 \implies m_k(m_k-1)/2 > 48 \cdot 8 y_k$). For each $s = 3, 4, \dots, \lfloor l/2 \rfloor$, sort $`\binom{G_k}{s}_\Pi`$ in increasing order. The transition $s = 2 \to 3$ was just established, and for $s = 4, \dots, \lfloor l/2 \rfloor$ the transition from $s - 1$ to $s$ holds because $`\sum_{b \in \binom{G_k}{s-1}_\Pi} b \ge \binom{l}{s-1} p_1 \cdots p_{s-1} \ge \binom{l}{2} p_1 \cdots p_{s-1} > 2 y_k p_1 \cdots p_{s-1} > p_1 \cdots p_s`$. Within $`\binom{G_k}{s}_\Pi`$, replacing one prime $p_a$ by a larger $p_b \in G_k$ multiplies the product by $p_b / p_a < 2$, yielding a chain from $`\min \binom{G_k}{s}_\Pi`$ to $`\max \binom{G_k}{s}_\Pi`$ with step ratios $< 2$; hence every consecutive ratio in the sorted set $`\binom{G_k}{s}_\Pi`$ is $< 2$. Thus all of $`\binom{G_k}{s}_\Pi`$ ($3 \le s \le \lfloor l/2 \rfloor$) append without gaps.

   - **Step (III):** Set $h := \lfloor l/2 \rfloor$, $A_{\text{lo}} := \prod_{i=1}^h p_i$, and $A_{\text{hi}} := \prod_{i=l-h+1}^l p_i$. Since $p_1 < \dots < p_l$ are odd primes, $p_{l-h+i} - p_i \ge 2(l - h) \ge l$ for every $1 \le i \le h$, so $p_{l-h+i}/p_i > 1 + l/(2 y_k)$. By the cubic term of the binomial expansion (with $h \ge \frac{18}{10} y_k^{2/3}$ and $y_k \ge 216{,}000$),
     $$\frac{A_{\text{hi}}}{A_{\text{lo}}} > \left(1 + \frac{l}{2 y_k}\right)^h > \binom{h}{3} \left(\frac{l}{2 y_k}\right)^3 > 5.6\thinspace y_k > y_k.$$
     Therefore, for every prime $q \in P_{<k} := \bigcup_{r < k} G_r$ (since $q < y_k$), we have $q A_{\text{lo}} < A_{\text{hi}}$.
     Now process all divisors $a \mid Q_k$ in order of increasing $\omega(a)$:
     - For $a = 1$: append $1$ (the only remaining divisor $b \mid M_k$ with $\omega(b) < h$ not yet used and not in $D_0$; clearly $1 < A_{\text{hi}}$).
     - For $a > 1$: write $a = a' q$ with $q \in P_{<k}$. By induction, $a' A_{\text{hi}}$ is already in the SGS, and $a A_{\text{lo}} = a' q A_{\text{lo}} < a' A_{\text{hi}}$, so we append all of $`a \cdot \binom{G_k}{h}_\Pi`$ in increasing order (all consecutive ratios $< 2$, up to $a A_{\text{hi}}$). Immediately after $a A_{\text{hi}}$, append all divisors $a \cdot b$ with $b \mid M_k$ and $0 \le \omega(b) < h$: each such $b$ is a product of at most $h - 1$ distinct primes of $G_k$, hence strictly less than the product $A_{\text{hi}}$ of the $h$ largest primes of $G_k$, so $a b < a A_{\text{hi}}$ and every $a b$ appends with no gap (and $a b \notin D_0$ because $a > 1$).

   - **Step (IV):** For each $s = h + 1, \dots, l - 2$, append $`Q_k \cdot \binom{G_k}{s}_\Pi`$ in increasing order (transition from $s - 1$: $`\sum_{b \in \binom{G_k}{s-1}_\Pi} Q_k b \ge \binom{l}{2} Q_k p_1 \cdots p_{s-1} > Q_k p_1 \cdots p_s`$, and consecutive ratios $< 2$), and then append all $a b$ with $`a \mid Q_k, a < Q_k, b \in \binom{G_k}{s}_\Pi`$ (each $< Q_k b$). Finally, for $s = l - 1$, the sum of $`Q_k \cdot \binom{G_k}{l-2}_\Pi`$ is $\ge \binom{l}{2} \frac{N_k}{4 y_k^2} > \frac{N_k}{y_k} \ge \frac{N_k}{p_l}$, so we append $N_k/p_l < N_k/p_{l-1} < \dots < N_k/p_1$ (all $< 2 N_k/p_l$), followed by all $a (M_k/p)$ with $a \mid Q_k, a < Q_k, p \in G_k$ (each $< N_k/p_l$).

   **Accounting: why every divisor is used exactly once.** Since $\gcd(Q_k, M_k) = 1$, every divisor $d$ of $N_k$ is $d = a b$ for exactly one pair $(a, b)$ with $a \mid Q_k$ and $b \mid M_k$. Put $s := \omega(b)$, so $0 \le s \le l$, and $s = l$ means $b = M_k$. The steps add the following pairs, and nothing else:

   | Step | Pairs $(a, b)$ added |
   |:---|:---|
   | $D_0$ (Step I) | $a = 1$, $s = 1$; and $a = 1$, $s = 2$ with $p_1 \mid b$ |
   | Step (II) | $a = 1$, $s = 2$ with $p_1 \nmid b$; and $a = 1$, $3 \le s \le h$ |
   | Step (III), $a = 1$ | $b = 1$, that is $s = 0$ |
   | Step (III), each $a > 1$ | first all $b$ with $s = h$, then all $b$ with $0 \le s < h$ |
   | Step (IV), each $s = h+1, \dots, l-1$ | first $a = Q_k$ with all $b$ with $\omega(b) = s$, then every $a < Q_k$ with the same $b$ |
   | Step (V) | $s = l$ and $a < Q_k$ |

   - *Step (III) covers $`s \le h`$ once.* For $a = 1$, the first two rows contain every $b$ with $1 \le s \le h$ exactly once, and Step (III) adds the only missing one, $b = 1$. For $a > 1$, nothing with this $a$ was used before, because $D_0$ and Step (II) only contain pairs with $a = 1$. Step (III) goes through the divisors $a > 1$ of $Q_k$ one at a time, each of them once, and for this $a$ it adds the $b$ with $s = h$ and the $b$ with $s < h$. These two families are disjoint, and together they are all $b$ with $`s \le h`$. Pairs with different $a$ are different divisors.
   - *The choice of $`q`$ does not matter.* An integer $a > 1$ can have several factorizations $a = a' q$ with $q \in P_{<k}$. The factorization is used only to show that the first new element $a A_{\text{lo}}$ is at most the current span: $a A_{\text{lo}} < a' A_{\text{hi}}$, and $a' A_{\text{hi}}$ was added earlier because $\omega(a') < \omega(a)$. One such $`q`$ is enough. The set of divisors that is added depends on $a$ only, so no divisor is added once for each $`q`$.
   - *The order matters only for the gaps.* The set $\lbrace a b : s \le h\rbrace$ does not depend on the order in which the $a$ are taken. The order by $\omega(a)$ guarantees that $a'$ comes before $a$.
   - *Steps (IV) and (V).* Step (IV) adds, for each $s$ with $h < s < l$, every pair with $\omega(b) = s$ once. So after Step (IV) the pairs used are exactly those with $b < M_k$. The remaining proper divisors are $a M_k$ with $a < Q_k$. For such an $a$ let $j < k$ be the largest index with $M_j \nmid a$. Then $a M_k = a_1 b_1 \prod_{r=j+1}^{k} M_r$ with $a_1 \mid Q_j$, $b_1 \mid M_j$, $b_1 < M_j$, which is an element of $`\mathcal{B}_j`$ in Step (V); since $j$, $a_1$ and $b_1$ are determined by $a$, each of these divisors is added once.

   If $k = 0$, then $Q_k = 1$: the row for $a > 1$, the part $a < Q_k$ of the row of Step (IV), and the row of Step (V) are empty.

   The sum of all $a b$ with $a \mid Q_k$, $b \mid M_k$, $b < M_k$ is therefore $\sigma(Q_k)(\sigma(M_k) - M_k) = N_k w_k$, and the elements added in Steps (II)–(IV) are these divisors without those of $D_0$. That no divisor is missing gives this sum; that none is repeated makes the final representation of $N_k$ a sum of distinct divisors. Since $\sum_{d \in D_0} d < 2 l y_k + 4 l y_k^2 < 5 l y_k^2$ and $N_k \ge M_k \ge y_k^l$ with $l \ge 12{,}961$, we have $\sum_{d \in D_0} d < \frac{N_k}{2 y_k}$. Thus the SGS span after Step (IV) is
   $$S^{(k)} = F + \sigma(Q_k)(\sigma(M_k) - M_k) - \sum_{d \in D_0} d > N_k\negthinspace\left(w_k - \frac{1}{2 y_k}\right).$$

   - **Step (V) (Descending through blocks $j = k - 1, \dots, 0$):** For each $j = k - 1, k - 2, \dots, 0$, let $`\mathcal{B}_j := \lbrace a b \prod_{r=j+1}^k M_r : a \mid Q_j,\thinspace b \mid M_j,\thinspace b < M_j\rbrace`$. The sets $`\mathcal{B}_{k-1}, \dots, \mathcal{B}_0`$ are pairwise disjoint, disjoint from Steps (I)–(IV), and satisfy $`\sum_{d \in \mathcal{B}_j} d = N_k w_j`$ and $`\max(\mathcal{B}_j) \le N_k / y_j`$. Before appending $`\mathcal{B}_j`$, the current SGS span is
     $$S^{(j+1)} > N_k\negthinspace\left(\sum_{r=j+1}^k w_r - \frac{1}{2 y_k}\right) > N_k\negthinspace\left(\frac{3}{2 y_j} - \frac{1}{2 y_k}\right) > \frac{N_k}{y_j},$$
     so every element of $`\mathcal{B}_j`$ is strictly smaller than the current span and appends without gaps.

   After $j = 0$, the final SGS span satisfies
   $$S^{(0)} > N_k\negthinspace\left(\sum_{r=0}^k w_r - \frac{1}{2 y_k}\right) > N_k\negthinspace\left(1 + \frac{1}{y_k} - \frac{1}{2 y_k}\right) > N_k.$$
   Since $E < 5 y_k^3 < y_k^l \le N_k$, we have $N_k \in E + I(S^{(0)}) \subseteq \Sigma(\mathrm{ProperDiv}(N_k))$, proving $N_k$ (and hence $m$) is semiperfect. $\square$

### Proof of Corollary 1
Since $(0.79371)^3 = 0.5000179\dots > \frac{1}{2}$, we have $2^{-1/3} < 0.79371$, so $1 - 2^{-1/3} > 0.20629$ and $\frac{18/5}{1 - 2^{-1/3}} < 17.46$. For $L \ge 216{,}000$, $(\frac{1}{L-1} + \frac{2}{L}) L^{1/3} \le (\frac{1}{215{,}999} + \frac{2}{216{,}000}) \cdot 60 < 0.00084 < 0.001$, so $\frac{1}{L-1} + \frac{2}{L} < 0.001 L^{-1/3}$ and the exponent in $\Lambda(L)$ satisfies $u < 17.47 L^{-1/3}$. When $L \ge \max(216{,}000, \lceil (42/\varepsilon)^3 \rceil)$ with $\varepsilon \in (0, 1]$, we have $L^{-1/3} \le \min(1/60, \varepsilon/42)$, hence $u < \min(0.2912, 0.4160\varepsilon)$. Using $k! \ge 2^{k-1}$ for $k \ge 1$, the elementary series bound $e^u \le 1 + \frac{u}{1 - u/2} \le 1 + \frac{u}{1 - 0.1456} < 1 + 1.1705 u < 1 + 0.4870\varepsilon$, together with $\frac{2}{L} \le \frac{2}{3600 \cdot 42}\varepsilon < 0.000014\varepsilon$, gives
$$\Lambda(L) = 2\negthinspace\left(1 + \frac{2}{L}\right) e^u < 2(1 + 0.000014\varepsilon)(1 + 0.4870\varepsilon) < 2 + 0.975\varepsilon < 2 + \varepsilon.$$
Theorem 2 therefore implies that every $`L(\varepsilon)`$-rough $m$ with $\sigma(m)/m > 2 + \varepsilon$ is semiperfect. $\square$

---

## 6. Smooth-Part Reduction and Proof of Theorem 3 & Corollary 2

### Proposition 1 (Smooth-Part Abundancy Bound for Non-Semiperfect Integers)
*Proved by hand via 19 explicit small semiperfect witnesses.*
Let $L \ge 29$, and let $n \ge 1$ be any integer that is **not** semiperfect. Write $n = n_{\text{sm}} \cdot n_{\text{rg}}$ where $n_{\text{sm}}$ is $`L`$-smooth and $n_{\text{rg}}$ is $`L`$-rough. Then
$$\frac{\sigma(n_{\text{sm}})}{n_{\text{sm}}} \le \frac{2}{5} \prod_{p < L} \frac{p}{p - 1}.$$

*Proof.* First observe the 19 explicit semiperfect numbers below (each displayed as a sum of distinct proper divisors):

| Witness $w$ | Factorization | Explicit proper-divisor sum equal to $w$ |
|---:|:---|:---|
| $6$ | $2 \cdot 3$ | $3 + 2 + 1$ |
| $20$ | $2^2 \cdot 5$ | $10 + 5 + 4 + 1$ |
| $28$ | $2^2 \cdot 7$ | $14 + 7 + 4 + 2 + 1$ |
| $88$ | $2^3 \cdot 11$ | $44 + 22 + 11 + 8 + 2 + 1$ |
| $104$ | $2^3 \cdot 13$ | $52 + 26 + 13 + 8 + 4 + 1$ |
| $770$ | $2 \cdot 5 \cdot 7 \cdot 11$ | $385 + 154 + 77 + 70 + 55 + 22 + 7$ |
| $910$ | $2 \cdot 5 \cdot 7 \cdot 13$ | $455 + 182 + 91 + 70 + 65 + 26 + 14 + 7$ |
| $1190$ | $2 \cdot 5 \cdot 7 \cdot 17$ | $595 + 238 + 119 + 85 + 70 + 35 + 34 + 14$ |
| $1330$ | $2 \cdot 5 \cdot 7 \cdot 19$ | $665 + 266 + 190 + 133 + 38 + 19 + 14 + 5$ |
| $1430$ | $2 \cdot 5 \cdot 11 \cdot 13$ | $715 + 286 + 143 + 130 + 110 + 22 + 13 + 11$ |
| $945$ | $3^3 \cdot 5 \cdot 7$ | $315 + 189 + 135 + 105 + 63 + 45 + 35 + 27 + 15 + 9 + 7$ |
| $1575$ | $3^2 \cdot 5^2 \cdot 7$ | $525 + 315 + 225 + 175 + 105 + 75 + 63 + 45 + 25 + 15 + 7$ |
| $4095$ | $3^2 \cdot 5 \cdot 7 \cdot 13$ | $1365 + 819 + 585 + 455 + 315 + 195 + 117 + 105 + 65 + 39 + 35$ |
| $6435$ | $3^2 \cdot 5 \cdot 11 \cdot 13$ | $2145 + 1287 + 715 + 585 + 495 + 429 + 195 + 165 + 143 + 117 + 65 + 55 + 39$ |
| $23205$ | $3 \cdot 5 \cdot 7 \cdot 13 \cdot 17$ | $7735 + 4641 + 3315 + 1785 + 1547 + 1365 + 1105 + 663 + 273 + 255 + 221 + 195 + 105$ |
| $15015$ | $3 \cdot 5 \cdot 7 \cdot 11 \cdot 13$ | $5005 + 3003 + 2145 + 1365 + 1155 + 1001 + 455 + 385 + 231 + 165 + 105$ |
| $19635$ | $3 \cdot 5 \cdot 7 \cdot 11 \cdot 17$ | $6545 + 3927 + 2805 + 1785 + 1309 + 1155 + 935 + 385 + 255 + 187 + 165 + 105 + 77$ |
| $21945$ | $3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$ | $7315 + 4389 + 3135 + 1995 + 1463 + 1155 + 1045 + 665 + 285 + 165 + 133 + 105 + 95$ |
| $26565$ | $3 \cdot 5 \cdot 7 \cdot 11 \cdot 23$ | $8855 + 5313 + 3795 + 2415 + 1771 + 1155 + 805 + 759 + 483 + 385 + 345 + 253 + 231$ |

Because $n$ is not semiperfect, no witness $w$ in this table divides $n$. Write $\rho(n) := \frac{\sigma(n_{\text{sm}})/n_{\text{sm}}}{\prod_{p < L} p/(p-1)} = \prod_{p < L} \left(1 - p^{-(v_p(n)+1)}\right)$. Note that $p \nmid n$ contributes a factor $(p-1)/p$, $p \parallel n$ contributes $(p^2-1)/p^2$, $p^2 \parallel n$ contributes $(p^3-1)/p^3$, and every other prime contributes $< 1$. We check all four cases for $v_2(n)$:

1. **$`2^3 \mid n`$:** Since $6, 20, 28, 88, 104 \nmid n$, none of $3, 5, 7, 11, 13$ divide $n$, so $\rho(n) \le \frac{2}{3}\cdot\frac{4}{5}\cdot\frac{6}{7}\cdot\frac{10}{11}\cdot\frac{12}{13} = \frac{1920}{5005} < \frac{2}{5}$.
2. **$`2^2 \parallel n`$:** Since $6, 20, 28 \nmid n$, none of $3, 5, 7$ divide $n$, so $\rho(n) \le \frac{7}{8}\cdot\frac{2}{3}\cdot\frac{4}{5}\cdot\frac{6}{7} = \frac{2}{5}$.
3. **$`2 \parallel n`$:** Since $6 \nmid n$, $3 \nmid n$, giving $`\lbrace2, 3\rbrace`$-factor $\frac{3}{4}\cdot\frac{2}{3} = \frac{1}{2}$.
   - If $5 \nmid n$: $\rho(n) \le \frac{1}{2}\cdot\frac{4}{5} = \frac{2}{5}$.
   - If $5 \mid n, 7 \mid n$: since $770, 910, 1190, 1330 \nmid n$, none of $11, 13, 17, 19$ divide $n$, so $\rho(n) \le \frac{1}{2}\cdot\frac{10}{11}\cdot\frac{12}{13}\cdot\frac{16}{17}\cdot\frac{18}{19} = \frac{17280}{46189} < 0.375 < \frac{2}{5}$.
   - If $5 \mid n, 7 \nmid n$: since $1430 \nmid n$, either $11 \nmid n$ or $13 \nmid n$, so $\rho(n) \le \frac{1}{2}\cdot\frac{6}{7}\cdot\frac{12}{13} = \frac{36}{91} < \frac{2}{5}$.
4. **$`2 \nmid n`$:** Factor $\frac{1}{2}$ from $2$.
   - If $3 \nmid n$: $\rho(n) \le \frac{1}{2}\cdot\frac{2}{3} = \frac{1}{3} < \frac{2}{5}$.
   - If $3 \mid n, 5 \nmid n$: $\rho(n) \le \frac{1}{2}\cdot\frac{4}{5} = \frac{2}{5}$.
   - If $3 \mid n, 5 \mid n, 7 \nmid n$: if $3 \parallel n$ then $\rho(n) \le \frac{1}{2}\cdot\frac{8}{9}\cdot\frac{6}{7} = \frac{8}{21} < \frac{2}{5}$; if $3^2 \mid n$ then $6435 \nmid n$ forces $11 \nmid n$ or $13 \nmid n$, giving $\rho(n) \le \frac{1}{2}\cdot\frac{6}{7}\cdot\frac{12}{13} = \frac{36}{91} < \frac{2}{5}$.
   - If $3 \mid n, 5 \mid n, 7 \mid n$: since $945 \nmid n$, $v_3(n) \in \lbrace1, 2\rbrace$ (factor $\le \frac{26}{27}$).
     - If $11 \mid n$: since $15015, 19635, 21945, 26565 \nmid n$, none of $13, 17, 19, 23$ divide $n$, so $\rho(n) \le \frac{1}{2}\cdot\frac{26}{27}\cdot\frac{12}{13}\cdot\frac{16}{17}\cdot\frac{18}{19}\cdot\frac{22}{23} < 0.380 < \frac{2}{5}$.
     - If $11 \nmid n$ and $3 \parallel n$: since $23205 \nmid n$, either $13 \nmid n$ or $17 \nmid n$, giving $\rho(n) \le \frac{1}{2}\cdot\frac{8}{9}\cdot\frac{10}{11}\cdot\frac{16}{17} = \frac{640}{1683} < \frac{2}{5}$.
     - If $11 \nmid n$ and $3^2 \parallel n$: since $4095 \nmid n$ and $1575 \nmid n$, we have $13 \nmid n$ and $5 \parallel n$ (factor $\frac{24}{25}$), giving $\rho(n) \le \frac{1}{2}\cdot\frac{26}{27}\cdot\frac{24}{25}\cdot\frac{10}{11}\cdot\frac{12}{13} = \frac{128}{330} < \frac{2}{5}$.

In every case $\rho(n) \le \frac{2}{5}$. $\square$

### Proof of Theorem 3
Take $L = 512{,}000 = 80^3$. Suppose $n \ge 1$ is not semiperfect, and write $n = n_{\text{sm}} \cdot n_{\text{rg}}$ into its $`L`$-smooth and $`L`$-rough parts. Since $n_{\text{rg}} \mid n$, $n_{\text{rg}}$ is also not semiperfect, so Theorem 2 gives $\sigma(n_{\text{rg}})/n_{\text{rg}} \le \Lambda(512{,}000)$. By Proposition 1, $\sigma(n_{\text{sm}})/n_{\text{sm}} \le \frac{2}{5} \prod_{p < 512{,}000} \frac{p}{p-1}$. Hence
$$\frac{\sigma(n)}{n} = \frac{\sigma(n_{\text{sm}})}{n_{\text{sm}}} \cdot \frac{\sigma(n_{\text{rg}})}{n_{\text{rg}}} \le \frac{2}{5} \Lambda(512{,}000) \prod_{p < 512{,}000} \frac{p}{p - 1}.$$
By exact finite arithmetic over the $`42{,}445`$ primes $< 512{,}000$ (independently computed in `verify_all.py` via scaled integer interval arithmetic and in `verify_independent.py` via deterministic Miller–Rabin and 50-digit `Decimal` arithmetic),
$$\prod_{p < 512{,}000} \frac{p}{p - 1} = 23.4165435325\dots < 23.416544, \qquad \Lambda(512{,}000) < 2.487542,$$
yielding the certified upper bound
$$\frac{\sigma(n)}{n} \le 23.299887 < 23.30 < 24.$$
Thus every integer $n$ with $\sigma(n)/n > 23.30$ (and in particular $> 24$) is semiperfect. $\square$

### Proof of Corollary 2
Given $\varepsilon \in (0, 1)$, let $L = \max(216{,}000, \lceil 1/\varepsilon \rceil)$ and write $n = n_{\text{sm}} \cdot n_{\text{rg}}$. Always $\sigma(n_{\text{sm}})/n_{\text{sm}} < \prod_{p < L} \frac{p}{p-1}$, so the hypothesis $\sigma(n)/n > \Lambda(L) \prod_{p < L} \frac{p}{p-1}$ forces $\sigma(n_{\text{rg}})/n_{\text{rg}} > \Lambda(L)$. By Theorem 2, $n_{\text{rg}} = \sum_{d \in S} d$ for a set $S$ of distinct proper divisors of $n_{\text{rg}}$. Because $n_{\text{rg}}$ is $`L`$-rough, every $d \in S$ satisfies $d \le n_{\text{rg}}/L \le \varepsilon n_{\text{rg}}$. Multiplying by $n_{\text{sm}}$ gives $n = \sum_{d \in S} (n_{\text{sm}} d)$, a sum of distinct proper divisors of $n$, each $\le \varepsilon n$. (Note: Proposition 1 is *not* used here, because $n_{\text{sm}}$ could itself be semiperfect without yielding divisors $\le \varepsilon n$.) $\square$

---

## 7. What Is Computational and Limits

- **Purely by hand:** Lemmas 1–5, Theorem 1, Theorem 2, Corollary 1, Proposition 1 (19 explicit witnesses checked directly), and Corollary 2.
- **Exact finite arithmetic:** Only the finite Euler product $\prod_{p < 512{,}000} \frac{p}{p-1}$ over $`42{,}445`$ primes in Theorem 3 (reproduced in $< 0.5\text{ s}$ by two independent pure-Python scripts, one using Eratosthenes sieve + scaled integer interval bounds and one using deterministic Miller–Rabin + 50-digit `Decimal`).
- **Limits:** Any rough-number reduction of this type carries a factor proportional to $\prod_{p < L} \frac{p}{p-1} \asymp \log L$; since our prime subset-sum engine operates at density $\Theta(x^{2/3})$ (where $3.6 x^{2/3}$ meets $\pi(2x) - \pi(x) \sim x/\log x$ near $x \sim 10^5$), pushing $C$ down to the conjectured $C = 3$ (or even below $4$, which is linked to the non-existence of odd weird numbers, Erdős Problem #470) requires fundamentally different methods that handle small prime factors directly rather than factoring out the $`L`$-smooth part.
