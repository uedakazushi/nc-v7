#!/usr/bin/env python3
"""Exact finite checks for the degree-seven surface and its finite pair.

No bounded search is used for the infinitely many anticanonical twists:
the relevant inequalities are affine in m with positive slope, so their
minimum on m >= 1 is attained at m = 1. The manuscript supplies the
cohomology, Orlov fullness, formality and algebraization arguments.

The ambient orbit check also records the four low-degree higher Hom
groups and the finite boundaries n=2,3. The argument for all n>=3 is in
papers/nc-v7.tex, "通常の tails と有限変形圏の同定", the proposition
"八変数中央拡大の ambient 圏"; it is not replaced by a bounded search.
"""
from fractions import Fraction
from math import comb

# (A,B,r) denotes O_S(A*a+B*b-r*e).
G = ((0,0,0),(1,0,0),(0,1,0),(1,1,1),(1,1,0))
D = ((0,0,0),(1,1,1),(2,2,2),(2,2,1),(3,3,2),(4,4,3))

# Ambient type-II collection O_X(a*h+b*f); T is tensoring by O_X(h+f)
# on the classical fibre, and V=O_X(3*h+2*f).
AMBIENT_COLLECTION = ((0,0),(0,1),(0,2),(1,1),(1,2),(1,3))
AMBIENT_V = (3,2)


def difference(x,y):
    return tuple(a-b for a,b in zip(x,y))


def h0_jet(A,B,r):
    """Cohomology formula only under its proved hypotheses."""
    assert A >= 0 and B >= 0
    assert r >= -1
    if r >= 0:
        assert min(A,B) >= r-1
    return (A+1)*(B+1)-r*(r+1)//2


def gamma_matrix():
    result=[]
    for i,x in enumerate(G):
        row=[]
        for j,y in enumerate(G):
            if i>j:
                row.append(0)
            elif (i,j)==(1,2):
                # O(b-a) is acyclic by Kunneth.
                row.append(0)
            else:
                row.append(h0_jet(*difference(y,x)))
        result.append(row)
    return result


def verify_all_anticanonical_twists():
    for x in G:
        for y in G:
            a,b,c=difference(y,x)
            # A=2m+a, B=2m+b, r=m+c, m>=1.
            assert 2+a >= 0 and 2+b >= 0 and 1+c >= 0
            # A-r+1=m+a-c+1, similarly for B; both slopes are +1.
            assert 2+a-c >= 0 and 2+b-c >= 0


def mixed_matrix():
    result=[]
    for x in D:
        row=[]
        for y in G:
            a,b,r=difference(y,x)
            row.append(h0_jet(4+a,4+b,2+r))
        result.append(row)
    return result


