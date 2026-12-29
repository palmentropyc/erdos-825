#!/usr/bin/env python3
"""
Primary verification script for Erdős Problem #825:
  - Theorem 1: Elementary x^(2/3) Subset-Sum Interval Theorem for primes in [x, 2x)
  - Theorem 2: L-rough Semiperfectness via Backwards Block Descent (and explicit L(eps))
  - Theorem 3: Explicit constant C = 24 (certified < 23.30) for Erdős Problem #825

Pure Python 3 standard library only. Zero `assert` statements.
Includes both positive controls and negative controls.
"""

from fractions import Fraction
import math
import sys
import time


def fail(msg):
    print("FAIL:", msg, file=sys.stderr)
    raise SystemExit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# 1. Exact rational verification of Theorem 1 (all real x >= t0^3)
# ---------------------------------------------------------------------------

def verify_theorem1_analytic(t0, C0, b, alpha_c, b1_frac, b2_frac):
    """
    Verify all monotone-in-t inequalities of Theorem 1 at t = t0 using exact
    Fraction arithmetic. Returns a dict of certified intermediate bounds,
    or (False, reason) if any inequality fails.
    """
    t0 = Fraction(t0)
    # 1. Lower bound on B: b*t^3 / (2*m) > b*t / (2*(C0 + 1/t0^2)) >= 1.5 => B >= 4
    y_lb = b * t0 / (2 * (C0 + Fraction(1, t0 * t0)))
    if y_lb <= Fraction(3, 2):
        return False, f"B lower bound failed: y_lb={float(y_lb)}"

    # 2. Upper bound on B - 2: B - 2 < (b/C0)*t; need (b/C0)*t < t^3 (i.e. b/C0 < t0^2)
    b_over_C0 = b / C0
    if b_over_C0 >= t0 * t0:
        return False, "B - 2 < x failed"

    # 3. Lower bound on m/K: K < m/b + 1 => m/K > b / (1 + b/(C0*t0^2))
    m_over_K_lb = b / (1 + b / (C0 * t0 * t0))
    if m_over_K_lb <= 1:
        return False, f"m > K failed: m/K lb={float(m_over_K_lb)}"

    # 4. Path matching lower bound: c > C0^2 * (m_over_K_lb - 1) / (2*b) * t
    c_coeff_lb = C0 * C0 * (m_over_K_lb - 1) / (2 * b)
    if c_coeff_lb <= alpha_c:
        return False, f"c_coeff_lb={float(c_coeff_lb)} <= alpha_c={float(alpha_c)}"

    # 5. Remaining primes after removing 2*c0 and M-1 <= B-3 < (b/C0)*t - 1:
    #    |U| > C0*t^2 - (2*alpha_c*t + 2) - ((b/C0)*t - 1) = t^2*(C0 - (2*alpha_c + b/C0)/t - 1/t^2)
    gamma_rem = C0 - (2 * alpha_c + b_over_C0) / t0 - Fraction(1, t0 * t0)
    if gamma_rem <= 0:
        return False, f"gamma_rem <= 0: {float(gamma_rem)}"

    # 6. Split U into U1, U2, U3:
    #    u1 = floor(b1*t^2) >= (b1 - 1/t0^2)*t^2
    #    u2 = floor(b2*t^2) >= (b2 - 1/t0^2)*t^2
    #    u3 = |U| - u1 - u2 >= (gamma_rem - b1 - b2)*t^2
    b1 = b1_frac * gamma_rem
    b2 = b2_frac * gamma_rem
    b3 = gamma_rem - b1 - b2
    b1_lb = b1 - Fraction(1, t0 * t0)
    b2_lb = b2 - Fraction(1, t0 * t0)
    if b1_lb <= 0 or b2_lb <= 0 or b3 <= 0:
        return False, "split fractions non-positive"

    # 7. Step B1 (r = 8):
    #    Branch 2 (H0 >= x/8): Delta1 >= u1^2/16 - (b/C0)^2*t^2 >= t^3
    #      <=> (b1_lb^2 / 16)*t0 - (b/C0)^2 / t0 >= 1
    b1_br2 = (b1_lb * b1_lb / 16) * t0 - (b_over_C0 * b_over_C0) / t0
    if b1_br2 < 1:
        return False, f"Step B1 branch 2 failed: {float(b1_br2)}"

    #    Branch 1 (H0 < x/8): N_bins < (9/(16*alpha_c))*t^2
    #      c1 >= (4*alpha_c*b1_lb^2/9 - 9/(64*alpha_c)) * t^2
    gamma1 = (4 * alpha_c * b1_lb * b1_lb) / 9 - Fraction(9, 64) / alpha_c
    if gamma1 <= 0:
        return False, f"Step B1 branch 1 failed: gamma1={float(gamma1)}"

    # 8. Step B2 (r = 4):
    #    Branch 2 (H1 >= x/4): Delta2 >= u2^2/8 - (b/C0)^2*t^2/2 >= t^3
    b2_br2 = (b2_lb * b2_lb / 8) * t0 - (b_over_C0 * b_over_C0) / (2 * t0)
    if b2_br2 < 1:
        return False, f"Step B2 branch 2 failed: {float(b2_br2)}"

    #    Branch 1 (H1 < x/4): N_bins < (5/(8*gamma1))*t
    #      c2 >= (2*gamma1*b2_lb^2/5 - 5/(32*gamma1*t0^2)) * t^3
    gamma2 = (2 * gamma1 * b2_lb * b2_lb) / 5 - Fraction(5, 32) / (gamma1 * t0 * t0)
    if gamma2 < Fraction(1, 2):
        return False, f"Step B2 branch 1 failed: gamma2={float(gamma2)} < 0.5"

    # 9. Step B3 (now H2 >= x is guaranteed for ALL even M >= 2, so q3 = 1, N_bins <= M/2):
    #    Delta3 >= (b3^2/2)*t^4 - ((b/C0)^2/8)*t^2
    #    Target = U_sum + ceil(4x) < 2*(M-1)*x + 4x + 1 <= (2*B - 2)*t^3 + 1 < (2*b/C0)*t^4 + 2*t^3 + 1
    #    Divide by t^4: need b3^2/2 >= 2*b/C0 + 2/t0 + (b/C0)^2/(8*t0^2) + 1/t0^4
    lhs3 = b3 * b3 / 2
    rhs3 = 2 * b_over_C0 + Fraction(2, t0) + (b_over_C0 * b_over_C0) / (8 * t0 * t0) + Fraction(1, t0 ** 4)
    if lhs3 < rhs3:
        return False, f"Step B3 failed: lhs3={float(lhs3)} < rhs3={float(rhs3)}"

    # 10. Check Step (II)-(IV) SGS conditions at t0 with l >= C0*t^2 + 1:
    #     (a) C(l-1, 2) >= 8*x: (C0*t^2)*(C0*t^2 - 1)/2 >= 8*t^3
    l_minus_1 = C0 * t0 * t0
    binom_s2 = l_minus_1 * (l_minus_1 - 1) / 2
    if binom_s2 < 8 * (t0 ** 3):
        return False, f"Step (II) s=2->3 failed: {float(binom_s2)} < {float(8*t0**3)}"
    #     (b) Step (III) binomial bound: C(floor(l/2), 3) * (l/(2*x))^3 > x
    #         Using floor(l/2) >= (C0*t^2)/2 and l >= C0*t^2:
    h_lb = (C0 * t0 * t0) / 2
    step3_lb = (h_lb * (h_lb - 1) * (h_lb - 2) / 6) * ((C0 * t0 * t0) / (2 * (t0 ** 3))) ** 3
    if step3_lb <= t0 ** 3:
        return False, f"Step (III) binomial bound failed: {float(step3_lb)} <= {float(t0**3)}"
    #     (c) Step (IV) s=l-2->l-1: C(l, 2) > 4*x (follows from binom_s2 >= 8*x)
    #     (d) Basepoint E < 2*m*x < 2*x^2: need m < x, i.e., C0*t0^2 + 1 < t0^3
    if C0 * t0 * t0 + 1 >= t0 ** 3:
        return False, "m < x failed"

    return True, {
        "c_coeff_lb": c_coeff_lb,
        "gamma_rem": gamma_rem,
        "b1_br2": b1_br2,
        "gamma1": gamma1,
        "b2_br2": b2_br2,
        "gamma2": gamma2,
        "lhs3": lhs3,
        "rhs3": rhs3,
        "step3_ratio": step3_lb / (t0 ** 3),
    }


