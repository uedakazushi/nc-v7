#!/usr/bin/env python3
"""V7 line-bundle very strong collections: exact finite classification.

Pure Python 3; no external dependencies. Coordinates (a,b) mean O_X(a h+b f).
The mathematical proof that these thirteen differences are exhaustive is in
papers/sections/exceptional-collections.tex. This script exhausts that finite
problem, checks the complete fifteen-row certificate, and computes equivalences.
It does not claim formal verification or classify arbitrary vector bundles.
"""
from collections import deque
from math import comb
import argparse

K_INV = (2, 2)
D = frozenset({(-1, 2), (0, 1), (0, 2), (2, 0), (2, 1), (3, 0)}
              | {(1, b) for b in range(-2, 5)})
REP_I = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
REP_II = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (1, 3))
CERTIFICATE = (
 ((0,0),(-1,2),(0,1),(0,2),(1,2),(1,3)),
 ((0,0),(0,1),(0,2),(1,0),(1,1),(1,2)),
 ((0,0),(0,1),(0,2),(1,1),(1,2),(1,3)),
 ((0,0),(0,1),(0,2),(1,2),(1,3),(1,4)),
 ((0,0),(0,1),(1,-1),(1,0),(1,1),(2,1)),
 ((0,0),(0,1),(1,0),(0,2),(1,1),(1,2)),
 ((0,0),(0,1),(1,0),(1,1),(1,2),(2,1)),
 ((0,0),(0,1),(1,1),(1,2),(1,3),(2,1)),
 ((0,0),(0,1),(1,1),(1,2),(2,1),(1,3)),
 ((0,0),(1,-2),(1,-1),(1,0),(2,0),(2,1)),
 ((0,0),(1,-1),(0,1),(1,0),(1,1),(2,1)),
 ((0,0),(1,-1),(1,0),(1,1),(2,0),(2,1)),
 ((0,0),(1,-1),(1,0),(2,0),(2,1),(3,0)),
 ((0,0),(1,0),(1,1),(1,2),(2,0),(2,1)),
 ((0,0),(1,0),(1,1),(2,0),(1,2),(2,1)),
)

def sub(v, w):
    return v[0]-w[0], v[1]-w[1]

def add(v, w):
    return v[0]+w[0], v[1]+w[1]

def p2_cohomology(k):
    return (comb(k+2, 2) if k >= 0 else 0,
            0,
            comb(-k-1, 2) if k <= -3 else 0)

def cohomology(a, b):
    """Exact dimensions H^0,...,H^3 via the projective-bundle formula."""
    out = [0, 0, 0, 0]
    if a >= 0:
        for r in range(a+1):
            for i, value in enumerate(p2_cohomology(b+r)):
                out[i] += value
    elif a <= -2:
        for r in range(-a-1):
            for i, value in enumerate(p2_cohomology(b-1-r)):
                out[i+1] += value
    return tuple(out)

def acyclic(v):
    return not any(cohomology(*v))

def higher_zero(v):
    return not any(cohomology(*v)[1:])

def sequences(prefix=((0, 0),)):
    if len(prefix) == 6:
        yield prefix
        return
    for v in sorted(D):
        if all(sub(v, w) in D for w in prefix):
            yield from sequences(prefix+(v,))

def normalized(seq):
    return tuple(sub(v, seq[0]) for v in seq)

def rotation(seq):
    return normalized(seq[1:]+(add(seq[0], K_INV),))

def neighbours(seq, orthogonal=True):
    yield rotation(seq)
    if orthogonal:
        for i in range(5):
            d = sub(seq[i+1], seq[i])
            if acyclic(d) and acyclic((-d[0], -d[1])):
                yield normalized(seq[:i]+(seq[i+1],seq[i])+seq[i+2:])

def orbit(start, universe, orthogonal=True):
    seen, pending = {start}, deque([start])
    while pending:
        for seq in neighbours(pending.popleft(), orthogonal):
            assert seq in universe
            if seq not in seen:
                seen.add(seq)
                pending.append(seq)
    return seen

def all_orbits(universe, orthogonal):
    remaining = set(universe)
    result = []
    while remaining:
        component = orbit(min(remaining), universe, orthogonal)
        result.append(component)
        remaining -= component
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--table', action='store_true', help='print all normalized collections')
    args = parser.parse_args()
    # m=0 and m=1 are the only potentially nonautomatic conditions.
    # For m>=2 and d in D, each of +/-d+m*(2,2) has a>=1,b>=0.
    for d in D:
        assert acyclic((-d[0], -d[1]))
        assert higher_zero(d)
        assert higher_zero(add(d, K_INV))
        assert higher_zero(sub(K_INV, d))
        assert min(4-d[0],4+d[0]) >= 1
        assert min(4-d[1],4+d[1]) >= 0
    assert {d for d in D if (-d[0],-d[1]) in D} == {(1,-2),(-1,2)}
    result = tuple(sequences())
    assert result == CERTIFICATE
    universe = set(result)
    indices = {seq: i+1 for i, seq in enumerate(result)}
    rotations = all_orbits(universe, orthogonal=False)
    full = all_orbits(universe, orthogonal=True)
    assert sorted(map(len, rotations)) == [3, 6, 6]
    assert sorted(map(len, full)) == [3, 12]
    assert len(orbit(REP_I,universe)) == 12
    assert len(orbit(REP_II,universe)) == 3
    print('Thirteen permitted differences; fifteen normalized ordered collections.')
    print('Tensor + rotation orbit sizes:', sorted(map(len, rotations)))
    print('Tensor + rotation + orthogonal swaps orbit sizes:', sorted(map(len, full)))
    print('Rotation orbits (row numbers):',
          [sorted(indices[s] for s in o) for o in rotations])
    for label, rep in [('I',REP_I),('II',REP_II)]:
        gaps = [sub(rep[i+1],rep[i]) for i in range(5)]+[sub(K_INV,rep[-1])]
        print(label, 'adjacent Hom dimensions:', [cohomology(*d)[0] for d in gaps])
    # The half-anticanonical three-step periodicity of type II.
    for i in range(3):
        assert sub(REP_II[i+3],REP_II[i]) == (1,1)
    if args.table:
        for i, seq in enumerate(result, 1):
            print(i, seq, 'rotation ->', indices[rotation(seq)])

if __name__ == '__main__':
    main()
