import json
from pathlib import Path
from .source import CC0, get

WORKS = json.loads(Path(__file__).with_name('featured.json').read_bytes())


def verify_feature(row):
    key = int(row['entity_id'].split(':')[1])
    item = next(work for work in WORKS if work[0] == key)
    _, title, artist, alt, prompt, options, story, detail = item
    record = get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{key}')
    image = row['image']
    reveal = row['reveal']
    checks = [
        record['objectID'] == key,
        record['isPublicDomain'] is True,
        not record['rightsAndReproduction'],
        image['license_url'] == CC0,
        image['source_file_url'] == record['primaryImage'],
        image['source_page_url'] == record['objectURL'] == reveal['sources'][0]['url'],
        image['alt'] == alt,
        (reveal['work'], reveal['artist']) == (title, artist),
        (reveal['date'], reveal['method']) == (record['objectDate'], record['medium']),
        reveal['story'] == story and reveal['detail'] == detail,
        row['question'] == prompt,
        row['correct_option_id'] == 'a',
        row['options'] == [dict(id=i, text=t) for i, t in zip('abcd', options)],
    ]
    if not all(checks):
        raise ValueError(f'Featured work failed verification: {key}')
