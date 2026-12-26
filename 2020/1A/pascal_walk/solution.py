def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    printf("Case #{}:".format(ti))
    if n == 1:
        printf(1, 1)
        continue
    i = 0
    while True:
        s = bin(n - i)[2:]
        if s.count("0") < i:
            right = False
            for j, c in enumerate(s[::-1]):
                if c == "1":
                    if right:
                        for k in range(j + 1, 0, -1):
                            printf(j + 1, k)
                    else:
                        for k in range(1, j + 2):
                            printf(j + 1, k)
                    right = not right
                    n -= 2 ** j
                else:
                    if right:
                        printf(j + 1, j + 1)
                    else:
                        printf(j + 1, 1)
                    n -= 1
            for j in range(len(s) + 1, len(s) + n + 1):
                if right:
                    printf(j, j)
                else:
                    printf(j, 1)
            break
        i += 1
