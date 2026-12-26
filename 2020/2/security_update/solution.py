from collections import defaultdict


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    c, d = map(int, input().split())
    positions = []
    times = []
    for i, x in enumerate(map(int, input().split())):
        if x < 0:
            positions.append((-x, i + 1))
        else:
            times.append((x, i + 1))
    positions.sort(reverse=True)
    times.sort(reverse=True)
    groups = defaultdict(list)
    ct, pp = 0, 0
    for i in range(1, c):
        if positions and positions[-1][0] <= i:
            if positions[-1][0] != pp:
                pp = i
                ct += 1
            groups[ct].append(positions.pop()[1])
        else:
            if times[-1][0] != ct:
                pp = i
                ct = times[-1][0]
            groups[ct].append(times.pop()[1])

    dist = [-1 for _ in range(c)]
    dist[0] = 0

    edges = {}
    adj = defaultdict(list)
    res = [10 ** 6 for _ in range(d)]
    for i in range(d):
        u, v = map(int, input().split())
        u -= 1
        v -= 1
        edges[(u, v)] = i
        adj[u].append((v, i))
        adj[v].append((u, i))
    seen = {0}
    for time, group in sorted(groups.items()):
        for u in group:
            for v, i in adj[u]:
                if v in seen:
                    res[i] = time - dist[v]
                    seen.add(u)
                    dist[u] = time
                    break
    printf("Case #{}:".format(ti), *res)
