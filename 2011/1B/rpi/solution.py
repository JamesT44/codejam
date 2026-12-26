import sys

filename = "A-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    grid = [list(input()) for _ in range(n)]
    nums = [sum(x != "." for x in row) for row in grid]
    wp = [sum(x == "1" for x in row) / num for row, num in zip(grid, nums)]
    owp = [sum((wp[j] * nums[j] - 1 + int(x)) / (nums[j] - 1) for j, x in enumerate(row) if x != ".") / nums[i] for i, row in enumerate(grid)]
    oowp = [sum(owp[j] for j, x in enumerate(row) if x != ".") / nums[i] for i, row in enumerate(grid)]
    printf("Case #{}:".format(ti))
    for i in range(n):
        printf((wp[i] + 2 * owp[i] + oowp[i]) / 4)
