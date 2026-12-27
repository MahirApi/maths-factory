"""Probe for OEIS A070797 (claude scout, 2026-12-26).

R(x) = x + reverse(x) (decimal 'Reverse and Add!').  A070797 lists the n whose trajectory
n, R(n), R(R(n)), ... meets the trajectory of 108.  Claim (Robert Price 2019, 'It appears'):
the first differences of the sequence are always multiples of 9.

Proof idea checked here: reverse(x) has the same digits as x, so reverse(x) == x (mod 9) and
R(x) == 2x (mod 9); if R^i(n) = R^j(108) then 2^i n == 2^j * 108 == 0 (mod 9), so 9 | n.
Every term is a multiple of 9, hence so is every difference.  (The same argument gives the
sibling remark on A070798, trajectory of 111 == 3 (mod 9): every term is == 0 (mod 3).)

Checks: R(x) == 2x (mod 9) for x < 10^6; the data terms are multiples of 9; and, by direct
iteration (60 steps each, as a sanity check), the trajectories of the data terms do meet the
trajectory of 108, while every n < 2000 whose trajectory meets it within 60 steps is == 0 (mod 9).
Runtime: under 1 s.
"""

def R(x):
    return x + int(str(x)[::-1])

assert all(R(x) % 9 == 2 * x % 9 for x in range(10 ** 6))

data = [108,126,144,153,162,171,180,189,207,225,243,252,261,270,279,288,306,324,342,351,360,378,
        387,405,423,441,450,477,486,504,522,540,549,576,585,603,621,648,675,684]
assert all(t % 9 == 0 for t in data)

STEPS = 60
traj108 = [108]
for _ in range(STEPS):
    traj108.append(R(traj108[-1]))
T = set(traj108)

def meets(n):
    x = n
    for _ in range(STEPS):
        if x in T:
            return True
        x = R(x)
    return x in T

assert all(meets(t) for t in data)
found = [n for n in range(1, 2000) if meets(n)]
assert all(n % 9 == 0 for n in found)
assert found[:len(data)] == data, found[:len(data)]
print(f"OK: R(x) == 2x mod 9 for x < 10^6; data terms meet 108's trajectory; {len(found)} terms < 2000 found, all == 0 mod 9")
