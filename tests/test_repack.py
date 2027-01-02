import json
from hashlib import sha256

import pytest

from exhibition.publish import publish
from exhibition.repack import repack


def test_exclude_and_rehash(tmp_path):
    (tmp_path / "media").mkdir()
    (tmp_path / "packs").mkdir()
    ledger = tmp_path / "quarantine.json"
    ledger.write_text("[]")
    path = tmp_path / "manifest.json"
    path.write_text('{"packs":[],"removed_ids":[]}')
    pairs = []
    for index in range(6):
        source = tmp_path / str(index)
        source.write_bytes(bytes([index]))
        digest = sha256(source.read_bytes()).hexdigest()
        image = dict(path=f"media/{digest}.webp", sha256=digest)
        row = dict(id=f"record-{index}", entity_id=f"linked:{index}", image=image)
        pairs.append((row, source))
    publish(pairs, "now", tmp_path)
    rows = [r for r, _ in pairs]
    with pytest.raises(ValueError, match="widespread"):
        repack(rows, {r["id"]: None for r in rows}, tmp_path, ledger)
    reject, amend = rows[:2]
    updates = {reject["id"]: None, amend["id"]: dict(amend, corrected=True)}
    result = repack(rows, updates, tmp_path, ledger)
    assert len(result) == 5 and updates[amend["id"]] in result
    assert json.loads(ledger.read_bytes()) == [reject["entity_id"]]
    assert json.loads(path.read_bytes())["removed_ids"] == [reject["id"]]
    assert not (tmp_path / reject["image"]["path"]).exists()
    assert len(list((tmp_path / "packs").iterdir())) == 1
