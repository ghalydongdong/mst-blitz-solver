import os
from operator import itemgetter

def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    it = iter(map(int, data.split()))
    n = next(it); m = next(it)
    need = n - 1
    if m < need:
        ans = -1
    else:
        edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
        if len(edges) < need:
            ans = -1
        else:
            edges.sort(key=itemgetter(0))
            parent = list(range(n)); size = [1] * n
            total = 0; taken = 0
            for w, u, v in edges:
                while parent[u] != u:
                    parent[u] = parent[parent[u]]; u = parent[u]
                while parent[v] != v:
                    parent[v] = parent[parent[v]]; v = parent[v]
                if u != v:
                    if size[u] < size[v]:
                        u, v = v, u
                    parent[v] = u; size[u] += size[v]
                    total += w; taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1
    with open('/output/' + name[:-2] + 'out', 'w') as fh:
        fh.write(str(ans) + '\n')

main()
