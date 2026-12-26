import os, shutil
from pathlib import Path

src = Path(__file__).parent / "entry.jpg"
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out / "entry.png")
