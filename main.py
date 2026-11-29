"""Copy the entry image to the output directory.

The image is drawn by a separate generator and committed to this
repository; this program only places it where the grader reads it.
A missing source is a hard failure, never a silent empty output.
"""
import os
import shutil
from pathlib import Path

SRC = Path(__file__).with_name("entry.png")
if not SRC.is_file():
    raise FileNotFoundError(f"entry image missing: {SRC}")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
dest = out_dir / "entry.png"
shutil.copyfile(SRC, dest)
if dest.stat().st_size != SRC.stat().st_size:
    raise RuntimeError(f"copied image size mismatch: {dest}")
