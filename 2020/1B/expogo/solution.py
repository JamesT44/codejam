def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    x, y = map(int, input().split())
    if x % 2 == y % 2:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
        continue
    moves = [["E", "W"], ["N", "S"]]
    if x < 0:
        moves[0] = moves[0][::-1]
        x = -x
    if y < 0:
        moves[1] = moves[1][::-1]
        y = -y

    res = []
    while x or y:
        a = x % 4
        b = y % 4
        swap = 0
        if b % 2:
            a, b = b, a
            x, y = y, x
            swap = 1
        if a == 1:
            if b == 2 or (x == 1 and y == 0):
                x -= 1
                res.append(moves[swap][0])
            else:
                x += 1
                res.append(moves[swap][1])
        elif a == 3:
            if b == 0:
                x -= 1
                res.append(moves[swap][0])
            else:
                x += 1
                res.append(moves[swap][1])
        else:
            assert False
        x //= 2
        y //= 2
        if swap:
            x, y = y, x
    printf("Case #{}: {}".format(ti, "".join(res)))
