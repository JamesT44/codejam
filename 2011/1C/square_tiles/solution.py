import sys

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    r, c = map(int, input().split())
    grid = [list(input()) for _ in range(r)]
    printf("Case #{}:".format(ti))
    fail = False
    for i in range(r):
        for j in range(c):
            if grid[i][j] == "#":
                if i == r - 1 or j == c - 1 or grid[i + 1][j] != "#" or grid[i + 1][j + 1] != "#" or grid[i][j + 1] != "#":
                    break
                grid[i][j:j + 2] = ["/", "\\"]
                grid[i + 1][j:j + 2] = ["\\", "/"]
        else:
            continue
        break
    else:
        for row in grid:
            printf("".join(row))
        continue
    printf("Impossible")
