"""Exact certificates for all semisimple zero-jet strata; Python 3 + SymPy."""
import sympy as s
x,y,z,a=s.symbols('x y z a'); X=s.Matrix([x,y,z])
mon=[x*x,x*y,x*z,y*y,y*z,z*z]; cs=s.symbols('q0:18')
Q=s.Matrix([sum(cs[6*i+j]*mon[j] for j in range(6)) for i in range(3)])
def matrix(A,F):
 B=4*s.Matrix([s.diff(F,t) for t in X])+3*s.Matrix(A).cross(X)
 expr=[sum(s.diff(Q[i],X[i]) for i in range(3)),s.expand(B.dot(Q))]
 eq=[]
 for f in expr:eq.extend(s.Poly(f,x,y,z).coeffs())
 M,_=s.linear_eq_to_matrix(eq,cs)
 return M

def minor(M,n):
 M0=M.subs(a,0)
 cols=list(M0.rref()[1])[:n]
 rows=list(M0[:,cols].T.rref()[1])[:n]
 return rows,cols,s.factor(M.extract(rows,cols).det())

def main():
 M=matrix([x,-y,0],a*x*y*z+z**3)
 rows,cols,D=minor(M,15)
 print('line+conic 15-minor rows/columns (0-based):',rows,cols)
 print('det:',D)
 roots=s.solve(D,a)
 for q in roots:
  r=M.subs(a,q).rank();print('candidate',q,'rank',r,'kernel',18-r)
 assert {q for q in roots if M.subs(a,q).rank()<15}=={s.Rational(3,4),s.Rational(-3,2)}
 assert M.subs(a,s.Rational(3,4)).rank()==9
 assert M.subs(a,s.Rational(-3,2)).rank()==13
 # The three coordinate-change directions give the matching upper rank bound15.
 for name,A,F in [('double',[x,y,-2*z],x*x*z),('triple',[x,-y,0],z**3)]:
  M0=matrix(A,F);r=M0.rank();assert r==15;print(name,'rank',r)
 # Triangle coefficient blocks: one group for each variable, plus off-diagonal monomials.
 for t,want in [((1,2,3),3),((0,2,3),6),((0,0,3),9),((2,1,1),4)]:
  B=s.Matrix([t[0]*y*z,t[1]*x*z,t[2]*x*y])
  eq=s.Poly(s.expand(B.dot(Q)),x,y,z).coeffs()+s.Poly(sum(s.diff(Q[i],X[i]) for i in range(3)),x,y,z).coeffs()
  N,_=s.linear_eq_to_matrix(eq,cs);assert 18-N.rank()==want
 print('semisimple certificates verified')
if __name__=='__main__':main()
