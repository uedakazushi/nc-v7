"""Exact Cox-monomial data for the two line-bundle helices on V7.

A_ij = H^0(L_j-L_i), i <= j. Cox variable degrees (h,f) are
x_0,x_1,x_2: (0,1), u: (1,0), v: (1,-1).
The all-degree generation proof and the AS-Gorenstein input are in the paper;
this script verifies the finite monomial calculations and proves the Hilbert
inverse identity in every degree by a polynomial identity for the tail.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from math import comb
import sympy as sp

FOUNDATIONS = {
    "I": ((0,0),(0,1),(0,2),(1,0),(1,1),(1,2)),
    "II": ((0,0),(0,1),(0,2),(1,1),(1,2),(1,3)),
}
ZERO = (0,0,0,0,0)
X = tuple(tuple(int(i == j) for i in range(5)) for j in range(3))
U = (0,0,0,1,0)
V = (0,0,0,0,1)


def plus(a, b):
    return tuple(x+y for x,y in zip(a,b))


def line(kind, i):
    q, r = divmod(i, 6)
    a, b = FOUNDATIONS[kind][r]
    return (a+2*q, b+2*q)


def h0(a, b):
    if a < 0:
        return 0
    return sum(comb(b+r+2, 2) for r in range(a+1) if b+r >= 0)


@lru_cache(None)
def monomials(a, b):
    if a < 0:
        return frozenset()
    result = set()
    for v in range(a+1):
        degree = b+v
        if degree < 0:
            continue
        for x in range(degree+1):
            for y in range(degree-x+1):
                result.add((x,y,degree-x-y,a-v,v))
    assert len(result) == h0(a,b)
    return frozenset(result)


@lru_cache(None)
def hom_monomials(kind, i, j):
    if j < i:
        return frozenset()
    a,b = line(kind,i)
    c,d = line(kind,j)
    return monomials(c-a,d-b)


def hilbert(kind, i, j):
    return len(hom_monomials(kind,i,j))


@lru_cache(None)
def arrows(kind, i):
    """Each arrow is (source, target, Cox monomial)."""
    result = []
    def add(offset, labels):
        result.extend((i,i+offset,label) for label in labels)
    if kind == "II":
        r = i % 3
        if r in (0,1):
            add(1,X)
        if r == 2:
            add(1,(V,))
        if r in (1,2):
            add(2,(U,))
    else:
        r = i % 6
        if r in (0,1,3,4):
            add(1,X)
        if r in (0,1,2):
            add(3,(U,))
        if r in (1,2):
            add(2,(V,))
        if r == 5:
            add(1,(U,)+tuple(plus(V,x) for x in X))
    return tuple(result)


def indecomposable_monomials(kind,i,j):
    products = set()
    for k in range(i+1,j):
        products.update(plus(a,b) for a in hom_monomials(kind,i,k)
                        for b in hom_monomials(kind,k,j))
    return hom_monomials(kind,i,j) - products


@lru_cache(None)
def paths(kind,i,j):
    if i == j:
        return ((),)
    return tuple((arrow,)+tail for arrow in arrows(kind,i) if arrow[1] <= j
                 for tail in paths(kind,arrow[1],j))


def path_monomial(path):
    total = ZERO
    for arrow in path:
        total = plus(total,arrow[2])
    return total


def minimal_relation_count(kind,i,j):
    """Dimension of I/(rad I+I rad), using exact path identifications.

In each commutative-monomial fiber, lower relations connect paths with the
same first or last arrow. If its resulting graph has c components, the
fiber contributes c-1 independent minimal relations.
"""
    fibers = defaultdict(list)
    for path in paths(kind,i,j):
        fibers[path_monomial(path)].append(path)
    count = 0
    for fiber in fibers.values():
        parent = list(range(len(fiber)))
        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        def union(a,b):
            parent[find(a)] = find(b)
        first, last = {}, {}
        for k,path in enumerate(fiber):
            if not path:
                continue
            for table,edge in ((first,path[0]),(last,path[-1])):
                if edge in table:
                    union(k,table[edge])
                else:
                    table[edge] = k
        count += len({find(k) for k in range(len(fiber))})-1
    return count


def euler_row(kind,i):
    inverse = [1]
    for j in range(i+1,i+7):
        inverse.append(-sum(inverse[k-i]*hilbert(kind,k,j)
                            for k in range(i,j)))
    return inverse


def certify_hilbert_inverse(kind,i,row):
    for j in range(i,18):
        result = sum(c*hilbert(kind,i+d,j) for d,c in enumerate(row))
        assert result == int(j == i), (kind,i,j,result)
    # For j=6m+r with m>=3 every relevant divisor has a,b>=0.
    # h0(a,b)=binom(a+b+3,3)-binom(b+2,3), a cubic polynomial.
    m = sp.symbols("m")
    choose3 = lambda n: n*(n-1)*(n-2)/6
    for r in range(6):
        a0,b0 = FOUNDATIONS[kind][r]
        total = 0
        for d,c in enumerate(row):
            a1,b1 = line(kind,i+d)
            a,b = 2*m+a0-a1,2*m+b0-b1
            assert int(a.subs(m,3)) >= 0 and int(b.subs(m,3)) >= 0
            total += c*(choose3(a+b+3)-choose3(b+2))
        assert sp.expand(total) == 0, (kind,i,r,total)


def betti_rows(kind,i,row):
    """Use AS dimension4 and Gorenstein translation i->i+6."""
    beta = [[0]*7 for _ in range(5)]
    beta[0][0] = beta[4][6] = 1
    for _,j,_ in arrows(kind,i):
        beta[1][j-i] += 1
    for j in range(i,i+7):
        beta[3][j-i] = sum(a[1] == i+6 for a in arrows(kind,j))
    for d in range(7):
        beta[2][d] = row[d]-beta[0][d]+beta[1][d]+beta[3][d]-beta[4][d]
        assert beta[2][d] >= 0
    return beta


def verify():
    expected = {"I": (78,21,30), "II": (123,18,24)}
    for kind in FOUNDATIONS:
        rows = [euler_row(kind,i) for i in range(6)]
        all_betti = []
        for i,row in enumerate(rows):
            certify_hilbert_inverse(kind,i,row)
            # A finite independent check of the generators; the all-degree
            # monomial-peeling argument is supplied in the manuscript.
            for j in range(i+1,i+13):
                found = indecomposable_monomials(kind,i,j)
                claimed = frozenset(a[2] for a in arrows(kind,i) if a[1] == j)
                assert found == claimed, (kind,i,j,found,claimed)
            beta = betti_rows(kind,i,row)
            for d in range(1,7):
                assert minimal_relation_count(kind,i,i+d) == beta[2][d]
            all_betti.append(beta)
        dimension = sum(hilbert(kind,i,j) for i in range(6) for j in range(i,6))
        arrow_count = sum(len(arrows(kind,i)) for i in range(6))
        relation_count = sum(sum(beta[2]) for beta in all_betti)
        assert (dimension,arrow_count,relation_count) == expected[kind]
        print(kind, {"foundation_dimension":dimension,
                     "arrows_per_six":arrow_count,
                     "relations_per_six":relation_count})
        for i,beta in enumerate(all_betti):
            if kind == "II" and i >= 3:
                assert beta == all_betti[i-3]
                continue
            print("  vertex",i,"Betti rows",beta)
        pure = all(sum(beta[n][d] > 0 for n in range(5)) <= 1
                   for beta in all_betti for d in range(7))
        assert pure == (kind == "II")
        print("  one cohomological degree per ordered pair:",pure)


if __name__ == "__main__":
    verify()
