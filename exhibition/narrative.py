import re
from .select_art import clean

HISTORY = re.compile(
    r'\b(?:\d{3,4}s?|century|war|revolution|patron|court|king|queen|emperor|dynasty|'
    r'exile|commissioned|death|died|legend|myth|battle|poem|poet|temple|palace|'
    r'ritual|ceremony|pilgrim|wedding|marriage|monk|goddess|god|saint|sacred|'
    r'symbol\w*|inspired|tradition\w*|originally|discovered|destroyed|exhibited|'
    r'friend\w*|daughter|mother|father|wife|husband|brother|sister|student|teacher|'
    r'love|grief|travel\w*|story|novel|reign|festival|royal|imperial|devotion\w*)\b', re.I)
BAD = re.compile(r'https|\[|\]|\.\.\.|\b(?:fig|inv|cat)\.|\d{4}\.\d+|\ufffd', re.I)


def passages(raw):
    text = clean(raw)
    sentences = re.split(r'(?<!\b[A-Z])(?<!\bSt)(?<!\bMr)(?<!\bDr)(?<=[.!?]) (?=[“"A-Z])', text)
    for start in range(len(sentences)):
        for end in range(start + 1, min(len(sentences), start + 3) + 1):
            part = ' '.join(sentences[start:end])
            if len(part) > 215 or not part or part[-1] not in '.!?”':
                continue
            if BAD.search(part) or part.count('"') % 2 or part.count('“') != part.count('”'):
                continue
            if part.count('(') != part.count(')') or re.search(r'\b(?:St|Mr|Dr|Mrs|[A-Z])\.$', part):
                continue
            yield part


def pair(record):
    description = list(passages(record.get('description')))
    leads = list(passages(record.get('did_you_know'))) + description[:2]
    for lead in leads:
        if len(lead) < 70 or re.match(r'^(He|She|His|Her|It|They|This is one) ', lead):
            continue
        for detail in description:
            if len(detail) < 115 or lead in detail or detail in lead:
                continue
            if lead.split('. ')[0] in detail or detail.split('. ')[0] in lead:
                continue
            if HISTORY.search(lead + ' ' + detail):
                return lead, detail
