#!/usr/bin/env python3
"""Exact scalar identities for the explicit Sklyanin trait (SymPy).

Centrality itself uses Smith--Stafford (1992), Corollary 3.9; this
certificate checks substitution, the distinct point-curve formulas,
the point section, the smooth special pencil, and Hilbert identities.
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
print("Exact trait, point-curve, pencil, and Hilbert identities verified.")
