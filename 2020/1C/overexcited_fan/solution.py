def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    x, y, m = input().split()
    x, y = int(x), int(y)
    for i, c in enumerate(m):
        if c == "N":
            y += 1
        elif c == "E":
            x += 1
        elif c == "S":
            y -= 1
        elif c == "W":
            x -= 1
        if abs(x) + abs(y) <= i + 1:
            printf("Case #{}: {}".format(ti, i + 1))
            break
    else:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
