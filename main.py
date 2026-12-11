"""Exact single-source shortest paths for the make.fun Shortest Path Blitz.

Input (one file in /input): N M Q, then M directed edges "u v w" with
non-negative integer weights, then Q queries "s t". Output: one line per
query, the exact minimum total weight from s to t, or -1 if unreachable.

Strategy:
  * Queries are grouped by source, so each distinct source costs one
    Dijkstra run instead of one per query.
  * Each run stops as soon as every target asked from that source has
    been settled (popped from the heap with its final distance), which
    on sparse graphs with a bounded reach skips most of the graph.
  * Self queries answer 0 without any search.
  * Distances are Python integers throughout, so path totals past 2**53
    stay exact.
"""

import os
import sys
from heapq import heappop, heappush


def dijkstra(adjacency, n, source, targets):
    """Distances from source to each node in targets (a set).

    Returns a dict target -> distance for the reachable targets; targets
    missing from the dict are unreachable. Stops early once every target
    has been settled. Distances live in a flat list (faster than a dict
    on dense reaches) with a bytearray marking the targets.
    """
    inf = 10 ** 30
    dist = [inf] * n
    dist[source] = 0
    is_target = bytearray(n)
    for t in targets:
        is_target[t] = 1
    found = {}
    remaining = len(targets)
    if source in targets:
        found[source] = 0
        remaining -= 1
        if remaining == 0:
            return found
    heap = [(0, source)]
    pop = heappop
    push = heappush
    while heap:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if is_target[u] and u not in found:
            found[u] = d
            remaining -= 1
            if remaining == 0:
                break
        for v, w in adjacency[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def bidirectional(adjacency, reverse, source, target):
    """Exact shortest path for a single (source, target) pair.

    Runs Dijkstra from both ends (forward on adjacency, backward on the
    reversed graph) and stops when the two frontier minima can no longer
    improve the best complete path seen. On sparse graphs this settles
    far fewer nodes than a one-way search when the target is distant.
    Returns the distance, or None when unreachable.
    """
    if source == target:
        return 0
    dist_f = {source: 0}
    dist_b = {target: 0}
    heap_f = [(0, source)]
    heap_b = [(0, target)]
    best = None
    pop = heappop
    push = heappush
    while heap_f and heap_b:
        top_f = heap_f[0][0]
        top_b = heap_b[0][0]
        if best is not None and top_f + top_b >= best:
            break
        if top_f <= top_b:
            d, u = pop(heap_f)
            if d != dist_f.get(u):
                continue
            other = dist_b.get(u)
            if other is not None and (best is None or d + other < best):
                best = d + other
            for v, w in adjacency[u]:
                nd = d + w
                old = dist_f.get(v)
                if old is None or nd < old:
                    dist_f[v] = nd
                    push(heap_f, (nd, v))
                    other = dist_b.get(v)
                    if other is not None and (best is None or nd + other < best):
                        best = nd + other
        else:
            d, u = pop(heap_b)
            if d != dist_b.get(u):
                continue
            other = dist_f.get(u)
            if other is not None and (best is None or d + other < best):
                best = d + other
            for v, w in reverse[u]:
                nd = d + w
                old = dist_b.get(v)
                if old is None or nd < old:
                    dist_b[v] = nd
                    push(heap_b, (nd, v))
                    other = dist_f.get(v)
                    if other is not None and (best is None or nd + other < best):
                        best = nd + other
    return best


def solve(data):
    nums = list(map(int, data.split()))
    if len(nums) < 3:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    pos = 3

    adjacency = [[] for _ in range(n)]
    edges = []
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        if u != v:  # a self loop never shortens a path
            adjacency[u].append((v, w))
            edges.append((u, v, w))

    # Group query indexes by source; collect each source's target set.
    answers = ["-1"] * q
    by_source = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[qi] = "0"
        else:
            entry = by_source.get(s)
            if entry is None:
                entry = by_source[s] = ([], set())
            entry[0].append((qi, t))
            entry[1].add(t)

    # Sources asked about exactly one target are cheaper with a
    # bidirectional search, but that needs the reversed graph; build it
    # only when enough such sources exist to repay the construction.
    single_sources = [s for s, (qs, ts) in by_source.items() if len(ts) == 1]
    reverse = None
    if len(single_sources) >= 16:
        reverse = [[] for _ in range(n)]
        for u, v, w in edges:
            reverse[v].append((u, w))

    for source, (queries, targets) in by_source.items():
        if not adjacency[source]:
            continue  # no outgoing edges: everything stays -1
        if reverse is not None and len(targets) == 1:
            target = next(iter(targets))
            d = bidirectional(adjacency, reverse, source, target)
            if d is not None:
                for qi, _t in queries:
                    answers[qi] = str(d)
            continue
        found = dijkstra(adjacency, n, source, targets)
        for qi, t in queries:
            d = found.get(t)
            if d is not None:
                answers[qi] = str(d)

    return ("\n".join(answers) + ("\n" if q else "")).encode()


def main():
    input_dir = "/input"
    if os.path.isdir(input_dir):
        names = os.listdir(input_dir)
        if names:
            name = names[0]
            with open(os.path.join(input_dir, name), "rb") as fh:
                data = fh.read()
            out = solve(data)
            os.makedirs("/output", exist_ok=True)
            stem = name[:-3] if name.endswith(".in") else name
            with open(os.path.join("/output", stem + ".out"), "wb") as fh:
                fh.write(out)
            return
    # Local fallback: stdin -> stdout (grading always provides /input).
    sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
