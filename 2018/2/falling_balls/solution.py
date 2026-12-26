def printf(*args, **kwargs): print(*args, **kwargs, flush=True)

t = int(input())
for ti in range(1, t + 1):
    c = int(input())
    balls = [int(x) for x in input().split(" ")]
    if balls[0] == 0 or balls[-1] == 0:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
        continue
    cols = [[] for _ in range(c)]
    col_i = 0
    locs = []
    max_diff = 0
    for ball in range(c):
        while len(cols[col_i]) == balls[col_i]:
            col_i += 1
        cols[col_i].append(ball)
        locs.append(col_i)
        max_diff = max(max_diff, abs(col_i - ball))
    printf("Case #{}: {}".format(ti, max_diff + 1))
    grid = [["." for _ in range(c)] for __ in range(max_diff + 1)]
    for i, loc in enumerate(locs):
        if i == loc:
            continue
        if i < loc:
            for r in range(loc - i):
                grid[r][i + r] = "\\"
        else:
            for r in range(i - loc):
                grid[r][i - r] = "/"
    for row in grid:
        printf("".join(row))
