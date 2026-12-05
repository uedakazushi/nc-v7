import sympy as s
x,y,z=s.symbols('x y z'); vs=(x,y,z)
mons=[x*x,x*y,x*z,y*y,y*z,z*z]
a=s.symbols('a:18')
Q=[sum(a[6*i+j]*mons[j] for j in range(6)) for i in range(3)]
div=sum(s.diff(Q[i],vs[i]) for i in range(3))
forms={
'smooth':x**3+y**3+z**3,
'nodal':y*y*z-x*x*(x+z),
'cuspidal':y*y*z-x**3,
'conic_transverse':z*(x*y-z*z),
'conic_tangent':z*(y*z-x*x),
'triangle':x*y*z,
'concurrent':x*y*(x-y),
'double':x*x*y,
'triple':x**3}
expected={'smooth':3,'nodal':3,'cuspidal':3,'conic_transverse':3,
          'conic_tangent':3,'triangle':3,'concurrent':4,'double':6,'triple':9}
for name,f in forms.items():
    qf=sum(Q[i]*s.diff(f,vs[i]) for i in range(3))
    eqs=s.Poly(qf,x,y,z).coeffs()+s.Poly(div,x,y,z).coeffs()
    M,b=s.linear_eq_to_matrix(eqs,a)
    basis=M.nullspace()
    assert len(basis)==expected[name], (name,len(basis),expected[name])
    print(name,'dim',len(basis))
    for v in basis: print(tuple(s.factor(q.subs(dict(zip(a,v)))) for q in Q))
