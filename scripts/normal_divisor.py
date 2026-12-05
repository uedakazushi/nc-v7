#!/usr/bin/env python3
"""Certificates for the normal half-anticanonical toric divisor on quantum V7.

Variables are (x1,x2,x3,e,w), of Picard degrees (f,f,f,h-f,h).
The ordered binomial is x1*w-zeta*x2*x3*e.  All q_ij and zeta are units.
This checks normality, the canonical-character identity, exact Hilbert data,
the five affine charts, a quadratic presentation, and the six-vertex window.
It does not replace the manuscript's proofs of Ore descent or Serre duality.

Run: python scripts/normal_divisor.py   (Python 3 and SymPy).
"""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

from quantization import cox_piece_basis, cox_piece_dimension, divisor


PAIRS = tuple(combinations(range(5), 2))
M1 = (1, 0, 0, 0, 1)
M2 = (0, 1, 1, 1, 0)
D = tuple(a - b for a, b in zip(M1, M2))
CANONICAL = (1, 1, 1, 1, 1)
ZERO = (0,) * 5
UNITS = tuple(tuple(int(i == j) for i in range(5)) for j in range(5))
POINTS = ((0, 0), (1, 0), (0, 1), (2, 0),
          (1, 1), (0, 2), (2, 1), (1, 2))
VERTICES = (0, 3, 6, 7, 5)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def normal_exponent(exponent):
    """Representative with no simultaneous x1 and w factors."""
    exponent = list(exponent)
    r = min(exponent[0], exponent[4])
    exponent[0] -= r
    exponent[4] -= r
    for i in (1, 2, 3):
        exponent[i] += r
    return tuple(exponent)


def check_normality():
    a, b, c, d, e, f = sp.symbols("q12 q13 q14 q23 q24 q34", nonzero=True)
    parameters = {
        (0, 1): a, (0, 2): b, (0, 3): c, (1, 2): d,
        (1, 3): e, (2, 3): f,
        (0, 4): a*b*c, (1, 4): a*d*e,
        (2, 4): b*f/d, (3, 4): c/(e*f),
    }

    def character(u, v):
        result = sp.Integer(1)
        for i, j in PAIRS:
            result *= parameters[i, j] ** (u[i]*v[j] - u[j]*v[i])
        return sp.cancel(result)

    equations = sp.Matrix([
        [(D[j] if i == k else -D[i] if j == k else 0)
         for i, j in PAIRS] for k in range(5)
    ])
    assert equations.rank() == 4
    smith = smith_normal_form(equations, domain=sp.ZZ)
    assert sorted(abs(smith[i, i]) for i in range(5)) == [0, 1, 1, 1, 1]
    assert all(character(u, D) == 1 for u in UNITS)
    assert tuple(2*x-y for x, y in zip(M1, CANONICAL)) == D
    assert all(character(u, CANONICAL) == character(u, M1)**2 for u in UNITS)
    torus_a = (-1, 1, 0, 0, 0)
    torus_b = (-1, 0, 1, 0, 0)
    assert character(torus_a, torus_b) == a*d/b
    linear_parameters = {
        (0, 1): a, (0, 2): b, (0, 3): c, (1, 2): d,
        (1, 3): e, (2, 3): f,
        (0, 4): a+b+c, (1, 4): a+d+e,
        (2, 4): b+f-d, (3, 4): c-e-f,
    }
    skew = sp.zeros(5)
    for (i, j), value in linear_parameters.items():
        skew[i, j], skew[j, i] = value, -value
    torus = sp.Matrix([torus_a, torus_b, (-1, 0, 0, -1, 1)])
    expected = (a-b+d)*sp.Matrix([[0, 1, 1], [-1, 0, -1], [-1, 1, 0]])
    assert (torus*skew*torus.T-expected).applyfunc(sp.expand) == sp.zeros(3)
    print("Normal locus: a connected six-dimensional torus (integer rank 4, saturated).")
    for i in range(4):
        print(f"  q{i+1}5 = {parameters[i, 4]}")
    print("Effective surface parameter: q_eff = q12*q23/q13.")
    print("Semiclassical projection has rank 1; c/(a*b) is its torus Casimir.")
    print("Canonical character: nu_g^2 = nu_ambient.")


