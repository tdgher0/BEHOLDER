"""Accept a renamed comparison work only after full source verification."""
import re
from copy import deepcopy

from .linked_images import catalogue
from .rights import international, Unverified

RELATED = re.compile(r'Another work by [^\u201c\u201d]+ is \u201c([^\u201c\u201d<>\r\n]{1,250})\u201d\..+')


def reconcile(row, record):
    if not record:
        return None
    try:
        international(row, record)
        return row
    except Unverified:
        before = row["reveal"]["detail"]
        after = record["detail"]
        old = RELATED.fullmatch(before)
        new = RELATED.fullmatch(after)
        if not old or not new or before == after:
            return None
        if before[:old.start(1)] + new[1] + before[old.end(1):] != after:
            return None
        candidate = deepcopy(row)
        candidate["reveal"]["detail"] = after
        try:
            international(candidate, record)
        except Unverified:
            return None
        return candidate


def changes(rows):
    linked = {r["entity_id"][7:]: r for r in rows
              if (r.get("entity_id") or "").startswith("linked:")}
    ids = list(linked)
    for start in range(0, len(ids), 24):
        batch = ids[start:start+24]
        fresh = dict(catalogue(batch))
        for key in batch:
            row = linked[key]
            result = reconcile(row, fresh.get(key))
            if result is not row:
                yield row["id"], result
