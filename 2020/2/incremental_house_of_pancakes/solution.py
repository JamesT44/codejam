import sys
from math import floor


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


def isqrt(n):
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


t = int(input())
for ti in range(1, t + 1):
    l, r = map(int, input().split())
    i = 1
    if l > r:
        d = l - r
        k = floor((1 + isqrt(8 * d + 1)) / 2)
        i = k
        l -= k * (k - 1) // 2
    elif r > l:
        d = r - l
        k = floor((1 + isqrt(8 * d + 1)) / 2)
        i = k
        r -= k * (k - 1) // 2

    if l >= r:
        b = i - 1
        max_l = floor((-b + isqrt(b ** 2 + 4 * l)) / 2)
        l -= max_l * (max_l + b)
        b = i
        max_r = floor((-b + isqrt(b ** 2 + 4 * r)) / 2)
        r -= max_r * (max_r + b)
    else:
        b = i
        max_l = floor((-b + isqrt(b ** 2 + 4 * l)) / 2)
        l -= max_l * (max_l + b)
        b = i - 1
        max_r = floor((-b + isqrt(b ** 2 + 4 * r)) / 2)
        r -= max_r * (max_r + b)
    i += max_l + max_r - 1
    printf("Case #{}: {} {} {}".format(ti, i, l, r))