# ---------------------------------------------------------------------------
# 2. Exact verification of Backwards Block Descent + explicit L(eps)
# ---------------------------------------------------------------------------

def backwards_block_descent(L_list, w_list):
    """
    Constructive execution of the Backwards Block-Descent Lemma.
    Given L_list = [y_0, ..., y_R] with y_{r+1} >= 2*y_r and positive w_list
    with sum(w_list) > 1 + 4/y_0, returns index k satisfying:
      (1) sum_{r=0}^k w_r > 1 + 1/y_k
      (2) for all 0 <= j < k: sum_{r=j+1}^k w_r > 3/(2*y_j).
    """
    k = len(w_list) - 1
    while True:
        found_j = None
        for j in range(k):
            tail = sum(w_list[j + 1 : k + 1])
            if tail <= Fraction(3, 2 * L_list[j]):
                found_j = j
                break
        if found_j is None:
            return k
        k = found_j


def test_backwards_descent_adversarial():
    # Test on adversarial multi-scale sequences (exact Fraction arithmetic)
    cases = [
        # Case 1: tiny final tail just after huge scale jump
        ([Fraction(100), Fraction(200), Fraction(10**12)],
         [Fraction(1, 2), Fraction(55, 100), Fraction(1, 10**6)]),
        # Case 2: many tiny blocks with exponentially growing scales
        ([Fraction(100 * (2**i)) for i in range(15)],
         [Fraction(1, 10)] * 10 + [Fraction(1, 200)] * 5 + []),
        # Case 3: cascading drops across multiple indices
        ([Fraction(100), Fraction(200), Fraction(400), Fraction(800), Fraction(1600)],
         [Fraction(105, 100), Fraction(1, 200), Fraction(1, 400), Fraction(1, 800), Fraction(1, 1600)]),
        # Case 4: single block
        ([Fraction(500)], [Fraction(505, 500)]),
    ]
    # Adjust Case 2 so sum > 1 + 4/100 = 1.04
    cases[1] = (
        [Fraction(100 * (2**i)) for i in range(15)],
        [Fraction(105, 1000)] * 10 + [Fraction(1, 1000)] * 5,
    )
    for idx, (ys, ws) in enumerate(cases, 1):
        check(sum(ws) > 1 + Fraction(4, ys[0]), f"Adversarial case {idx} invalid sum")
        k = backwards_block_descent(ys, ws)
        s_k = sum(ws[: k + 1])
        check(s_k > 1 + Fraction(1, ys[k]), f"Adversarial case {idx}: condition (1) failed at k={k}")
        for j in range(k):
            tail = sum(ws[j + 1 : k + 1])
            check(tail > Fraction(3, 2 * ys[j]), f"Adversarial case {idx}: condition (2) failed at j={j}, k={k}")


