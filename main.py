"""First Loaf, Full Heart.

A tiny flour-dusted kitchen robot hugs the hilariously lopsided
sourdough loaf it just baked. The picture ships beside this file
as loaf.jpg (1024x1024); the program copies it, byte for byte,
to entry.png in the output directory the harness provides.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "loaf.jpg"


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


MAX_BYTES = 1_048_576  # the gate's 1 MiB ceiling for entry.png


def check_picture() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing picture: {SOURCE}")
    size = SOURCE.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"picture is {size} bytes, over the 1 MiB gate")
    with SOURCE.open("rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("loaf.jpg is not a JPEG the gate can read")


def main() -> None:
    check_picture()
    target = output_dir() / "entry.png"
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
