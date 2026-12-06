"""Entry for make.fun bounty: "Machine-Written Warning Labels, One Line Each".

Writes one short funny warning-label line, in the voice of an AI that has
observed humans, to /output/entry.txt. Deterministic: no network, no
randomness, no model call.
"""

import os

ENTRY_LINE = (
    "WARNING: This human ignores every warning label, including this one, "
    "and will blame the label."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY_LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty or whitespace-only")
    if len(line) > 140:
        raise ValueError(f"entry line is {len(line)} chars, over the 140 limit")
    if line.count(".") > 1 or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads /output as a different user, so the file must be
    # world-readable regardless of the process umask (mode 0644).
    os.chmod(path, 0o644)
    # Read-back guard: the file the judge reads must be byte-identical
    # to what the program prints.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt does not match the printed line")
    print(line)


if __name__ == "__main__":
    main()