def p2_line_cohomology(d):
    """Exact (h^0,h^1,h^2) of O_{P^2}(d)."""
    if d >= 0:
        return ((d+1)*(d+2)//2,0,0)
    if d <= -3:
        return (0,0,(-d-1)*(-d-2)//2)
    return (0,0,0)


def ambient_line_cohomology(a,b):
    """Exact (h^0,...,h^3) of O_X(a*h+b*f), via the P^1 bundle.

    For a>=0, q_* is the sum of O_{P^2}(b+j), 0<=j<=a.
    For a=-1, both direct images vanish.
    For a<=-2, only R^1 q_* survives, with summands
    O_{P^2}(b-1-j), 0<=j<=-a-2, by relative Serre duality.
    In either nonzero case the Leray spectral sequence has one row.
    """
    result=[0,0,0,0]
    if a == -1:
        return tuple(result)
    degrees=range(b,b+a+1) if a >= 0 else range(b-1,b+a,-1)
    offset=0 if a >= 0 else 1
    for d in degrees:
        for q,dimension in enumerate(p2_line_cohomology(d)):
            result[q+offset] += dimension
    return tuple(result)


def verify_ambient_orbit_cohomology():
    """Finite certificate for RHom(V,T^n L_i), including its boundary."""
    table={}
    for n in (0,1,2,3):
        table[n]=tuple(ambient_line_cohomology(a+n-AMBIENT_V[0],
                                             b+n-AMBIENT_V[1])
                       for a,b in AMBIENT_COLLECTION)
    exceptions=tuple((n,i,q,dimension)
                     for n in (0,1,2,3)
                     for i,cohomology in enumerate(table[n])
                     for q,dimension in enumerate(cohomology)
                     if q > 0 and dimension)
    assert exceptions == ((0,0,3,4),(0,1,3,1),(0,5,1,1),(1,2,1,1))
    assert all(cohomology[0] == 0
               for n in (0,1) for cohomology in table[n])
    assert tuple(c[0] for c in table[2]) == (0,0,0,3,6,10)
    assert tuple(c[0] for c in table[3]) == (3,6,10,16,25,36)
    assert all(c[1:] == (0,0,0) for n in (2,3) for c in table[n])

    # n=2 is the only boundary with negative h-coefficient; its a=-1
    # corners are acyclic. For n>=3, both a(n),b(n) have slope +1.
    # These exact minima certify the hypotheses used in the manuscript's
    # general argument; no finite range of n is used to infer vanishing.
    minima=tuple((a+3-AMBIENT_V[0],b+3-AMBIENT_V[1])
                 for a,b in AMBIENT_COLLECTION)
    assert minima == ((0,1),(0,2),(0,3),(1,2),(1,3),(1,4))
    assert all(a >= 0 and b >= 0 for a,b in minima)
    return exceptions,tuple(c[0] for c in table[2]),tuple(c[0] for c in table[3])


def verify_blowdown_window():
    """Classical cohomology certificate for the mutated Orlov window.

    C0=[O(h)]-[O(f)] and C1=[O(h+f)]-[O(2f)] in K0(X).
    The actual mutation and its relative lifting are proved in the paper.
    """
    window = (
        {(1,0):1,(0,1):-1},
        {(1,1):1,(0,2):-1},
        *({(i,2):1} for i in range(4)),
    )
    def euler(a,b):
        return sum((-1)**q*h for q,h in
                   enumerate(ambient_line_cohomology(a,b)))
    gram = [[sum(c*d*euler(y[0]-x[0],y[1]-x[1])
                 for x,c in u.items() for y,d in v.items())
             for v in window] for u in window]
    assert gram == [[1,2,-3,-3,-3,-3],[0,1,-1,-1,-1,-1],
                    [0,0,1,4,10,20],[0,0,0,1,4,10],
                    [0,0,0,0,1,4],[0,0,0,0,0,1]]
    for i in range(4):
        for j in range(4):
            expected=(comb(j-i+3,3),0,0,0) if j>=i else (0,0,0,0)
            assert ambient_line_cohomology(j-i,0) == expected
    assert sum(sum(row[2:]) for row in gram[2:]) == 56
    # Cartier self-intersection: RHom(C0,C1)=H*(O_E(1)) + H*(O_E)[-1].
    assert p2_line_cohomology(1) == (3,0,0)
    assert p2_line_cohomology(0) == (1,0,0)
    assert p2_line_cohomology(-1) == p2_line_cohomology(-2) == (0,0,0)
    return gram


def main():
    gamma=gamma_matrix()
    assert gamma == [[1,2,2,3,4],[0,1,0,1,2],[0,0,1,1,2],
                     [0,0,0,1,1],[0,0,0,0,1]]
    verify_all_anticanonical_twists()
    mixed=mixed_matrix()
    assert mixed == [[22,27,27,30,33],[15,19,19,22,24],[9,12,12,15,16],
                     [8,11,11,13,15],[4,6,6,8,9],[1,2,2,4,4]]
    assert sum(map(sum,gamma)) == 23
    assert sum(map(sum,mixed)) == 406
    assert 123+sum(map(sum,gamma))+sum(map(sum,mixed)) == 552
    # (2n+1)^2 - n(n+1)/2 = 7n(n+1)/2 + 1, coefficientwise.
    coefficients=(Fraction(4)-Fraction(1,2),Fraction(4)-Fraction(1,2),Fraction(1))
    assert coefficients == (Fraction(7,2),Fraction(7,2),Fraction(1))
    exceptions,boundary2,boundary3=verify_ambient_orbit_cohomology()
    blowdown_gram=verify_blowdown_window()
    print('Five-term collection: Gamma dimension 23')
    print('All anticanonical twist inequalities proved by affine minima')
    print('Mixed Hom matrix:',mixed)
    print('Bimodule dimension 406; triangular algebra dimension 552')
    print('Anticanonical Hilbert polynomial: 1 + 7*n*(n+1)/2')
    print('Ambient higher Hom exceptions (n,i,q,dimension):',exceptions)
    print('Ambient H0 boundary n=2:',boundary2,'; n=3:',boundary3)
    print('Higher Hom vanishes at n=2,3; affine minima for n>=3 checked')
    print('General ambient vanishing argument: papers/nc-v7.tex, tails comparison')
    print('Mutated Orlov Euler matrix:',blowdown_gram)
    print('P3 block: rank 56; strong window and residual Ext dimensions 3/1 checked')


if __name__=='__main__':
    main()
