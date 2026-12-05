#!/usr/bin/env python3
"""Exact scalar identities for the explicit Sklyanin trait (SymPy).

Centrality itself uses Smith--Stafford (1992), Corollary 3.9; this
certificate checks substitution, the distinct point-curve formulas,
the point section, the smooth special pencil, Hilbert identities,
and the six semiclassical Jacobian brackets.
"""
import sympy as s

t, a, b = s.symbols("t a b")
z2, x12, x22, x32 = s.symbols("z2 x12 x22 x32")
D = 1 + a*b*t**4
c = -(a+b)/D
alpha, beta, gamma = t**2*a, t**2*b, t**2*c


def equal(lhs, rhs=0):
    assert s.cancel(lhs-rhs) == 0


equal(alpha+beta+gamma+alpha*beta*gamma)
omega1 = -t**2*z2+x12+x22+x32
omega2 = x12+(1+alpha)/(1-beta)*x22+(1-alpha)/(1+gamma)*x32
V = (1-b*t**2)*z2+(a+b)*x22+b*(1+a*t**2)*x32
equal((1-b*t**2)*(omega2-omega1)/t**2, V)

g1 = t**2*z2+x12+x22+x32
g2 = x32+(1-gamma)/(1+alpha)*x12+(1+gamma)/(1-beta)*x22
P1 = D*z2-b*(1-a*t**2)*x12+a*(1+b*t**2)*x22
equal(D*(g1-g2)/t**2, P1)
point = {x22: 0, x32: 1, x12: -D/(1+b*t**2),
         z2: -b*(1-a*t**2)/(1+b*t**2)}
equal(g1.subs(point))
equal(P1.subs(point))
equal(P1.subs(t, 0)+b*g1.subs(t, 0), V.subs(t, 0))

lam, mu = s.symbols("lam mu")
pencil = s.diag(mu, lam, lam+(a+b)*mu, lam+b*mu)
equal(pencil.det(), mu*lam*(lam+(a+b)*mu)*(lam+b*mu))
equal(s.discriminant(lam*(lam+a+b)*(lam+b), lam), a**2*b**2*(a+b)**2)

q = s.symbols("q")
h_T = (1+6*q+q*q)/(1-q)**4
h_N = q/(1-q)**4
h_B = (1+5*q+q*q)/(1-q)**4
equal(h_T-h_N, h_B)
equal((1-q)*h_B, (1+5*q+q*q)/(1-q)**3)
equal((1-q)**2*h_B, 1+7*q/(1-q)**2)
equal(h_N, (q*s.diff(1/(1-q), q))/(1-q)**2)
assert s.expand(s.series(h_B, q, 0, 3).removeO()).coeff(q, 1) == 9
assert s.expand(s.series(h_B, q, 0, 3).removeO()).coeff(q, 2) == 31
assert 9**2-31 == 15+35 == 50

# Semiclassical bracket [f,g]/t modulo t, with fixed volume orientation.
z, x1, x2, x3 = coordinates = s.symbols("z x1 x2 x3")
Q0 = x1**2+x2**2+x3**2
Q1 = z**2+(a+b)*x2**2+b*x3**2
expected = {(0, 1): 2*a*x2*x3,
            (0, 2): 2*b*x3*x1,
            (0, 3): -2*(a+b)*x1*x2,
            (1, 2): 2*z*x3,
            (1, 3): -2*z*x2,
            (2, 3): 2*z*x1}
poisson = s.zeros(4)
for (i, j), value in expected.items():
    jacobian = s.Matrix([[s.diff(f, x) for x in coordinates]
                         for f in (Q0, Q1, coordinates[i], coordinates[j])])
    equal(-jacobian.det()/2, value)
    poisson[i, j], poisson[j, i] = value, -value
for casimir in (Q0, Q1):
    for value in poisson*s.Matrix([s.diff(casimir, x) for x in coordinates]):
        equal(value)

# The explicit marked point for a=2,b=1: [i:i:0:1].
# On x3=1, the linear jet is -4*(Z*partial_Z+X*partial_X) wedge partial_Y.
point0 = {z: s.I, x1: s.I, x2: 0}
Z, X, Y = local = s.symbols("Z X Y")
local_expected = {(0, 1): 0, (0, 2): -4*Z, (1, 2): -4*X}
for i, j in local_expected:
    affine = (poisson[i, j]-coordinates[j]*poisson[i, 3]
              +coordinates[i]*poisson[j, 3]).subs({x3: 1, a: 2, b: 1})
    equal(affine.subs(point0))
    linear = sum(s.diff(affine, coordinates[k]).subs(point0)*local[k]
                 for k in range(3))
    equal(linear, local_expected[i, j])
print("Exact trait, point curve, pencil, Hilbert, and semiclassical identities verified.")
