from copy import deepcopy
from exhibition.audit import evidence
from exhibition.check import read
from exhibition.publish import ROOT
from exhibition.select_art import acceptable

def test_integrity_and_uniqueness():
    rows=list(read(ROOT))
    assert len(rows)>=300
    assert len({r['image']['sha256'] for r in rows})==len(rows)
    assert all(r['category']=='art' for r in rows)

def test_museum_claims():
    row=next(r for r in read(ROOT) if r['tags']==['painting','surface'])
    r=row['reveal']
    im=row['image']
    x=dict(id=int(row['entity_id'][4:]),title=r['work'],culture=[r['culture']],
        type='Painting',share_license_status='CC0',url=im['source_page_url'],
        technique=r['method'],creation_date=r['date'],creators=[dict(role='artist',name=r['artist'])],
        images={'web':dict(url=im['source_file_url'],width=im['width'],height=im['height'])})
    x[r['field']]=r['story']
    assert evidence(row,x)
    assert not acceptable(dict(x,type='Photograph'))
    assert not acceptable(dict(x,share_license_status='Copyrighted'))
    altered=deepcopy(row)
    altered['reveal']['story']='A made-up story.'
    assert not evidence(altered,x)
    altered=deepcopy(row)
    altered['options'][0]['text']='cardboard'
    assert not evidence(altered,x)
