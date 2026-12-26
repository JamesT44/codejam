def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    xs, ys = [], []
    for _ in range(n):
        x, y = map(int, input().split())
        xs.append(x)
        ys.append(y)
    printf("Case #{}: {}".format(ti, (max(max(xs) - min(xs), max(ys) - min(ys)) + 1) // 2))