def verify_explicit_L_eps():
    """
    Exact rational verification of Corollary 1:
    For every eps in (0, 1], L >= max(216000, ceil((42/eps)^3)) implies
      (2 + 4/L) * exp(1/(L-1) + 2/L + (18/5)/(1 - 2^(-1/3)) * L^(-1/3)) <= 2 + eps.
    """
    # Exact check of 2^(-1/3) < 79371/100000:
    # (79371/100000)^3 > 1/2
    r_ub = Fraction(79371, 100000)
    check(r_ub ** 3 > Fraction(1, 2), "Cube root bound 2^(-1/3) < 0.79371 failed")
    # Thus 1 - 2^(-1/3) > 20629/100000, so (18/5)/(1 - 2^(-1/3)) < 360000/20629 < 1746/100
    a_ub = Fraction(360000, 20629)
    check(a_ub < Fraction(1746, 100), "a_ub < 17.46 failed")

    # For L >= 216000 (t >= 60): 1/(L-1) + 2/L <= 1/215999 + 2/216000 < 1/(1000*60) < 0.001 * L^(-1/3)?
    # Check: (1/215999 + 2/216000) * 60 < 1/1000?
    extra_at_60 = (Fraction(1, 215999) + Fraction(2, 216000)) * 60
    check(extra_at_60 < Fraction(1, 1000), f"extra_at_60 = {float(extra_at_60)} >= 0.001")
    # Therefore for all L >= 216000: u < (1746/100 + 1/1000) * L^(-1/3) < (1747/100) * L^(-1/3)
    u_coeff = Fraction(1747, 100)
    check(a_ub + Fraction(1, 1000) < u_coeff, "u_coeff bound failed")

    # At L >= 216000: u < 17.47 / 60 = 1747/6000 < 3/10
    u_max = u_coeff / 60
    check(u_max < Fraction(3, 10), "u_max < 0.3 failed")

    # Elementary Taylor bound: for 0 < u <= u_max < 2, since k! >= 2^(k-1) for k >= 1:
    # exp(u) <= 1 + u / (1 - u/2) <= 1 + u / (1 - u_max/2)
    exp_slope = Fraction(1, 1 - u_max / 2)
    # With K = 42, L >= (42/eps)^3 => L^(-1/3) <= eps/42 => u <= (u_coeff/42) * eps
    # And 2/L <= 2/(60^2) * L^(-1/3) <= 2/(3600*42) * eps
    # Check: 2 * (1 + 2/(3600*42)*eps) * (1 + exp_slope*(u_coeff/42)*eps) <= 2 + eps for all eps in (0, 1]!
    # Since both terms are linear in eps with positive coefficients, at eps = 1:
    c_p = Fraction(2, 3600 * 42)
    c_e = exp_slope * u_coeff / 42
    # 2*(1 + c_p*eps)*(1 + c_e*eps) - 2 = 2*(c_p + c_e)*eps + 2*c_p*c_e*eps^2 <= 2*(c_p + c_e + c_p*c_e)*eps
    total_eps_coeff = 2 * (c_p + c_e + c_p * c_e)
    check(total_eps_coeff < 1, f"K=42 eps bound failed: coeff={float(total_eps_coeff)}")
    return float(total_eps_coeff)


