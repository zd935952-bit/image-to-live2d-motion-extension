import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.diagnose import reach, register


class Geometry(unittest.TestCase):
    def test_target_outside(self):
        r = reach((2,3),(8,11),5)
        self.assertEqual((r['wrist'], r['residual']), ([5,7],5))

    def test_zero_direction(self):
        self.assertIsNone(reach((0,0),(0,0),1)['angle_deg'])

    def test_inside(self):
        self.assertEqual(reach((0,0),(-1,1),2)['wrist'], [-1,1])

    def test_joint_alignment_does_not_guarantee_contact(self):
        r = register((1,1),(3,1),(4,2),(7,8),(7,12),(5,15))
        self.assertEqual((r['angle_deg'],r['scale'],r['tip'],r['residual']), (90,2,[5,14],1))

    def test_bad_inputs(self):
        for pair in ((0,0), (float('nan'),2)):
            with self.assertRaises(ValueError):
                register((0,0),pair,(3,4),(2,3),(4,5),(5,6))
        with self.assertRaises(ValueError):
            reach((0,0),(1,1),-1)
