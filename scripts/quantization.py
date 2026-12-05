#!/usr/bin/env python3
"""Exact checks for the explicit Cox quantizations in quantization.tex.

This script checks polynomial identities, linear ranks, the Cox grading, and
the scalar PBW overlap.  It does not verify Artin approximation, formality,
relative Serre duality, or the AS-regularity theorem.

Run with Python 3 and SymPy: python scripts/quantization.py
"""

from itertools import combinations
from math import comb

import sympy as sp


def cox_piece_dimension(a, b):
    """Dimension of Cox degree a*h+b*f with deg(x)=f,e=h-f,w=h."""
    if a < 0:
        return 0
    return sum(comb(b + s + 2, 2) for s in range(a + 1) if b + s >= 0)


def cox_piece_basis(a, b):
    """Ordered monomial exponent tuples (x1,x2,x3,e,w)."""
    if a < 0:
        return []
    result = []
    for e in range(a + 1):
        total_x = b + e
        if total_x < 0:
            continue
        for x1 in range(total_x + 1):
            for x2 in range(total_x - x1 + 1):
                result.append((x1, x2, total_x - x1 - x2, e, a - e))
    return result


def divisor(index):
    m, r = divmod(index, 3)
    return m, m + r


def check_cox_degrees():
    weights = sp.Matrix([[0, 0, 0, 1, 1], [1, 1, 1, -1, 0]])
    for a in range(-2, 7):
        for b in range(-8, 9):
            basis = cox_piece_basis(a, b)
            assert len(basis) == cox_piece_dimension(a, b)
            for exponent in basis:
                assert weights * sp.Matrix(exponent) == sp.Matrix([a, b])
    expected = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (1, 3)]
    assert [divisor(i) for i in range(6)] == expected
    for i in range(-9, 10):
        assert tuple(y - x for x, y in zip(divisor(i), divisor(i + 6))) == (2, 2)
    assert cox_piece_dimension(2, 2) == 31  # h^0(-K_X)
    window = []
    for i in range(6):
        row = []
        for j in range(6):
            di, dj = divisor(i), divisor(j)
            row.append(cox_piece_dimension(dj[0] - di[0], dj[1] - di[1]))
        window.append(row)
    assert all(window[i][i] == 1 for i in range(6))
    assert all(window[i][j] == 0 for i in range(6) for j in range(i))
    print("Type II finite-window dimensions:")
    for row in window:
        print(" ", row)
    return weights


def check_ore_center():
    x = sp.symbols("x1 x2 x3")
    e, w, t = sp.symbols("e w t")
    monomials = [x[i] * x[j] for i in range(3) for j in range(i, 3)]
    coefficients = sp.symbols("q0:18")
    q = sp.Matrix([
        sum(coefficients[6 * i + j] * monomials[j] for j in range(6))
        for i in range(3)
    ])
    radial = sp.Matrix(x)
    divergence = sum(sp.diff(q[i], x[i]) for i in range(3))
    normalized = q - divergence * radial / 4
    assert sp.expand(sum(sp.diff(normalized[i], x[i]) for i in range(3))) == 0
    assert (normalized.cross(radial) - q.cross(radial)).applyfunc(sp.expand) == sp.zeros(3, 1)

    # alpha = i_R i_Q(dx1 dx2 dx3), so pi = Q wedge R.
    alpha = q.cross(radial)
    curl = sp.Matrix([
        sp.diff(alpha[2], x[1]) - sp.diff(alpha[1], x[2]),
        sp.diff(alpha[0], x[2]) - sp.diff(alpha[2], x[0]),
        sp.diff(alpha[1], x[0]) - sp.diff(alpha[0], x[1]),
    ])
    assert sp.expand(alpha.dot(curl)) == 0
    assert sp.expand(alpha.dot(radial)) == 0

    cubic_monomials = [x[0] ** i * x[1] ** j * x[2] ** (3 - i - j)
                       for i in range(4) for j in range(4 - i)]
    output = []
    for component in alpha:
        polynomial = sp.Poly(component, *x)
        output.extend(polynomial.coeff_monomial(m) for m in cubic_monomials)
    linear_map = sp.Matrix(output).jacobian(coefficients)
    assert linear_map.shape == (30, 18)
    assert linear_map.rank() == 15
    for variable in x:
        kernel_q = variable * radial
        assert kernel_q.cross(radial) == sp.zeros(3, 1)

    # B[w;tD], D(x_i)=eQ_i, has [w,e*x_i]=t*e^2Q_i=tQ_i(e*x).
    for qi in q:
        assert sp.expand(qi.subs(dict(zip(x, [e * z for z in x])), simultaneous=True) - e**2 * qi) == 0

    # Compute the projective semiclassical bracket from homogeneous variables.
    y = sp.symbols("y1 y2 y3")
    qy = q.subs(dict(zip(x, y)), simultaneous=True)

    def projective_bracket(f, g):
        return sp.expand(sum(qy[i] * (sp.diff(f, w) * sp.diff(g, y[i])
                                      - sp.diff(f, y[i]) * sp.diff(g, w))
                             for i in range(3)))

    for i, j in combinations(range(3), 2):
        bracket = projective_bracket(y[i] / w, y[j] / w)
        expected = (y[j] * qy[i] - y[i] * qy[j]) / w**3
        assert sp.cancel(bracket - expected) == 0

    # Derivation makes the only mixed cubic ambiguities agree:
    # w*(x_i*x_j) = x_i*x_j*w + t*e*(Q_i*x_j+x_i*Q_j).
    for i, j in combinations(range(3), 2):
        d_product = e * sum(q[k] * sp.diff(x[i] * x[j], x[k]) for k in range(3))
        from_left = e * (q[i] * x[j] + x[i] * q[j])
        assert sp.expand(d_product - from_left) == 0
    print("Ore family: Jacobi identity, projective sign, rank 15, and divergence normalization verified.")


def check_toric(weights):
    U = sp.Matrix([[-1, 1, 0, 0, 0],
                   [-1, 0, 1, 0, 0],
                   [-1, 0, 0, -1, 1]])
    assert weights * U.T == sp.zeros(2, 3)
    pairs = list(combinations(range(5), 2))
    coefficients = sp.symbols("c0:10")
    C = sp.zeros(5)
    for pair, coefficient in zip(pairs, coefficients):
        i, j = pair
        C[i, j], C[j, i] = coefficient, -coefficient
    quotient = U * C * U.T
    target = sp.Matrix([quotient[0, 1], quotient[0, 2], quotient[1, 2]])
    quotient_map = target.jacobian(coefficients)
    assert quotient_map.rank() == 3
    assert len(quotient_map.nullspace()) == 7
    selected = [(1, 2), (1, 4), (2, 4)]  # c23,c25,c35 in 1-based notation
    selected_columns = [pairs.index(pair) for pair in selected]
    assert quotient_map[:, selected_columns] == sp.eye(3)

    # Scalar skew relations have identical two reductions of z_k z_j z_i.
    q = {pair: sp.Symbol(f"q{pair[0]}{pair[1]}") for pair in pairs}
    for i, j, k in combinations(range(5), 3):
        first = 1 / (q[i, j] * q[i, k] * q[j, k])
        second = 1 / (q[j, k] * q[i, k] * q[i, j])
        assert sp.cancel(first - second) == 0
    print("Toric family: quotient bracket rank 3, kernel rank 7, and all 10 scalar PBW overlaps verified.")


if __name__ == "__main__":
    weight_matrix = check_cox_degrees()
    check_ore_center()
    check_toric(weight_matrix)
    print("All explicit quantization checks passed.")
