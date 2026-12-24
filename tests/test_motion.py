import io
from pathlib import Path
import unittest
from scripts.check_motion import check


SAMPLE = (Path(__file__).resolve().parents[1] / 'examples/transfer.csv').read_text(encoding='utf-8')


class MotionTest(unittest.TestCase):
    def test_round_trip(self):
        self.assertEqual(check(io.StringIO(SAMPLE)), ([0.8, 2.3], 0))

    def test_reject_bad_samples(self):
        for before, after in [('0.7,12,52,0,1', '0.7,12,52,0,0'),
                              ('2.3,12,52,0,1', '2.3,12,52,0,0'),
                              ('0.8,', '0.7,'), ('1.5,20', '1.5,nan'),
                              ('3,10,60', '3,15,60'), ('held', 'bad'),
                              ('0.7,12', '0.7,12,2'), ('0,10,60,0', '0,10,60,1'),
                              (',1,1', ',0,1')]:
            with self.subTest(before=before), self.assertRaises(ValueError):
                check(io.StringIO(SAMPLE.replace(before, after)))

    def test_tolerance(self):
        text = SAMPLE.replace('3,10,60', '3,13,64')
        self.assertEqual(check(io.StringIO(text), 5)[1], 5)
        for limit in (4.99, -1, float('nan')):
            with self.assertRaises(ValueError):
                check(io.StringIO(text), limit)
