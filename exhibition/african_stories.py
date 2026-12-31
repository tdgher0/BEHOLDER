from .linked_data import label, one, values, year
from .worldwide import matches


def profiles(q, item):
    if not any(matches(q, k) for k in ("Africa", "African places", "African subjects")):
        return
    artist = one(q, "P170")
    name = item["artist"]
    title = item["title"]
    date = year(q, "P571")
    birth = label(one(artist, "P19"))
    death = label(one(artist, "P20"))
    if not birth or not death or birth == death:
        return
    born, died = year(artist, "P569"), year(artist, "P570")
    if not 0 < born < date < died:
        return
    places = ["Alexandria", "Dakar", "Cape Town", "Tunis", "Kimberley"]
    options = [birth] + [p for p in places if p not in (birth, death)][:3]
    prompt = f"Where did the life of {name}, who painted “{title}”, begin?"
    lead = f"{name} was born in {birth} in {born} and died in {death} in {died}."
    for subject in list(values(q, "P180"))[:3]:
        sitter = label(subject)
        start = year(subject, "P569")
        end = year(subject, "P570")
        built = year(subject, "P571")
        if sitter and one(subject, "P31") == "Q5" and 0 < start < date < end and start != born:
            detail = (f"{sitter} was born in {start}, {abs(start-born)} years "
                      f"{'before' if start < born else 'after'} the artist. "
                      f"How does the portrait from {date} suggest the sitter’s age?")
            yield prompt, options, lead, detail, subject
        if sitter and 0 < built < date and subject == "Q4817466":
            detail = (f"The record dates {sitter} to {built}. Only {date-built} years "
                      f"separate that date from this painting. What looks new to you?")
            yield prompt, options, lead, detail, subject
