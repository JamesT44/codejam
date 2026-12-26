import sys

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    children = [set() for _ in range(n + 1)]
    roots = []
    for i in range(1, n + 1):
        c = list(map(int, input().split()))
        m, *c = c
        if m == 0:
            roots.append(i)
        for child in c:
            children[child].add(i)
    for root in roots:
        seen = {root}
        level = [root]
        while level:
            new_level = []
            for node in level:
                for child in children[node]:
                    if child in seen:
                        break
                    seen.add(child)
                    new_level.append(child)
                else:
                    continue
                break
            else:
                level = new_level
                continue
            break
        else:
            continue
        printf("Case #{}: {}".format(ti, "Yes"))
        break
    else:
        printf("Case #{}: {}".format(ti, "No"))