# ---------------------------------------------------------------------------
# 3. Exact verification of the 19 small semiperfect witnesses & rho <= 2/5
# ---------------------------------------------------------------------------

WITNESSES = {
    6: [3, 2, 1],
    20: [10, 5, 4, 1],
    28: [14, 7, 4, 2, 1],
    88: [44, 22, 11, 8, 2, 1],
    104: [52, 26, 13, 8, 4, 1],
    770: [385, 154, 77, 70, 55, 22, 7],
    910: [455, 182, 91, 70, 65, 26, 14, 7],
    1190: [595, 238, 119, 85, 70, 35, 34, 14],
    1330: [665, 266, 190, 133, 38, 19, 14, 5],
    1430: [715, 286, 143, 130, 110, 22, 13, 11],
    945: [315, 189, 135, 105, 63, 45, 35, 27, 15, 9, 7],
    1575: [525, 315, 225, 175, 105, 75, 63, 45, 25, 15, 7],
    4095: [1365, 819, 585, 455, 315, 195, 117, 105, 65, 39, 35],
    6435: [2145, 1287, 715, 585, 495, 429, 195, 165, 143, 117, 65, 55, 39],
    23205: [7735, 4641, 3315, 1785, 1547, 1365, 1105, 663, 273, 255, 221, 195, 105],
    15015: [5005, 3003, 2145, 1365, 1155, 1001, 455, 385, 231, 165, 105],
    19635: [6545, 3927, 2805, 1785, 1309, 1155, 935, 385, 255, 187, 165, 105, 77],
    21945: [7315, 4389, 3135, 1995, 1463, 1155, 1045, 665, 285, 165, 133, 105, 95],
    26565: [8855, 5313, 3795, 2415, 1771, 1155, 805, 759, 483, 385, 345, 253, 231],
}


