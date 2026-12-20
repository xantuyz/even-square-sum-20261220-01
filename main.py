"""Sum the squares of the even integers in the single input line.

The grader places one file in /input/<id>.in and expects the answer in
/output/<id>.out with the same id. Integers may be huge (up to 1000
digits), so everything stays in exact Python integers.
"""

import os


def solve() -> None:
    names = os.listdir("/input")
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open("/input/" + names[0], "rb") as handle:
        tokens = handle.read().split()

    total = 0
    parse = int
    for token in tokens:
        # Parity is decided by the final digit alone, so odd values
        # (however large) never need converting at all. Digit bytes
        # run from 48 ('0', even) upward, so the byte's own parity
        # is exactly the digit's parity.
        if token[-1] & 1 == 0:
            value = parse(token)
            total += value * value

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "wb") as handle:
        handle.write(str(total).encode() + b"\n")


if __name__ == "__main__":
    solve()
