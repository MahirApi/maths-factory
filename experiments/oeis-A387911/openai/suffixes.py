"""Compare literal cuts with the right-to-left count, including zero padding."""

from time import perf_counter


def root(x):
    while x >= 10:
        x = sum(int(digit) for digit in str(x))
    return x


def targets(word):
    values = {int(word[i:]) for i in range(len(word))}
    return {2 * value % 9 for value in values if value}


def check(k):
    width = 10**k
    bad = [0] * 9
    for tail in range(width):
        word = str(tail).zfill(k) if k else ""
        hit = targets(word)
        totals = set()
        for digit in range(1, 10):
            x = digit * width + tail
            digits = str(x)
            split = any(root(int(digits[:j])) == root(int(digits[j:]))
                        for j in range(1, k + 1))
            assert split == (x % 9 in hit), x
            totals.add(x % 9)
            bad[x % 9] += not split
        assert len(totals) == 9

        # Extend a suffix with one extra position, including the zero digit.
        extensions = [targets(str(d) + word) for d in range(10)]
        for target in range(9):
            choices = [d for d in range(10) if target not in extensions[d]]
            if target in hit:
                assert not choices
            else:
                assert len(choices) == 9 and 0 in choices, (word, target)
    assert bad == [9**k] * 9
    print(f"{k + 1} digits: {9 * width - sum(bad)} hits, {bad[0]} misses per residue")


if __name__ == "__main__":
    start = perf_counter()
    for length in range(6):
        check(length)
    print(f"Elapsed: {perf_counter() - start:.3f} s")
