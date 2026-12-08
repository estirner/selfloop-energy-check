# check.py output

| n | graphs | pairs (G, S) | counterexamples E(G_S) < E(G) | graphs with one | numerical ties | graphs with no S giving E(G_S) > E(G) |
|---|---|---|---|---|---|---|
| 2 | 2 | 4 | 0 | 0 | 0 | 0 |
| 3 | 4 | 24 | 0 | 0 | 0 | 0 |
| 4 | 11 | 154 | 2 | 1 | 2 | 0 |
| 5 | 34 | 1020 | 33 | 7 | 0 | 0 |
| 6 | 156 | 9672 | 474 | 60 | 17 | 0 |
| 7 | 1044 | 131544 | 6485 | 552 | 0 | 0 |
| 8 | 12346 | 3135884 | 152352 | 8504 | 151 | 0 |

n = 4: first counterexample found: edges [(0, 2), (0, 3), (1, 3), (2, 3)], S = [0, 2]: E(G) = 4.962389 > E(G_S) = 4.685846
n = 5: first counterexample found: edges [(0, 2), (0, 4), (1, 3), (2, 4)], S = [0, 2, 4]: E(G) = 6.000000 > E(G_S) = 5.600000
n = 6: first counterexample found: edges [(0, 3), (0, 5), (1, 4), (2, 5), (3, 5)], S = [0, 3]: E(G) = 6.962389 > E(G_S) = 6.685846
n = 7: first counterexample found: edges [(0, 4), (0, 6), (1, 5), (1, 6), (2, 5), (4, 6)], S = [0, 4]: E(G) = 7.549246 > E(G_S) = 7.505311
n = 8: first counterexample found: edges [(0, 5), (0, 6), (1, 5), (1, 7), (2, 5), (2, 7), (3, 6), (3, 7), (4, 6), (4, 7), (5, 7), (6, 7)], S = [1, 2, 3, 4, 5, 6, 7]: E(G) = 10.828427 > E(G_S) = 10.822990
