import sys

filename = "B-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    c, d = map(int, input().split())
    res = 0
    closest = -1e10
    prev = -1e10
    k = 1
    for i in range(c):
        p, v = map(int, input().split())
        for j in range(v):
            d1 = d * k + closest - p
            d2 = d + prev - p
            if d2 > d1:
                closest = prev
                k = 1
                res = max(res, d2)
            else:
                res = max(res, d1)
            k += 1
            prev = p
    printf("Case #{}: {}".format(ti, res / 2))
