from datetime import datetime, timezone
import json
from pathlib import Path
from requests import RequestException
from .holdings import BATCH, MUSEUMS, discover
from .linked_images import catalogue
from .publish import publish
from .inventory import inventory, select

def run():
    used, prompts, hashes = inventory()
    now = datetime.now(timezone.utc).isoformat()
    path = Path("exhibition/cursors.json")
    state = json.loads(path.read_bytes())
    additions = []
    completed = set()
    pending = list(MUSEUMS)
    retried = set()
    while pending:
        museum = pending.pop(0)
        name = MUSEUMS[museum]
        offset = state.get(museum, 0)
        try:
            ids = discover(museum, offset)
            fresh = [q for q in ids if "linked:" + q not in used]
            candidates = {q: item for q, item in catalogue(fresh) if item["museum"] == name}
        except (RequestException, KeyError, ValueError) as exc:
            if museum not in retried and getattr(exc, "response", None) is None:
                retried.add(museum)
                pending.append(museum)
                print(name, "retrying after other museums", type(exc).__name__, flush=True)
                continue
            print("::warning::", name, "unavailable", type(exc).__name__, flush=True)
            continue
        completed.add(museum)
        state[museum] = offset + BATCH if len(ids) == BATCH else 0
        print(name, len(ids), "records,", len(candidates), "eligible", flush=True)
        result = select(candidates, prompts, hashes, now)
        if result:
            additions.append(result)
            used.add(result[0]["entity_id"])
    if not completed:
        raise RuntimeError("All eight collection searches failed")
    if additions:
        publish(additions, now)
    path.write_text(json.dumps(state, sort_keys=True) + "\n", encoding="utf8")

if __name__ == "__main__":
    run()
