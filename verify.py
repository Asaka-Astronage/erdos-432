"""Exact finite instances of the row/column construction in RESULT.md."""

from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt, prod


def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def prime_factors(n):
    factors = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.add(d)
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors.add(n)
    return factors


def square_gap(rows, p):
    forbidden = {-a % p for a in rows}
    if p == 2:
        assert 1 not in forbidden
        return 1
    for t in range((p + 1) // 2):
        q = t * t % p
        if q not in forbidden:
            return q
    raise AssertionError(("no available square", sorted(rows), p))


def check_gaps(rows):
    # For an odd p above this cutoff the number of square residues exceeds |rows|.
    for p in range(2, max(2, 2 * len(rows)) + 1):
        if is_prime(p):
            square_gap(rows, p)


def add_square(rows, columns):
    old_entries = [a + b for a in rows for b in columns]
    differences = [abs(a - c) for a, c in combinations(rows, 2)]
    obstruction = prod(old_entries) * prod(differences)
    # The CRT lemma guarantees that searching odd roots terminates.
    root = isqrt(columns[-1]) + 2 if columns else 1
    while True:
        h = root * root
        entries = [a + h for a in rows]
        if all(gcd(v, obstruction) == 1 for v in entries):
            assert all(gcd(v, w) == 1 for v, w in combinations(entries, 2))
            assert all(gcd(v, w) == 1 for v in entries for w in old_entries)
            columns.append(h)
            return h
        root += 2


def find_rows(rows, columns, required, excluded, start, count):
    # Use one of the required prime shifts as the witness h in the row lemma.
    witness = min(required)
    odd_bad_primes = {p for a in rows for p in prime_factors(a + witness) if p > 2}
    spacing = 8
    while len({h % spacing for h in columns}) < len(columns):
        spacing += 1
    n0 = max(start, max(rows, default=0) + max(columns) + 1, 4 * len(rows) + 1)
    while n0 <= 2_000_000:
        buckets = defaultdict(list)
        first_even = 2 * (n0 // 2 + 1)
        for a in range(first_even, 2 * n0 + 1, 2):
            # Euler's criterion verifies (4) at each odd prime of the fixed exception set.
            if any(pow(-a, (p - 1) // 2, p) != p - 1 for p in odd_bad_primes):
                continue
            if not all(is_prime(a + h) for h in required):
                continue
            pattern = tuple(h for h in columns if is_prime(a + h))
            if any(h in pattern for h in excluded):
                continue
            bucket = buckets[pattern, a % spacing]
            bucket.append(a)
            if len(bucket) == count:
                assert count <= n0 // 4
                assert all(n0 < r <= 2 * n0 for r in bucket)
                assert all(is_prime(v) for v in check_grid(bucket, pattern))
                check_gaps(rows | set(bucket))
                return n0, bucket, pattern
        n0 *= 2
    raise ArithmeticError("finite example exceeded its search bound")


def check_grid(rows, columns):
    values = sorted({a + b for a in rows for b in columns})
    assert len(values) == len(rows) * len(columns)
    assert all(gcd(v, w) == 1 for v, w in combinations(values, 2))
    return values


def count_valid_selections(groups, records, start=0, rows=(), columns=()):
    """Check each nonempty finite selection allowed by the stage ordering."""
    checked = 0
    for i in range(start, len(groups)):
        for b in groups[i]:
            selected_columns = (*columns, b)
            for m in range(i, len(groups)):
                for row_block, pattern in records[m]:
                    if not set(selected_columns).issubset(pattern):
                        continue
                    selected_rows = (*rows, *row_block)
                    check_grid(selected_rows, selected_columns)
                    checked += 1 + count_valid_selections(
                        groups, records, m + 1, selected_rows, selected_columns
                    )
    return checked


def check_first_two_group_sizes():
    rows, columns = set(), []
    for _ in range(2 ** (2 ** 1)):
        add_square(rows, columns)
    first, alternative = columns[:2]
    n1, kept, _ = find_rows(rows, columns, [first], [], 60, 2)
    rows.update(kept)
    n2, unused, _ = find_rows(rows, columns, [alternative], [first], 2 * n1 + 1, 1)
    rows.update(unused)
    second_group = [add_square(rows, columns) for _ in range(2 ** (2 ** 2))]
    second = second_group[0]
    _, latest, _ = find_rows(rows, columns, [first, second], [], 2 * n2 + 1, 1)
    values = check_grid(kept + latest, [first, second])
    print(f"group sizes (4, 16): A={kept + latest}, B={[first, second]}, sums={values}")


def main():
    if not __debug__:
        raise RuntimeError("Run the finite checks without -O")
    rows, columns = set(), []
    blocks, groups, records = [], [], []
    chosen_columns = []
    next_start = 60
    for stage in range(1, 4):
        chosen, other = [add_square(rows, columns) for _ in range(2)]
        groups.append((chosen, other))
        records.append([])
        chosen_columns.append(chosen)
        # Two different exact prime patterns at different scales.
        for keep, required, excluded in (
            (True, chosen_columns, []),
            (False, [other], [chosen]),
        ):
            count = stage if keep else 1
            n0, block, pattern = find_rows(rows, columns, required, excluded, next_start, count)
            next_start = 2 * n0 + 1
            rows.update(block)
            records[-1].append((block, pattern))
            if keep:
                blocks.append((n0, block))
            print(f"stage={stage} kept={keep} N={n0} U={block} prime_shifts={pattern}")

    selected = sorted(a for _, block in blocks for a in block)
    distinct = check_grid(selected, chosen_columns)
    composites = [v for v in distinct if not is_prime(v)]
    assert composites
    for j, (n0, block) in enumerate(blocks, start=1):
        assert all(is_prime(a + b) for a in block for b in chosen_columns[:j])
        assert all(a + b <= 3 * n0 for a in block for b in chosen_columns[:j])
    check_gaps(rows)
    print(f"candidate columns={columns}, candidate rows={len(rows)}")
    print(f"A={selected}, B={chosen_columns}")
    print(f"sums={distinct}")
    print(f"composites={composites}")
    print(f"gcd pairs checked={len(distinct) * (len(distinct) - 1) // 2}")
    print(f"finite selections checked={count_valid_selections(groups, records)}")
    for n0, _ in blocks:
        print(f"x={3*n0}, finite S(x)={sum(v <= 3*n0 for v in distinct)}")
    check_first_two_group_sizes()


if __name__ == "__main__":
    main()
