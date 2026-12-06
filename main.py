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
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
