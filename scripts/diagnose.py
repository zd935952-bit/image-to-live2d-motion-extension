"""Local 2D measurements. No model, image decoder or renderer required."""
import argparse
import json
from math import atan2, degrees, hypot, isfinite


def point(p):
    x, y = p
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v) for v in (x, y)):
        raise ValueError('expected finite XY pair')
    return x, y


def reach(elbow, target, limit):
    """Nearest wrist in a disk, not a fixed-length IK solver."""
    ex, ey = point(elbow)
    tx, ty = point(target)
    if not isfinite(limit) or limit <= 0:
        raise ValueError('expected positive projected limit')
    x, y = tx-ex, ty-ey
    d = hypot(x, y)
    if not d:
        return dict(wrist=[ex, ey], angle_deg=None, residual=0, degenerate=True)
    k = min(1, limit/d)
    return dict(wrist=[ex+k*x, ey+k*y], angle_deg=degrees(atan2(y, x)),
                residual=max(0, d-limit), degenerate=False)


def register(root, knuckle, tip, wrist, joint, contact):
    """Map art to pose via two anchors and evaluate an independent third."""
    a, b, c, w, j, t = (complex(*point(p)) for p in (root, knuckle, tip, wrist, joint, contact))
    if abs(b-a) < 1e-9 or abs(j-w) < 1e-9:
        raise ValueError('coincident anchors: choose another landmark')
    z = (j-w)/(b-a)
    pred = w + z*(c-a)
    return dict(scale=abs(z), angle_deg=degrees(atan2(z.imag, z.real)),
                tip=[pred.real, pred.imag], residual=abs(pred-t))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='mode', required=True)
    arm = sub.add_parser('reach')
    for key in ('elbow', 'target'):
        arm.add_argument('--'+key, nargs=2, type=float, required=True)
    arm.add_argument('--limit', type=float, required=True)
    hand = sub.add_parser('register')
    for key in ('root','knuckle','tip','wrist','joint','contact'):
        hand.add_argument('--'+key, nargs=2, type=float, required=True)
    args = vars(parser.parse_args())
    fn = {'reach': reach, 'register': register}[args.pop('mode')]
    try:
        print(json.dumps(fn(**args), allow_nan=False))
    except (ValueError, OverflowError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
