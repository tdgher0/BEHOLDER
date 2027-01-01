"""Rebuild from zero in a separate directory, leaving Git history intact."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

from .check import read
from .publish import ROOT, encode, publish

RESET_AT = 18_000
CURSORS = Path("exhibition/cursors.json")


def rotate(root=ROOT, cursors=CURSORS, threshold=RESET_AT):
    size = sum(p.is_file() for p in root.rglob("*"))
    if size < threshold:
        return False
    ids = re.findall(r"'([a-f0-9]{24})',", Path("web/src/tour.ts").read_text("utf8"))
    manifest = json.loads((root / "manifest.json").read_bytes())
    seeds = [(r, root / r["image"]["path"]) for r in read(root) if r["id"] in ids]
    if len(ids) != 12 or len(seeds) != 12 or len(set(ids)) != 12:
        raise ValueError("Incomplete guided tour")
    with TemporaryDirectory(dir=root.parent) as tmp:
        fresh = Path(tmp) / "new"
        previous = Path(tmp) / "previous"
        (fresh / "media").mkdir(parents=True)
        (fresh / "packs").mkdir()
        manifest.update(packs=[], cycle=manifest.get("cycle", 0) + 1)
        (fresh / "manifest.json").write_bytes(encode(manifest))
        print("New collection starts at zero. Restoring the guided tour first.")
        publish(seeds, datetime.now(timezone.utc).isoformat(), fresh)
        root.rename(previous)
        try:
            fresh.rename(root)
        except OSError:
            previous.rename(root)
            raise
        cursors.write_text("{}\n", encoding="utf8")
    return True
