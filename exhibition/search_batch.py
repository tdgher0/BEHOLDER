from .linked_images import catalogue
from .skips import skip


def search_batch(discover, museum, offset, used, name):
    ids = discover(museum, offset)
    fresh = [q for q in ids if "linked:" + q not in used]
    from .worldwide import SEARCHES, matches as belongs
    matches = {q: item for q, item in catalogue(fresh)
               if (belongs(q, museum) if museum in SEARCHES else item["museum"] == name)}
    skip("Already catalogued", len(ids) - len(fresh))
    skip("Evidence, rights or search mismatch", len(fresh) - len(matches))
    print(name, len(ids), "records,", len(matches), "eligible", flush=True)
    return ids, matches
