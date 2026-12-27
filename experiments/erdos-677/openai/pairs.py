"""Cross-check the reflected pair criterion and measure early rejections."""
from math import lcm
from time import perf_counter


def probe(limit):
    lc = [1] * (limit + 1)
    entered = 0
    passed = [0] * (limit + 1)
    example = {}
    for k in range(1, limit // 2 + 1):
        for n in range(limit - k + 1):
            lc[n] = lcm(lc[n], n + k)
        for d in range(k, limit - k + 1):
            for n in range(limit - d - k + 1):
                m = n + d
                entered += 1
                count = 0
                for t in range(k):
                    g = lc[d - k + t]
                    if g % (n + k - t) or g % (m + 1 + t):
                        break
                    count += 1
                    passed[count] += 1
                    example.setdefault(count, (n, m, k))
                assert (count == k) == (lc[n] == lc[m])
    print("triples", entered, "prefix passes", passed[1:len(example) + 1])
    print("longest prefix", max(example), "example", example[max(example)])


if __name__ == "__main__":
    start = perf_counter()
    probe(600)
    print(f"{perf_counter() - start:.2f} seconds")
