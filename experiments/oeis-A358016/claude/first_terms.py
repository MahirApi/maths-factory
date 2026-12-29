"""Print the first terms of A358016 and A277777 (brute force), for the Statement.lean examples."""


def a(n):
    return max(k for k in range(0, n - 1) if k * k % n == 1) if any(
        k * k % n == 1 for k in range(0, n - 1)) else 0


def lns(N):
    c = [x for x in range(N) if x * x % N == 1 and x != 1 and x != N - 1]
    return max(c) if c else 0


print("A358016 n=3..20:", [(n, a(n)) for n in range(3, 21)])
print("lns for 8,12,15,16,20,21,24:", [(N, lns(N)) for N in (8, 12, 15, 16, 20, 21, 24)])
