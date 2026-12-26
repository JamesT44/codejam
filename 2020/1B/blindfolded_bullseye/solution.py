def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t, a, b = map(int, input().split())
tries = [(0, 500000000), (0, -500000000), (500000000, 0), (-500000000, 0)]

def case():
    cx, cy = 0, 0
    for x, y in tries:
        printf(x, y)
        response = input()
        if response == "CENTER":
            return
        if response == "HIT":
            cx, cy = x, y
            break
    lo = -1000000000
    hi = cx
    while lo < hi:
        mid = (lo + hi) // 2
        printf(mid, cy)
        response = input()
        if response == "CENTER":
            return
        if response == "HIT":
            hi = mid
        else:
            lo = mid + 1
    lx = lo
    lo = cx
    hi = 1000000000
    while lo < hi:
        mid = (lo + hi) // 2 + 1
        printf(mid, cy)
        response = input()
        if response == "CENTER":
            return
        if response == "HIT":
            lo = mid
        else:
            hi = mid - 1
    cx = (lx + lo) // 2

    lo = -1000000000
    hi = cy
    while lo < hi:
        mid = (lo + hi) // 2
        printf(cx, mid)
        response = input()
        if response == "CENTER":
            return
        if response == "HIT":
            hi = mid
        else:
            lo = mid + 1
    ly = lo
    lo = cy
    hi = 1000000000
    while lo < hi:
        mid = (lo + hi) // 2 + 1
        printf(cx, mid)
        response = input()
        if response == "CENTER":
            return
        if response == "HIT":
            lo = mid
        else:
            hi = mid - 1
    cy = (ly + lo) // 2
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            printf(cx, cy)
            if input() == "CENTER":
                return


for ti in range(1, t + 1):
    case()
