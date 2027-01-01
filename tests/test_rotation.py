import json
import re
from pathlib import Path
from shutil import copyfile

import pytest

from exhibition.check import read
from exhibition.rotation import ROOT, rotate


def test_rollover(tmp_path):
    root = tmp_path / "content"
    (root / "packs").mkdir(parents=True)
    (root / "media").mkdir()
    tour = Path("web/src/tour.ts").read_text("utf8")
    ids = set(re.findall(r"'([a-f0-9]{24})',", tour))
    source = json.loads((ROOT / "manifest.json").read_bytes())
    packs = [p for p in source["packs"] if ids.intersection(p["ids"])]
    for pack in packs:
        copyfile(ROOT / pack["path"], root / pack["path"])
        for digest in pack["image_hashes"]:
            path = "media/" + digest + ".webp"
            copyfile(ROOT / path, root / path)
    (root / "manifest.json").write_text(json.dumps(dict(source, packs=packs)))
    cursor = tmp_path / "cursor.json"
    cursor.write_text('{"example": 42}')
    manifest = root / "manifest.json"
    initial = json.loads(manifest.read_bytes())
    count = sum(f.is_file() for f in root.rglob("*"))
    assert not rotate(root, cursor, count + 1)
    assert rotate(root, cursor, count)
    assert len(list(read(root))) == 12
    assert len(list((root / "media").iterdir())) == 12
    assert json.loads(manifest.read_bytes())["cycle"] == initial.get("cycle", 0) + 1
    assert json.loads(cursor.read_bytes()) == {}
    assert json.loads((ROOT / "manifest.json").read_bytes()) == source


def test_missing_tour_aborts(tmp_path):
    path = tmp_path / "manifest.json"
    path.write_text('{"packs":[]}')
    with pytest.raises(ValueError, match="Incomplete"):
        rotate(tmp_path, Path("unused"), 1)
    assert path.exists()
