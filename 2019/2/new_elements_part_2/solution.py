from fractions import Fraction
from math import floor, inf, isinf


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    pc, pj = map(int, input().split())
    lower = Fraction(0)
    upper = inf
    fail = False
    for _ in range(n - 1):
        c, j = map(int, input().split())
        d1, d2 = c - pc, j - pj
        if d1 >= 0 and d2 >= 0:
            if not (d1 or d2):
                fail = True
        elif d1 <= 0 and d2 <= 0:
            fail = True
        elif d1 > 0:
            lower = max(lower, Fraction(-d2, d1))
        else:
            upper = min(upper, Fraction(-d2, d1))
        pc, pj = c, j
    if fail or upper <= lower:
        printf("Case #{}: IMPOSSIBLE".format(ti))
    elif isinf(upper):
        printf("Case #{}: {} 1".format(ti, floor(lower) + 1))
    else:
        l = 1
        r = lower.denominator + upper.denominator
        halfway = (lower + upper) * Fraction(1, 2)
        while l < r:
            mid = (l + r) // 2
            if lower < halfway.limit_denominator(mid) < upper:
                r = mid
            else:
                l = mid + 1
        printf("Case #{}: {} {}".format(ti, floor(lower * l) + 1, l))
