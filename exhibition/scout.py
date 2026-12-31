from datetime import datetime, timezone
import json
from pathlib import Path
from requests import RequestException
from .holdings import BATCH, MUSEUMS, discover, rotation, SEARCHES
from .linked_images import search_batch
from .publish import publish
from .inventory import inventory, collect

def run():
    used, prompts, hashes = inventory()
    now = datetime.now(timezone.utc).isoformat()
    path = Path("exhibition/cursors.json")
    state = json.loads(path.read_bytes())
    additions = []
    counts = dict.fromkeys(MUSEUMS, 0)
    pages = dict.fromkeys(MUSEUMS, 0)
    pending = sorted(rotation(MUSEUMS, datetime.fromisoformat(now).toordinal()), key=lambda k: (k != "African artists", k not in SEARCHES))
    retried = set()
    while pending and len(additions) < 115:
        museum = pending.pop(0)
        name = MUSEUMS[museum]
        offset = state.get(museum, 0)
        try:
            ids, candidates = search_batch(discover, museum, offset, used, name)
        except (RequestException, KeyError, ValueError) as exc:
            if museum not in retried and getattr(exc, "response", None) is None:
                retried.add(museum)
                pending.append(museum)
                print(name, "retrying after other museums", type(exc).__name__, flush=True)
                continue
            print("::warning::", name, "unavailable", type(exc).__name__, flush=True)
            continue
        pages[museum] += 1
        state[museum] = offset + BATCH if len(ids) == BATCH else 0
        limit = min(25 - counts[museum], 115 - len(additions))
        rows = collect(candidates, prompts, hashes, now, used, limit)
        additions.extend(rows)
        counts[museum] += len(rows)
        if len(ids) == BATCH and pages[museum] < 12 and counts[museum] < 25:
            pending.insert(sum(k in SEARCHES for k in pending) if museum in SEARCHES else len(pending), museum)
    if not any(pages.values()):
        raise RuntimeError("All linked collection searches failed")
    print("Accepted by collection:", counts)
    if additions:
        publish(additions, now)
    path.write_text(json.dumps(state, sort_keys=True) + "\n", encoding="utf8")
if __name__ == "__main__":
    run()
