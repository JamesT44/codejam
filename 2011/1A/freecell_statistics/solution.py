import sys
from math import gcd

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n, d, g = map(int, input().split())
    printf("Case #{}: {}".format(ti, "Broken" if (d < 100 and g == 100) or (d > 0 and g == 0) or (100 // gcd(100, d) > n) else "Possible"))
