"""Exact auxiliary checks for formal-half-anticanonical.tex.

These calculations check one smooth pencil, its projective infinitesimal
stabilizer, and the displayed first-order canonical defect.  They do not
replace the sheaf or universal-base arguments in the manuscript.
"""

import sympy as sp

w, x, y, z, lam = sp.symbols("w x y z lam")
coords = (w, x, y, z)
G = w*x + y*z
F = w*y + x*x + z*z
GM = sp.hessian(G, coords)
FM = sp.hessian(F, coords)
disc_polynomial = sp.factor((FM-lam*GM).det())
assert sp.expand(disc_polynomial - (lam**4 - 4)) == 0
assert sp.discriminant(disc_polynomial, lam) == -16384

# For trace-zero A, the induced infinitesimal action on Omega^1(4)
# representing projective bivectors is the ordinary Lie derivative.
alpha = sp.Matrix([sp.expand(G*sp.diff(F,c)-F*sp.diff(G,c)) for c in coords])
parabolic_basis = []
for j in range(1,4):
    A = sp.zeros(4)
    A[0,j] = 1
    parabolic_basis.append(A)
for i in range(1,4):
    for j in range(1,4):
        A = sp.zeros(4)
        A[i,j] = 1
        if i == j:
            A[0,0] = -1
        parabolic_basis.append(A)

monomials = [(i,j,k,3-i-j-k)
             for i in range(4)
             for j in range(4-i)
             for k in range(4-i-j)]
columns = []
for A in parabolic_basis:
    assert sp.trace(A) == 0
    velocity = A*sp.Matrix(coords)
    lie_alpha = alpha.jacobian(coords)*velocity + A.T*alpha
    column = []
    for component in lie_alpha:
        polynomial = sp.Poly(sp.expand(component), *coords)
        column.extend(polynomial.coeff_monomial(m) for m in monomials)
    columns.append(sp.Matrix(column))
stabilizer_matrix = sp.Matrix.hstack(*columns)
assert stabilizer_matrix.rank() == 12

# The first-order defect for omega=i_R i_v(dx dy dz), in the chart w=1.
a,b,c = sp.symbols("a b c")
affine_coords = (x,y,z)
g = x+y*z
omega = (b*z-c*y, c*x-a*z, a*y-b*x)
twoform = {}
for i in range(3):
    for j in range(i+1,3):
        twoform[i,j] = sp.expand(
            g*(sp.diff(omega[j],affine_coords[i])-sp.diff(omega[i],affine_coords[j]))
            - sp.diff(g,affine_coords[i])*omega[j]
            + sp.diff(g,affine_coords[j])*omega[i])
modular_vector = sp.Matrix([twoform[1,2], -twoform[0,2], twoform[0,1]])
Amod = sp.Matrix([[-a,0,-c,-b],[0,a,0,0],[0,b,0,0],[0,c,0,0]])
velocity = Amod*sp.Matrix(coords)
affine_velocity = sp.Matrix([velocity[i]-coords[i]*velocity[0] for i in range(1,4)])
affine_velocity = affine_velocity.subs(w,1)
assert all(sp.expand(q) == 0 for q in modular_vector-affine_velocity)
assert sp.expand(sum(sp.diff(G,coords[i])*velocity[i] for i in range(4))) == 0

print("Pencil discriminant: lambda^4 - 4, discriminant -16384.")
print("Infinitesimal stabilizer matrix: rank 12 (zero stabilizer on V7).")
print("The displayed canonical-defect matrix agrees with G*d(omega)-dG wedge omega.")
