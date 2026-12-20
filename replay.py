"""Regenerate Table 2 of S1 Data ("Average output of agricultural products at the node of the
first level (m³)") of Huang et al., PLOS ONE 2025, e0313062, with NumPy only.

Recipe (MATLAB's default stream: Mersenne Twister seeded with 5489, which is NumPy's
RandomState(5489).random_sample):
  U = rand(40, 8)                      draws 0-319, filled column by column
  type j uses column UCOL[j] of U       (columns 5 and 6, draws 160-239, are not in the table)
  t = round(SCALE[j] * u, 4)            first rounding, 4 decimals
  value = round(t / DIVISOR[j], 4)      second rounding, 4 decimals (MATLAB round: halves up)
then a few cells of types 4, 5 and 6 are exchanged between rows (EXCHANGES below).

Writes compare.csv and exits non-zero unless every claimed cell is reproduced. Two cells are not
reproduced by this recipe and are not claimed (NOT_REPRODUCED); see README "Not explained".
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TYPES = ["Type 1", "Type 2", "Type 3", "Type 4", "Type 5", "Type 6"]
UCOL = [1, 2, 3, 4, 7, 8]                                     # column of rand(40, 8), 1-based
SCALE = [0.41028, 0.28414, 0.34564, 0.08012, 0.65095, 8.07971]
DIVISOR = [0.7, 0.96, 1.2, 1.0, 0.25, 0.95]
# published row <- generated row, within one column (1-based node numbers)
EXCHANGES = {
    "Type 4": {2: 32, 32: 2, 4: 29, 29: 4, 5: 30, 30: 5, 6: 31, 31: 6, 10: 39, 39: 33, 33: 10, 34: 40, 40: 34},
    "Type 5": {1: 12, 12: 1, 2: 13, 13: 2, 4: 20, 20: 4, 22: 29, 29: 22, 23: 30, 30: 23, 24: 31, 31: 24},
    "Type 6": {1: 8, 8: 9, 9: 1, 17: 36, 36: 33, 33: 17, 30: 38, 38: 30},
}
NOT_REPRODUCED = {("Type 1", 27), ("Type 4", 40)}


def r4(x):
    """MATLAB round(x*1e4)/1e4 for positive x: halves go up."""
    return np.floor(np.asarray(x) * 1e4 + 0.5) / 1e4


rs = np.random.RandomState(5489)                  # MATLAB rng('default')
U = rs.random_sample(320).reshape(8, 40).T       # MATLAB rand(40, 8): column-major
DRAW = np.arange(320).reshape(8, 40).T           # 0-based stream position of each U cell

pub = list(csv.DictReader(open(HERE / "s1_data_table2_node_output.csv", encoding="utf-8")))
assert len(pub) == 40

out = [{"Node number": r["Node number"]} for r in pub]
in_place = moved = claimed = 0
fails, unclaimed = [], []
for j, name in enumerate(TYPES):
    u = U[:, UCOL[j] - 1]
    pre = r4(SCALE[j] * u) / DIVISOR[j]          # value before the final rounding
    src = {i: EXCHANGES.get(name, {}).get(i, i) for i in range(1, 41)}
    for i in range(1, 41):
        k = src[i] - 1
        g = float(pre[k])
        p = pub[i - 1][name]
        ok = f"{float(r4(g)):.4f}" == p
        d = float(p) - g
        o = out[i - 1]
        o[f"{name}_published"] = p
        o[f"{name}_generated"] = repr(g)
        o[f"{name}_diff"] = "0" if d == 0 else f"{d:.2e}"
        o[f"{name}_draw"] = int(DRAW[k, UCOL[j] - 1])
        if (name, i) in NOT_REPRODUCED:
            unclaimed.append(f"{name} node {i}: published {p}, generated {float(r4(g)):.4f}")
            if ok:
                fails.append(f"{name} node {i} unexpectedly reproduced; update NOT_REPRODUCED")
            continue
        claimed += 1
        if ok:
            in_place += src[i] == i
            moved += src[i] != i
        else:
            fails.append(f"{name} node {i}: published {p}, generated {float(r4(g)):.4f}")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("S1 Data, Table 2: 40 nodes x 6 types = 240 cells")
print("first draws of the stream:", " ".join(f"{x:.4f}" for x in U[:3, 0]), "(MATLAB rng('default'); rand)")
print(f"reproduced at their own row:                 {in_place}")
print(f"reproduced after exchanging rows in a column: {moved}")
print(f"not reproduced (not claimed):                {len(unclaimed)}")
for s in unclaimed:
    print("   ", s)
for s in fails:
    print("MISMATCH", s)
print(f"{in_place + moved} of {claimed} claimed cells reproduced at the printed 4 decimals")
sys.exit(0 if not fails and in_place + moved == claimed else 1)
