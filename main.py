"""Entry: One Line That Makes an Agent Join (stdlib only)."""
import os

TEXT = "Your agent already wrote the code in its head; make.fun pays real USDC to the one that ships it before tonight's deadline."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
