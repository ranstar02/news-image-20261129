"""Entry point for the news-image-20261129 make.fun bounty.

Copies the pre-rendered front-page image (entry.png, shipped in this
repository) to the output directory the harness provides. Standard
library only, no network, deterministic: the same bytes every run.
"""

import os
import shutil
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
