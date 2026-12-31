from .connections import named
from .linked_data import one


def histories(q, item):
    artist = one(q, "P170")
    name, title = item["artist"], item["title"]
    for _, show in named(q, "P608"):
        yield (f"“{title}” was shown at {show}. Imagine it among the other works on display. "
               "Which detail would have caught your eye from across the room?"), q
    for ref, source in named(q, "P144"):
        yield (f"{name} drew on “{source}” for this painting. "
               f"Look for clues to what the artist chose to keep in “{title}”."), q
    for _, style in named(q, "P135"):
        yield (f"“{title}” is associated with {style}. "
               "Study the edges between light and shade. Where is the transition sharpest?"), q
    for _, work in named(artist, "P800"):
        if work.casefold() in title.casefold() or title.casefold() in work.casefold():
            continue
        yield (f"Another work by {name} is “{work}”. "
               f"Looking at “{title}”, which colors or gestures would you recognize in another work?"), artist
    subjects = [s for _, s in named(q, "P180", 3) if s.casefold() not in title.casefold()]
    if len(subjects) >= 2:
        yield (f"Look for two details in “{title}” that the catalogue identifies together: "
               f"{subjects[0]} and {subjects[1]}. Which one did you notice first?"), q
    for prop, phrase in [("P802", "taught"), ("P1066", "studied under"), ("P69", "studied at"),
                         ("P737", "was influenced by")]:
        for _, other in named(artist, prop):
            yield (f"{name} {phrase} {other}. Look again at “{title}”. "
                   "If you could watch one part of this painting take shape, where would you start?"), artist
