def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]
t = int(input())
for ti in range(1, t + 1):
    r, c = map(int, input().split())
    pairs = list(map(int, input().split()))
    pairs = list(zip(pairs[::2], pairs[1::2]))
    grid = [[None for _ in range(c)] for _ in range(r)]
    ahead = {i: i + 1 for i in range(1, 2 * (r + c) + 1)}
    ahead[2 * (r + c)] = 1
    behind = {v: u for u, v in ahead.items()}
    while pairs:
        for i, (u, v) in enumerate(pairs):
            if ahead[v] == u:
                u, v = v, u
            elif ahead[u] != v:
                continue
            ahead[behind[u]] = ahead[v]
            behind[ahead[v]] = behind[u]
            del pairs[i]
            if u <= c:
                x, y = u - 1, 0
                d = 0
            elif u <= r + c:
                x, y = c - 1, u - c - 1
                d = 3
            elif u <= 2 * c + r:
                x, y = r + 2 * c - u, r - 1
                d = 2
            else:
                x, y = 0, 2 * (r + c) - u
                d = 1
            while 0 <= x < r and 0 <= y < c:
                if grid[y][x] is None:
                    if d % 2:
                        grid[y][x] = "/"
                    else:
                        grid[y][x] = "\\"
                    d += 1
                    d %= 4
                else:
                    if grid[y][x] == "\\":
                        d = (1 - d) % 4
                    else:
                        d = 3 - d
                x += dx[d]
                y += dy[d]
            break
        else:
            break
    else:
        printf("Case #{}:".format(ti))
        for row in grid:
            print("".join("/" if x is None else x for x in row))
        continue
    printf("Case #{}:\nIMPOSSIBLE".format(ti))
