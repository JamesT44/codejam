import sys

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


mod = 1000002013


t = int(input())
for ti in range(1, t + 1):
    n, m = map(int, input().split())
    groups = []
    res = 0
    for _ in range(m):
        o, e, p = map(int, input().split())
        groups.append((o, False, p))
        groups.append((e, True, p))
        res -= (e - o) * (e - o - 1) // 2 * p
        res %= mod
    stack = []
    for (s, exiting, p) in sorted(groups):
        if exiting:
            while p:
                if stack[-1][1] > p:
                    stack[-1] = (stack[-1][0], stack[-1][1] - p)
                    o = stack[-1][0]
                    res += (s - o) * (s - o - 1) // 2 * p
                    res %= mod
                    break
                else:
                    p -= stack[-1][1]
                    o = stack[-1][0]
                    res += (s - o) * (s - o - 1) // 2 * stack.pop()[1]
                    res %= mod
        else:
            stack.append((s, p))
    printf("Case #{}: {}".format(ti, res))
