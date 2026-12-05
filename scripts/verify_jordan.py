#!/usr/bin/env python3
"""Exact symbolic checks for zerojet-jordan.tex; Python 3 + SymPy.
Conventions: alpha_2=dF/3+(A cross R).dx, alpha_3=(Q cross R).dx.
"""
import sympy as s

x, y, z, a, b = s.symbols('x y z a b')
coords = (x, y, z)
R = s.Matrix(coords)
mon2 = (x*x, x*y, x*z, y*y, y*z, z*z)
mon4 = tuple(x**i*y**j*z**(4-i-j)
             for i in range(4, -1, -1) for j in range(4-i, -1, -1))
c = s.symbols('q0:18')
Q = s.Matrix([sum(c[6*i+j]*mon2[j] for j in range(6)) for i in range(3)])

def grad(f):
    return s.Matrix([s.diff(f, u) for u in coords])

def curl(v):
    return s.Matrix([s.diff(v[2], y)-s.diff(v[1], z),
                     s.diff(v[0], z)-s.diff(v[2], x),
                     s.diff(v[1], x)-s.diff(v[0], y)])

def alpha2(A, F):
    return grad(F)/3 + A.cross(R)

def equation_matrix(A, F):
    div = s.Poly(sum(s.diff(Q[i], coords[i]) for i in range(3)), *coords)
    jac = s.Poly(s.expand((4*grad(F)+3*A.cross(R)).dot(Q)), *coords)
    equations = [div.coeff_monomial(u) for u in coords]
    equations += [jac.coeff_monomial(m) for m in mon4]
    return s.linear_eq_to_matrix(equations, c)[0]

def selected_maximal_minor(M, substitutions):
    numerical = M.subs(substitutions)
    columns = numerical.rref()[1]
    rows = numerical[:, list(columns)].T.rref()[1]
    return s.factor(M.extract(rows, columns).det())

def zero(v):
    if isinstance(v, s.MatrixBase):
        return all(s.expand(e) == 0 for e in v)
    return s.expand(v) == 0

N = s.Matrix([0, x, y])
g = y*y-2*x*z
F = a*x**3+b*x*g
M = equation_matrix(N, F)
minor = selected_maximal_minor(M.subs(a, 0), {b: 1})
expected = (b-3)*(4*b-3)**2*(7*b-3)*(8*b+3)**6*(16*b-3)
ratio = s.cancel(minor/expected)
assert not ratio.free_symbols and ratio != 0
for value, dimension in ((-s.Rational(3, 8), 9), (s.Rational(3, 7), 4),
                         (s.Rational(3, 4), 5), (s.Rational(3, 16), 3), (3, 3)):
    assert 18-M.subs({a: 0, b: value}).rank() == dimension
assert 18-M.subs(b, 0).rank() == 3
assert 18-M.subs({a: 0, b: 0}).rank() == 3
assert selected_maximal_minor(M.subs(b, 0), {a: 0}) == 25509168
print('Regular nilpotent: complete candidate factors and all rank jumps verified.')

E_basis = [s.Matrix(v) for v in (
    (0, x*x, x*y),
    (-s.Rational(5, 8)*x*x, s.Rational(7, 8)*x*y, (3*x*z+8*y*y)/8),
    (-s.Rational(5, 7)*x*y, (4*x*z-y*y)/7, y*z),
    (-s.Rational(5, 3)*x*z, -y*z/3, z*z),
)]
B_E = (4*grad(F)+3*N.cross(R)).subs({a: 0, b: s.Rational(3, 7)})
for v in E_basis:
    assert zero(B_E.dot(v))
    assert zero(sum(s.diff(v[i], coords[i]) for i in range(3)))
assert s.Matrix.hstack(*[s.Matrix([s.Poly(e,*coords).coeff_monomial(m)
    for e in v for m in mon2]) for v in E_basis]).rank() == 4
E2 = s.Matrix([x*z-2*y*y, 3*x*y, -3*x*x])
E3 = s.Matrix([y*z*z, -2*x*z*z, x*y*z])
assert zero((E2+E3).dot(curl(E2+E3)))
print('Exceptional four-vector basis and canonical integrable form verified.')

J = s.Matrix([x, x+y, -2*z])
J_F = a*x*x*z
J_M = equation_matrix(J, J_F)
J_minor = selected_maximal_minor(J_M, {a: 1})
J_ratio = s.cancel(J_minor/(4*a-3)**3)
assert not J_ratio.free_symbols and J_ratio != 0
assert 18-J_M.subs(a, s.Rational(3, 4)).rank() == 6
J2 = s.Rational(3,4)*(z*s.Matrix([2*x+4*y,-4*x,0])-x*x*grad(z))
assert zero(J2-alpha2(J,J_F).subs(a,s.Rational(3,4)))
print('Repeated-eigenvalue Jordan type: unique rank jump and resonant form verified.')

q = s.Rational(2,3)*a*x*x-x*z+y*y/2
assert zero(alpha2(N,F).subs(b,s.Rational(3,4))
            -s.Rational(3,2)*(x*grad(q)-q*grad(x)))
assert zero((4*grad(F)+3*N.cross(R)).subs(b,s.Rational(3,4))-9*x*grad(q))
for A, polynomial in ((N,F),(J,J_F)):
    v = alpha2(A,polynomial)
    for ell in coords:
        delta = -ell*v+polynomial*grad(ell)
        q_delta = curl(delta)/4
        assert zero(q_delta.cross(R)-delta)
        assert zero((4*grad(polynomial)+3*A.cross(R)).dot(q_delta))
print('Contraction signs, projective translations, and quadric-pencil formula verified.')
