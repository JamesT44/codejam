import sys

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n, *s = list(map(int, input().split()))
    x = sum(s)
    r = 0
    ss = sorted(s)
    target = 0
    for i, si in enumerate(ss):
        r += si
        if i == n - 1 or r + x < ss[i + 1] * (i + 1):
            target = (r + x) / (i + 1)
            break
    x /= 100
    printf("Case #{}: {}".format(ti, " ".join(map(str, (max(0.0, (target - si) / x) for si in s)))))
