"""Replay noisy GPIO traces and extract stable transitions."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def times(rows):
    if not rows or any(b[0] <= a[0] for a, b in zip(rows, rows[1:])):
        raise ValueError("expected strictly increasing timestamps")


def analyze(hold_ms, samples):
    positive(hold_ms)
    times(samples)
    stable = candidate = samples[0][1]
    changes = []
    for t, level in samples:
        if level not in (0, 1):
            raise ValueError("binary input required")
        if candidate != level:
            candidate, since = level, t
        if candidate != stable and t - since >= hold_ms:
            stable = candidate
            changes.append([t, stable])
    return dict(transitions=changes, final=stable)


EXAMPLE = {"hold_ms":5,"samples":[[0,0],[1,1],[2,0],[3,1],[8,1],[10,0],[16,0]]}


def self_test():
    result = analyze(**EXAMPLE)
    if result["transitions"] != [[8,1],[16,0]]:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"hold_ms":-1}})
    except ValueError:
        print("PASS: reference case and invalid input")
        return
    raise AssertionError("invalid input accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", nargs="?", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        try:
            data = json.loads(args.capture.read_text()) if args.capture else EXAMPLE
            print(json.dumps(analyze(**data), indent=2, allow_nan=False))
        except (ValueError, TypeError, OSError, ArithmeticError, IndexError, KeyError) as error:
            parser.error(str(error))
