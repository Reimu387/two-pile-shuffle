"""Verify A323712 and A373416 using only Python 3.9+ and the standard library."""

import argparse
from math import isqrt, lcm
from pathlib import Path


def deal(n):
    """Return the old indices in their new order, with piles built bottom up."""
    left, right = [], []
    for i in range(n):
        (left if i % 2 == 0 else right).append(i)
    return left[::-1] + right[::-1]


def period(perm):
    """The order of a permutation is the LCM of its cycle lengths."""
    seen = bytearray(len(perm))
    result = 1
    for start in range(len(perm)):
        if seen[start]:
            continue
        i, length = start, 0
        while not seen[i]:
            seen[i] = 1
            length += 1
            i = perm[i]
        result = lcm(result, length)
    return result


def order(modulus):
    x = 1
    for k in range(1, modulus + 1):
        x = (-2 * x) % modulus
        if x == 1:
            return k
    raise ArithmeticError(f"no order modulo {modulus}")


def prime_factors(n):
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
    if n > 1:
        yield n


def predicted_fixed(n):
    if n % 2:
        while n % 3 == 0:
            n //= 3
        return n == 1
    p = n + 1
    if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        return False
    return all(pow(-2, n // q, p) != 1 for q in prime_factors(n))


def check_table(path, values):
    count = 0
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.partition("#")[0].strip()
        if not line:
            continue
        index, expected = map(int, line.split())
        if not 1 <= index <= len(values) or values[index - 1] != expected:
            raise ValueError(f"{path.name}: mismatch or insufficient limit at {index}")
        count += 1
    if not count:
        raise ValueError(f"{path.name}: no rows")
    print(f"{path.name}: {count} rows matched")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1024)
    parser.add_argument("--periods", type=Path, help="optional OEIS A323712 b-file")
    parser.add_argument("--fixed", type=Path, help="optional OEIS A373416 b-file")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    periods, fixed = [], []
    triples = 0
    for n in range(1, args.limit + 1):
        actual = period(deal(n))
        formula = order(3 * n if n % 2 else n + 1)
        if actual != formula or actual > n:
            raise ValueError(f"period or bound failed at {n}")
        if (actual == n) != predicted_fixed(n):
            raise ValueError(f"fixed-point test failed at {n}")
        if actual == n:
            fixed.append(n)
        if n > 1 and n % 2:
            d = periods[-1]
            power = 1
            while n % (3 * power) == 0:
                power *= 3
            factor = 1 if d % power == 0 else 3
            if actual != d * factor:
                raise ValueError(f"adjacent-period test failed at {n}")
            triples += int(factor == 3)
        periods.append(actual)
    print(f"Decks checked: {args.limit}. Fixed points: {len(fixed)}.")
    print(f"Adjacent pairs: {(args.limit - 1) // 2}. Triples: {triples}.")
    print("First fixed points:", *fixed[:16])
    if args.periods:
        check_table(args.periods, periods)
    if args.fixed:
        check_table(args.fixed, fixed)


if __name__ == "__main__":
    main()
