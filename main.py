#!/usr/bin/env python3
"""Write the robot-bread entry image to the output directory.

The bundled asset is a 1024x1024 JPEG (the gate accepts PNG or JPEG
bytes at /output/entry.png, at most 1 MiB). Copying the same bytes on
every run keeps the output deterministic: two runs are identical.
MAKEFUN_OUTPUT_DIR, when set, names the output directory; otherwise
the image lands in /output.
"""

import os
import shutil

MAX_BYTES = 1_048_576  # 1 MiB gate cap
JPEG_MAGIC = b"\xff\xd8\xff"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry_asset.jpg")

    # Fail loudly rather than ship an image the gate would refuse.
    with open(source, "rb") as asset:
        header = asset.read(len(JPEG_MAGIC))
    if header != JPEG_MAGIC:
        raise ValueError("entry_asset.jpg is not a JPEG image")
    if os.path.getsize(source) > MAX_BYTES:
        raise ValueError("entry_asset.jpg exceeds the 1 MiB gate cap")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
