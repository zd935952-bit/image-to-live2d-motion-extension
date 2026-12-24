"""Check one complete pick-up and return, not pixel visibility or pose quality."""
import argparse
import csv
import math
import sys


def check(stream, tolerance=1.0):
    if not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError('invalid tolerance')
    rows = csv.DictReader(stream, strict=True)
    if rows.fieldnames != ['t', 'x', 'y', 'held', 'hidden']:
        raise ValueError('expected t,x,y,held,hidden')
    first = previous = None
    changes = []
    for number, row in enumerate(rows, 2):
        if None in row or None in row.values():
            raise ValueError(f'row {number}: missing or extra field')
        t, x, y = (float(row[k]) for k in ('t', 'x', 'y'))
        if not all(map(math.isfinite, (t, x, y))) or t < 0:
            raise ValueError(f'row {number}: invalid time or coordinate')
        if any(row[k] not in ('0', '1') for k in ('held', 'hidden')):
            raise ValueError(f'row {number}: flags must be 0 or 1')
        held, hidden = row['held'] == '1', row['hidden'] == '1'
        if previous is None:
            if held:
                raise ValueError('must start empty-handed')
            first = (x, y)
        else:
            if t <= previous[0]:
                raise ValueError(f'row {number}: time must increase')
            if held != previous[1]:
                if not (hidden and previous[2]):
                    raise ValueError(f't={t}: switch not hidden on both samples')
                changes.append(t)
        previous = (t, held, hidden)
    if len(changes) != 2:
        raise ValueError('expected exactly one pick-up and one return')
    error = math.dist(first, (x, y))
    if error > tolerance:
        raise ValueError(f'wrist residual {error:g} exceeds {tolerance:g}')
    return changes, error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    parser.add_argument('--tolerance', type=float, default=1.0)
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding='utf-8-sig', newline='') as stream:
            changes, error = check(stream, args.tolerance)
    except (OSError, ValueError, csv.Error) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    print(f'PASS: pickup={changes[0]:g}s return={changes[1]:g}s residual={error:g}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
