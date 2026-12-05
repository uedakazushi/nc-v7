import sympy as s
from itertools import combinations_with_replacement
x,y,z=s.symbols('x y z'); X=s.Matrix([x,y,z]); w=s.symbols('w')
mon=lambda n:[x**i*y**j*z**(n-i-j) for i in range(n+1) for j in range(n-i+1)]
grad=lambda f:s.Matrix([s.diff(f,t) for t in X])
curl=lambda a:s.Matrix([s.diff(a[2],y)-s.diff(a[1],z),s.diff(a[0],z)-s.diff(a[2],x),s.diff(a[1],x)-s.diff(a[0],y)])
def pieces(alpha):
 return [s.Matrix([sum(c*x**i*y**j*z**k for (i,j,k),c in s.Poly(v,x,y,z).terms() if i+j+k==d) for v in alpha]) for d in (1,2,3)]
def rational(L,C,d):
 return s.expand(L).subs(w,1)*grad(C.subs(w,1))-d*C.subs(w,1)*grad(L.subs(w,1))
def logform(fs,rs):
 out=s.zeros(3,1)
 for i,(f,r) in enumerate(zip(fs,rs)):
  out+=r*s.prod(fs[j] for j in range(len(fs)) if j!=i)*grad(f)
 return out.applyfunc(lambda u:s.expand(u.subs(w,1)))
B=[]
for i in range(3):
 v=s.eye(3)[:,i]; B.append(v.cross(X))
for m in mon(3):B.append(grad(m))
for i in range(3):
 for j in range(3):
  if i==j:continue
  A=s.zeros(3,1); A[i]=X[j]; B.append(A.cross(X))
for i in [0,1]:
 A=s.zeros(3,1);A[i]=X[i];A[2]=-z;B.append(A.cross(X))
raw=[]
for i in range(3):
 for m in mon(2):
  Q=s.zeros(3,1);Q[i]=m;raw.append(Q)
D=s.Matrix([[s.diff(Q[i],X[i]) for i in range(3)] for Q in raw])
div=[sum(s.diff(Q[i],X[i]) for i in range(3)) for Q in raw]
DM=s.Matrix([[s.expand(e).coeff(t) for e in div] for t in X])
for v in DM.nullspace():
 Q=sum((v[j]*raw[j] for j in range(18)),s.zeros(3,1));B.append(Q.cross(X))
assert len(B)==36
mons=mon(2)+mon(3)+mon(4)
def tang(alpha):
 alpha=alpha.applyfunc(s.expand);J=s.expand(alpha.dot(curl(alpha)));assert J==0,J
 a1,a2,a3=pieces(alpha)
 assert s.expand(a1.dot(X))==0
 assert s.expand(a3.dot(X))==0
 M=s.Matrix([[s.Poly(s.expand(b.dot(curl(alpha))+alpha.dot(curl(b))),x,y,z).coeff_monomial(m) for b in B] for m in mons])
 r=M.rank();return 36-r,r
q1=x*x+2*x*y+3*x*z+5*y*y+7*y*z+11*z*z
q2=2*x*x+3*x*y+5*x*z+7*y*y+11*y*z+13*z*z
q3=3*x*x+5*x*y+7*x*z+11*y*y+13*y*z+17*z*z
c3=x**3+2*y**3+3*z**3+5*x*x*y+7*x*x*z+11*x*y*y+13*y*y*z+17*x*z*z+19*y*z*z+23*x*y*z
beta=s.Matrix([-y,x,0])
pq1=x*x+2*x*y+3*y*y+x*z
pq2=5*x*x+7*x*y+11*y*y+y*z
samples={
'R22':rational(w*x+q1,w*y+q2,1),
'Srad': beta + x*grad(pq2)-pq2*grad(x)+pq1*grad(y)-y*grad(pq1)+pq1*grad(pq2)-pq2*grad(pq1)+(x*x+2*x*y+5*y*y)*beta,
'L4pair':logform([x,y,w+z,w+2*x+3*y+4*z],[1,-1,3,-3]),
'multiplier':(1+2*x+3*y+5*z+q1)*beta,
'R13A':rational(x,w*q1+c3,3),
'R13B':rational(w,c3,3),
'Scenter':s.Matrix([q1,q2,q3]).cross(X),
'L4triple':logform([x,y,z,w+x+2*y+3*z],[1,2,4,-7]),
'L112triple':logform([x,y,w*z+q1],[1,3,-2]),
'L112sing':logform([x,w+z,q1],[1,3,-2]),
'E':s.Matrix([2*y*y-x*z-y*z*z, -3*x*y+2*x*z*z,3*x*x-x*y*z])
}
# E formula: A_x=2y²-xz-y z², A_y=2x z²-3xy, A_z=3x²-xyz
if __name__=='__main__':
 expected={'R22':15,'Srad':13,'L4pair':12,'multiplier':12,'R13A':17,
           'R13B':13,'Scenter':18,'L4triple':12,'L112triple':14,
           'L112sing':12,'E':11}
 for name,alpha in samples.items():
  dimension,rank=tang(alpha)
  assert dimension==expected[name],(name,dimension,expected[name])
  print(name, (dimension,rank),flush=True)