def check_quotient_and_hilbert():
    for a in range(5):
        for b in range(-5, 7):
            basis = cox_piece_basis(a, b)
            normal = {normal_exponent(m) for m in basis}
            expected = cox_piece_dimension(a, b)-cox_piece_dimension(a-1, b-1)
            assert len(normal) == expected
            assert normal == {m for m in basis if not (m[0] and m[4])}

    n, i = sp.symbols("n i", integer=True, nonnegative=True)
    ehrhart = ((n+1)*(2*n+1)
               + sp.summation(3*n-i+1, (i, n+1, 2*n)))
    assert sp.expand(ehrhart - (1+7*n*(n+1)/2)) == 0
    ambient = (7*n**3+21*n**2+20*n+6)/6
    assert sp.expand(ambient-ambient.subs(n, n-1)-ehrhart) == 0
    for value in range(9):
        assert cox_piece_dimension(value, value) == ambient.subs(n, value)
        polygon = {(x, y) for x in range(2*value+1)
                   for y in range(2*value+1) if x+y <= 3*value}
        assert len(polygon) == ehrhart.subs(n, value)
        if value:
            interior = {(x, y) for x in range(1, 2*value)
                        for y in range(1, 2*value) if x+y < 3*value}
            previous = {(x+1, y+1) for x in range(2*value-1)
                        for y in range(2*value-1) if x+y <= 3*(value-1)}
            assert interior == previous
    print("Hilbert series: ambient (1+5t+t^2)/(1-t)^4; divisor (1+5t+t^2)/(1-t)^3.")


def check_five_charts():
    chart_coordinates = (
        ((1, 0), (0, 1)),
        ((0, 1), (-1, 0)),
        ((-1, 1), (0, -1)),
        ((-1, 0), (1, -1)),
        ((0, -1), (1, 0)),
    )
    for vertex, (u, v) in zip(VERTICES, chart_coordinates):
        matrix = sp.Matrix.hstack(sp.Matrix(u), sp.Matrix(v))
        assert matrix.det() == 1
        origin = sp.Matrix(POINTS[vertex])
        for point in POINTS:
            coefficients = matrix.inv()*(sp.Matrix(point)-origin)
            assert all(c.is_Integer and c >= 0 for c in coefficients)
        # Each primitive cone generator occurs as a neighboring section ratio.
        assert tuple(origin+sp.Matrix(u)) in POINTS
        assert tuple(origin+sp.Matrix(v)) in POINTS
    print("Five charts: (a,b), (b,a^-1), (a^-1*b,b^-1), (a^-1,a*b^-1), (b^-1,a).")
    print("Each chart has the relation u*v = q_eff*v*u.")


