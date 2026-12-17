"""Write the entry image (1024x1024 JPEG, per kit gate) to the output dir."""
import os
import shutil
from pathlib import Path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    asset = Path(__file__).resolve().parent / "entry_asset.jpg"
    shutil.copyfile(asset, out_dir / "entry.png")


if __name__ == "__main__":
    main()
