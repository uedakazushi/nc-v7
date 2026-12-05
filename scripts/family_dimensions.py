"""Exact differential-rank certificates for the four logarithmic families.

The affine parameter charts normalize one nonzero coefficient of each polar
polynomial. Residue parameters include the scale of the resulting one-form.
An injective differential gives the claimed lower bound for the image
dimension; the number of parameters gives the matching upper bound.
Run with Python 3 and SymPy; no numerical approximation is used.
"""
import sympy as sp

x, y, z, w = sp.symbols("x y z w")
variables = (x, y, z)
q = x**2 + 2*x*y + 3*x*z + 5*y**2 + 7*y*z + 11*z**2


def gradient(f):
    return sp.Matrix([sp.diff(f, u) for u in variables])


def affine(form):
    return form.applyfunc(lambda a: sp.expand(a.subs(w, 1)))


def logarithmic_form(polars, residues):
    result = sp.zeros(3, 1)
    for i, residue in enumerate(residues):
        result += residue * sp.prod(
            polars[j] for j in range(len(polars)) if j != i
        ) * gradient(polars[i])
    return affine(result)


def parameter_matrix(polars, residues, polar_directions, residue_directions):
    """Differentiate the polynomial parametrization in the stated charts."""
    columns = []
    count = len(polars)
    for i, directions in enumerate(polar_directions):
        for direction in directions:
            derivative = residues[i] * sp.prod(
                polars[j] for j in range(count) if j != i
            ) * gradient(direction)
            for j in range(count):
                if j != i:
                    derivative += residues[j] * direction * sp.prod(
                        polars[k] for k in range(count) if k not in (i, j)
                    ) * gradient(polars[j])
            columns.append(affine(derivative))
    for direction in residue_directions:
        columns.append(logarithmic_form(polars, direction))

    monomials = [
        x**i * y**j * z**(d-i-j)
        for d in range(4)
        for i in range(d+1)
        for j in range(d-i+1)
    ]
    # All coefficients of three polynomial components of degrees at most 3.
    return sp.Matrix([
        [sp.Poly(column[k], *variables).coeff_monomial(m) for column in columns]
        for k in range(3) for m in monomials
    ])


def verify():
    half = sp.Rational(1, 2)
    families = {
        # H=x, K=y, Q=w*z+q; coefficients of x, y, w*z fixed to 1.
        "L112_triple": (
            [x, y, w*z+q], [1, 3, -2],
            [[y, z], [x, z], [w*x, w*y, x*x, x*y, x*z, y*y, y*z, z*z]],
            [[1, 0, -half], [0, 1, -half]], 14,
        ),
        # H=x, K=w+z, Q=q; coefficients of x, w, x^2 fixed to 1.
        "L112_cone": (
            [x, w+z, q], [1, 3, -2],
            [[y, z], [x, y, z], [x*y, x*z, y*y, y*z, z*z]],
            [[1, 0, -half], [0, 1, -half]], 12,
        ),
        # Three planes through p; their x,y,z coefficients fixed respectively.
        "L1111_triple": (
            [x, y, z, w+x+2*y+3*z], [1, 2, 4, -7],
            [[y, z], [x, z], [x, y], [x, y, z]],
            [[1, 0, 0, -1], [0, 1, 0, -1], [0, 0, 1, -1]], 12,
        ),
        # Two planes through p, two off p; paired opposite residues.
        "L1111_pair": (
            [x, y, w+z, w+2*x+3*y+4*z], [1, -1, 3, -3],
            [[y, z], [x, z], [x, y, z], [x, y, z]],
            [[1, -1, 0, 0], [0, 0, 1, -1]], 12,
        ),
    }
    for name, (polars, residues, polar_dirs, residue_dirs, expected) in families.items():
        degrees = [sp.Poly(f, w, x, y, z).total_degree() for f in polars]
        assert sum(d*r for d, r in zip(degrees, residues)) == 0
        assert all(sum(d*r for d, r in zip(degrees, direction)) == 0
                   for direction in residue_dirs)
        matrix = parameter_matrix(polars, residues, polar_dirs, residue_dirs)
        assert matrix.cols == expected
        rank = matrix.rank()
        assert rank == expected, (name, rank, expected)
        print(f"{name}: {matrix.cols} parameters, differential rank {rank}")


if __name__ == "__main__":
    verify()
