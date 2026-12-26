from itertools import combinations
from math import gcd


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    molecules = [tuple(map(int, input().split())) for _ in range(n)]
    boundaries = set()
    for a, b in combinations(molecules, 2):
        d1, d2 = a[0] - b[0], b[1] - a[1]
        if d1 > 0 and d2 > 0:
            hcf = gcd(d1, d2)
            boundaries.add((d1 // hcf, d2 // hcf))
        elif d1 < 0 and d2 < 0:
            hcf = gcd(d1, d2)
            boundaries.add((-d1 // hcf, -d2 // hcf))
    printf("Case #{}: {}".format(ti, len(boundaries) + 1))
