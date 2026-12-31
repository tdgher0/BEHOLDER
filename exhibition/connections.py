from itertools import islice
from .linked_data import label, one, values, year


def named(q, prop, limit=4):
    for ref in islice(values(q, prop), limit):
        name = label(ref)
        if name and len(name) <= 40:
            yield ref, name


def family(q, title):
    people = list(named(q, "P180", 3))
    for person, name in people:
        for prop, role in [("P22", "father"), ("P25", "mother"), ("P26", "spouse")]:
            for other, relative in people:
                if other == person or other not in values(person, prop):
                    continue
                prompt = f"How was {relative} related to {name} in this scene?"
                story = (f"{relative} was the {role} of {name}. Look again at the space between "
                         f"the two figures in “{title}”. How does it change the way you read this moment?")
                options = [role] + [s for s in ["father", "mother", "spouse", "cousin"] if s != role]
                yield prompt, options, story, person


def timeline(q, item):
    artist = one(q, "P170")
    name = item["artist"]
    span = year(artist, "P570") - year(q, "P571")
    if 1 < span <= 10:
        return f"The painting dates to {item['date']}, just {span} years before {name} died."
    return f"In {item['date']}, {name} painted “{item['title']}”."
