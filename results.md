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

Counterexamples on 4 vertices (degree sequence of G; degrees of the looped vertices; E(G); E(G_S)):
  [3, 2, 2, 1]; loops at degrees [2, 2]; E(G) = 4.962389 > E(G_S) = 4.685846
  [3, 2, 2, 1]; loops at degrees [3, 2, 2]; E(G) = 4.962389 > E(G_S) = 4.729815

Largest violation for each n (degree sequence of G; degrees of the looped vertices):
  n = 4: E(G) - E(G_S) = 0.276542; G with degrees [3, 2, 2, 1]; loops at degrees [2, 2]; E(G) = 4.962389, E(G_S) = 4.685846
  n = 5: E(G) - E(G_S) = 0.551335; G with degrees [4, 3, 3, 3, 1]; loops at degrees [3, 3, 3]; E(G) = 7.028274, E(G_S) = 6.476939
  n = 6: E(G) - E(G_S) = 0.682427; G with degrees [5, 4, 4, 4, 4, 1]; loops at degrees [4, 4, 4, 4]; E(G) = 9.068140, E(G_S) = 8.385713
  n = 7: E(G) - E(G_S) = 1.024438; G with degrees [4, 4, 4, 4, 4, 2, 2]; loops at degrees [4, 4, 4]; E(G) = 11.014007, E(G_S) = 9.989569
  n = 8: E(G) - E(G_S) = 1.399948; G with degrees [5, 5, 5, 5, 5, 5, 2, 2]; loops at degrees [5, 5, 5, 5]; E(G) = 13.143208, E(G_S) = 11.743260
