# Mirrored Gap Windows

Count disjoint pairs of equal-width consecutive blocks of strictly increasing
integer coordinates such that pairing the left block forward with the right
block backward gives the same sum at every position. The first certificate
uses the least right start and then the least left start.

    >>> from mirrored_gap_windows import analyze, verify
    >>> points = [0, 3, 5, 8, 10, 13]
    >>> result = analyze(points, 3)
    >>> result.count
    1
    >>> result.first
    Mirror(left=0, right=3, width=3)
    >>> verify(points, result.first)
    True

For m points and width w, consecutive gaps give exact tuple keys. Left blocks
enter the index only when disjoint from the current right block. Time and
storage are O(mw) in the usual hash table model, counting each tuple operation
by its length. All arithmetic is exact Python integer arithmetic. The
independent checker uses sums rather than matching gap keys.

Requires Python 3.10+ and no runtime dependencies. Run tests with
`python3 -m unittest`, and examples with `python3 -m doctest README.md`.
