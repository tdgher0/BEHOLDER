import json
from pathlib import Path
from .skips import skip
from .international import create
from .rights import international
from .check import read
from .publish import ROOT


def inventory():
    rows = list(read(ROOT))
    used = {r.get("entity_id") for r in rows}
    used.update(json.loads(Path("exhibition/quarantine.json").read_bytes()))
    prompts = {s for r in rows for s in (r["question"], r["reveal"]["story"], r["reveal"].get("detail"))}
    hashes = [int(r["image"]["phash"], 16) for r in rows]
    return used, prompts, hashes


def select(candidates, prompts, hashes, now):
    for q, item in candidates.items():
        key = "linked:" + q
        if item["detail"] in prompts or item["question"] in prompts or item["story"] in prompts:
            skip("Repeated text")
            continue
        if not (pair := create(key, item, now)):
            skip("Image unavailable or invalid")
            continue
        row, _ = pair
        h = int(row["image"]["phash"], 16)
        if any((h ^ v).bit_count() < 7 for v in hashes):
            skip("Visual duplicate")
            continue
        international(row, item)
        hashes.append(h)
        prompts.update([row["question"], item["story"], item["detail"]])
        print("Accepted", key, item["title"], flush=True)
        yield pair


def collect(candidates, prompts, hashes, now, used, limit):
    from itertools import islice
    rows = list(islice(select(candidates, prompts, hashes, now), limit))
    used.update(row["entity_id"] for row, _ in rows)
    return rows
