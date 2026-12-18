def counts(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    def connected(s):
        todo = [next(iter(s))]
        reached = set(todo)
        for v in todo:
            for u in (adj[v] & s) - reached:
                reached.add(u)
                todo.append(u)
        return reached == s
    if not connected(set(range(n))):
        return None
    a = [0] * (n+1)
    for mask in range(1, 1 << n):
        blue = {v for v in range(n) if (mask >> v) & 1}
        if not connected(blue):
            continue
        size = len(blue)
        while True:
            forced = set()
            for v in blue:
                white = adj[v] - blue
                if len(white) == 1:
                    forced.update(white)
            if not forced:
                break
            blue.update(forced)
        if len(blue) == n:
            a[size] += 1
    return a

if __name__ == "__main__":
    from itertools import combinations
    for n in range(3, 7):
        total = 0
        for edges in combinations(list(combinations(range(n), 2)), n):
            a = counts(n, edges)
            if a is not None:
                total += 1
                assert all(a[j] ** 2 >= a[j-1]*a[j+1] for j in range(1,n))
        print(n, total)
    a = counts(7, [(i,(i+1)%5) for i in range(5)] + [(0,5),(5,6)])
    assert a == [0,0,5,7,10,8,5,1]
    print(a)
