"""0/1 knapsack blitz solver.

Reads a batch of cases from /input/<id>.in (the only file in /input) and
writes one answer per case to /output/<id>.out. Falls back to stdin/stdout
when no /input file is present (local runs).

Per case the cheapest exact method is picked:
  * every usable item fits -> sum of values
  * n <= 30 -> meet in the middle with dominance pruning
  * else DP by weight or DP by value, whichever is smaller
DP by weight prunes each weight class to the most items that can fit.
"""

import os
import sys
from bisect import bisect_right

INF = 1 << 62


def _mitm(items, W):
    h = len(items) // 2
    left = items[:h]
    right = items[h:]

    def subsets(part):
        res = [(0, 0)]
        for wt, v in part:
            res += [(w + wt, val + v) for w, val in res if w + wt <= W]
        return res

    L = subsets(left)
    R = subsets(right)
    R.sort()
    rw = []
    rv = []
    best = -1
    for w, v in R:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for wl, vl in L:
        i = bisect_right(rw, W - wl) - 1
        if i >= 0:
            tot = vl + rv[i]
            if tot > ans:
                ans = tot
    return ans


def _dp_weight(items, W):
    n = len(items)
    if n * W > 200000:
        groups = {}
        for w, v in items:
            g = groups.get(w)
            if g is None:
                groups[w] = [v]
            else:
                g.append(v)
        pruned = []
        for w0, vals in groups.items():
            lim = W // w0
            if len(vals) > lim:
                vals.sort(reverse=True)
                vals = vals[:lim]
            pruned.extend((w0, v) for v in vals)
        items = pruned
    dp = [0] * (W + 1)
    for w, v in items:
        dp = dp[:w] + [a if a >= b + v else b + v
                       for a, b in zip(dp[w:], dp[:W + 1 - w])]
    return dp[W]


def _dp_value(items, W, tot_v):
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in items:
        dp = dp[:v] + [a if a <= b + w else b + w
                       for a, b in zip(dp[v:], dp[:tot_v + 1 - v])]
    ans = 0
    for v, w in enumerate(dp):
        if w <= W and v > ans:
            ans = v
    return ans


def _pareto(items, W):
    # Exact fallback for a case meeting none of the cheap bounds: keep the
    # list of (weight, value) pairs no other pair beats, built item by item.
    frontier = [(0, 0)]
    for wt, v in items:
        cand = [(w + wt, val + v) for w, val in frontier if w + wt <= W]
        if not cand:
            continue
        merged = sorted(frontier + cand)
        new = []
        best = -1
        for w, val in merged:
            if val > best:
                new.append((w, val))
                best = val
        frontier = new
    return frontier[-1][1] if frontier else 0


def solve_one(pairs, W):
    items = [(w, v) for w, v in pairs if w <= W and v > 0]
    n = len(items)
    if n == 0:
        return 0
    tot_w = 0
    tot_v = 0
    for w, v in items:
        tot_w += w
        tot_v += v
    if tot_w <= W:
        return tot_v
    if n <= 30:
        return _mitm(items, W)
    if n * W <= 2000000:
        return _dp_weight(items, W)
    if n * tot_v <= 2000000:
        return _dp_value(items, W, tot_v)
    return _pareto(items, W)


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for nm in names:
        if nm.endswith(".in"):
            in_path = "/input/" + nm
            out_path = "/output/" + nm[:-3] + ".out"
            break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    answers = []
    if nums:
        t = nums[0]
        i = 1
        for _ in range(t):
            n = nums[i]
            W = nums[i + 1]
            i += 2
            pairs = list(zip(nums[i:i + 2 * n:2], nums[i + 1:i + 2 * n + 1:2]))
            i += 2 * n
            answers.append(str(solve_one(pairs, W)))
    out = "\n".join(answers)
    if out:
        out += "\n"
    if out_path is not None:
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        with open(out_path, "w") as f:
            f.write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
