import sys

filename = "B-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


tn = int(input())
for ti in range(1, tn + 1):
    x = input().split()
    d, n, _ = x
    d, n = float(d), int(n)
    tx = []
    ended = False
    for _ in range(n):
        t, x = map(float, input().split())
        if ended:
            continue
        if x > d:
            ended = True
            if not tx:
                continue
            prev_t = tx[-1][0]
            prev_x = tx[-1][1]
            t = prev_t + (t - prev_t) / (x - prev_x) * (d - prev_x)
            tx.append((t, d))
            continue
        tx.append((t, x))
        if x == d:
            ended = True
            continue

    print("Case #{}:".format(ti))
    for a in map(float, input().split()):
        wait = 0
        for t, x in tx:
            wait = max(t - (2 * x / a) ** 0.5, wait)
        print(wait + (2 * d / a) ** 0.5)
