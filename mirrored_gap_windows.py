"""Exact mirrored-gap windows for strictly increasing integer coordinates."""
from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Mirror:
    """Zero-based starts of disjoint equal-width blocks."""
    left: int
    right: int
    width: int

@dataclass(frozen=True)
class Analysis:
    """Number of pairs and earliest witness (right start, then left start)."""
    count: int
    first: Mirror | None

def _checked(points: Iterable[int]) -> tuple[int, ...]:
    result = tuple(points)
    if any(type(x) is not int for x in result):
        raise TypeError('points must be Python integers')
    if any(a >= b for a,b in zip(result,result[1:])):
        raise ValueError('points must be in strictly increasing order')
    return result

def analyze(points: Iterable[int], width: int) -> Analysis:
    """Count all disjoint consecutive blocks with common inward pair sum."""
    if type(width) is not int or width < 1:
        raise ValueError('width must be a positive integer')
    xs = _checked(points)
    if len(xs) < 2*width:
        return Analysis(0,None)
    g = tuple(b-a for a,b in zip(xs,xs[1:]))
    history: dict[tuple[int,...],tuple[int,int]] = {}
    count = 0
    first = None
    for right in range(width,len(xs)-width+1):
        left = right-width
        key = g[left:left+width-1]
        if key in history:
            earliest, multiplicity = history[key]
            history[key] = (earliest,multiplicity+1)
        else:
            history[key] = (left,1)
        reverse = g[right:right+width-1][::-1]
        if reverse in history:
            earliest, multiplicity = history[reverse]
            count += multiplicity
            if first is None:
                first = Mirror(earliest,right,width)
    return Analysis(count,first)

def verify(points: Iterable[int], witness: Mirror) -> bool:
    """Validate by sums, independent of the gap-key implementation."""
    xs = _checked(points)
    if not isinstance(witness,Mirror):
        return False
    l,r,w = witness.left,witness.right,witness.width
    if any(type(i) is not int for i in (l,r,w)):
        return False
    if not (w >= 1 and 0 <= l and l+w <= r and r+w <= len(xs)):
        return False
    target = xs[l] + xs[r+w-1]
    return all(xs[l+i] + xs[r+w-1-i] == target for i in range(w))
