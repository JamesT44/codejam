from collections import Counter


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    input()
    c = Counter()
    s = set()
    for _ in range(10000):
        word = input().split()[1]
        c.update(word[0])
        s.update(word)
    s -= set(c)
    printf("Case #{}: {}".format(ti, s.pop() + "".join(x[0] for x in c.most_common())))
