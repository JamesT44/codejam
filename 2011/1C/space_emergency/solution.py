import sys

filename = "B-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    l, time, n, c, *a = map(int, input().split())
    s = 2 * sum(a)
    res = 2 * sum(a[:n % c]) + s * (n // c)
    tot = time - (time % s)
    i = (time // s) * c
    while tot < time:
        tot += 2 * a[i % c]
        i += 1
    reductions = [((tot - time) / 2, 1)]
    for j in range(c):
        reductions.append((a[j % c], ((n + c - j - 1) // c) - ((i + c - j - 1) // c)))
    for reduction, num in sorted(reductions, reverse=True):
        if num < 0:
            continue
        if num >= l:
            res -= reduction * l
            break
        else:
            res -= reduction * num
            l -= num
    printf("Case #{}: {}".format(ti, int(res)))
