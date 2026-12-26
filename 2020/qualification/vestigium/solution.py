import sys

# filename = "-small-practice"
# sys.stdin = open(filename + ".in", "r")
# sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    k, r = 0, 0
    cols = [set() for _ in range(n)]
    for i in range(n):
        row = list(map(int, input().split()))
        k += row[i]
        if len(set(row)) < n:
            r += 1
        for j, x in enumerate(row):
            cols[j].add(x)
    c = sum(len(col) < n for col in cols)
    printf("Case #{}: {} {} {}".format(ti, k, r, c))
