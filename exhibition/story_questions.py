from pathlib import Path
import random
import re
from .narrative import HISTORY, pair
from .questions import CLUES
from .context import contextualize


def load_motifs():
    path = Path(__file__).with_name('motifs.tsv')
    for line in path.read_text(encoding='utf8').splitlines():
        prompt, *words = line.split('|')
        terms = '|'.join(re.escape(w) for w in sorted(words, key=len, reverse=True))
        yield prompt, words, re.compile(r'\b(' + terms + r')\b', re.I)


MOTIFS = list(load_motifs())
PROMPTS = {}
for line in Path(__file__).with_name('story_prompts.tsv').read_text(encoding='utf8').splitlines():
    key, answer, question = line.split('|')
    PROMPTS[key, answer.casefold()] = question


def compose(record, caption):
    passages = pair(record)
    if not passages:
        return
    lead, detail = passages
    clue = CLUES.get(record.get('id'))
    if clue and clue[1].lower() in lead.lower() and len(clue[1]) <= 42:
        return clue[0], clue[1:], lead, detail
    rich = len(set(HISTORY.findall(lead + " " + detail))) >= 2
    rng = random.Random(record['id'])
    for first, second in [(lead, detail), (detail, lead)]:
        for prompt, words, pattern in MOTIFS:
            match = pattern.search(first)
            if not match or match[0].lower() in caption.lower():
                continue
            if match[0] in ('Paris', 'Church', 'Jacob', 'John', 'Mary', 'David', 'Christian'):
                continue
            alternatives = [w for w in words if w.lower() not in (caption+lead+detail).lower()]
            if len(alternatives) < 3:
                continue
            choice = match[0]
            custom = PROMPTS.get((str(record['id']), choice.casefold()))
            if not custom and (not rich or 'dynasty' in prompt or choice.lower() in {
                'eve', 'novel', 'joseph', 'general', 'play', 'rose', 'spring', 'palm', 'cross', 'fan', 'bow', 'execution'}):
                continue
            return custom or contextualize(prompt,first,choice,record), [choice, *rng.sample(alternatives, 3)], first, second
