# A counterexample to Conjecture C of Pettersson, Tverberg and Östergård

V. Pettersson, H. Tverberg and P. R. J. Östergård, "A Note on Toeplitz' Conjecture",
*Discrete Comput. Geom.* 51 (2014), 722–728, [doi:10.1007/s00454-014-9578-5](https://doi.org/10.1007/s00454-014-9578-5).

**Conjecture C.** A Jordan curve J made of unit edges of the integer grid contains four lattice
points that are the corners of a square of side at least i(J)/√2. Here i(J) is the side of a
largest open axis-parallel square in the bounded component of the complement of J.

## The curve

J is the boundary of the orthogonal polygon with these 38 corners, in order:

```
(18,0) (21,0) (21,4) (22,4) (22,12) (18,12) (18,15) (16,15) (16,16) (13,16) (13,21) (12,21)
(12,22) (11,22) (11,23) (0,23) (0,14) (1,14) (1,13) (9,13) (9,11) (5,11) (5,10) (2,10)
(2,6) (4,6) (4,3) (8,3) (8,2) (12,2) (12,3) (13,3) (13,7) (15,7) (15,4) (16,4) (16,1) (18,1)
```

![The curve J](curve.svg)

| quantity | value |
|---|---|
| lattice points on J | 114 |
| bounding box | 22 × 23, so o(J) = 23 |
| i(J) | 10, for example the open square (1,11) × (13,23) |
| squares with four lattice corners on J | 8 |
| largest such square | side² = 41, for example (9,2), (13,7), (8,11), (4,6) |
| test | 2 · 41 = 82 < 100 = i(J)² |

So J has no inscribed lattice square of side at least i(J)/√2. By Theorem 2 of the paper, a
largest inscribed square of a grid curve can be taken with lattice corners, so no inscribed square
of J reaches i(J)/√2. The curve has o(J) = 23 > 13, so it does not conflict with the computer
result of the paper (Theorem 4, o(J) ≤ 13).

## Check

```
python verify.py
```

The script is pure Python with no dependencies and uses integer arithmetic only. It checks that J
is a simple closed grid curve, computes i(J) and all inscribed squares with lattice corners, and
checks the inequality. `curve.txt` lists the 114 lattice points of J in order.

## Origin

The shape comes from the three-room polygons of A. Paloviita (2026 preprint), which refute the big
peg conjecture of R. Schwartz. Grid curves inside these polygons violate Conjecture C; the curve
above is a reduced example found by computer search. The search and the checks were done with AI
assistance (Claude). Three independent programs agree on the numbers.

## License and citation

License: CC BY 4.0 (Creative Commons Attribution), see `LICENSE`. You may use and change this work
if you give credit. Cite it as given in `LICENSE` and
`CITATION.cff`: Federico Devigili, "A counterexample to Conjecture C of Pettersson, Tverberg and Östergård", 2026, https://github.com/fededevi/grid-square-peg-counterexample.
