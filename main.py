import os

def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = os.listdir(inp)
    fname = None
    for name in names:
        if name.endswith('.in'):
            fname = name
            break
    with open(inp + '/' + fname, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        ws = nums[4::3]
        mw = max(ws)
        if mw <= 4096:
            # counting sort by weight: buckets of packed (u<<17)|v
            buckets = [[] for _ in range(mw + 1)]
            for w, u, v in zip(ws, nums[2::3], nums[3::3]):
                buckets[w].append((u << 17) | v)
            done = False
            for w in range(mw + 1):
                for uv in buckets[w]:
                    u = uv >> 17
                    v = uv & 131071
                    while parent[u] != u:
                        parent[u] = parent[parent[u]]
                        u = parent[u]
                    ru = u
                    while parent[v] != v:
                        parent[v] = parent[parent[v]]
                        v = parent[v]
                    rv = v
                    if ru != rv:
                        if size[ru] < size[rv]:
                            ru, rv = rv, ru
                        parent[rv] = ru
                        size[ru] += size[rv]
                        total += w
                        taken += 1
                        if taken == need:
                            done = True
                            break
                if done:
                    break
        else:
            keys = [(w << 34) | (u << 17) | v
                    for w, u, v in zip(ws, nums[2::3], nums[3::3])]
            keys.sort()
            for k in keys:
                w = k >> 34
                u = (k >> 17) & 131071
                v = k & 131071
                while parent[u] != u:
                    parent[u] = parent[parent[u]]
                    u = parent[u]
                ru = u
                while parent[v] != v:
                    parent[v] = parent[parent[v]]
                    v = parent[v]
                rv = v
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        break
        ans = total if taken == need else -1
    os.makedirs(out, exist_ok=True)
    with open(out + '/' + fname[:-3] + '.out', 'w') as f:
        f.write(str(ans))
        f.write('\n')

main()
