from collections import defaultdict
from itertools import combinations
from fractions import Fraction


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


class UFDS:
    def __init__(self, n):
        self.parents = list(range(n))
        self.ranks = [0] * n
        self.sizes = [1] * n
        self.numdisjoint = n

    def find(self, x):
        xp = x
        children = []
        while xp != self.parents[xp]:
            children.append(xp)
            xp = self.parents[xp]
        for c in children:
            self.parents[c] = xp
        return xp

    def union(self, a, b):
        ap = self.find(a)
        bp = self.find(b)
        if ap == bp:
            return

        if self.ranks[ap] < self.ranks[bp]:
            self.parents[ap] = bp
            self.sizes[bp] += self.sizes[ap]
        elif self.ranks[bp] < self.ranks[ap]:
            self.parents[bp] = ap
            self.sizes[ap] += self.sizes[bp]
        else:
            self.parents[bp] = ap
            self.ranks[ap] += 1
            self.sizes[ap] += self.sizes[bp]

        self.numdisjoint -= 1

    def size(self, x):
        return self.sizes[self.find(x)]


t = int(input())
for ti in range(1, t + 1):
    n = int(input())
    holes = [tuple(map(int, input().split())) + (i,) for i in range(n)]
    if n <= 4:
        printf("Case #{}: {}".format(ti, n))
        continue
    groups = defaultdict(list)
    counts = defaultdict(set)
    for u, v in combinations(holes, 2):
        dx, dy = v[0] - u[0], v[1] - u[1]
        if dx == 0:
            groups["inf"].append((u[2], v[2]))
            counts["inf"].update((u[2], v[2]))
        else:
            f = Fraction(dy, dx)
            groups[(f.numerator, f.denominator)].append((u[2], v[2]))
            counts[(f.numerator, f.denominator)].update((u[2], v[2]))
    res = 0
    group = groups[max(counts.items(), key=lambda x: len(x[1]))[0]]
    uf = UFDS(n)
    for u, v in group:
        uf.union(u, v)
    sizes = [uf.size(p) for p in set(uf.parents)]
    assert(sum(sizes) == n)
    odds, ones = 0, 0
    for s in sizes:
        if s == 1:
            ones += 1
        elif s % 2:
            odds += 1
    if odds % 2 == 0:
        ones -= 2
        if ones < 0:
            ones = 0
        res = n - ones
    elif odds == 1:
        if ones:
            res = n - (ones - 1)
        else:
            res = n
    else:
        if ones:
            res = n - (ones - 1)
        else:
            res = n - 1
    printf("Case #{}: {}".format(ti, res))
