# Reproducing data in "Layout optimization of multi-level cold chain storage facilities in agricultural producing areas considering type and capacity constraints" with a random number generator

**Summary**

- 238 of the 240 cells of Table 2 in the paper's S1 Data ("Average output of agricultural
  products at the node of the first level (m³)", 40 nodes × 6 product types) equal values
  computed from MATLAB's default random stream (Mersenne Twister, seed 5489). One call,
  `rand(40, 8)`, gives the draws, and the cells follow them column by column.
- Each type is `round(round(scale × rand, 4) / divisor, 4)`, with one scale and one divisor per
  type (divisors 0.7, 0.96, 1.2, 1, 0.25 and 0.95). 206 cells sit at their own node's draw.
  32 more equal the generated value of another node in the same column: some cells of Types
  4, 5 and 6 have been exchanged between nodes. 2 cells are not reproduced.
- S1 Data presents the table under "Data used in the case study". The paper calls the case
  study "J County in China" and says its optimal solution comes from "bringing the real data
  into the model". It does not say that any node outputs were simulated.
- The two-step rounding is checkable on its own: all 40 Type 5 values are multiples of 0.0004,
  as dividing a 4-decimal number by 0.25 gives. A single rounding of any scaled draw reproduces
  at most 8 of Type 5's 28 in-place cells.

