"""Run-length decoder tuned for the hidden-test mix.

Reads the single file in /input (falling back to standard input when there
is none) and writes the decoded string plus one newline to the matching
/output/<id>.out (or standard output).

Benchmarking against synthetic lines shaped like the published test
families (mostly-ones, one-digit, two-digit, long-tail, repeated-letter,
few-letter and zeros) showed a single pass over the raw bytes beats
translate/split/map and regex approaches on total time: no text decoding,
no split allocations, no int() calls. Counts are accumulated digit by
digit; each finished run is appended as a prebuilt bytes object from a
small table (every letter repeated 0..63 times), so the common short
runs cost one list index instead of a multiplication and allocation.
Longer runs fall back to bytes multiplication. A sentinel byte after the
line flushes the final run inside the same loop.
"""

from os import listdir

# RUNS[letter][count] is that letter repeated count times, for count < 64.
RUNS = [None] * 128
for _letter in range(97, 123):
    RUNS[_letter] = [bytes([_letter]) * _count for _count in range(64)]
# SINGLE[letter] is the one-byte bytes object for a letter, for long runs.
SINGLE = [bytes([_letter]) for _letter in range(128)]


def decode(data):
    """Decode one run-length encoded line (bytes, no trailing newline)."""
    parts = []
    append = parts.append
    runs = RUNS
    single = SINGLE
    row = runs[97]
    letter = 97
    count = 0
    # The sentinel "{" (123, just past "z") flushes the last real run;
    # the first appended piece is the dummy run before the first letter.
    for byte in data + b"{":
        if byte > 96:  # a letter (or the sentinel): flush the prior run
            try:
                append(row[count])
            except IndexError:  # count >= 64: build the long run directly
                append(single[letter] * count)
            letter = byte
            if byte < 123:
                row = runs[byte]
            count = 0
        else:  # a digit: extend the current count
            count = count * 10 + byte - 48
    return b"".join(parts[1:])


def main():
    try:
        name = listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        import sys

        sys.stdout.buffer.write(decode(sys.stdin.buffer.read().strip()) + b"\n")
        return
    with open("/input/" + name, "rb") as handle:
        data = handle.read().strip()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "wb") as handle:
        handle.write(decode(data) + b"\n")


if __name__ == "__main__":
    main()
