#!/usr/bin/env python3
"""
Independent verification script for Erdős Problem #825.
Uses completely separate algorithms and arithmetic from verify_all.py:
  - Deterministic Miller-Rabin primality test (bases 2, 7, 61) instead of sieve
  - 50-digit decimal.Decimal arithmetic instead of scaled Fraction intervals
  - Recursive backtracking subset-sum solver instead of bitset DP
  - Iterative tuple enumeration for smooth-part case analysis instead of DFS
  - Direct per-M integer evaluation of Theorem 1 across all even M in [2, B-2]

Pure Python 3 standard library only. Zero `assert` statements.
Includes both positive controls and negative controls.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import math
import sys
import time

getcontext().prec = 50


def fail(msg):
    print("FAIL:", msg, file=sys.stderr)
    raise SystemExit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# 1. Independent primality (deterministic Miller-Rabin for n < 4.759e9)
#    and 50-digit Decimal Euler product
# ---------------------------------------------------------------------------

def is_prime_mr(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    # Bases {2, 7, 61} are deterministic for all n < 4,759,123,141
    for a in (2, 7, 61):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        composite = True
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                composite = False
                break
        if composite:
            return False
    return True


def independent_euler_product_decimal(limit):
    count = 0
    log_sum = Decimal(0)
    for n in range(2, limit):
        if is_prime_mr(n):
            count += 1
            dn = Decimal(n)
            log_sum += (dn / (dn - 1)).ln()
    return count, log_sum.exp()


# ---------------------------------------------------------------------------
# 2. Independent semiperfectness check via recursive backtracking with suffix sums
# ---------------------------------------------------------------------------

def proper_divisors_desc(n):
    small = []
    large = []
    r = math.isqrt(n)
    for d in range(1, r + 1):
        if n % d == 0:
            small.append(d)
            q = n // d
            if q != d and q != n:
                large.append(q)
    # large is descending, small is ascending
    res = large + small[::-1]
    return [d for d in res if d < n]


def is_semiperfect_backtrack(n):
    divs = proper_divisors_desc(n)
    total = sum(divs)
    if total < n:
        return False
    if total == n:
        return True
    # Suffix sums for exact branch-and-bound pruning
    m = len(divs)
    suffix = [0] * (m + 1)
    for i in range(m - 1, -1, -1):
        suffix[i] = suffix[i + 1] + divs[i]

    memo_fail = set()

    def search(idx, rem):
        if rem == 0:
            return True
        if idx == m or rem < 0 or rem > suffix[idx]:
            return False
        if rem == suffix[idx]:
            return True
        state = (idx, rem)
        if state in memo_fail:
            return False
        if divs[idx] <= rem and search(idx + 1, rem - divs[idx]):
            return True
        if search(idx + 1, rem):
            return True
        memo_fail.add(state)
        return False

    return search(0, n)


# ---------------------------------------------------------------------------
# 3. Independent iterative enumeration of smooth-part ratio rho
# ---------------------------------------------------------------------------

WITNESS_NUMBERS = [
    6, 20, 28, 88, 104,
    770, 910, 1190, 1330,
    1430,
    945, 1575, 4095, 6435, 23205,
    15015, 19635, 21945, 26565,
]


def iterative_max_rho(witness_list):
    """
    Enumerate every tuple of exponent cases across primes [2,3,5,7,11,13,17,19,23]
    iteratively (non-recursive) and compute the exact maximum ratio among all
    tuples not divisible by any witness in witness_list.
    """
    opts_2 = [(1, Fraction(1, 2)), (2, Fraction(3, 4)), (4, Fraction(7, 8)), (8, Fraction(1, 1))]
    opts_3 = [(1, Fraction(2, 3)), (3, Fraction(8, 9)), (9, Fraction(26, 27)), (27, Fraction(1, 1))]
    opts_5 = [(1, Fraction(4, 5)), (5, Fraction(24, 25)), (25, Fraction(1, 1))]
    other_primes = [7, 11, 13, 17, 19, 23]

    # Build table iteratively layer by layer
    states = [(1, Fraction(1))]
    for layer in [opts_2, opts_3, opts_5] + [[(1, Fraction(p - 1, p)), (p, Fraction(1, 1))] for p in other_primes]:
        next_states = []
        for d, r in states:
            for mult, rf in layer:
                nd = d * mult
                blocked = False
                for w in witness_list:
                    if nd % w == 0:
                        blocked = True
                        break
                if not blocked:
                    next_states.append((nd, r * rf))
        states = next_states

    max_r = Fraction(0)
    for _, r in states:
        if r > max_r:
            max_r = r
    return max_r, len(states)


# ---------------------------------------------------------------------------
# 4. Direct per-M integer evaluation of Theorem 1 (no analytic relaxation)
# ---------------------------------------------------------------------------

def direct_theorem1_check_at_t(t, C0_num, C0_den, b_num, b_den):
    """
    At integer t >= 60 (x = t^3), directly evaluate exact integer Cauchy-Schwarz
    minima for EVERY even M in {2, 4, ..., B-2} using our 3-step Lemma 4 pipeline.
    """
    x = t ** 3
    m = (C0_num * t * t + C0_den - 1) // C0_den  # ceil(C0 * t^2)
    # B = 2 * ceil(b * x / (2 * m))
    y_num = b_num * x
    y_den = 2 * b_den * m
    B = 2 * ((y_num + y_den - 1) // y_den)
    if B < 4 or B >= x:
        return False, "B out of range"
    K = (x + B - 1) // B
    if m <= K:
        return False, "m <= K"
    # Exact integer minimum of sum C(n_j, 2) over K bins summing to m:
    qm, rm = divmod(m, K)
    total_pairs = rm * (qm + 1) * qm // 2 + (K - rm) * qm * (qm - 1) // 2
    num_even = (B - 2) // 2
    e = (total_pairs + num_even - 1) // num_even
    c_avail = (e + 1) // 2
    # Keep c0 = ceil(2.87 * t)
    c0 = (287 * t + 99) // 100
    if c_avail < c0:
        return False, f"c_avail={c_avail} < c0={c0}"
    # Remaining after 2*c0 and M-1 <= B-3
    rem = m - 2 * c0 - (B - 3)
    if rem <= 10:
        return False, "rem too small"
    u1 = (32 * rem) // 100
    u2 = (26 * rem) // 100
    u3 = rem - u1 - u2
    # Check EVERY even M in {2, 4, ..., B-2}!
    for M in range(2, B - 1, 2):
        # Exact phi(M) <= M//2 (in fact compute exact phi(M) or conservative M//2)
        phi_ub = M // 2
        H = c0 * M
        target = 2 * (M - 1) * x + 4 * x + 1
        for u in (u1, u2, u3):
            q_int = (x + H - 1) // H
            bins = q_int * phi_ub
            if u > bins:
                qb, rb = divmod(u, bins)
                # Exact minimum of sum floor(r_j/2)*ceil(r_j/2) over bins summing to u
                s_min = rb * ((qb + 1) // 2) * ((qb + 2) // 2) + (bins - rb) * (qb // 2) * ((qb + 1) // 2)
                H += s_min * M
        if H < target:
            return False, f"Failed at t={t}, M={M}: H={H} < target={target}"
    return True, f"B={B}, c0={c0} (avail {c_avail}), all {num_even} even M passed"


# ---------------------------------------------------------------------------
# 5. Independent 50-digit Decimal check of Corollary 1 (K=42) and Theorem 3
# ---------------------------------------------------------------------------

def decimal_threshold_L(L_int):
    L = Decimal(L_int)
    cbrt2_inv = Decimal(2) ** (Decimal(-1) / Decimal(3))
    one_minus = Decimal(1) - cbrt2_inv
    c_omit = (Decimal(18) / Decimal(5)) / one_minus
    L_m13 = L ** (Decimal(-1) / Decimal(3))
    u = Decimal(1) / (L - 1) + Decimal(2) / L + c_omit * L_m13
    return (Decimal(2) + Decimal(4) / L) * u.exp()


def main():
    t_start = time.time()
    print("=== Independent Verification for Erdős Problem #825 ===")

    # 1. Independently verify all 19 witnesses via recursive backtracking (no hardcoded subsets)
    for w in WITNESS_NUMBERS:
        check(is_semiperfect_backtrack(w), f"Independent backtrack says witness {w} is NOT semiperfect!")
    print(f"[PASS] All {len(WITNESS_NUMBERS)} witnesses independently confirmed semiperfect via backtracking")

    # 2. Independently verify smooth-part ratio rho <= 2/5 via iterative enumeration
    max_rho, n_surv = iterative_max_rho(WITNESS_NUMBERS)
    check(max_rho == Fraction(2, 5), f"Iterative max_rho={max_rho} != 2/5")
    print(f"[PASS] Iterative smooth-part enumeration: max_rho = {max_rho} ({n_surv} surviving states)")

    # 3. Direct per-M integer check of Theorem 1 for t in {60, 61, 65, 70, 80, 90, 100, 150, 250, 500}
    for t in [60, 61, 65, 70, 80, 90, 100, 150, 250, 500]:
        ok, info = direct_theorem1_check_at_t(t, 18, 5, 9, 5)
        check(ok, f"Direct Theorem 1 check failed at t={t}: {info}")
    print("[PASS] Direct per-M integer verification of Theorem 1 passed for all even M at t in {60..500}")

    # 4. Independent Miller-Rabin + 50-digit Decimal Euler product for L = 512,000
    L = 512_000
    p_count, eu_dec = independent_euler_product_decimal(L)
    check(p_count == 42445, f"Miller-Rabin prime count < 512000 = {p_count} != 42445")
    print(f"[PASS] Deterministic Miller-Rabin count < 512,000 = {p_count}; "
          f"Decimal Euler product = {eu_dec:.15f}")

    # 5. Independent 50-digit Decimal evaluation of Theorem 3 constant C
    rough_thresh = decimal_threshold_L(L)
    C_dec = (Decimal(2) / Decimal(5)) * eu_dec * rough_thresh
    check(C_dec < Decimal("23.30"), f"Decimal C = {C_dec} >= 23.30")
    check(C_dec < Decimal("24"), f"Decimal C = {C_dec} >= 24")
    print(f"[PASS] 50-digit Decimal Theorem 3 constant: C = {C_dec:.15f} < 23.30 < 24")

    # 6. Independent 50-digit Decimal check of Corollary 1 (K = 42) over 60 values of eps in [1e-10, 1]
    for i in range(61):
        # eps = 10^(-10 * i / 60)
        eps = Decimal(10) ** (Decimal(-10 * i) / Decimal(60))
        L_eps_dec = (Decimal(42) / eps) ** 3
        L_eps = max(216_000, int(L_eps_dec.to_integral_value(rounding="ROUND_CEILING")))
        val = decimal_threshold_L(L_eps)
        check(val <= Decimal(2) + eps, f"K=42 failed at eps={eps}: val={val} > {2+eps}")
    print("[PASS] 50-digit Decimal check of Corollary 1 (K = 42) passed across 61 scales eps in [1e-10, 1]")

    # 7. Positive controls
    for n in [6, 12, 18, 20, 24, 28, 30, 770, 945, 1430, 6435, 23205]:
        check(is_semiperfect_backtrack(n), f"Positive control {n} rejected!")
    print("[PASS] Positive controls: 12 known semiperfect numbers accepted by backtracking")

    # 8. Negative controls (must be rejected for the right reason)
    # NC1: Known weird numbers 70, 836, 4030, 5830 are abundant yet NOT semiperfect
    for w_num in [70, 836, 4030, 5830]:
        divs = proper_divisors_desc(w_num)
        check(sum(divs) > w_num, f"Negative control {w_num} is not abundant!")
        check(not is_semiperfect_backtrack(w_num), f"Negative control failed: weird {w_num} accepted as semiperfect!")

    # NC2: Removing witness 6435 breaks rho <= 2/5 (hits 3/7)
    rho_no_6435, _ = iterative_max_rho([w for w in WITNESS_NUMBERS if w != 6435])
    check(rho_no_6435 == Fraction(3, 7), f"Negative control expected 3/7 without 6435, got {rho_no_6435}")

    # NC3: C0 = 2.0 fails direct Theorem 1 evaluation at t = 80
    ok_bad_c0, _ = direct_theorem1_check_at_t(80, 2, 1, 9, 5)
    check(not ok_bad_c0, "Negative control failed: C0=2.0 should fail direct Theorem 1 check!")

    # NC4: K = 35 fails Corollary 1 at eps = 0.2
    eps_nc = Decimal("0.2")
    L_bad = max(216_000, int(((Decimal(35) / eps_nc) ** 3).to_integral_value(rounding="ROUND_CEILING")))
    val_bad = decimal_threshold_L(L_bad)
    check(val_bad > Decimal(2) + eps_nc, "Negative control failed: K=35 at eps=0.2 should exceed 2+eps!")

    print(f"[PASS] All 4 independent negative controls rejected as expected "
          f"(weird 70,836,4030,5830 rejected; without 6435 rho={rho_no_6435}; K=35 fails at eps=0.2)")
    print(f"ALL INDEPENDENT CHECKS PASSED in {time.time() - t_start:.2f}s.")


if __name__ == "__main__":
    main()
