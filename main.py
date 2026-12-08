"""Exact 0/1 knapsack solver, built for speed.

Reads one batch of cases from the single .in file in the input directory
(default /input, or MAKEFUN_INPUT_DIR) and writes one maximum total value
per case to the matching .out file in the output directory (default /output,
or MAKEFUN_OUTPUT_DIR).

Per case the solver keeps only usable items (weight <= W, value > 0) and
picks the cheapest exact method: an all-fit shortcut, a DP over capacity, a
DP over value, or meet in the middle for n <= 30. Standard library only.
"""
import os
from bisect import bisect_right

INF = 1 << 62


def solve_case(W, ws, vs):
    n = len(ws)
    if n == 0:
        return 0
    tw = sum(ws)
    if tw <= W:
        return sum(vs)
    tv = sum(vs)
    cap_cost = n * W
    val_cost = n * tv
    if n <= 30:
        mitm_cost = 1 << (n // 2 + 1)
        if mitm_cost < cap_cost and mitm_cost < val_cost:
            return _mitm(W, ws, vs)
    if cap_cost <= val_cost:
        if cap_cost <= 4000000:
            return _dp_capacity(W, ws, vs)
    elif val_cost <= 4000000:
        return _dp_value(W, ws, vs, tv)
    return _pareto(W, ws, vs)


def _dp_capacity(W, ws, vs):
    dp = [0] * (W + 1)
    for w, v in zip(ws, vs):
        dp[w:] = [x if x > y + v else y + v for x, y in zip(dp[w:], dp)]
    return dp[W]


def _dp_value(W, ws, vs, tv):
    dp = [INF] * (tv + 1)
    dp[0] = 0
    for w, v in zip(ws, vs):
        dp[v:] = [x if x < y + w else y + w for x, y in zip(dp[v:], dp)]
    return bytes(x <= W for x in dp).rfind(1)


def _mitm(W, ws, vs):
    h = len(ws) // 2
    left = [(0, 0)]
    for w, v in zip(ws[:h], vs[:h]):
        left += [(a + w, b + v) for a, b in left]
    right = [(0, 0)]
    for w, v in zip(ws[h:], vs[h:]):
        right += [(a + w, b + v) for a, b in right]
    right = [(w, v) for w, v in right if w <= W]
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
        if w <= W:
            i = bisect_right(rw, W - w) - 1
            if i >= 0 and v + rv[i] > ans:
                ans = v + rv[i]
    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    p = 1
    t = nums[0]
    out = []
    for _ in range(t):
        n = nums[p]
        W = nums[p + 1]
        p += 2
        if n == 0 or W == 0:
            p += 2 * n
            out.append("0")
            continue
        pairs = [(w, v) for w, v in
                 zip(nums[p:p + 2 * n:2], nums[p + 1:p + 2 * n:2])
                 if w <= W and v]
        p += 2 * n
        if pairs:
            ws, vs = zip(*pairs)
            out.append(str(solve_case(W, list(ws), list(vs))))
        else:
            out.append("0")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
        fh.write(("\n".join(out) + "\n").encode())


def _pareto(W, ws, vs):
    fw = [0]
    fv = [0]
    for w, v in zip(ws, vs):
        cw = []
        cv = []
        for a, b in zip(fw, fv):
            nw = a + w
            if nw <= W:
                cw.append(nw)
                cv.append(b + v)
        nw_list = []
        nv_list = []
        best = -1
        i = j = 0
        nf = len(fw)
        nc = len(cw)
        while i < nf or j < nc:
            if j >= nc or (i < nf and (fw[i] < cw[j] or
                           (fw[i] == cw[j] and fv[i] >= cv[j]))):
                a, b = fw[i], fv[i]
                i += 1
            else:
                a, b = cw[j], cv[j]
                j += 1
            if b > best:
                nw_list.append(a)
                nv_list.append(b)
                best = b
        fw, fv = nw_list, nv_list
    return fv[-1] if fv else 0


main()
