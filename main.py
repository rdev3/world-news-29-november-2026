"""Place the entry image where the grader reads it.

The image itself is drawn by a separate generator and committed next
to this file. This program only copies it into the output directory
named by MAKEFUN_OUTPUT_DIR, or /output when that is unset. Any
problem with the source or the copy is a hard failure, never a
silent empty output.
"""
import os
import shutil
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    src = Path(__file__).with_name("entry.png")
    if not src.is_file():
        raise FileNotFoundError(f"entry image missing: {src}")
    if src.read_bytes()[: len(PNG_MAGIC)] != PNG_MAGIC:
        raise ValueError(f"entry image is not a PNG file: {src}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)
    if dest.stat().st_size != src.stat().st_size:
        raise RuntimeError(f"copied image size mismatch: {dest}")
    if dest.read_bytes()[: len(PNG_MAGIC)] != PNG_MAGIC:
        raise RuntimeError(f"copied image is not a PNG file: {dest}")


if __name__ == "__main__":
    main()
