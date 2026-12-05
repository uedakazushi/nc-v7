#!/usr/bin/env python3
"""Exact finite checks for the degree-seven surface and its finite pair.

No bounded search is used for the infinitely many anticanonical twists:
the relevant inequalities are affine in m with positive slope, so their
minimum on m >= 1 is attained at m = 1. The manuscript supplies the
cohomology, Orlov fullness, formality and algebraization arguments.
"""
from fractions import Fraction

# (A,B,r) denotes O_S(A*a+B*b-r*e).
G = ((0,0,0),(1,0,0),(0,1,0),(1,1,1),(1,1,0))
D = ((0,0,0),(1,1,1),(2,2,2),(2,2,1),(3,3,2),(4,4,3))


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
    print('Five-term collection: Gamma dimension 23')
    print('All anticanonical twist inequalities proved by affine minima')
    print('Mixed Hom matrix:',mixed)
    print('Bimodule dimension 406; triangular algebra dimension 552')
    print('Anticanonical Hilbert polynomial: 1 + 7*n*(n+1)/2')


if __name__=='__main__':
    main()
