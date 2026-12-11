import os

def main():
    inp = os.listdir('/input')
    name = inp[0]
    for f in inp:
        if f.endswith('.in'):
            name = f
            break
    path = '/input/' + name
    with open(path, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        os.makedirs('/output', exist_ok=True)
        out = '/output/' + name[:-3] + '.out'
        with open(out, 'w') as f:
            f.write('0\n')
        return
    # Pack each edge into one int: (w << 32) | (u << 16) | v.
    # n <= 50000 < 2**16, so u, v fit in 16 bits each; w < 2**62.
    # Sorting single ints is faster than sorting (w, u, v) tuples.
    # Loops (u == v) are dropped; they can never join the tree.
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    ws = nums[4::3]
    maxw = max(ws) if ws else 0
    if maxw <= 4096:
        # Counting sort by weight: skips the O(m log m) sort entirely.
        # Within one weight, edge order is irrelevant to the MST total.
        buckets = [[] for _ in range(maxw + 1)]
        for u, v, w in zip(nums[2::3], nums[3::3], ws):
            if u != v:
                buckets[w].append((u << 16) | v)
        for w in range(maxw + 1):
            for k in buckets[w]:
                u = k >> 16
                v = k & 0xFFFF
                pu = u
                while parent[pu] != pu:
                    parent[pu] = parent[parent[pu]]
                    pu = parent[pu]
                pv = v
                while parent[pv] != pv:
                    parent[pv] = parent[parent[pv]]
                    pv = parent[pv]
                if pu != pv:
                    if size[pu] < size[pv]:
                        pu, pv = pv, pu
                    parent[pv] = pu
                    size[pu] += size[pv]
                    total += w
                    taken += 1
                    if taken == need:
                        break
            if taken == need:
                break
    else:
        edges = [(w << 32) | (u << 16) | v
                 for u, v, w in zip(nums[2::3], nums[3::3], ws) if u != v]
        edges.sort()
        for k in edges:
            u = (k >> 16) & 0xFFFF
            v = k & 0xFFFF
            # find with path halving
            pu = u
            while parent[pu] != pu:
                parent[pu] = parent[parent[pu]]
                pu = parent[pu]
            pv = v
            while parent[pv] != pv:
                parent[pv] = parent[parent[pv]]
                pv = parent[pv]
            if pu != pv:
                if size[pu] < size[pv]:
                    pu, pv = pv, pu
                parent[pv] = pu
                size[pu] += size[pv]
                total += k >> 32
                taken += 1
                if taken == need:
                    break
    os.makedirs('/output', exist_ok=True)
    out = '/output/' + name[:-3] + '.out'
    with open(out, 'w') as f:
        f.write(str(total if taken == need else -1) + '\n')

main()
