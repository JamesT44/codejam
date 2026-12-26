def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    vases = []
    cand = 0
    for _ in range(100):
        n = int(input())
        if n <= 60:
            printf((n - 1) % 15 + 1, n)
        elif n <= 80:
            printf(len(vases) + 1, 0)
            vases.append(int(input().split()[0]))
            if n == 80:
                best = 1000
                for i, x in enumerate(vases):
                    if x <= best:
                        cand, best = i + 1, x
        elif n <= 99:
            best = 1000
            target = 0
            for i, x in enumerate(vases):
                if i + 1 == cand:
                    continue
                if x <= best:
                    target, best = i + 1, x
            vases[target - 1] += 1
            printf(target, n)
        else:
            printf(cand, 100)