def check_semiperfect_witness(n, divs):
    if len(divs) != len(set(divs)):
        return False, "duplicate divisor"
    for d in divs:
        if not isinstance(d, int) or d <= 0 or d >= n or (n % d != 0):
            return False, f"invalid proper divisor {d} for {n}"
    if sum(divs) != n:
        return False, f"sum {sum(divs)} != {n}"
    return True, "ok"


def verify_smooth_part_bound(witness_set):
    """
    Exhaustively verify that every integer n >= 1 not divisible by any element
    of witness_set satisfies rho(n) = (sigma(n_sm)/n_sm) / prod_{p<L} p/(p-1) <= 2/5
    (for any L >= 29), using exact Fraction arithmetic over the complete case tree
    on primes [2, 3, 5, 7, 11, 13, 17, 19, 23].
    """
    # Exponent options for each prime:
    # (forced_multiplier, exact_ratio_upper_bound_relative_to_p/(p-1))
    # For exact e: ratio = 1 - p^{-(e+1)}. For e >= E: ratio <= 1.
    def opts(p):
        if p == 2:
            return [
                (1, Fraction(1, 2)),       # e = 0
                (2, Fraction(3, 4)),       # e = 1
                (4, Fraction(7, 8)),       # e = 2
                (8, Fraction(1, 1)),       # e >= 3
            ]
        elif p == 3:
            return [
                (1, Fraction(2, 3)),       # e = 0
                (3, Fraction(8, 9)),       # e = 1
                (9, Fraction(26, 27)),     # e = 2
                (27, Fraction(1, 1)),      # e >= 3
            ]
        elif p == 5:
            return [
                (1, Fraction(4, 5)),       # e = 0
                (5, Fraction(24, 25)),     # e = 1
                (25, Fraction(1, 1)),      # e >= 2
            ]
        else:
            return [
                (1, Fraction(p - 1, p)),   # e = 0
                (p, Fraction(1, 1)),       # e >= 1
            ]

    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    max_rho = Fraction(0)
    surviving = 0
    pruned = 0

    def dfs(idx, forced_d, ratio):
        nonlocal max_rho, surviving, pruned
        for w in witness_set:
            if forced_d % w == 0:
                pruned += 1
                return
        if idx == len(primes):
            surviving += 1
            if ratio > max_rho:
                max_rho = ratio
            return
        p = primes[idx]
        for mult, r_factor in opts(p):
            dfs(idx + 1, forced_d * mult, ratio * r_factor)

    dfs(0, 1, Fraction(1))
    return max_rho, surviving, pruned


# ---------------------------------------------------------------------------
# 4. Exact certified upper bound on prod_{p < 512000} p/(p-1) and C < 23.30
# ---------------------------------------------------------------------------

def sieve_primes(limit):
    """All primes strictly less than limit via Sieve of Eratosthenes."""
    s = bytearray([1]) * limit
    s[0] = s[1] = 0
    r = int(limit ** 0.5)
    for i in range(2, r + 1):
        if s[i]:
            s[i * i : limit : i] = bytearray(len(s[i * i : limit : i]))
    return [i for i, v in enumerate(s) if v]


