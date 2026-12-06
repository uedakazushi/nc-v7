#!/usr/bin/env python3
"""Primitive arrows of the classical degree-7 helix (forward convention)."""
G = ((0,0,0),(1,0,0),(0,1,0),(1,1,1),(1,1,0))
K = (2,2,1)  # -K_S in (a,b,-e) coordinates

def L(i):
    q,r = divmod(i,5)
    return tuple(x+q*y for x,y in zip(G[r],K))

def H(i,j):
    a,b,c = (y-x for x,y in zip(L(i),L(j)))
    return {(u,v) for u in range(a+1) for v in range(b+1) if u+v>=c}

def primitive(i,j):
    products = {(u+x,v+y) for k in range(i+1,j)
                for u,v in H(i,k) for x,y in H(k,j)}
    return len(H(i,j)-products)

# The classical 3-CY resolution with index 5 bounds primitive arrows by
# 0 < j-i < 5. The mathematical bound is independent of finite testing.
arrows = {(i,j): primitive(i,j) for i in range(5) for j in range(i+1,i+5)}
arrows = {ij:n for ij,n in arrows.items() if n}
assert arrows == {(0,1):2,(0,2):2,(1,3):1,(1,4):1,(2,3):1,(2,4):1,
                  (3,4):1,(3,5):1,(4,5):3}
rolled = {(i,j%5):n for (i,j),n in arrows.items()}
assert sum(rolled.values()) == 13
assert all(i!=j and (j,i) not in rolled for i,j in rolled)
# In a 3-CY helix the degree-two terms come from reverse arrows, with
# index shift 5. Disjointness guarantees no cross-degree cancellations.
for i in range(5):
    for j in range(i+1,i+5):
        assert not (rolled.get((i,j%5),0) and rolled.get((j%5,i),0))
print('dp7: 13 primitive arrows, no 2-cycles; classical Betti supports disjoint')
