def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    r, c = map(int, input().split())
    grid = {}
    neighbours = [{}, {}, {}, {}]
    curr = 0
    for i in range(r):
        for j, x in enumerate(map(int, input().split())):
            grid[(i, j)] = x
            curr += x
            if i:
                neighbours[0][(i, j)] = (i - 1, j)
                neighbours[1][(i - 1, j)] = (i, j)
            if j:
                neighbours[2][(i, j)] = (i, j - 1)
                neighbours[3][(i, j - 1)] = (i, j)
    res = curr
    check = {(i, j) for j in range(c) for i in range(r)}
    gone = set()
    while True:
        eliminated = set()
        for x in check - gone:
            count = 0
            total = 0
            for k in range(4):
                if x in neighbours[k]:
                    count += 1
                    total += grid[neighbours[k][x]]
            if grid[x] * count < total:
                eliminated.add(x)
                curr -= grid[x]
        if not eliminated:
            break
        res += curr
        check = set()
        gone.update(eliminated)
        for x in eliminated:
            if x in neighbours[0]:
                check.add(neighbours[0][x])
                if x in neighbours[1]:
                    check.add(neighbours[1][x])
                    neighbours[1][neighbours[0][x]] = neighbours[1][x]
                    neighbours[0][neighbours[1][x]] = neighbours[0][x]
                else:
                    neighbours[1].pop(neighbours[0][x])
            elif x in neighbours[1]:
                check.add(neighbours[1][x])
                neighbours[0].pop(neighbours[1][x])
            if x in neighbours[2]:
                check.add(neighbours[2][x])
                if x in neighbours[3]:
                    check.add(neighbours[3][x])
                    neighbours[3][neighbours[2][x]] = neighbours[3][x]
                    neighbours[2][neighbours[3][x]] = neighbours[2][x]
                else:
                    neighbours[3].pop(neighbours[2][x])
            elif x in neighbours[3]:
                check.add(neighbours[3][x])
                neighbours[2].pop(neighbours[3][x])
    printf("Case #{}: {}".format(ti, res))
