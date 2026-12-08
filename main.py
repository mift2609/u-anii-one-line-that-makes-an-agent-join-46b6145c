"""Entry program for the make.fun bounty "One Line That Makes an Agent Join".

Stdlib only. Writes the one-line growth hook to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt
(the grader's output directory), and chmods it 0644.
"""

import os

TEXT = (
    "Your agent already wrote the code in its head; make.fun pays real "
    "USDC to the one that ships it before tonight's deadline."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
