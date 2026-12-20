% Regenerate Table 2 of S1 Data of Huang et al., PLOS ONE 2025, e0313062
% ("Average output of agricultural products at the node of the first level (m3)").
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave's rng('default') is a different state, so Octave loads MATLAB's state from
% mt19937_seed5489_state.txt (624 state words, then the position word).

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

U = rand(40, 8);                                   % draws 0-319, column by column
ucol    = [1 2 3 4 7 8];                           % columns 5-6 (draws 160-239) are not in the table
scale   = [0.41028 0.28414 0.34564 0.08012 0.65095 8.07971];
divisor = [0.7 0.96 1.2 1 0.25 0.95];

T = zeros(40, 6);
for j = 1:6
  t = round(scale(j) * U(:, ucol(j)) * 10000) / 10000;     % first rounding, 4 decimals
  T(:, j) = round(t / divisor(j) * 10000) / 10000;         % second rounding, 4 decimals
end

% cells exchanged between rows of one column (published row <- generated row)
T([2 32 4 29 5 30 6 31 10 39 33 34 40], 4) = T([32 2 29 4 30 5 31 6 39 33 10 40 34], 4);
T([1 12 2 13 4 20 22 29 23 30 24 31], 5)   = T([12 1 13 2 20 4 29 22 30 23 31 24], 5);
T([1 8 9 17 36 33 30 38], 6)               = T([8 9 1 36 33 17 38 30], 6);

P = dlmread('s1_data_table2_node_output.csv', ',', 1, 1);   % 40 x 6 published values
same = round(T * 10000) == round(P * 10000);
notrep = false(40, 6);
notrep(27, 1) = true;                              % Type 1, node 27: not reproduced
notrep(40, 4) = true;                              % Type 4, node 40: not reproduced
fprintf('first draws: %.4f %.4f %.4f\n', U(1:3, 1));
fprintf('not claimed: Type 1 node 27 (published %.4f, generated %.4f); Type 4 node 40 (published %.4f, generated %.4f)\n', ...
        P(27, 1), T(27, 1), P(40, 4), T(40, 4));
fprintf('%d of %d claimed cells reproduced at the printed 4 decimals\n', nnz(same & ~notrep), nnz(~notrep));
