def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t, b = map(int, input().split())
for ti in range(1, t + 1):
    if b == 10:
        res = []
        for i in range(10):
            printf(i + 1)
            res.append(input())
        printf("".join(res))
        verd = input()
        if verd == "N":
            break
        continue
    known = [-1 for _ in range(b)]
    same, diff = -1, -1
    i = 0
    moves = 0
    while True:
        printf(i + 1)
        d1 = int(input())
        printf(b - i)
        d2 = int(input())
        known[i] = d1
        known[b - 1 - i] = d2
        if d1 == d2:
            if same == -1:
                same = i
        else:
            if diff == -1:
                diff = i
        i += 1
        moves += 2
        if i == b // 2:
            break
        if moves % 10 == 0:
            if diff == -1 or same == -1:
                printf(1)
                moves += 1
                if int(input()) != known[0]:
                    known = [-1 if x == -1 else 1 - x for x in known]
                printf(2)
                int(input())
                moves += 1
            else:
                printf(same + 1)
                moves += 1
                flipped = int(input()) != known[same]
                printf(diff + 1)
                swapped = int(input()) != known[diff]
                moves += 1
                if flipped:
                    known = [-1 if x == -1 else 1 - x for x in known]
                    if not swapped:
                        known = known[::-1]
                elif swapped:
                    known = known[::-1]

    printf("".join(map(str, known)))
    verd = input()
    if verd == "N":
        break
