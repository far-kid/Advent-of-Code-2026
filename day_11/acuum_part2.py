import re
from pathlib import Path

INF = 10**30
LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(lines):
    prog = []
    for line in lines:
        if not line.strip():
            continue
        m = LINE.fullmatch(line.strip())
        add, sub, op, y = m.groups()
        kind, x = ("add", int(add)) if add is not None else ("sub", int(sub))
        prog.append((kind, x, op, int(y) if y is not None else None))
    return prog


def normalize(pieces):
    """Turn overlapping weighted intervals into disjoint ones (piecewise-constant density)."""
    events = {}
    for lo, hi, w in pieces:
        if lo > hi:
            continue
        events[lo] = events.get(lo, 0) + w
        events[hi + 1] = events.get(hi + 1, 0) - w
    out, cur, prev = [], 0, None
    for p in sorted(events):
        if prev is not None and cur != 0:
            if out and out[-1][1] == prev - 1 and out[-1][2] == cur:
                out[-1][1] = p - 1          # merge equal neighbours
            else:
                out.append([prev, p - 1, cur])
        cur += events[p]
        prev = p
    return out


def solve(prog, target=2026):
    # density[v] = number of starting location IDs whose accumulator is v right now
    dens = [[-INF, INF, 1]]
    for kind, x, op, y in prog:
        new = []
        for lo, hi, w in dens:
            if op is None:
                parts = [(lo, hi, True)]
            elif op == "<":
                parts = [(lo, min(hi, y - 1), True), (max(lo, y), hi, False)]
            else:
                parts = [(max(lo, y + 1), hi, True), (lo, min(hi, y), False)]
            for a, b, run in parts:
                if a > b:
                    continue
                if not run:
                    new.append((a, b, w))
                elif kind == "add":
                    new.append((a + x, b + x, w))
                else:
                    new.append((x - b, x - a, w))
        dens = normalize(new)
    return sum(w for lo, hi, w in dens if lo <= target <= hi)


EXAMPLE = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

if __name__ == "__main__":
    assert solve(parse(EXAMPLE.splitlines())) == 40
    lines = Path("input.txt").read_text().splitlines()
    print(solve(parse(lines)))