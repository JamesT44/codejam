from itertools import chain


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


def match(graph):
    matching = {}
    for u in graph:
        for v in graph[u]:
            if v not in matching:
                matching[v] = u
                break

    while True:
        preds = {}
        unmatched = []
        pred = dict([(u, unmatched) for u in graph])
        for v in matching:
            del pred[matching[v]]
        layer = list(pred)

        while layer and not unmatched:
            newLayer = {}
            for u in layer:
                for v in graph[u]:
                    if v not in preds:
                        newLayer.setdefault(v, []).append(u)
            layer = []
            for v in newLayer:
                preds[v] = newLayer[v]
                if v in matching:
                    layer.append(matching[v])
                    pred[matching[v]] = v
                else:
                    unmatched.append(v)

        if not unmatched:
            unlayered = {}
            for u in graph:
                for v in graph[u]:
                    if v not in preds:
                        unlayered[v] = None
            return matching

        def recurse(v):
            if v in preds:
                l = preds[v]
                del preds[v]
                for u in l:
                    if u in pred:
                        pu = pred[u]
                        del pred[u]
                        if pu is unmatched or recurse(pu):
                            matching[v] = u
                            return True
            return False

        for v in unmatched:
            recurse(v)


t = int(input())
for ti in range(1, t + 1):
    n, k = map(int, input().split())
    if k == n + 1 or k == n * n - 1:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
        continue
    if n == 3 and k % n:
        printf("Case #{}: {}".format(ti, "IMPOSSIBLE"))
        continue
    printf("Case #{}: {}".format(ti, "POSSIBLE"))
    if k % n:
        diag = []
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                if a == b:
                    continue
                c = k - (n - 2) * a - b
                if c != a and 1 <= c <= n:
                    diag = [b, c] + [a for _ in range(n - 2)]
                    break
            else:
                continue
            break
        cols = {i: set(range(1, n + 1)) - {diag[i]} for i in range(n)}
        for i in range(n):
            ncols = {k: v - {diag[i]} for k, v in cols.items() if k != i}
            row = match(ncols)
            res = [0] * n
            res[i] = diag[i]
            for x, pos in row.items():
                res[pos] = x
                cols[pos].remove(x)
            printf(*res)
    else:
        a = k // n
        for i in range(n):
            printf(*chain(range(a, n + 1), range(1, a)))
            a -= 1
            a = a if a else n
