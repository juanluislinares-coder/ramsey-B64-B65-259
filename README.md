# The book Ramsey number R(B_64, B_65) is 259

**Juan Luis Linares O.** · 19 December 2026 · Short note and certificate · Licence: CC BY 4.0

Spanish version: Ramsey259_es.pdf (source Ramsey259_es.tex) is the same note in Spanish, and LEEME.md is this page in Spanish.

This package contains an explicit red/blue colouring of the complete graph on 258 vertices in which every red edge lies in
at most 63 red triangles and every blue edge in at most 64 blue triangles. It has no red B_64 and no blue B_65 (B_k = k
triangles sharing an edge), so R(B_64, B_65) >= 259. The note `Ramsey259.pdf` also proves the matching upper bound by
counting triangles and parity (the bound is due to Rousseau and Sheehan, 1978). Hence **R(B_64, B_65) = 259**.

This settles the case n = 65 of the question whether R(B_(n-1), B_n) = 4n - 1 for all n. That case is listed as open in
Appendix A of Chung and Wesley, arXiv:2610.36522v1 (October 2026); 129 = 3 x 43 is not a prime power, so the known algebraic
families do not apply. A search of arXiv, Zenodo and OpenAlex on 19 December 2026 found no earlier claim.

## Check the witness

Python 3, no third-party packages, about one second:

```
python3 verify.py
```

`verify.py` builds the graph from the two sets in `witness.json`, counts the same-colour common neighbours of each of the
33,153 vertex pairs, and separately decodes `red_graph.g6` and checks it is the same graph. Expected output:

| Colour | Edges | Degree of every vertex | Largest book |
|---|---:|---:|---:|
| Red | 16,512 | 128 | B_63 |
| Blue | 16,641 | 129 | B_64 |

Further independent checks: `second_checker_bitmask.py` (a second program with bitmask arithmetic, written separately;
it prints in Spanish) gives the same numbers; the graph6 file was also read with NetworkX; and all triangles were recounted
with a program in S1N-PROG compiled to C. Changing one element of B makes the checkers fail.
The note reduces the whole verification to 64 integer inequalities that can be checked by hand (Section 3).

## Construction

Vertices are pairs (s, x) with s in {0, 1} and x in Z_129; vertex number = 129*s + x. Red edges: inside block 0 when the
difference is in A; inside block 1 when the nonzero difference is not in A; between (0, x) and (1, y) when y - x is in B.
All other pairs are blue. A is symmetric with 64 elements; B has 64 elements. Both sets are in `witness.json` and in the note.

## Files

- `Ramsey259.pdf`, `main.tex` — the note (compile twice with pdfLaTeX).
- `witness.json` — m, A, B and the construction rule. `red_graph.g6` — the red graph in graph6 format.
- `verify.py` — checker. `second_checker_bitmask.py` — second, independent checker.
- `MANIFEST.sha256` — checksums (`shasum -a 256 -c MANIFEST.sha256`).

## How it was found, and tools

The witness comes from a heuristic search; its validity rests only on the checks above.

- **S1N** (Sistema Uno Numérico) is the author's own software system; its language S1N-PROG works on balanced ternary
  values (-1, 0, +1). It is not yet public. S1N generated the candidate sets A (a tabu search over symmetric 64-sets),
  ranked them with a Fourier-based score that estimates how many admissible B exist (the set used ranked first), computed
  the distance weights of the search cost, recounted the triangles of the witness and ran the literature search.
- The search for B ran in a CUDA tabu engine on an NVIDIA L4 (one element of B exchanged at a time, 20,000 steps per
  descent), with a cost that rewards slack at selected distances. The weights are listed in the note. With weights of
  growing strength the search reached low excess 3 to 4.5 times more often than without them. The witness appeared after
  2,893,968 descents (78 minutes), on 2026-12-19 at 03:39:19 UTC, the time recorded by the project.

## AI disclosure

The author directed the work and takes responsibility for the result. Claude (Anthropic) assisted with the search cost
and verification; Gemini (Google) with the GPU engine, the run and the original certificate; OpenAI Codex with independent
checks, the upper-bound argument and drafting. The certificate can be checked without trusting any of these tools.

## References

- C. C. Rousseau and J. Sheehan, On Ramsey numbers for books, J. Graph Theory 2 (1978), 77-87.
- W. J. Wesley, Lower bounds for book Ramsey numbers, Discrete Math.; arXiv:2410.03625.
- S. Chung and W. J. Wesley, Constructions for nearly diagonal book Ramsey numbers, arXiv:2610.36522v1 (2026).
