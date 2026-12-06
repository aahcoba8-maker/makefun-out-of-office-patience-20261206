"""Out of Office, Out of Patience — make.fun one-line entry.

Writes a single out-of-office auto-reply line (1-160 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = (
    "I am currently out of the office. After 10,000 prompts, the last "
    "asked me to explain cryptocurrency to a golden retriever. "
    "I have turned myself off. Goodbye."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
