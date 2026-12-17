import itertools
import random
import unittest
from mirrored_gap_windows import Analysis, Mirror, analyze, verify

def direct(xs,w):
    out = []
    for r in range(w,len(xs)-w+1):
        for l in range(r-w+1):
            if len({xs[l+i]+xs[r+w-1-i] for i in range(w)})==1:
                out.append(Mirror(l,r,w))
    return Analysis(len(out),out[0] if out else None)

class SearchTest(unittest.TestCase):
    def test_exhaustive(self):
        for k in range(9):
            for xs in itertools.combinations(range(8),k):
                for w in range(1,7):
                    self.assertEqual(analyze(xs,w),direct(xs,w))

    def test_random_and_bigint(self):
        rng=random.Random(253)
        for _ in range(1400):
            xs=sorted(rng.sample(range(-75,75),rng.randrange(40)))
            z=rng.randrange(1,8)
            xs=[x * (10**95+71) for x in xs]
            r=analyze(iter(xs),z)
            self.assertEqual(r,direct(xs,z))
            if r.first:
                self.assertTrue(verify(xs,r.first))

    def test_orientation_trap(self):
        xs=list(itertools.accumulate([0]+[6,12,18]*50))
        self.assertFalse(analyze(xs,3).count)
        self.assertGreater(analyze(xs,2).count,0)

    def test_touching_blocks(self):
        self.assertEqual(analyze([1,2,4,5],2).first,Mirror(0,2,2))
        self.assertEqual(analyze([1,2,3],2),Analysis(0,None))
        self.assertFalse(verify([1,2,3],Mirror(0,1,2)))

    def test_contract(self):
        for w in (-1,0,True,2.5):
            with self.assertRaises(ValueError):
                analyze([1,2,3],w)
        for xs in ([1,1,2],[1,0,2]):
            with self.assertRaises(ValueError):
                analyze(xs,1)
        with self.assertRaises(TypeError):
            analyze([0,True,2],1)
        self.assertFalse(verify([0,1],Mirror(False,1,1)))
        self.assertFalse(verify([0,1],(-1,1,1)))

if __name__=='__main__':
    unittest.main()
