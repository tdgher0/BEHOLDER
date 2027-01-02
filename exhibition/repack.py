"""Rebuild affected packs only, after validating original files and sources."""
import json
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

from .publish import ROOT, encode
from .check import read


def repack(rows, changes, root=ROOT, ledger=Path("exhibition/quarantine.json")):
    if not changes:
        return rows
    rejected = [r for r in rows if changes.get(r["id"], True) is None]
    tour = Path("web/src/tour.ts").read_text("utf8")
    if len(rejected) > 5 or any(r["id"] in tour for r in rejected):
        raise ValueError("Investigate widespread or guided-tour source changes")
    path = root / "manifest.json"
    manifest = json.loads(path.read_bytes())
    records = {r["id"]: changes.get(r["id"], r) for r in rows}
    packs = []
    for pack in manifest["packs"]:
        if changes.keys().isdisjoint(pack["ids"]):
            packs.append(pack)
            continue
        group = [records[k] for k in pack["ids"] if records[k]]
        (root / pack["path"]).unlink()
        if group:
            body = encode(group)
            digest = sha256(body).hexdigest()
            name = "packs/" + digest[:24] + ".json"
            (root / name).write_bytes(body)
            packs.append(dict(path=name, checksum=digest, count=len(group),
                              ids=[r["id"] for r in group],
                              image_hashes=[r["image"]["sha256"] for r in group]))
    excluded = set(json.loads(ledger.read_bytes()))
    for row in rejected:
        print("Quarantining", row["entity_id"])
        excluded.add(row["entity_id"])
        manifest["removed_ids"].append(row["id"])
        (root / row["image"]["path"]).unlink()
    ledger.write_bytes(encode(sorted(excluded)) + b"\n")
    manifest.update(packs=packs, generated_at=datetime.now(timezone.utc).isoformat(),
                    content_version=sha256(encode(packs)).hexdigest()[:20])
    path.write_bytes(encode(manifest))
    print("Corrected", len(changes) - len(rejected), "quarantined", len(rejected))
    return list(read(root))
