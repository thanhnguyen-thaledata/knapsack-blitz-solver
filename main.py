"""Exact 0/1 knapsack solver for the make.fun Knapsack Blitz bounty.

Reads the batch of cases from the single file in /input and writes one
answer per case to the matching file in /output.

Every case is guaranteed to meet at least one of four bounds, so the
solver picks, case by case, the exact method that is fast under a bound
the case actually meets:

  * total usable weight <= W          -> take everything (sum of values)
  * n * W small                       -> DP over capacities
  * n * total usable value small      -> DP over values (min weight)
  * n <= 30                           -> meet in the middle

Items heavier than W can never be taken, and items of value 0 never
change the best total (weights are >= 1), so both are dropped up front;
that only shrinks every bound above.
"""

import os
from bisect import bisect_right

DP_BUDGET = 2000000


def dp_capacity(ws, vs, cap):
    """dp[c] = best value with total weight at most c; one row, in place."""
    dp = [0] * (cap + 1)
    for w, v in zip(ws, vs):
        dp[w:] = list(map(max, dp[w:], [x + v for x in dp[:cap + 1 - w]]))
    return dp[cap]


def dp_value(ws, vs, total_v, cap):
    """dp[s] = least weight achieving total value exactly s."""
    inf = 1 << 62  # above any reachable total weight (<= 60000 * 10**12)
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for w, v in zip(ws, vs):
        dp[v:] = list(map(min, dp[v:], [x + w for x in dp[:total_v + 1 - v]]))
    s = total_v
    while dp[s] > cap:
        s -= 1
    return s


def meet_middle(ws, vs, cap):
    """Split the items, enumerate both halves, prune one to its Pareto
    frontier of (weight, value) pairs, then match each pair of the other
    half with the best frontier pair that still fits (exact fits count)."""
    n = len(ws)
    half = n // 2

    def subsets(lo, hi):
        pairs = [(0, 0)]
        for i in range(lo, hi):
            w = ws[i]
            v = vs[i]
            pairs += [(pw + w, pv + v) for pw, pv in pairs]
        return pairs

    left = subsets(0, half)
    right = subsets(half, n)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        if w > cap:
            continue
        i = bisect_right(rw, cap - w) - 1
        if i >= 0:
            s = v + rv[i]
            if s > ans:
                ans = s
    return ans


def solve_case(ws, vs, cap):
    n = len(ws)
    if n == 0:
        return 0
    total_w = sum(ws)
    if total_w <= cap:
        return sum(vs)
    total_v = sum(vs)
    cost_cap = n * cap
    cost_val = n * total_v
    if cost_cap <= DP_BUDGET and cost_cap <= cost_val:
        return dp_capacity(ws, vs, cap)
    if cost_val <= DP_BUDGET:
        return dp_value(ws, vs, total_v, cap)
    if n <= 30:
        return meet_middle(ws, vs, cap)
    # The four bounds promise one of the branches above always applies;
    # if a case ever slipped through, stay exact with the cheaper method.
    if n <= 34:
        return meet_middle(ws, vs, cap)
    if cap <= total_v:
        return dp_capacity(ws, vs, cap)
    return dp_value(ws, vs, total_v, cap)


def main():
    # On the grading server /input and /output are real mounts; the local
    # process driver stages the same folders and names them through these
    # environment variables (the harness's own null entry reads them too).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        n_items = data[pos]
        cap = data[pos + 1]
        pos += 2
        ws = []
        vs = []
        push_w = ws.append
        push_v = vs.append
        for _ in range(n_items):
            w = data[pos]
            v = data[pos + 1]
            pos += 2
            if w <= cap and v:
                push_w(w)
                push_v(v)
        out.append(str(solve_case(ws, vs, cap)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(out))
        fh.write("\n")


if __name__ == "__main__":
    main()
