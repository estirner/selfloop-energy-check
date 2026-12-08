#!/usr/bin/env python3
"""Energy of graphs with self-loops: every graph on n <= NMAX vertices, every loop set S.

Gutman, Redzepovic, Furtula, Sahal (MATCH 87 (2022) 645-652), Conjecture 2: for every simple graph G of order n and
every S subset of V(G) with 1 <= sigma = |S| <= n - 1, E(G_S) > E(G). Here G_S has a loop at each vertex of S and
E(G_S) = sum_i |lambda_i(A(G) + I_S) - sigma/n|. Jovanovic, Zogic, Glogic (MATCH 89 (2023) 479-488) disproved it
with K_n o K_2 (a pendant edge at a vertex of K_n), loops at the n vertices of degree n - 1 and n.
Akbari et al. (2023) conjectured the weaker statement that some S has E(G_S) > E(G); Rakshith, Das and Manjunatha
(arXiv:2405.15547) proved it.

For each n, every graph from nauty's geng (connected or not) and every S with 1 <= |S| <= n - 1 is tested.
Eigenvalues come from numpy's eigvalsh (backward stable; errors here are far below 1e-9). A pair (G, S) is reported
as a counterexample only if E(G_S) < E(G) - 1e-6; pairs with |E(G_S) - E(G)| <= 1e-6 are counted separately as
numerical ties and are not decided here."""
import itertools, os, subprocess
import numpy as np

GENG = os.environ.get("GENG", "geng")
NMAX = int(os.environ.get("NMAX", "8"))

def decode(line, n):
    m = n * (n - 1) // 2
    A = np.zeros((n, n))
    bits = []
    for ch in line[1:]:
        v = ch - 63
        bits += [(v >> s) & 1 for s in range(5, -1, -1)]
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                A[i, j] = A[j, i] = 1
            k += 1
    return A

print("# check.py output\n")
print("| n | graphs | pairs (G, S) | counterexamples E(G_S) < E(G) | graphs with one | numerical ties | graphs with no S giving E(G_S) > E(G) |")
print("|---|---|---|---|---|---|---|")
examples = {}
for n in range(2, NMAX + 1):
    out = subprocess.run([GENG, "-q", str(n)], capture_output=True).stdout.split(b"\n")
    graphs = [decode(l, n) for l in out if l]
    subsets = [S for r in range(1, n) for S in itertools.combinations(range(n), r)]
    D = np.zeros((len(subsets), n, n))
    for t, S in enumerate(subsets):
        D[t, list(S), list(S)] = 1
    shifts = np.array([len(S) / n for S in subsets])
    npairs = nbad = ngbad = nties = nnone = 0
    for gi, A in enumerate(graphs):
        e0 = np.abs(np.linalg.eigvalsh(A)).sum()
        ev = np.linalg.eigvalsh(A[None, :, :] + D)
        e = np.abs(ev - shifts[:, None]).sum(axis=1)
        bad = e < e0 - 1e-6
        tie = np.abs(e - e0) <= 1e-6
        npairs += len(subsets); nbad += int(bad.sum()); ngbad += int(bad.any()); nties += int(tie.sum())
        nnone += int(not (e > e0 + 1e-6).any())
        if bad.any() and n not in examples:
            t = int(np.argmin(e - e0))
            edges = [(i, j) for i in range(n) for j in range(i + 1, n) if A[i, j]]
            examples[n] = (edges, subsets[t], e0, e[t])
    print(f"| {n} | {len(graphs)} | {npairs} | {nbad} | {ngbad} | {nties} | {nnone} |")
print()
for n, (edges, S, e0, e1) in sorted(examples.items()):
    print(f"n = {n}: first counterexample found: edges {edges}, S = {list(S)}: E(G) = {e0:.6f} > E(G_S) = {e1:.6f}")
