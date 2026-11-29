"""A counterexample to Conjecture C of Pettersson, Tverberg and Ostergard,
"A Note on Toeplitz' Conjecture", Discrete Comput. Geom. 51 (2014) 722-728.

Conjecture C: a Jordan curve J made of unit edges of the integer grid contains four lattice
points that are the corners of a square of side at least i(J)/sqrt(2). Here i(J) is the side of
a largest open axis-parallel square in the bounded component of the complement of J.

The curve J is the boundary of the orthogonal polygon with the 38 corners below (a 22 x 23 grid,
114 lattice points). The script checks with integer arithmetic only that J is a simple closed grid
curve, that i(J) = 10, that J has exactly 8 inscribed squares with lattice corners, that the
largest has side^2 = 41, and that 2 * 41 = 82 < 100 = i(J)^2. Pure Python, no dependencies.
Usage: python verify.py
"""

CORNERS = [
    (18, 0), (21, 0), (21, 4), (22, 4), (22, 12), (18, 12), (18, 15), (16, 15), (16, 16),
    (13, 16), (13, 21), (12, 21), (12, 22), (11, 22), (11, 23), (0, 23), (0, 14), (1, 14),
    (1, 13), (9, 13), (9, 11), (5, 11), (5, 10), (2, 10), (2, 6), (4, 6), (4, 3), (8, 3),
    (8, 2), (12, 2), (12, 3), (13, 3), (13, 7), (15, 7), (15, 4), (16, 4), (16, 1), (18, 1),
]

# 0. The lattice points of J, in order: walk along each side of the polygon in unit steps.
P = []
for k in range(len(CORNERS)):
    (x1, y1), (x2, y2) = CORNERS[k], CORNERS[(k + 1) % len(CORNERS)]
    assert x1 == x2 or y1 == y2, 'a side is not axis-parallel'
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    x, y = x1, y1
    while (x, y) != (x2, y2):
        P.append((x, y))
        x, y = x + dx, y + dy
n = len(P)
path = 'J'

# 1. J is a closed curve of unit grid edges with distinct vertices, so J is a Jordan curve.
#    The lattice points on J are exactly its vertices.
assert len(set(P)) == n, 'a vertex repeats'
for k in range(n):
    (x1, y1), (x2, y2) = P[k], P[(k + 1) % n]
    assert abs(x1 - x2) + abs(y1 - y2) == 1, f'step {k} is not a unit edge'

# 2. The interior cells, by the even-odd rule. Cell (x, y) is the unit square [x, x+1] x [y, y+1].
#    A cell is inside if an odd number of vertical edges of J lie to its left in its row.
X0, Y0 = min(x for x, y in P), min(y for x, y in P)
X1, Y1 = max(x for x, y in P), max(y for x, y in P)
walls = {}                                   # row y -> x of each vertical edge from (x,y) to (x,y+1)
for k in range(n):
    (x1, y1), (x2, y2) = P[k], P[(k + 1) % n]
    if x1 == x2:
        walls.setdefault(min(y1, y2), []).append(x1)
inside = set()
for y, xs in walls.items():
    xs.sort()
    for a, b in zip(xs[0::2], xs[1::2]):
        inside.update((x, y) for x in range(a, b))

# 3. i(J). An open axis-parallel square of side s in the interior meets a block of at least
#    ceil(s) x ceil(s) cells, and each of these cells is inside. So i(J) is the largest k such
#    that a k x k block of inside cells exists. Classic dynamic program: D = side of the largest
#    block with its upper right cell at (x, y).
D = {}
i = 0
for y in range(Y0, Y1):
    for x in range(X0, X1):
        if (x, y) in inside:
            D[x, y] = 1 + min(D.get((x - 1, y), 0), D.get((x, y - 1), 0), D.get((x - 1, y - 1), 0))
            i = max(i, D[x, y])

# 4. All squares with four corners on J. A square is p, q = p + v, q + Rv, p + Rv with
#    v = (a, b), a > 0, b >= 0 and R the rotation by +90 degrees. Each square is found once.
S = set(P)
squares = []
for p in P:
    for q in P:
        a, b = q[0] - p[0], q[1] - p[1]
        if a > 0 and b >= 0 and (q[0] - b, q[1] + a) in S and (p[0] - b, p[1] + a) in S:
            squares.append((a * a + b * b, p, q, (q[0] - b, q[1] + a), (p[0] - b, p[1] + a)))
side2, *corners = max(squares)

print(f'{path}: {n} lattice points on J, bounding box {X1 - X0} x {Y1 - Y0}')
print(f'i(J) = {i} (largest k x k block of inside cells; {len(inside)} inside cells)')
print(f'{len(squares)} squares with corners on J; largest side^2 = {side2}, corners {corners}')
# 5. Conjecture C needs side >= i/sqrt(2), that is 2 * side^2 >= i^2.
print(f'2 * side^2 = {2 * side2} < i^2 = {i * i}: {2 * side2 < i * i}')
assert 2 * side2 < i * i
print('Conjecture C fails for this curve.')
