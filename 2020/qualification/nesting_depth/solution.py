import sys

# filename = "-small-practice"
# sys.stdin = open(filename + ".in", "r")
# sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    s = input()
    res = []
    level = 0
    for digit in s:
        d = int(digit)
        if level > d:
            res.append(")" * (level - d))
        elif level < d:
            res.append("(" * (d - level))
        level = d
        res.append(digit)
    res.append(")" * level)
    printf("Case #{}: {}".format(ti, "".join(res)))