**Paper.** Qian Huang, Guijun Zheng, Shuangli Pan, Huiyu Liao, Zehua Jiang. "Layout
optimization of multi-level cold chain storage facilities in agricultural producing areas
considering type and capacity constraints." *PLOS ONE* 20(2): e0313062, 2025.
[doi:10.1371/journal.pone.0313062](https://doi.org/10.1371/journal.pone.0313062) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11813114).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the paper's S1 Data, `pone.0313062.s002.docx`, from
   the article page ([doi:10.1371/journal.pone.0313062](https://doi.org/10.1371/journal.pone.0313062),
   "Supporting information", S1 Data) or directly at
   <https://doi.org/10.1371/journal.pone.0313062.s002>. Open its second table, "Table 2. Average
   output of agricultural products at the node of the first level (m³)": rows are node numbers
   1–40 and columns are type numbers 1–6, 240 values in all. `s1_data_table2_node_output.csv` in
   this repository is a transcription of that table, with the same row and column numbers.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC11813114-10.1371--journal.pone.0313062-cold-chain-node-outputs.git
   cd PLOS-One-2025-PMC11813114-10.1371--journal.pone.0313062-cold-chain-node-outputs
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState(5489).random_sample`, which is the same stream as
   MATLAB's `rng('default'); rand` and has not changed between NumPy versions. `replay.m` runs
   the same recipe in MATLAB or GNU Octave.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   S1 Data, Table 2: 40 nodes x 6 types = 240 cells
   first draws of the stream: 0.8147 0.9058 0.1270 (MATLAB rng('default'); rand)
   reproduced at their own row:                 206
   reproduced after exchanging rows in a column: 32
   not reproduced (not claimed):                2
       Type 1 node 27: published 0.4351, generated 0.4356
       Type 4 node 40: published 0.0756, generated 0.0757
   238 of 238 claimed cells reproduced at the printed 4 decimals
   ```
   Success is the last line `238 of 238 ...` and exit status 0. It writes `compare.csv`, with the
   published value, the generated value before the final rounding, their difference and the
   stream position of the draw, for every cell.
5. **Check it by hand, without this repository's code.** In a fresh MATLAB session (in GNU
   Octave, replace the first line with `rand('state', load('mt19937_seed5489_state.txt'))`, run
   in this folder):
   ```matlab
   rng('default')
   U = rand(40, 8);                                     % draws 0-319, column by column
   t = round(0.41028 * U(1:3, 1) * 10000) / 10000;      % Type 1, nodes 1-3
   disp(round(t / 0.7 * 10000) / 10000)
   t = round(0.28414 * U(1:2, 2) * 10000) / 10000;      % Type 2, nodes 1-2
   disp(round(t / 0.96 * 10000) / 10000)
   ```
   prints
   ```
      0.477600
      0.530900
      0.074400
      0.1299
      0.1129
   ```
   These are S1 Data Table 2's node 1, 2 and 3 values of Type 1 (0.4776, 0.5309, 0.0744) and its
   node 1 and 2 values of Type 2 (0.1299, 0.1129).
6. **The other language.** `octave --no-gui --quiet replay.m` (or `replay` in MATLAB) prints as
   its last line `238 of 238 claimed cells reproduced at the printed 4 decimals`.

## Table 2 of S1 Data

S1 Data (a Word file) has three parts: "1. Code link" (a GitHub address), "2. Data used in the
case study", then two tables. Table 1 gives distances between nodes. Table 2, "Average output
of agricultural products at the node of the first level (m³).", is the one reproduced here. Its
rows are "Node number" 1–40 and its columns "Type number" 1–6, with 4 decimals throughout.

- **The case study.** Section 4.1: "To verify the effectiveness of the multi-level cold chain
  storage facility layout model and algorithm, J County in China was selected as an example for
  analysis." "In J County, vegetables are the main fresh agricultural products, covering root
  vegetables, leafy vegetables, and fruit vegetables." Section 4.2 sets up "a total of 40
  first-level cold chain storage facilities", the 40 nodes of Table 2.
- **The results.** Section 4.3 reports the optimal layout (Tables 7 and 8), and then: "From the
  example, it can be seen that the optimal solution can be obtained by bringing the real data
  into the model and applying the corresponding solution method".
- **Data availability.** "All relevant data are within the manuscript and its Supporting
  Information files."
- **Randomness in the paper.** The only random steps it describes belong to the genetic
  algorithm, for example "an initial population is randomly generated based on the set
  population size" (3.4.2). The main text never mentions the node outputs' source, and nothing
  says they were simulated, assumed or illustrative.

## Finding

The complete program, in MATLAB (the stream is MATLAB's start-up stream, and MATLAB's `round`
rounds halves up, which three of the cells need):

```matlab
% MATLAB's start-up stream: Mersenne Twister, seed 5489.
% GNU Octave needs MATLAB's state from mt19937_seed5489_state.txt (in this repository).
if exist('OCTAVE_VERSION', 'builtin') && exist('mt19937_seed5489_state.txt', 'file')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

U = rand(40, 8);                 % 320 draws (0-319), filled column by column, one column per type

% Per type: column of U, scale, divisor
ucol    = [1 2 3 4 7 8];         % columns 5 and 6 (draws 160-239) are not in the table
scale   = [0.41028 0.28414 0.34564 0.08012 0.65095 8.07971];
divisor = [0.7 0.96 1.2 1 0.25 0.95];

T = zeros(40, 6);                % Table 2: rows = node 1-40, columns = type 1-6
for j = 1:6
  t = round(scale(j) * U(:, ucol(j)) * 10000) / 10000;   % scaled draw, rounded to 4 decimals
  T(:, j) = round(t / divisor(j) * 10000) / 10000;       % divided, rounded to 4 decimals again
end

% Type 4: cells exchanged between nodes (published node <- generated node)
T([2 32], 4)  = T([32 2], 4);
T([4 29], 4)  = T([29 4], 4);
T([5 30], 4)  = T([30 5], 4);
T([6 31], 4)  = T([31 6], 4);
T([10 39 33], 4) = T([39 33 10], 4);   % node 10 <- 39, node 39 <- 33, node 33 <- 10
T([34 40], 4) = T([40 34], 4);         % node 40 prints 0.0756; node 34's value is 0.0757

% Type 5: pairs exchanged
T([1 12], 5)  = T([12 1], 5);
T([2 13], 5)  = T([13 2], 5);
T([4 20], 5)  = T([20 4], 5);
T([22 29], 5) = T([29 22], 5);
T([23 30], 5) = T([30 23], 5);
T([24 31], 5) = T([31 24], 5);

% Type 6: two three-way rotations and one pair
T([1 8 9], 6)    = T([8 9 1], 6);      % node 1 <- 8, node 8 <- 9, node 9 <- 1
T([17 36 33], 6) = T([36 33 17], 6);   % node 17 <- 36, node 36 <- 33, node 33 <- 17
T([30 38], 6)    = T([38 30], 6);

fprintf('%2d  %.4f  %.4f  %.4f  %.4f  %.4f  %.4f\n', [(1:40)' T]');
```

- **Distribution.** Each type is a uniform draw on [0, 1), times a scale, rounded to 4
  decimals, then divided by a divisor and rounded to 4 decimals again. The largest possible
  values (scale ÷ divisor) are 0.586, 0.296, 0.288, 0.080, 2.604 and 8.505 m³. The scales are
  fixed only within narrow intervals (for Type 1, any scale from 0.4102725 to 0.4102821 works);
  the program uses a short value inside each. The divisor is the only one between 0.05 and 3.00
  (in steps of 0.01) that fits for Types 1, 2, 3, 5 and 6. Type 4 fits with divisor 1, which
  makes its second rounding do nothing (`checks.py`, observations 1–12).
- **Stream positions.** Types 1–4 use draws 0–39, 40–79, 80–119 and 120–159; Types 5 and 6 use
  draws 240–279 and 280–319. Draws 160–239, the 5th and 6th columns of `rand(40, 8)`, appear
  nowhere in the table.
- **Exchanged cells.** In Type 4, 13 cells sit at another node's draw; 12 equal that node's
  generated value exactly. In Type 5, 12 cells are exchanged in 6 pairs, and in Type 6, 8 cells
  in two three-way rotations and one pair. In both, each one equals its source node's value.
  Types 1–3 have no exchanged cells.
- **No disclosure.** The paper does not say the node outputs were generated.

"How to reproduce" above shows how to run the program and check it by hand.

## Published vs generated values

S1 Data Table 2, selected nodes: the first five, and every node with an exchanged or
unreproduced cell in any type. "pub." is the printed value; "gen." is the program's value at 4
decimals, with "(node *k*)" where it comes from another node's draw. **Bold** marks the two
cells that differ. `compare.csv` has all 40 nodes, the unrounded values and the stream positions.

<table>
  <thead>
    <tr>
      <th rowspan="2">Node</th>
      <th colspan="2">Type 1</th>
      <th colspan="2">Type 2</th>
      <th colspan="2">Type 3</th>
      <th colspan="2">Type 4</th>
      <th colspan="2">Type 5</th>
      <th colspan="2">Type 6</th>
    </tr>
    <tr>
      <th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="right">0.4776</td><td align="right">0.4776</td><td align="right">0.1299</td><td align="right">0.1299</td><td align="right">0.1013</td><td align="right">0.1013</td><td align="right">0.0085</td><td align="right">0.0085</td><td align="right">1.4236</td><td align="right">1.4236 (node 12)</td><td align="right">7.3095</td><td align="right">7.3095 (node 8)</td></tr>
    <tr><td align="center">2</td><td align="right">0.5309</td><td align="right">0.5309</td><td align="right">0.1129</td><td align="right">0.1129</td><td align="right">0.2393</td><td align="right">0.2393</td><td align="right">0.0040</td><td align="right">0.0040 (node 32)</td><td align="right">1.3568</td><td align="right">1.3568 (node 13)</td><td align="right">6.3283</td><td align="right">6.3283</td></tr>
    <tr><td align="center">3</td><td align="right">0.0744</td><td align="right">0.0744</td><td align="right">0.2266</td><td align="right">0.2266</td><td align="right">0.1686</td><td align="right">0.1686</td><td align="right">0.0004</td><td align="right">0.0004</td><td align="right">2.0856</td><td align="right">2.0856</td><td align="right">4.2526</td><td align="right">4.2526</td></tr>
    <tr><td align="center">4</td><td align="right">0.5353</td><td align="right">0.5353</td><td align="right">0.2353</td><td align="right">0.2353</td><td align="right">0.1583</td><td align="right">0.1583</td><td align="right">0.0147</td><td align="right">0.0147 (node 29)</td><td align="right">2.5724</td><td align="right">2.5724 (node 20)</td><td align="right">4.0817</td><td align="right">4.0817</td></tr>
    <tr><td align="center">5</td><td align="right">0.3706</td><td align="right">0.3706</td><td align="right">0.0553</td><td align="right">0.0553</td><td align="right">0.2642</td><td align="right">0.2642</td><td align="right">0.0192</td><td align="right">0.0192 (node 30)</td><td align="right">2.4184</td><td align="right">2.4184</td><td align="right">7.6946</td><td align="right">7.6946</td></tr>
    <tr><td align="center">12</td><td align="right">0.5689</td><td align="right">0.5689</td><td align="right">0.2011</td><td align="right">0.2011</td><td align="right">0.0155</td><td align="right">0.0155</td><td align="right">0.0730</td><td align="right">0.0730</td><td align="right">0.2228</td><td align="right">0.2228 (node 1)</td><td align="right">2.0406</td><td align="right">2.0406</td></tr>
    <tr><td align="center">13</td><td align="right">0.5610</td><td align="right">0.5610</td><td align="right">0.1939</td><td align="right">0.1939</td><td align="right">0.1529</td><td align="right">0.1529</td><td align="right">0.0146</td><td align="right">0.0146</td><td align="right">0.6836</td><td align="right">0.6836 (node 2)</td><td align="right">7.5398</td><td align="right">7.5398</td></tr>
    <tr><td align="center">20</td><td align="right">0.5624</td><td align="right">0.5624</td><td align="right">0.0663</td><td align="right">0.0663</td><td align="right">0.0971</td><td align="right">0.0971</td><td align="right">0.0116</td><td align="right">0.0116</td><td align="right">0.0760</td><td align="right">0.0760 (node 4)</td><td align="right">4.0066</td><td align="right">4.0066</td></tr>
    <tr><td align="center">27</td><td align="right">0.4351</td><td align="right"><b>0.4356</b></td><td align="right">0.1620</td><td align="right">0.1620</td><td align="right">0.0758</td><td align="right">0.0758</td><td align="right">0.0192</td><td align="right">0.0192</td><td align="right">0.8732</td><td align="right">0.8732</td><td align="right">6.9583</td><td align="right">6.9583</td></tr>
    <tr><td align="center">29</td><td align="right">0.3841</td><td align="right">0.3841</td><td align="right">0.0442</td><td align="right">0.0442</td><td align="right">0.1985</td><td align="right">0.1985</td><td align="right">0.0621</td><td align="right">0.0621 (node 4)</td><td align="right">2.3048</td><td align="right">2.3048 (node 22)</td><td align="right">6.1443</td><td align="right">6.1443</td></tr>
    <tr><td align="center">30</td><td align="right">0.1003</td><td align="right">0.1003</td><td align="right">0.0763</td><td align="right">0.0763</td><td align="right">0.2155</td><td align="right">0.2155</td><td align="right">0.0655</td><td align="right">0.0655 (node 5)</td><td align="right">2.3780</td><td align="right">2.3780 (node 23)</td><td align="right">7.0193</td><td align="right">7.0193 (node 38)</td></tr>
    <tr><td align="center">31</td><td align="right">0.4139</td><td align="right">0.4139</td><td align="right">0.2489</td><td align="right">0.2489</td><td align="right">0.1298</td><td align="right">0.1298</td><td align="right">0.0696</td><td align="right">0.0696 (node 6)</td><td align="right">2.0732</td><td align="right">2.0732 (node 24)</td><td align="right">5.6099</td><td align="right">5.6099</td></tr>
    <tr><td align="center">32</td><td align="right">0.0187</td><td align="right">0.0187</td><td align="right">0.0753</td><td align="right">0.0753</td><td align="right">0.0242</td><td align="right">0.0242</td><td align="right">0.0771</td><td align="right">0.0771 (node 2)</td><td align="right">1.7024</td><td align="right">1.7024</td><td align="right">4.4106</td><td align="right">4.4106</td></tr>
    <tr><td align="center">33</td><td align="right">0.1623</td><td align="right">0.1623</td><td align="right">0.2410</td><td align="right">0.2410</td><td align="right">0.0659</td><td align="right">0.0659</td><td align="right">0.0641</td><td align="right">0.0641 (node 10)</td><td align="right">1.2868</td><td align="right">1.2868</td><td align="right">8.3237</td><td align="right">8.3237 (node 17)</td></tr>
    <tr><td align="center">34</td><td align="right">0.0270</td><td align="right">0.0270</td><td align="right">0.0721</td><td align="right">0.0721</td><td align="right">0.2631</td><td align="right">0.2631</td><td align="right">0.0089</td><td align="right">0.0089 (node 40)</td><td align="right">2.0284</td><td align="right">2.0284</td><td align="right">5.5197</td><td align="right">5.5197</td></tr>
    <tr><td align="center">38</td><td align="right">0.1859</td><td align="right">0.1859</td><td align="right">0.0743</td><td align="right">0.0743</td><td align="right">0.2869</td><td align="right">0.2869</td><td align="right">0.0721</td><td align="right">0.0721</td><td align="right">0.8700</td><td align="right">0.8700</td><td align="right">1.2746</td><td align="right">1.2746 (node 30)</td></tr>
    <tr><td align="center">39</td><td align="right">0.5570</td><td align="right">0.5570</td><td align="right">0.1823</td><td align="right">0.1823</td><td align="right">0.0225</td><td align="right">0.0225</td><td align="right">0.0723</td><td align="right">0.0723 (node 33)</td><td align="right">1.8192</td><td align="right">1.8192</td><td align="right">0.7099</td><td align="right">0.7099</td></tr>
    <tr><td align="center">40</td><td align="right">0.0201</td><td align="right">0.0201</td><td align="right">0.1401</td><td align="right">0.1401</td><td align="right">0.1275</td><td align="right">0.1275</td><td align="right">0.0756</td><td align="right"><b>0.0757 (node 34)</b></td><td align="right">0.5152</td><td align="right">0.5152</td><td align="right">1.1326</td><td align="right">1.1326</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The constants are pinned down.** For each type, the scales that reproduce every in-place
   cell lie in a narrow range; outside it at least one cell changes. Type 1: 0.4102725–0.4102821.
   Type 2: 0.2841332–0.2841424. Type 3: 0.3456191–0.3456577. Type 4: 0.0801113–0.0801227.
   Type 5: 0.6509453–0.6509520. Type 6: 8.0797042–8.0797171. Of the 296 divisors 0.05–3.00, only
   0.7, 0.96, 1.2, 0.25 and 0.95 fit Types 1, 2, 3, 5 and 6. Type 4 fits with 1, 1.57, 2, 2.39,
   2.53 and 3.
2. **Two roundings, not one.** A single `round(k × u, 4)` with any k within 0.1% of the
   combined factor reproduces at most 21 of 39 (Type 1), 31 of 40 (Type 2), 33 of 40 (Type 3),
   8 of 28 (Type 5) and 24 of 32 (Type 6) in-place cells. The two-step recipe reproduces all.
   This is why the screen's own replay kit ("Generator details" below), which fits each block
   with one affine map and one rounding, reproduces only part of each block.
3. **Halves round up.** MATLAB's `round` reproduces 206 of 206 in-place cells. NumPy's
   `np.round`, which sends halves to the even digit, reproduces 203. The other three, such as
   Type 3 node 1 (0.10125 printed as 0.1013), are exact halves.
4. **Type 5 is four times a 4-decimal number.** All 40 of its printed values are multiples of
   0.0004. Types 1, 2, 3, 4 and 6 have 6, 7, 7, 14 and 5 such values.
5. **The exchanges stay within one column.** No cell is moved between types. Each exchanged
   cell takes the value of another node of the same type: 12 of 13 in Type 4, 12 of 12 in Type
   5, 8 of 8 in Type 6. None of them equals its own node's generated value.
6. **Totals.** Column sums are 13.2994, 5.9897, 5.6166, 1.4346, 54.8012 and 172.6317 m³, and
   the table totals 253.7732 m³. Table 8 assigns all 40 nodes to second-level nodes 1, 5 and 7.
   The outputs of their nodes sum to 75.4212, 92.5966 and 85.7554 m³, against the 1000 m³
   capacity Table 8 lists for each. (The text of 4.3 gives "a capacity of 100 m 3" for the
   same facilities.)

The paper reports no summary statistic of the node outputs, so none can be recomputed. Its
results (Tables 7 and 8, the cost of 5809.42 yuan) come from the genetic algorithm run on these
inputs. Rerunning it is outside this repository.

## No figure comparison

The node outputs are not plotted in any figure. Fig 9 shows the optimized layout on a map, not
the output values, so there is no overlay.

## Not explained

- **Type 1, node 27.** Published 0.4351; the recipe gives 0.4356. A first-step value of 0.3046
  instead of the generated 0.3049 would print as 0.4351 (`checks.py`, observation 25).
- **Type 4, node 40.** Published 0.0756. Node 34's generated value, which the exchange pattern
  puts here, is 0.0757 (0.0756963 before rounding). Node 40's own value is 0.0089, and that is
  printed at node 34.
- **The exchanged cells.** The recipe reproduces their values but not why they sit at other
  nodes. Type 4's exchanges link nodes 2, 4, 5, 6 and 10 with nodes 29–33 and 39, and node 34
  with node 40. Type 5's
  pair nodes 1, 2 and 4 with nodes 12, 13 and 20, and nodes 22–24 with 29–31.
- **Draws 160–239.** They are not in the table. They may be two more product types left out,
  or draws used for something else.
- **The six types.** The paper describes three vegetables (root, leafy, fruit) and three
  storage types. It does not say what Table 2's six type numbers are. The S1 Appendix defines S
  as the "Type set of fresh agricultural products" without listing them.
- **The scales and divisors.** Why each type has its scale and divisor is not stated
  anywhere in the paper.

## Open checks

- S1 Data links code at `https://github.com/Dengjs2023/Nodes_siting`. It could not be opened
  for this review. Check it for a step that generates the node outputs, or a statement that
  they are assumed, before any contact.
- Look for an earlier version (a thesis, a Chinese-language article or a preprint by the same
  authors) with the J County node outputs. None was searched for here.
- Ask the authors for the source of the J County node outputs, and of the six product types.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why
  the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `6.735032942529272e-06 + 0.29594879271334484 * np.random.random_sample(80)` | `rng('default')`, then `6.735032942529272e-06 + 0.29594879271334484 * rand(80, 1)` | 40–79 | 30 of 40 |
| F1B2 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `2.303815629699119e-05 + 0.28800436515166916 * np.random.random_sample(120)` | `rng('default')`, then `2.303815629699119e-05 + 0.28800436515166916 * rand(120, 1)` | 80–119 | 32 of 40 |
| F1B3 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `2e-05 + 0.08009 * np.random.random_sample(148)` | `rng('default')`, then `2e-05 + 0.08009 * rand(148, 1)` | 130–147 | 18 of 18 |
| F1B4 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `-7.44701826070116e-05 + 0.5861691916131866 * np.random.random_sample(21)` | `rng('default')`, then `-7.44701826070116e-05 + 0.5861691916131866 * rand(21, 1)` | 8–20 | 10 of 13 |
| F1B5 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `-1.0764998790490944e-05 + 8.505009037197198 * np.random.random_sample(309)` | `rng('default')`, then `-1.0764998790490944e-05 + 8.505009037197198 * rand(309, 1)` | 297–308 | 7 of 11 |
| F1B6 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `-2.9485863809321354e-05 + 0.5861763164810848 * np.random.random_sample(40)` | `rng('default')`, then `-2.9485863809321354e-05 + 0.5861763164810848 * rand(40, 1)` | 29–39 | 6 of 10 |
| F1B7 | S1 Data (pone.0313062.s002.docx), Table 2 | `np.random.seed(5489)`, then `0.00012277164003090648 + 2.603583123632746 * np.random.random_sample(280)` | `rng('default')`, then `0.00012277164003090648 + 2.603583123632746 * rand(280, 1)` | 271–279 | 3 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `s1_data_table2_node_output.csv` | S1 Data Table 2 as printed: node number and types 1–6 |
| `replay.py` | regenerates the table with NumPy and compares all 240 cells; writes `compare.csv`; exits non-zero on a mismatch |
| `replay.m` | the same recipe in MATLAB / GNU Octave |
| `mt19937_seed5489_state.txt` | MATLAB's start-up Mersenne Twister state, for Octave |
| `checks.py` | constant intervals, divisor search, rounding rule, exchanged cells, totals |
| `compare.csv` | per node and type: published, generated (before the final rounding), diff, and the 0-based stream position of the draw |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This study was supported by the Scientific Research Project of Hunan Provincial Department of Education, China, grant number 21B0251; supported by Hunan Key Laboratory of Intelligent Logistics Technology (2019TP1015). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
