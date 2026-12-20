"""Checks on S1 Data Table 2 of Huang et al., PLOS ONE 2025, e0313062 that support or qualify
the replay: how tightly the constants are pinned, why two roundings are needed, the exchanged
cells, and the table's totals against the paper's Table 8. NumPy only; uses the same stream as
replay.py but none of its comparison code.
"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TYPES = ["Type 1", "Type 2", "Type 3", "Type 4", "Type 5", "Type 6"]
UCOL = [1, 2, 3, 4, 7, 8]
SCALE = [0.41028, 0.28414, 0.34564, 0.08012, 0.65095, 8.07971]
DIVISOR = [0.7, 0.96, 1.2, 1.0, 0.25, 0.95]
EXCHANGES = {
    "Type 4": {2: 32, 32: 2, 4: 29, 29: 4, 5: 30, 30: 5, 6: 31, 31: 6, 10: 39, 39: 33, 33: 10, 34: 40, 40: 34},
    "Type 5": {1: 12, 12: 1, 2: 13, 13: 2, 4: 20, 20: 4, 22: 29, 29: 22, 23: 30, 30: 23, 24: 31, 31: 24},
    "Type 6": {1: 8, 8: 9, 9: 1, 17: 36, 36: 33, 33: 17, 30: 38, 38: 30},
}
NOT_REPRODUCED = {("Type 1", 27), ("Type 4", 40)}

rows = list(csv.DictReader(open(HERE / "s1_data_table2_node_output.csv", encoding="utf-8")))
P = np.array([[float(r[t]) for t in TYPES] for r in rows])
U = np.random.RandomState(5489).random_sample(320).reshape(8, 40).T


def r4(x):
    return np.floor(np.asarray(x) * 1e4 + 0.5) / 1e4


def in_place(j):
    """0-based rows of type j that stay in place and are reproduced (not exchanged, not unexplained)."""
    ex = EXCHANGES.get(TYPES[j], {})
    return [i for i in range(40) if (i + 1) not in ex and (TYPES[j], i + 1) not in NOT_REPRODUCED]


def scale_interval(j, divisor):
    """Scales c for which round(round(c*u, 4)/divisor, 4) gives every in-place cell of type j
    (interval arithmetic on the two roundings; returns a list of (lo, hi) intervals)."""
    u = U[:, UCOL[j] - 1]
    allowed = [(0.0, math.inf)]
    for i in in_place(j):
        y = P[i, j]
        lo_t = math.ceil(round((y - 5e-5) * divisor * 1e4, 9) - 1e-9)
        hi_t = math.floor(round((y + 5e-5) * divisor * 1e4, 9) + 1e-9)
        row = [((T - 0.5) / 1e4 / u[i], (T + 0.5) / 1e4 / u[i]) for T in range(lo_t, hi_t + 1) if T > 0]
        allowed = [(max(a, c), min(b, d)) for a, b in allowed for c, d in row if max(a, c) < min(b, d)]
        if not allowed:
            break
    return allowed


n = 0


def obs(text):
    global n
    n += 1
    print(f"{n}. {text}")


# 1. constants
for j, t in enumerate(TYPES):
    iv = scale_interval(j, DIVISOR[j])
    lo, hi = min(a for a, _ in iv), max(b for _, b in iv)
    obs(f"{t}: with divisor {DIVISOR[j]}, every scale from {lo:.7f} to {hi:.7f} reproduces all "
        f"{len(in_place(j))} in-place cells; replay.py uses {SCALE[j]}.")

# 2. the divisor
grid = [round(0.05 + 0.01 * k, 2) for k in range(296)]       # 0.05 to 3.00
for j, t in enumerate(TYPES):
    hits = [d for d in grid if scale_interval(j, d)]
    obs(f"{t}: of the {len(grid)} divisors 0.05, 0.06, ..., 3.00, those for which some scale reproduces "
        f"all in-place cells: {hits if len(hits) <= 8 else str(hits[:8])[:-1] + ', ... (' + str(len(hits)) + ' in all)]'}")

# 3. one rounding is not enough
for j, t in enumerate(TYPES):
    if DIVISOR[j] == 1.0:
        continue
    u = U[in_place(j), UCOL[j] - 1]
    y = P[in_place(j), j]
    ks = np.linspace(SCALE[j] / DIVISOR[j] * 0.999, SCALE[j] / DIVISOR[j] * 1.001, 20001)
    best = max(int((np.abs(r4(k * u) - y) < 1e-9).sum()) for k in ks)
    obs(f"{t}: a single rounding, round(k*u, 4), reproduces at most {best} of the {len(y)} in-place cells "
        f"for any k within 0.1% of {SCALE[j] / DIVISOR[j]:.6f}; the two roundings reproduce all {len(y)}.")

# 4. rounding rule
for name, f in (("MATLAB round (halves up)", r4), ("NumPy np.round (halves to even)", lambda x: np.round(x, 4))):
    k = 0
    for j, t in enumerate(TYPES):
        g = f(f(SCALE[j] * U[:, UCOL[j] - 1]) / DIVISOR[j])
        k += int(sum(abs(g[i] - P[i, j]) < 1e-9 for i in in_place(j)))
    obs(f"{name} for both roundings: {k} of {sum(len(in_place(j)) for j in range(6))} in-place cells.")

# 5. Type 5 is a multiple of 0.0004
m = int(sum(round(v * 1e4) % 4 == 0 for v in P[:, 4]))
obs(f"Type 5: {m} of 40 printed values are multiples of 0.0004 (four times a 4-decimal number, as "
    f"divisor 0.25 gives); for Types 1-4 and 6 the counts are "
    f"{[int(sum(round(v * 1e4) % 4 == 0 for v in P[:, j])) for j in (0, 1, 2, 3, 5)]}.")

# 6. the exchanged cells
for t, ex in EXCHANGES.items():
    j = TYPES.index(t)
    g = r4(r4(SCALE[j] * U[:, UCOL[j] - 1]) / DIVISOR[j])
    same = [i for i, s in ex.items() if abs(P[i - 1, j] - g[s - 1]) < 1e-9]
    own = [i for i in ex if abs(P[i - 1, j] - g[i - 1]) < 1e-9]
    obs(f"{t}: {len(ex)} cells sit at another node's draw; {len(same)} of them equal that node's generated "
        f"value and {len(own)} equal their own. Published node <- generated node: "
        + ", ".join(f"{i}<-{s}" for i, s in ex.items()))
    if t == "Type 4":
        obs(f"Type 4, node 40: published {P[39, 3]:.4f}; node 34's generated value is {g[33]:.4f} "
            f"(round of {SCALE[3] * U[33, 3]:.7f}); node 40's own generated value is {g[39]:.4f}.")
j = 0
t1 = SCALE[0] * U[26, 0]
obs(f"Type 1, node 27: published {P[26, 0]:.4f}; generated {float(r4(r4(t1) / 0.7)):.4f} "
    f"(round({t1:.7f}, 4) = {float(r4(t1)):.4f}, / 0.7). A first-step value of 0.3046 would print as "
    f"{float(r4(0.3046 / 0.7)):.4f}.")

# 7. totals and the paper's Table 8
obs("column sums (m³): " + ", ".join(f"{t} {P[:, j].sum():.4f}" for j, t in enumerate(TYPES))
    + f"; all 240 cells {P.sum():.4f}.")
table8 = {"second-level node 1 (ventilated)": [5, 10, 11, 13, 17, 19, 20, 28, 30, 34],
          "second-level node 5 (air-cooled)": [1, 9, 14, 15, 16, 21, 22, 23, 24, 25, 26, 27, 29, 32, 33, 35, 37],
          "second-level node 7 (water-cooled)": [2, 3, 4, 6, 7, 8, 12, 18, 31, 36, 38, 39, 40]}
cover = sorted(sum(table8.values(), []))
obs(f"Table 8 assigns {len(cover)} first-level nodes ({'all 40, once each' if cover == list(range(1, 41)) else 'not all 40'}); "
    "summed outputs of the nodes assigned to each second-level node (m³): "
    + "; ".join(f"{k}: {P[[i - 1 for i in v]].sum():.4f}" for k, v in table8.items())
    + ". Table 8 lists capacity 1000 m³ for each.")
