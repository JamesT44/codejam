import sys
from string import ascii_lowercase as alphabet
from collections import defaultdict

alpha_ind = {c: i for i, c in enumerate(alphabet)}

filename = "B-large-practice"
sys.stdin = open(filename + ".in", "r")
sys.stdout = open(filename + ".out", "w")


def printf(*args, **kwargs): print(*args, **kwargs, flush=True)


t = int(input())
for ti in range(1, t + 1):
    n, m = map(int, input().split())
    inds_lists = defaultdict(list)
    for i in range(n):
        inds = [[] for _ in range(26)]
        word = input()
        for j, c in enumerate(word):
            inds[alpha_ind[c]].append(j)
        inds_lists[len(word)].append([tuple(ind) for ind in inds] + [i])
    res = []
    for i in range(m):
        order = input()
        best = [-1, []]
        groups = [[inds_list, 0] for inds_list in inds_lists.values()]
        i = 0
        while groups:
            new_groups = []
            for group, score in groups:
                if len(group) == 1:
                    if score > best[0]:
                        best = [score, group]
                    elif score == best[0]:
                        best[1].extend(group)
                else:
                    sub_groups = defaultdict(list)
                    index = alpha_ind[order[i]]
                    for inds in group:
                        sub_groups[inds[index]].append(inds)
                    matched = 1 if any(sub_groups.keys()) else 0
                    for (k, v) in sub_groups.items():
                        new_groups.append([v, score + (0 if k else matched)])
            i += 1
            groups = new_groups
        word = [""] * 10
        for j, ind in enumerate(min(best[1], key=lambda x: x[26])[:26]):
            for k in ind:
                word[k] = alphabet[j]
        word = "".join(word)
        res.append(word)
    printf("Case #{}: {}".format(ti, " ".join(res)))
