"""For each data term n of A070797, find the least i (then least j) with R^i(n) = R^j(108).

R(x) = x + reverse(x) (decimal).  Prints the pairs (n, i, j, meeting value) used as
membership witnesses in MathsFactory/OeisA070797/Statement.lean.  Runtime: well under 1 s.
"""

DATA = [108, 126, 144, 153, 162, 171, 180, 189, 207, 225, 243, 252, 261, 270, 279, 288, 306,
        324, 342, 351, 360, 378, 387, 405, 423, 441, 450, 477, 486, 504, 522, 540, 549, 576,
        585, 603, 621, 648, 675, 684, 702, 720, 747, 774, 783, 801, 846, 873, 882, 900, 909]


def R(x):
    return x + int(str(x)[::-1])


STEPS = 200
traj108 = [108]
for _ in range(STEPS):
    traj108.append(R(traj108[-1]))
pos = {v: k for k, v in reversed(list(enumerate(traj108)))}

pairs = []
for n in DATA:
    x, i = n, 0
    while x not in pos:
        x, i = R(x), i + 1
        assert i < STEPS
    pairs.append((n, i, pos[x], x))
    print(n, i, pos[x], x)
print("max i", max(p[1] for p in pairs), "max j", max(p[2] for p in pairs))
print("all data terms divisible by 9:", all(n % 9 == 0 for n in DATA))
