"""Exact shortest-path solver for the make.fun Shortest Path Blitz bounty.

Reads the single case file in /input (or $MAKEFUN_INPUT_DIR), writes answers
to /output/<stem>.out (or $MAKEFUN_OUTPUT_DIR). Input: "N M Q", then M lines
"u v w" (directed edge, 0 <= w <= 10^12), then Q lines "s t". Output: one
exact distance per query in input order, or -1 when unreachable.

Method: queries are grouped by source and one Dijkstra run serves every
query sharing a source, stopping as soon as every distinct target of that
source has been settled, so a run never searches past the last target
asked. Distances are exact Python integers (answers can pass 2^53).

Two priority queues, chosen from the input alone (deterministic):

- Small weights (max w <= 64) on a reasonably dense graph: a bucket queue.
  Nodes are grouped by their exact distance in a dict of stacks and a heap
  holds only the distinct distances present, so the many ties such graphs
  produce cost one heap operation per distance value, not per node.
- Otherwise: a binary heap of packed integers, key = (distance << shift)
  | node, which avoids building and comparing a tuple per heap entry. The
  one exception is a sparse graph with huge weights (a long chain is the
  shape that matters): distances there grow past 2^53, packed keys become
  wide integers, and plain (distance, node) tuples are faster.

With few sources each run gets a fresh distance list; with many sources
one list is reused and only the nodes a run actually touched are reset,
which keeps cases with hundreds of small sources cheap. Self-loops are
dropped while parsing (with non-negative weights they can never shorten
a path).
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    end = 3 + 3 * m
    ws = nums[5:end:3]
    maxw = max(ws, default=0)
    for u, v, w in zip(nums[3:end:3], nums[4:end:3], ws):
        if u != v:
            adj[u].append((v, w))

    ans = [0] * q
    groups = {}
    for idx, (s, t) in enumerate(zip(nums[end::2], nums[end + 1::2])):
        if s != t:
            lst = groups.get(s)
            if lst is None:
                groups[s] = [(t, idx)]
            else:
                lst.append((t, idx))
        # s == t: answer stays 0.

    use_bucket = maxw <= 64 and m >= 2 * n
    use_tuple = maxw > 10**9 and 2 * m < 3 * n
    many = len(groups) > 16
    dist = [INF] * n
    tstamp = [0] * n
    gen = 0
    shift = max(1, (n - 1).bit_length())
    mask = (1 << shift) - 1

    for s, lst in groups.items():
        gen += 1
        remaining = 0
        for t, _ in lst:
            if tstamp[t] != gen:
                tstamp[t] = gen
                remaining += 1

        if not many:
            dist = [INF] * n
        touched = [s] if many else None
        dist[s] = 0

        if use_bucket:
            buckets = {0: [s]}
            bheap = [0]
            while bheap:
                cur = heappop(bheap)
                stack = buckets.pop(cur, None)
                if stack is None:
                    continue
                while stack:
                    u = stack.pop()
                    if dist[u] != cur:
                        continue
                    if tstamp[u] == gen:
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = cur + w
                        dv = dist[v]
                        if nd < dv:
                            if many and dv == INF:
                                touched.append(v)
                            dist[v] = nd
                            if nd == cur:
                                stack.append(v)
                            else:
                                b = buckets.get(nd)
                                if b is None:
                                    buckets[nd] = [v]
                                    heappush(bheap, nd)
                                else:
                                    b.append(v)
                if remaining == 0:
                    break
        elif use_tuple:
            heap = [(0, s)]
            while heap:
                d, u = heappop(heap)
                if d != dist[u]:
                    continue
                if tstamp[u] == gen:
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    dv = dist[v]
                    if nd < dv:
                        if many and dv == INF:
                            touched.append(v)
                        dist[v] = nd
                        heappush(heap, (nd, v))
        else:
            heap = [s]
            while heap:
                key = heappop(heap)
                u = key & mask
                d = key >> shift
                if d != dist[u]:
                    continue
                if tstamp[u] == gen:
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    dv = dist[v]
                    if nd < dv:
                        if many and dv == INF:
                            touched.append(v)
                        dist[v] = nd
                        heappush(heap, (nd << shift) | v)

        for t, idx in lst:
            d = dist[t]
            ans[idx] = d if d != INF else -1
        if many:
            for v in touched:
                dist[v] = INF

    return "\n".join(map(str, ans)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
