"""Construct locally irregular edge colorings of connected simple subcubic graphs.

Python 3, standard library. Input on stdin is a single JSON object such as
    {"n": 4, "edges": [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]}
Output is a list of [u,v,color] triples with colors in {0,1,2}, or null
for a nondecomposable cactus. The method follows the proof, without
enumerating graphs, independent sets, or global edge-color assignments.

Programmatic interface: coloring(n, edges) -> {(min(u,v),max(u,v)): color},
or None. Input vertex names are the integers from 0 through n-1.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations, product
import json
import sys

RED, BLUE, GREEN = COLORS = (0, 1, 2)


def require(ok, *data):
    if not ok:
        raise ValueError(data)


def e(a, b):
    return (a, b) if a < b else (b, a)


def edges(g):
    return {(u, v) for u in g for v in g[u] if u < v}


def sub(g, vertices):
    keep = set(vertices)
    return {v: {u for u in g[v] if u in keep} for v in keep}


def link(g, path):
    for x, y in zip(path, path[1:]):
        require(x != y and y not in g.get(x, ()), "bad edge", x, y)
        g.setdefault(x, set()).add(y)
        g.setdefault(y, set()).add(x)


def parents(g, a, stop=None):
    prev = {a: None}
    todo = deque([a])
    while todo:
        v = todo.popleft()
        if v == stop:
            break
        for w in g[v]:
            if w not in prev:
                prev[w] = v
                todo.append(w)
    return prev


def path(g, a, b):
    prev = parents(g, a, b)
    result = []
    while b is not None:
        result.append(b)
        b = prev[b]
    return result[::-1]


def graph(n, pairs):
    require(type(n) is int and n >= 1, "expected a positive order")
    g = {v: set() for v in range(n)}
    for u, v in pairs:
        require(type(u) is int and type(v) is int and u in g and v in g, "bad name")
        link(g, [u, v])
        require(max(len(g[u]), len(g[v])) <= 3, "maximum degree exceeded")
    require(len(parents(g, 0)) == n, "disconnected graph")
    return g


def verify(g, coloring):
    """Check a positive witness from the original edge inequalities only."""
    require(set(coloring) == edges(g), "wrong edge set")
    d = Counter()
    for (u, v), c in coloring.items():
        require(c in COLORS, "invalid color", c)
        d[u, c] += 1
        d[v, c] += 1
    for (u, v), c in coloring.items():
        require(d[u, c] != d[v, c], "equal degrees", u, v, c, d[u, c])


def bridges(g):
    """Iterative depth-first traversal, including graphs with a single vertex."""
    a = next(iter(g))
    parent, index, low = {a: None}, {a: 0}, {a: 0}
    answer = set()
    stack = [(a, iter(g[a]))]
    while stack:
        v, it = stack[-1]
        u = next(it, None)
        if u is None:
            stack.pop()
            p = parent[v]
            if p is not None:
                if low[v] > index[p]:
                    answer.add(e(v, p))
                low[p] = min(low[p], low[v])
        elif u not in index:
            parent[u] = v
            index[u] = low[u] = len(index)
            stack.append((u, iter(g[u])))
        elif u != parent[v]:
            low[v] = min(low[v], index[u])
    require(len(index) == len(g), "unexpected disconnected subproblem")
    return answer


def cactus(g, cuts):
    return all(sum(e(v, u) not in cuts for u in g[v]) <= 2 for v in g)


def join(x, y):
    """Test the two reported states on the same edge."""
    return x[0] == y[0] and x[1] != y[1]


def thread(length, left, right):
    """Find the word on a thread with specified (color, degree) ports."""
    front = {left: (left[0], None)}
    for _ in range(1, length):
        next_front = {}
        for (a, i), history in front.items():
            for b in COLORS:
                j = 2 if a == b else 1
                if i != j:
                    next_front[b, j] = b, history
        front = next_front
    for x, history in front.items():
        if join(x, right):
            word = []
            while history:
                c, history = history
                word.append(c)
            return word[::-1]
    return None


def paint(answer, vertices, left, right):
    word = thread(len(vertices)-1, left, right)
    require(word is not None, "unexpected impossible thread", vertices, left, right)
    for u, v, c in zip(vertices, vertices[1:], word):
        answer[e(u, v)] = c


def blocks(g, cuts, root):
    """Root the tree obtained by contracting each cycle. Return vertices
    in cyclic order with the attachment to the parent block first."""
    ring = {v: [u for u in g[v] if e(u,v) not in cuts] for v in g}
    todo = [(root, None)]
    out = []
    while todo:
        start, parent = todo.pop()
        cycle = [start]
        if ring[start]:
            a, b = start, ring[start][0]
            while b != start:
                cycle.append(b)
                a, b = b, next(u for u in ring[b] if u != a)
        out.append((cycle, parent))
        for v in cycle:
            for u in g[v]:
                if u != parent and e(u,v) in cuts:
                    todo.append((u, v))
    return out


def cactus_color(g, marks=None, stem=None):
    """Exact table for a cactus with optional red marks and one open stem.
    The table for a child maps its possible states to witness records.
    An open stem is a pair (root, exterior vertex). Only its near-end
    degree is tested inside the piece. A mark is counted, but omitted
    from the output as its red edge belongs to the deleted star.
    """
    if marks is None:
        marks = {}
    root = stem[0] if stem else next(iter(g))
    cuts = bridges(g)
    require(cactus(g, cuts), "cactus DP on a noncactus")
    tables = {}

    def choices(v, up):
        nb = list(g[v])
        if stem and v == root:
            nb.append(stem[1])
        children = [u for u in g[v] if e(u,v) in cuts and u != up]
        for word in product(COLORS, repeat=len(nb)):
            counts = Counter(word)
            counts[RED] += marks.get(v, 0)
            if marks.get(v, 0) and counts[RED] == 3:
                continue
            local = {u: (c, counts[c]) for u, c in zip(nb, word)}
            descendants = []
            for u in children:
                record = next((rec for y, rec in tables[u].items()
                               if join(local[u], y)), None)
                if record is None:
                    break
                descendants.append(record)
            else:
                yield (v, local, descendants)

    for cycle, parent in reversed(blocks(g, cuts, root)):
        v = cycle[0]
        up = stem[1] if stem and v == root else parent
        table = tables[v] = {}
        layers = [list(choices(z, up if z == v else None)) for z in cycle]
        for first in layers[0]:
            state = first[1].get(up)
            if state in table:
                continue
            if len(cycle) == 1:
                table[state] = first, None
                continue
            front = {first[1][cycle[1]]: (first, None)}
            for j in range(1, len(cycle)):
                later = {}
                for record in layers[j]:
                    local = record[1]
                    for end, hist in front.items():
                        if join(end, local[cycle[j-1]]):
                            later[local[cycle[(j+1) % len(cycle)]]] = record, hist
                            break
                front = later
            for end, hist in front.items():
                if join(end, first[1][cycle[-1]]):
                    table[state] = hist
                    break
        if not table:
            return None

    answer = {}
    todo = [next(iter(tables[root].values()))]
    while todo:
        hist = todo.pop()
        while hist:
            (v, local, descendants), hist = hist
            todo.extend(descendants)
            for u, (c, _) in local.items():
                require(answer.setdefault(e(v,u), c) == c, "state mismatch")
    return answer

def marks_attempt(g, removed):
    """Color deleted stars red and solve the remaining marked cactus."""
    h = sub(g, g.keys() - removed)
    marks = Counter(v for s in removed for v in g[s])
    answer = cactus_color(h, marks)
    if answer is not None:
        answer.update({e(s, v): RED for s in removed for v in g[s]})
    return answer


def exchanges(g, removed):
    t = sub(g, g.keys() - removed)
    for s in sorted(removed):
        a, b, c = g[s]
        (median,) = set(path(t,a,b)) & set(path(t,b,c)) & set(path(t,c,a))
        yield (removed - {s}) | {median}


def final_path(g, removed):
    """The final case has two stars. Their medians are consecutive."""
    s, t = sorted(removed)
    h = sub(g, g.keys() - removed)
    a, b = [v for v in h if len(h[v]) == 1]
    vertices = path(h, a, b)
    (m,) = g[s] - {a,b}
    (n,) = g[t] - {a,b}
    if vertices.index(m) > vertices.index(n):
        vertices.reverse()
    i = vertices.index(m)
    require(len(vertices) == len(h) and vertices[i+1] == n, "final path shape")
    answer = {e(s,v): RED for v in g[s]}
    answer.update({e(t,v): BLUE for v in g[t]})
    answer[e(m,n)] = GREEN
    paint(answer, vertices[:i+1], (BLUE,2), (RED,2))
    paint(answer, vertices[i+1:], (GREEN,2), (RED,2))
    return answer


def triangle_free(g):
    """The proof guarantees success at depth at most two, or the final path."""
    h, removed = g, set()
    while True:
        for v in h:
            if len(h[v]) == 3:
                smaller = sub(h, h.keys() - {v})
                if len(parents(smaller, next(iter(smaller)))) == len(smaller):
                    h = smaller
                    removed.add(v)
                    break
        else:
            break
    require(removed, "2-connected noncactus must allow a first deletion")
    answer = marks_attempt(g, removed)
    if answer is not None:
        return answer
    if all(len(h[u]) == 2 for u in h):
        s = min(removed)
        v = min(g[s])
        answer = marks_attempt(g, (removed - {s}) | {v})
        require(answer is not None, "cycle exchange")
        return answer
    require(len(edges(h)) == len(h)-1, "marked cactus with long cycle and bridge")
    for moved in exchanges(g, removed):
        answer = marks_attempt(g, moved)
        if answer is not None:
            return answer
    for moved in exchanges(g, removed):
        for twice in exchanges(g, moved):
            if twice == removed:
                continue
            answer = marks_attempt(g, twice)
            if answer is not None:
                return answer
    return final_path(g, removed)


def theta(g, u, v):
    """The direct edge, a path of length two and one more path."""
    answer = {e(u,v): RED}
    for first in g[u] - {v}:
        p = [u, first]
        while p[-1] != v:
            p.append(next(iter(g[p[-1]] - {p[-2]})))
        paint(answer, p, (RED,3), (BLUE,2))
    return answer


def tetrahedron(g):
    root, a, b, c = sorted(g)
    return {e(root,a): RED, e(root,b): BLUE, e(root,c): GREEN,
            e(a,b): RED, e(b,c): BLUE, e(c,a): GREEN}


def add_stem(g, colors, x, y):
    used = {colors[e(x,z)] for z in g[x]}
    colors[e(x,y)] = min(set(COLORS) - used)


def count(colors, x, c):
    return sum(1 for pair, k in colors.items() if x in pair and k == c)


def solve_piece(g):
    """A coroutine requests recursive subproblems by yielding a graph.
    Only a cactus at the top level may fail. Every recursive call is on
    a noncactus or on a cactus known to admit three colors.
    """
    cuts = bridges(g)
    if cactus(g, cuts):
        return cactus_color(g)
    for a, b in cuts:
        if min(len(g[a]), len(g[b])) == 1:
            continue
        cut_graph = sub(g, g)
        cut_graph[a].remove(b)
        cut_graph[b].remove(a)
        side = set(parents(cut_graph,a))
        A, B = sub(g, side), sub(g, g.keys() - side)
        if cactus(A, bridges(A)):
            A, B, a, b = B, A, b, a
        if cactus(B, bridges(B)):
            right = cactus_color(B, stem=(b,a))
            require(right is not None, "missing cactus stem")
        else:
            right = yield B
            add_stem(B, right, b, a)
        c = right[e(a,b)]
        if count(right, b, c) == 1:
            link(A, [a,b])
            left = yield A
        else:
            left = yield A
            add_stem(A, left, a, b)
        d = left[e(a,b)]
        rename = {d:c, c:d}
        right.update({xy:rename.get(k,k) for xy,k in left.items()})
        return right

    leaf = next((v for v in g if len(g[v]) == 1), None)
    triangle = None
    if leaf is not None:
        (u,) = g[leaf]
        x,y = g[u] - {leaf}
        h = sub(g, g.keys() - {leaf,u})
    else:
        for u in g:
            for v, w in combinations(g[u], 2):
                if w in g[v]:
                    triangle = {u,v,w}
                    break
            if triangle is not None:
                break
        if triangle is None:
            return triangle_free(g)
        outside = [(v,x) for v in triangle for x in g[v] - triangle]
        if len({x for v,x in outside}) == 1:
            if len(outside) == 3:
                return tetrahedron(g)
            return theta(g, outside[0][0], outside[1][0])
        u, x = outside.pop()
        v, y = outside.pop(next(i for i, (_,y) in enumerate(outside) if x != y))
        (w,) = triangle - {u,v}
        h = sub(g, g.keys() - triangle)
        if outside:
            _, z = outside[0]
            link(h, [z, max(g)+3])

    p = max(g)+1
    q = p+1
    link(h, [x,p,q,y])
    if triangle is not None and all(len(h[j]) == 2 for j in h):
        return theta(g, u, v)
    temp = yield h
    a, b = temp[e(x,p)], temp[e(y,q)]
    if count(temp,x,a) == 2 or count(temp,y,b) == 1:
        x, y, a, b = y, x, b, a
        if triangle is not None:
            u, v = v, u
    require(a != b and count(temp,x,a) != 2 and count(temp,y,b) != 1,
            "three-edge thread")
    answer = {xy:col for xy,col in temp.items() if max(xy) < p}
    if leaf is not None:
        answer.update({e(x,u):a, e(y,u):b, e(u,leaf):a})
        return answer

    if outside:
        c = temp[e(z,p+2)]
        if c not in (a,b) and count(temp,z,c) == 3 and count(temp,y,b) == 2:
            v, w, b, c, y, z = w, v, c, b, z, y
        answer[e(w,z)] = c
    answer.update({e(u,x):a, e(v,y):b, e(u,v):a})
    if not outside or c in (a,b):
        (third,) = set(COLORS) - {a,b}
        answer[e(u,w)] = answer[e(v,w)] = third
    else:
        answer[e(u,w)] = c
        answer[e(v,w)] = c if count(temp,z,c) == 2 else b
    return answer


def coloring(n, pairs):
    """Use an explicit stack so long chains need no recursion limit change."""
    g = graph(n, pairs)
    stack = [(g, solve_piece(g))]
    result = None
    while stack:
        h, gen = stack[-1]
        try:
            subproblem = gen.send(result)
        except StopIteration as finished:
            result = finished.value
            stack.pop()
            if result is None:
                require(not stack and cactus(g, bridges(g)), "uncolorable subproblem")
            else:
                verify(h, result)
        else:
            stack.append((subproblem, solve_piece(subproblem)))
            result = None
    return result


if __name__ == "__main__":
    obj = json.load(sys.stdin)
    answer = coloring(obj["n"], obj["edges"])
    json.dump(None if answer is None else [[u,v,c] for (u,v),c in sorted(answer.items())],
              sys.stdout)
    print()
