"""Finite algebraic multiplication base for the selected Type II foundation.

The construction is exact over Q. It supplies all 8,268 multiplication
coordinates and the 13,698 associativity equations as sparse quadratic
polynomials, and chooses 1,504 coordinate equations transverse to the
change-of-basis orbit. Equations are generated on demand, not archived.

A coordinate key is (i,j,k,a,b,c): the coefficient of monomial c in
m_{ijk}(monomial a, monomial b). All monomials are sorted lexicographically.
The classical value is 1 exactly when a+b=c. Slice coordinates are the
remaining coefficients after fixing pivot coordinates to classical values.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
import argparse
import json
import sympy as sp
from helix_algebra import hom_monomials, plus

VERTICES = range(6)
HOM = {(i,j): tuple(sorted(hom_monomials('II', i, j)))
       for i,j in combinations(VERTICES,2)}
POS = {key: {m:a for a,m in enumerate(basis)} for key,basis in HOM.items()}
C1 = tuple((i,j,a,c) for (i,j),basis in HOM.items()
           for a in range(len(basis)) for c in range(len(basis)))
C1_POS = {key:n for n,key in enumerate(C1)}
C2 = tuple((i,j,k,a,b,c) for i,j,k in combinations(VERTICES,3)
           for a in range(len(HOM[i,j])) for b in range(len(HOM[j,k]))
           for c in range(len(HOM[i,k])))
C2_POS = {key:n for n,key in enumerate(C2)}


def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b))


def weight1(key):
    i,j,a,c = key
    return subtract(HOM[i,j][c], HOM[i,j][a])


def weight2(key):
    i,j,k,a,b,c = key
    return subtract(HOM[i,k][c], plus(HOM[i,j][a], HOM[j,k][b]))


def classical(n):
    i,j,k,a,b,c = C2[n]
    return int(plus(HOM[i,j][a],HOM[j,k][b]) == HOM[i,k][c])


def differential_row(key):
    """d f(a,b)=a f(b)-f(ab)+f(a)b, as a sparse C1 coefficient row."""
    i,j,k,a,b,c = key
    x,y,z = HOM[i,j][a], HOM[j,k][b], HOM[i,k][c]
    row = defaultdict(int)
    zy = POS[i,j].get(subtract(z,y))
    if zy is not None:
        row[C1_POS[i,j,a,zy]] += 1
    zx = POS[j,k].get(subtract(z,x))
    if zx is not None:
        row[C1_POS[j,k,b,zx]] += 1
    xy = POS[i,k][plus(x,y)]
    row[C1_POS[i,k,xy,c]] -= 1
    return {column:value for column,value in row.items() if value}


@lru_cache(None)
def slice_pivots():
    """Pick coordinate projections restricting isomorphically on im d1.

The Cox monomial weight separates the rational row reduction into small
blocks. Pivot columns of d1^t are pivot rows of d1. Their corresponding
multiplication coefficients are fixed to their classical values.
"""
    columns_by_weight = defaultdict(list)
    rows_by_weight = defaultdict(list)
    for n,key in enumerate(C1):
        columns_by_weight[weight1(key)].append(n)
    for n,key in enumerate(C2):
        rows_by_weight[weight2(key)].append(n)
    result = []
    for weight,columns in sorted(columns_by_weight.items()):
        rows = rows_by_weight[weight]
        column_number = {old:new for new,old in enumerate(columns)}
        entries = {}
        for r,oldrow in enumerate(rows):
            for oldcolumn,value in differential_row(C2[oldrow]).items():
                assert oldcolumn in column_number
                entries[column_number[oldcolumn],r] = value
        transpose = sp.MutableSparseMatrix(len(columns),len(rows),entries)
        _,pivots = transpose.rref()
        result.extend(rows[p] for p in pivots)
    return tuple(sorted(result))


def associativity_equations():
    """Yield (label, sparse polynomial) in the raw multiplication variables.

A polynomial is {(coordinate1,coordinate2): integer coefficient}; each
pair is sorted because the coefficient base is commutative. No quotient
by gauge is implicit here. The slice fixes pivot coordinates to mu0.
"""
    for i,j,k,l in combinations(VERTICES,4):
        for a,b,c,d in product(range(len(HOM[i,j])),range(len(HOM[j,k])),
                               range(len(HOM[k,l])),range(len(HOM[i,l]))):
            polynomial = defaultdict(int)
            for r in range(len(HOM[i,k])):
                p = C2_POS[i,j,k,a,b,r]
                q = C2_POS[i,k,l,r,c,d]
                polynomial[tuple(sorted((p,q)))] += 1
            for s in range(len(HOM[j,l])):
                p = C2_POS[j,k,l,b,c,s]
                q = C2_POS[i,j,l,a,s,d]
                polynomial[tuple(sorted((p,q)))] -= 1
            yield (i,j,k,l,a,b,c,d), {
                pair:value for pair,value in polynomial.items() if value}


def verify():
    assert len(C1) == 1521
    assert len(C2) == 8268
    pivots = slice_pivots()
    assert len(pivots) == 1504
    assert len(set(pivots)) == len(pivots)
    count = 0
    mu = [classical(n) for n in range(len(C2))]
    for _,equation in associativity_equations():
        assert sum(value*mu[p]*mu[q] for (p,q),value in equation.items()) == 0
        count += 1
    assert count == 13698
    print('Type II finite algebraic slice:')
    print('  corner dimension:', sum(len(v) for v in HOM.values())+6)
    print('  relative C1,C2,C3:', len(C1),len(C2),count)
    print('  exact rank d1:', len(pivots))
    print('  ambient slice coordinates:', len(C2)-len(pivots))
    print('  classical multiplication satisfies every associativity equation')
    print('  tangent dimension36 follows from HH2 and the manuscript;')
    print('  no numerical irreducible decomposition is claimed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--equations',action='store_true',
                        help='stream full raw equations and slice constraints as JSON lines')
    args = parser.parse_args()
    if args.equations:
        print(json.dumps({'coordinates':C2,'fixed':[
            [n,classical(n)] for n in slice_pivots()]}))
        for label,polynomial in associativity_equations():
            print(json.dumps({'label':label,'terms':[
                [p,q,value] for (p,q),value in polynomial.items()]}))
    else:
        verify()
