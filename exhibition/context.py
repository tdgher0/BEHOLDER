import re

ANCHORS = re.compile(
    r'\b(?:[A-Z][a-zÀ-ž]+(?: [A-Z][a-zÀ-ž]+){1,3}|1[0-9]{3}s?|'
    r'[A-Za-z]+ (?:dynasty|temple|monastery|palace|cathedral|festival|court))\b'
)


def contextualize(prompt, passage, answer, record):
    subject = re.split(r' (?:does|is|helps|figures|appears|features|plays) ', prompt)[0]
    if subject == prompt or len(subject) > 40:
        subject = 'Which detail'
    for match in ANCHORS.finditer(passage):
        name = match[0]
        if answer.casefold() in name.casefold() or name.startswith(('The ', 'This ', 'In ')):
            continue
        if name[0].isdigit():
            return f'{subject} appears in the museum’s account alongside the date {name}?'
        return f'{subject} does the museum mention alongside {name}?'
    title = record.get('title', '')
    if title and len(title) <= 42 and answer.casefold() not in title.casefold():
        return f'{subject} appears in the story of “{title}”?'
    return prompt
