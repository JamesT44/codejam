def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    patterns = [input().split("*") for _ in range(n)]
    starts = [pattern[0] for pattern in patterns]
    mids = ["".join(pattern[1:-1]) for pattern in patterns]
    ends = [pattern[-1] for pattern in patterns]
    start, end = "", ""
    for nstart in starts:
        if len(nstart) > len(start):
            if nstart[:len(start)] != start:
                printf("Case #{}: {}".format(ti, "*"))
                break
            else:
                start = nstart
        else:
            if start[:len(nstart)] != nstart:
                printf("Case #{}: {}".format(ti, "*"))
                break
    else:
        for nend in ends:
            if end == "":
                end = nend
            elif nend:
                if len(nend) > len(end):
                    if nend[-len(end):] != end:
                        printf("Case #{}: {}".format(ti, "*"))
                        break
                    else:
                        end = nend
                else:
                    if end[-len(nend):] != nend:
                        printf("Case #{}: {}".format(ti, "*"))
                        break
        else:
            res = start + "".join(mids) + end
            printf("Case #{}: {}".format(ti, res))
