from .connections import named, timeline
from .linked_data import one, values


def relationships(q, item):
    artist = one(q, "P170")
    name, title = item["artist"], item["title"]
    roles = [
        (q, "P88", "Commissioned the work", f"commissioned “{title}”"),
        (artist, "P1066", "Taught the artist", f"taught {name}"),
        (artist, "P802", "Studied under the artist", f"was a student of {name}"),
    ]
    for owner, prop, answer, action in roles:
        for ref, person in named(owner, prop):
            if any(ref in values(o, p) for o, p, _, _ in roles if p != prop):
                continue
            if ref in values(q, "P180") or len(person) > 32:
                continue
            options = [answer] + [r[2] for r in roles if r[2] != answer] + ["Appears in the painting"]
            question = f"How did {person} figure in the story of “{title}”?"
            story = f"{person} {action}. {timeline(q, item)}"
            if owner == q:
                story = f"{person} commissioned this painting from {name}. The work dates to {item['date']}."
            yield question, options, story, q if owner == q else artist


def places(q, item):
    artist = one(q, "P170")
    for owner, prop, phrase in [(q, "P1071", "made this painting"),
                                (artist, "P937", "worked")]:
        for _, place in named(owner, prop):
            if place.casefold() in item["title"].casefold():
                continue
            known = {n for _, n in named(owner, prop, 100)}
            places = ["Kyoto", "Lisbon", "Delhi", "Prague", "Seville", "Cairo"]
            choices = [p for p in places if p not in known][:3]
            if len(choices) != 3:
                continue
            question = f"Where did {item['artist']} work on this painting?" if owner == q else (
                f"Which place was part of {item['artist']}’s working life?")
            story = f"{item['artist']} {phrase} in {place}. {timeline(q, item)}"
            if owner == artist:
                story = f"One place tied to {item['artist']}’s working life is {place}. {timeline(q, item)}"
            yield question, [place, *choices], story, owner
