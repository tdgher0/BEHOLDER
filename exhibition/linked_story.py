from itertools import chain
from .connections import family, named, timeline
from .history import histories
from .linked_data import one
from .relationships import places, relationships


def training(q, item):
    artist = one(q, "P170")
    for _, school in named(artist, "P69"):
        if len(school) > 36:
            continue
        others = ["Academy of Fine Arts Vienna", "Royal Academy of Arts",
                  "Academy of San Luca", "École des Beaux-Arts"]
        known = {s for _, s in named(artist, "P69", 100)}
        answers = [school] + [s for s in others if s not in known][:3]
        prompt = f"Where did {item['artist']}, the artist behind “{item['title']}”, study?"
        story = f"{item['artist']} studied at {school}. {timeline(q, item)}"
        yield prompt, answers, story, artist


def compose(q, item):
    choices = chain(family(q, item["title"]), relationships(q, item),
                    places(q, item), training(q, item))
    for prompt, answers, lead, source in choices:
        if len(prompt) > 115 or len(answers) != 4 or not 62 <= len(lead) <= 210:
            continue
        for detail, extra in histories(q, item):
            if len(detail) > 210 or any(a.casefold() in detail.casefold() for a in answers):
                continue
            if any(n in lead and n in detail for p in ["P1066", "P802"]
                   for _, n in named(one(q, "P170"), p)):
                continue
            refs = list(dict.fromkeys([source, extra, q, one(q, "P170")]))
            return dict(item, question=prompt, answers=answers, story=lead, detail=detail,
                        references=["https://www.wikidata.org/wiki/" + ref for ref in refs],
                        detail_index=refs.index(extra))

    from .african_stories import profiles
    for prompt, answers, lead, detail, subject in profiles(q, item):
        if len(prompt) > 115 or len(lead) > 210 or len(detail) > 210:
            continue
        refs = [one(q, "P170"), subject, q]
        return dict(item, question=prompt, answers=answers, story=lead, detail=detail,
                    references=["https://www.wikidata.org/wiki/" + ref for ref in refs],
                    detail_index=1)