def check_quadratic_presentation():
    z = sp.symbols("z0:8")
    fibers = defaultdict(list)
    for i, j in combinations_with_replacement(range(8), 2):
        fibers[add(POINTS[i], POINTS[j])].append((i, j))
    relations = []
    for fiber in fibers.values():
        a, b = fiber[0]
        relations.extend(z[i]*z[j]-z[a]*z[b] for i, j in fiber[1:])
    assert len(relations) == 14
    groebner = sp.groebner(relations, *z, order="lex")
    assert len(groebner.polys) == 14
    leading = [p.monoms()[0] for p in groebner.polys]
    assert all(sum(m) == 2 and max(m) == 1 for m in leading)

    # Hilbert series of the squarefree initial ideal, exactly in every degree.
    forbidden = [{i for i, power in enumerate(m) if power} for m in leading]
    faces = []
    for mask in range(1 << 8):
        face = {i for i in range(8) if mask & (1 << i)}
        if not any(edge <= face for edge in forbidden):
            faces.append(face)
    t = sp.symbols("t")
    hilbert = sum((t/(1-t))**len(face) for face in faces)
    assert sp.cancel(hilbert-(1+5*t+t*t)/(1-t)**3) == 0
    triangles = [tuple(sorted(face)) for face in faces if len(face) == 3]
    assert len(triangles) == 7
    assert max(map(len, faces)) == 3
    for a, b, c in triangles:
        matrix = sp.Matrix.hstack(sp.Matrix(POINTS[b])-sp.Matrix(POINTS[a]),
                                 sp.Matrix(POINTS[c])-sp.Matrix(POINTS[a]))
        assert abs(matrix.det()) == 1

    # The quantum coefficients come from (t*a^i*b^j)(t*a^k*b^l)
    # = q^(-j*k)*t^2*a^(i+k)*b^(j+l); all overlap scalars are cocycle scalars.
    def exponent(a, b):
        return -a[1]*b[0]

    for a, b, c in product(POINTS, repeat=3):
        assert exponent(a, b)+exponent(add(a, b), c) == (
            exponent(b, c)+exponent(a, add(b, c)))
    print("Divisor presentation: 8 generators, 28 skew commutators + 14 toric quadrics.")
    print("A quadratic Groebner basis and its full Hilbert series are certified.")
    print("Unimodular triangles:", triangles)


@lru_cache(None)
def arrows(i):
    result = []
    if i % 3 in (0, 1):
        result.extend((i, i+1, x) for x in UNITS[:3])
    if i % 3 == 2:
        result.append((i, i+1, UNITS[3]))
    if i % 3 in (1, 2):
        result.append((i, i+2, UNITS[4]))
    return tuple(result)


@lru_cache(None)
def paths(i, j):
    if i == j:
        return ((),)
    return tuple((arrow,)+tail for arrow in arrows(i) if arrow[1] <= j
                 for tail in paths(arrow[1], j))


def relation_count(i, j):
    fibers = defaultdict(list)
    for path in paths(i, j):
        exponent = ZERO
        for arrow in path:
            exponent = add(exponent, arrow[2])
        fibers[normal_exponent(exponent)].append(path)
    result = 0
    for fiber in fibers.values():
        parent = list(range(len(fiber)))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        first, last = {}, {}
        for k, path in enumerate(fiber):
            if not path:
                continue
            for table, edge in ((first, path[0]), (last, path[-1])):
                if edge in table:
                    parent[find(k)] = find(table[edge])
                else:
                    table[edge] = k
        result += len({find(k) for k in range(len(fiber))})-1
    return result


def check_window():
    matrix = []
    for i in range(6):
        row = []
        for j in range(6):
            a, b = (y-x for x, y in zip(divisor(i), divisor(j)))
            row.append(cox_piece_dimension(a, b)-cox_piece_dimension(a-1, b-1))
        matrix.append(row)
    assert sum(map(sum, matrix)) == 108
    assert sum(arrow[1] < 6 for i in range(6) for arrow in arrows(i)) == 15
    relations = {(i, j): relation_count(i, j)
                 for i in range(6) for j in range(i+1, 6)}
    relations = {pair: count for pair, count in relations.items() if count}
    assert relations == {(0, 2): 3, (0, 3): 1, (1, 4): 7, (2, 5): 1, (3, 5): 3}
    print("Restricted six-vertex window: dimension 108, 15 arrows, 15 relations.")
    print("  This restricted collection is NOT asserted to be tilting on the surface.")
    for row in matrix:
        print(" ", row)


if __name__ == "__main__":
    check_normality()
    check_quotient_and_hilbert()
    check_five_charts()
    check_quadratic_presentation()
    check_window()
    print("All normal-divisor certificates passed.")
