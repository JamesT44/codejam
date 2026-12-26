import sys

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    vines = []
    for _ in range(n):
        d, l = map(int, input().split())
        vines.append((d, l))
    vines.append((int(input()), 1))
    max_swing = [0] * (n + 1)
    max_swing[0] = vines[0][0]
    k = 1
    for i, (d, l) in enumerate(vines):
        if k == n + 1:
            break
        for d2, l2 in vines[k:]:
            if d2 - d > max_swing[i]:
                break
            max_swing[k] = max(max_swing[k], min(d2 - d, l2))
            k += 1
    printf("Case #{}: {}".format(ti, "YES" if max_swing[-1] else "NO"))