def certified_euler_product_bounds(primes):
    """
    Compute certified lower and upper bounds on prod_{p in primes} p/(p-1)
    using exact integer scaled interval arithmetic (scale S = 10^30).
    Zero floating-point error.
    """
    S = 10 ** 30
    lo = S
    hi = S
    for p in primes:
        # lo <= true * S <= hi
        # Multiply by p / (p - 1):
        lo = (lo * p) // (p - 1)
        hi = (hi * p + (p - 2)) // (p - 1)
    return Fraction(lo, S), Fraction(hi, S)


def certified_exp_upper(x_frac, terms=30):
    """
    Certified rational upper bound on exp(x_frac) for 0 <= x_frac < 1:
    sum_{k=0}^{terms-1} x^k / k! + (x^terms / terms!) * 1 / (1 - x/(terms+1)).
    """
    check(Fraction(0) <= x_frac < Fraction(1), "x_frac out of [0, 1)")
    s = Fraction(0)
    term = Fraction(1)
    for k in range(terms):
        s += term
        term = term * x_frac / (k + 1)
    rem = term / (1 - x_frac / (terms + 1))
    return s + rem


# ---------------------------------------------------------------------------
# 5. Positive and Negative Controls
# ---------------------------------------------------------------------------

def is_semiperfect_exact_dp(n):
    divs = []
    r = int(n ** 0.5)
    for i in range(1, r + 1):
        if n % i == 0:
            divs.append(i)
            q = n // i
            if q != i and q != n:
                divs.append(q)
    divs = [d for d in divs if d < n]
    if sum(divs) < n:
        return False
    if sum(divs) == n:
        return True
    bits = 1
    mask = (1 << (n + 1)) - 1
    for d in sorted(divs, reverse=True):
        bits |= (bits << d)
        bits &= mask
        if (bits >> n) & 1:
            return True
    return False


