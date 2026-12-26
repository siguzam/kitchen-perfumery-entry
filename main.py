"""Validate the kitchen perfume entry and copy it to the make.fun output folder."""

from pathlib import Path
import os
import shutil
import sys


entry_path = Path(__file__).with_name("entry.txt")
entry_text = entry_path.read_text(encoding="utf-8")

if len(entry_text) > 1000:
    print(
        "Sorry, entry.txt is too long; please keep it to 1000 characters or fewer.",
        file=sys.stderr,
    )
    raise SystemExit(1)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(entry_path, output_dir / "entry.txt")
print(len(entry_text))
