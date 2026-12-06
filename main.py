"""Indonesia in One Line — entry for the make.fun bounty.

Writes one vivid line (at most 280 characters) promoting Indonesia
to /output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
Pure Python standard library only.
"""

import os
from pathlib import Path

LINE = (
    "At dawn on Bromo, the crater smokes beneath a sea of clouds while a "
    "vendor presses hot coffee into your cold hands and grins, 'Welcome "
    "home.' Book Indonesia — and let a stranger prove him right."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry line is {len(line)} characters, limit is 280")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
