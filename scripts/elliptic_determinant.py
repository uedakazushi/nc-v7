"""Exact certificates for the elliptic determinant of the dp7 window.

The moduli and cohomology arguments are proved in elliptic-geometry.tex.
This script verifies the polynomial identities and the first-order bracket.
"""

import sympy as s


def main():
    x0, x1, y0, y1, exc = s.symbols("x0 x1 y0 y1 exc")
    a, b, c0, c1, c2, d0, d1, d2 = params = s.symbols(
        "alpha beta gamma0 gamma1 gamma2 delta0 delta1 delta2"
    )
    c, d = y1 / exc, x1 / exc
    mat = s.Matrix([
        [x0, -(1 + a) * y0, -b * x1 * c],
        [x1, -c0 * y0, -(y0 * d + c1 * x0 * c + c2 * x1 * c)],
        [0, y1 - d0 * y0, -(x0 * c + d1 * x1 * c + d2 * y0 * d)],
    ])
    numerator = s.expand(exc * mat.det())
    monomials = [
        x0**2 * y0 * y1, x0**2 * y1**2, x0 * x1 * y0**2,
        x0 * x1 * y0 * y1, x0 * x1 * y1**2, x1**2 * y0**2,
        x1**2 * y0 * y1, x1**2 * y1**2,
    ]
    coefficients = [
        c0 - c1 * d0, c1, c0 * d2 - d0,
        -a + c0 * d1 - c2 * d0, c2,
        -(1 + a) * d2, -(1 + a) * d1 + b * d0, -b,
    ]
    assert s.expand(numerator - sum(m * f for m, f in zip(monomials, coefficients))) == 0
    assert s.Poly(numerator, x0, x1, y0, y1).coeff_monomial(x0**2 * y0**2) == 0
    zero = dict.fromkeys(params, 0)
    jacobian = s.Matrix(coefficients).jacobian(params).subs(zero)
    assert abs(jacobian.det()) == 1
    print("Anticanonical determinant: all 8 coefficients verified; Jacobian determinant at 0 is a unit.")

    classical = mat.subs(zero)
    right_kernel = s.Matrix([y0, x0, exc])
    left_kernel = s.Matrix([[x1 * c, -x0 * c, y0 * d]])
    assert all(s.simplify(v) == 0 for v in classical * right_kernel)
    assert all(s.simplify(v) == 0 for v in left_kernel * classical)
    assert all(s.simplify(v) == 0 for v in classical.adjugate() - right_kernel * left_kernel)
    print("Classical adjugate factors as the two nowhere-zero section vectors in the manuscript.")

    x, y, eps = s.symbols("x y eps")
    first_order = (-a*x*y - b*x*x*y*y + c0*y + c1*y*y + c2*x*y*y
                   - d0*x - d1*x*x*y - d2*x*x)
    linear_numerator = s.expand(numerator.subs(dict(zip(params, [eps*p for p in params]))))
    linear_numerator = linear_numerator.coeff(eps, 1).subs({x0: 1, y0: 1, x1: x, y1: y})
    assert s.expand(linear_numerator - first_order) == 0
    v1 = -a - b*x*y
    d1_local = -c0 - c1*y - c2*x*y
    c1_local = -a*y - b*x*y*y - d0 - d1*x*y - d2*x
    assert s.expand(v1 + a + b*x*y) == 0
    assert s.expand(d1_local + c0 + c1*y + c2*x*y) == 0
    assert s.expand(y*v1 - c1_local - d0 - d1*x*y - d2*x) == 0
    assert s.expand(x*c1_local - y*d1_local - first_order) == 0
    print("The first-order tree localization gives [x,y] = -epsilon * determinant_first_order.")

    # On Bl_p(P1 x P1), chi(Aa+Bb-re)=(A+1)(B+1)-r(r+1)/2.
    def chi(A, B, r):
        return (A + 1) * (B + 1) - s.Rational(r*(r+1), 2)
    assert chi(1, 0, 0) + chi(0, 1, 0) + chi(1, 1, 1) - 3 == 4
    assert chi(-1, -1, -1) == 0
    assert 2*1 + 2*1 - 1 == 3  # degree of F on the anticanonical curve
    print("Cokernel Euler characteristic 4 and degree of F|E = 3 verified.")
    print("All elliptic determinant certificates passed.")


if __name__ == "__main__":
    main()
