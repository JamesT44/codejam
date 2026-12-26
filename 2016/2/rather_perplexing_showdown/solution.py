from functools import lru_cache


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


chars = "RPS"
mapping = {"R":"RS", "P":"PR", "S": "PS"}


@lru_cache(maxsize=None)
def gen(c, n):
    if not n:
        return c
    return "".join(sorted(map(lambda x: gen(x, n - 1), mapping[c])))


t = int(input())
for ti in range(1, t + 1):
    n, *counts = map(int, input().split())
    if max(counts) - min(counts) > 1:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
        continue
    res = gen(chars[([i for i, c in enumerate(counts) if counts.count(c) == 1][0] - n) % 3], n)
    printf("Case #{}: {}".format(ti, res))
