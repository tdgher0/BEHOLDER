from copy import deepcopy
from exhibition.audit import evidence
from exhibition.check import read
from exhibition.publish import ROOT
from exhibition.select_art import acceptable

def test_integrity_and_uniqueness():
    rows=list(read(ROOT))
    assert len(rows)>=300
    assert len({r["question"] for r in rows})==len(rows)
    assert all(r['reveal']['detail'] and r['reveal']['story'] for r in rows)
    assert len({r['image']['sha256'] for r in rows})==len(rows)
    assert all(r['category']=='art' for r in rows)

def test_museum_claims():
    row=next(r for r in read(ROOT) if r['tags']==['painting','narrative'] and len(r['reveal']['detail'])>120)
    r=row['reveal']
    im=row['image']
    x=dict(id=int(row['entity_id'][4:]),title=r['work'],culture=[r['culture']],
        type='Painting',share_license_status='CC0',url=im['source_page_url'],
        technique=r['method'],creation_date=r['date'],creators=[dict(role='artist',name=r['artist'])],
        images={'web':dict(url=im['source_file_url'],width=im['width'],height=im['height'])})
    x.update(did_you_know=r['story'],description=r['detail'])
    assert evidence(row,x)
    assert not evidence(row,dict(x,description='Unverified.'))
    assert not acceptable(dict(x,type='Photograph'))
    assert not acceptable(dict(x,share_license_status='Copyrighted'))
    altered=deepcopy(row)
    altered['reveal']['story']='A made-up story.'
    assert not evidence(altered,x)
    altered=deepcopy(row)
    altered['options'][0]['text']='cardboard'
    assert not evidence(altered,x)


def test_story_gate():
    from exhibition.world import draft
    work=dict(title='A family portrait',artist='Artist',date='1820',medium='oil on canvas',
              note='Oil on canvas, purchased in 1908.')
    assert not draft('rijks:1',work)
    work['note']=('In 1820 the painter returned to Venice to finish a commission for a local patron. '
                  'The portrait stayed with the family for three generations before the youngest '
                  'daughter donated it to the museum in 1908.')
    reveal,kind,prompt,answers=draft('rijks:1',work)
    assert kind=='narrative' and '1820' in prompt
    assert answers[0]=='Venice' and '1908' in reveal['detail']
    assert not draft('rijks:1',dict(work,title='Still Life with Fruit'))
