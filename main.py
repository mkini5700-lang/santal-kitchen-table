#!/usr/bin/env python3
"""Write the Santal 33-inspired beginner perfume recipe to the entry file.

The recipe is a single text of at most 1000 characters: grams per
ingredient for a 100 g batch, mixing and maceration steps, a curing
time, and a patch-test warning. It is inspired by the publicly known
notes of Santal 33; it is not the original formula and does not claim
to duplicate it.

Output path: $ENTRY_OUTPUT if set, else $MAKEFUN_OUTPUT_DIR/entry.txt,
else /output/entry.txt. The write is atomic (temp file in the same
directory, fsync, chmod 0644, os.replace).
"""

import os
import re
import tempfile

ENTRY = """Cardamom Cream over Worn Suede - Santal 33-inspired beginner perfume, 100g batch. Not the original formula: cardamom over creamy sandalwood, powdery iris, soft leather.

Need: 0.1g scale, glass bottle, gloves. Buy accords pre-diluted for skin; obey supplier limits.
80.0g perfumer's alcohol
8.5g sandalwood accord
2.5g cedarwood oil
2.0g iris (orris) accord
2.0g ambrox accord
1.5g leather accord
1.5g papyrus accord
1.0g cardamom oil
1.0g violet accord
Total: 100.0g.

1. Bottle on scale, tare, weigh in accords/oils. Swirl 1 minute, add alcohol slowly, cap, shake 30 seconds.
2. Macerate 14 days cool and dark, swirling daily week one. Cure 14 more days untouched (4 weeks total) until cardamom melts into the sandalwood, iris and leather.
3. Decant to a spray bottle; label it.

Safety: alcohol is flammable - no flame/heat. Patch test: one drop on inner elbow, wait 24 hours before wider use; wash off and stop if itching, redness or burning. Avoid eyes/broken skin; keep from children.
"""

REQUIRED_NOTES = (
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
)


def validate(text):
    """Fail loudly if the entry would break the gate or the brief."""
    assert text.strip(), "entry is blank"
    assert len(text) <= 1000, f"entry is {len(text)} chars, limit is 1000"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing note: {note}"
    # Every ingredient line starts with its gram amount; they must
    # add up to exactly the 100 g batch.
    grams = [float(g) for g in re.findall(r"^(\d+(?:\.\d+)?)g ", text, re.M)]
    assert len(grams) == 9, f"expected 9 ingredient lines, got {len(grams)}"
    assert abs(sum(grams) - 100.0) < 1e-9, f"grams sum to {sum(grams)}, not 100"
    for phrase in ("macerate", "cure", "patch test"):
        assert phrase in lowered, f"missing: {phrase}"


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def write_atomically(path, text):
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    dir_fd = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)


def main():
    validate(ENTRY)
    path = output_path()
    write_atomically(path, ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, grams sum to 100.0")


if __name__ == "__main__":
    main()
