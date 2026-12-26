import sys

# filename = "-small-practice"
# sys.stdin = open(filename + ".in", "r")
# sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


def overlap(a, b):
    return b[1] < a[0]

t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    segs = []
    for i in range(n):
        s, e = map(int, input().split())
        segs.append((e, s, i))
    segs.sort()
    res = ["" for _ in range(n)]
    prev = "J"
    res[segs[0][2]] = prev
    fail = False
    for i in range(1, n):
        switch = False
        for j in range(i - 1, -1, -1):
            if overlap(segs[j], segs[i]):
                if prev != res[segs[j][2]]:
                    fail = True
                    break
                else:
                    switch = True
            else:
                break
        if fail:
            break
        if switch:
            prev = "J" if prev == "C" else "C"
        res[segs[i][2]] = prev
    if fail:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
    else:
        printf("Case #{}: {}".format(ti, "".join(res)))