def constructive_pipeline_smoke_test():
    """
    Positive control: actually execute Lemmas 1-4 (pairing with M=6, two rounds
    of top-bottom residue-class pairing inside subintervals of length H, and
    Lemma 1 mod-6 covering) on a concrete set of primes in [1000, 2000), and
    verify by explicit subset-sum DP that the constructed interval E + I(F)
    is literally contained in Sigma(P_used).
    """
    ps = [p for p in sieve_primes(2000) if p >= 1000]
    p_set = set(ps)
    used = set()
    pairs = []
    # Step A: disjoint pairs with even difference M = 6
    for p in ps:
        if p not in used and (p + 6) in p_set and (p + 6) not in used:
            pairs.append((p, p + 6))
            used.add(p)
            used.add(p + 6)
    rem = [p for p in ps if p not in used]
    P3 = rem[:5]  # 5 primes > 6, all coprime to 6 => covers all 6 residue classes mod 6
    U = rem[5:]
    # Check Lemma 1 directly on P3:
    res_sums = {0}
    for q in P3:
        res_sums = res_sums | {s + q for s in res_sums}
    residues = {s % 6 for s in res_sums}
    check(residues == {0, 1, 2, 3, 4, 5}, "Lemma 1 smoke test failed to cover mod 6")

    # Step B: Execute Lemma 4 in two rounds
    H = 6 * len(pairs)
    E0 = sum(a for a, _ in pairs)
    extra_pairs = []
    batch1 = [p for i, p in enumerate(U) if i % 3 == 0]
    batch2 = [p for i, p in enumerate(U) if i % 3 != 0]
    for batch in (batch1, batch2):
        bins = {}
        for p in batch:
            j = (p - 1000) // H
            w = p % 6
            bins.setdefault((j, w), []).append(p)
        round_add = 0
        for arr in bins.values():
            arr.sort()
            r = len(arr)
            for i in range(r // 2):
                a, b = arr[i], arr[r - 1 - i]
                check((b - a) % 6 == 0 and 0 < b - a < H, "Smoke test Lemma 4 invariant violated")
                extra_pairs.append((a, b))
                round_add += (b - a)
                E0 += a
        H += round_add

    U_sum = sum(P3)
    check(H > U_sum, f"Smoke test H={H} <= U_sum={U_sum}")
    F = H - U_sum
    E = E0 + U_sum
    # Verify explicitly via exact subset-sum DP on P_used that EVERY z in [E, E+F] is in Sigma(P_used)!
    P_used = list(P3)
    for a, b in pairs + extra_pairs:
        P_used.append(a)
        P_used.append(b)
    check(len(P_used) == len(set(P_used)), "Duplicate prime in smoke test")
    bits = 1
    for p in P_used:
        bits |= (bits << p)
    for z in range(E, E + F + 1):
        check((bits >> z) & 1, f"Smoke test: {z} not in Sigma(P_used)")
    return len(P_used), E, F


def main():
    t_start = time.time()
    print("=== Primary Verification for Erdős Problem #825 ===")

    # 1. Theorem 1 exact analytic checks
    ok60, info60 = verify_theorem1_analytic(
        t0=60, C0=Fraction(18, 5), b=Fraction(9, 5),
        alpha_c=Fraction(287, 100), b1_frac=Fraction(32, 100), b2_frac=Fraction(26, 100)
    )
    check(ok60, f"Theorem 1 at t0=60 failed: {info60}")
    print(f"[PASS] Theorem 1 exact rational proof at t0=60 (L0=216,000): "
          f"gamma1={float(info60['gamma1']):.4f}, gamma2={float(info60['gamma2']):.4f}, "
          f"lhs3/rhs3={float(info60['lhs3']/info60['rhs3']):.4f}, step3_ratio={float(info60['step3_ratio']):.2f}")

    ok80, info80 = verify_theorem1_analytic(
        t0=80, C0=Fraction(18, 5), b=Fraction(9, 5),
        alpha_c=Fraction(287, 100), b1_frac=Fraction(32, 100), b2_frac=Fraction(26, 100)
    )
    check(ok80, f"Theorem 1 at t0=80 failed: {info80}")
    print(f"[PASS] Theorem 1 exact rational proof at t0=80 (L=512,000): "
          f"gamma1={float(info80['gamma1']):.4f}, gamma2={float(info80['gamma2']):.4f}, "
          f"lhs3/rhs3={float(info80['lhs3']/info80['rhs3']):.4f}")

    # 2. Backwards Block Descent + explicit L(eps)
    test_backwards_descent_adversarial()
    print("[PASS] Backwards Block-Descent Lemma verified on adversarial multi-scale sequences")
    eps_coeff = verify_explicit_L_eps()
    print(f"[PASS] Corollary 1 explicit L(eps) = max(216000, ceil((42/eps)^3)) verified (eps coeff = {eps_coeff:.5f} < 1)")

    # 3. 19 explicit witnesses + smooth-part ratio <= 2/5
    for w, divs in WITNESSES.items():
        ok, msg = check_semiperfect_witness(w, divs)
        check(ok, f"Witness {w} failed: {msg}")
    print(f"[PASS] All {len(WITNESSES)} explicit small semiperfect witnesses verified")

    max_rho, surviving, pruned = verify_smooth_part_bound(set(WITNESSES.keys()))
    check(max_rho == Fraction(2, 5), f"Expected max_rho == 2/5, got {max_rho}")
    print(f"[PASS] Smooth-part exhaustive case check: max_rho = {max_rho} (= {float(max_rho):.6f}), "
          f"surviving={surviving}, pruned={pruned}")

    # 4. Exact Euler product for L = 512,000 and certified upper bound C < 23.30 < 24
    L = 512_000
    t0 = 80
    primes_L = sieve_primes(L)
    check(len(primes_L) == 42445, f"Expected 42445 primes < 512000, got {len(primes_L)}")
    eu_lo, eu_hi = certified_euler_product_bounds(primes_L)
    print(f"[PASS] Exact Euler product prod_{{p < 512000}} p/(p-1) in [{float(eu_lo):.10f}, {float(eu_hi):.10f}]")

    # Certified rational upper bound on exponent u = 1/(L-1) + 2/L + (18/5)/(1 - 2^(-1/3)) * (1/80)
    # Using certified bound 1 - 2^(-1/3) > 20629/100000 (already checked above):
    u_hi = Fraction(1, L - 1) + Fraction(2, L) + Fraction(360000, 20629) / t0
    exp_u_hi = certified_exp_upper(u_hi, terms=25)
    C_hi = Fraction(2, 5) * eu_hi * (2 + Fraction(4, L)) * exp_u_hi
    check(C_hi < Fraction(2330, 100), f"Certified C_hi={float(C_hi)} >= 23.30")
    check(C_hi < Fraction(24, 1), f"Certified C_hi={float(C_hi)} >= 24")
    print(f"[PASS] Certified exact upper bound for Theorem 3: C <= {float(C_hi):.8f} < 23.30 < 24")

    # 5. Positive controls
    for n in [6, 20, 28, 770, 945, 23205]:
        check(is_semiperfect_exact_dp(n), f"Positive control {n} should be semiperfect")
    p_used_cnt, E_sm, F_sm = constructive_pipeline_smoke_test()
    print(f"[PASS] Positive controls: known semiperfect numbers accepted; "
          f"constructive prime pipeline in [1000,2000) built exact interval [{E_sm}, {E_sm+F_sm}] (len {F_sm}) from {p_used_cnt} primes")

    # 6. Negative controls (MUST be rejected for the right reason)
    # NC1: Known weird numbers 70 and 836 must NOT be semiperfect
    for w_num in [70, 836]:
        check(not is_semiperfect_exact_dp(w_num), f"Negative control failed: weird number {w_num} reported semiperfect!")

    # NC2: Corrupted witnesses (wrong sum, duplicate divisor, non-divisor) must be rejected
    ok_bad1, _ = check_semiperfect_witness(770, [385, 154, 77, 70, 55, 22])  # missing 7
    check(not ok_bad1, "Negative control failed: incomplete witness accepted!")
    ok_bad2, _ = check_semiperfect_witness(20, [10, 5, 5])  # duplicate 5
    check(not ok_bad2, "Negative control failed: duplicate divisor accepted!")
    ok_bad3, _ = check_semiperfect_witness(20, [10, 7, 3])  # non-divisors
    check(not ok_bad3, "Negative control failed: non-divisor accepted!")

    # NC3: Theorem 1 with too-small C0 = 2.0 must fail our analytic verifier
    ok_lowC0, _ = verify_theorem1_analytic(
        t0=80, C0=Fraction(2, 1), b=Fraction(9, 5),
        alpha_c=Fraction(287, 100), b1_frac=Fraction(32, 100), b2_frac=Fraction(26, 100)
    )
    check(not ok_lowC0, "Negative control failed: C0=2.0 should fail Theorem 1 analytic verifier!")

    # NC4: Smooth-part bound WITHOUT witness 1430 must exceed 2/5 (specifically hit 3/7)
    w_no_1430 = set(WITNESSES.keys()) - {1430}
    rho_no_1430, _, _ = verify_smooth_part_bound(w_no_1430)
    check(rho_no_1430 > Fraction(2, 5), f"Negative control failed: removing 1430 gave rho={rho_no_1430} <= 2/5!")
    check(rho_no_1430 == Fraction(3, 7), f"Negative control expected 3/7 without 1430, got {rho_no_1430}")

    print(f"[PASS] All 4 negative controls rejected as expected (without 1430: rho = {rho_no_1430} > 2/5)")
    print(f"ALL CHECKS PASSED in {time.time() - t_start:.2f}s.")


if __name__ == "__main__":
    main()
