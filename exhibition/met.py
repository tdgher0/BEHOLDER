from .source import get,CC0

BASE='https://collectionapi.metmuseum.org/public/collection/'

def search(cursor=None):
    query='v1.1/search?isPublicDomain=true&hasImages=true&medium=Paintings&q=portrait&limit=100'
    offset=int(cursor or 0)
    data=get(BASE+query+'&offset='+str(offset))
    return data['objectIDs'],offset+100 if offset+100<data['total'] else 0

def lookup(key):
    x=get(BASE+'v1/objects/'+str(int(key)))
    if x['isPublicDomain'] is not True or x['rightsAndReproduction']:return
    if x['classification']!='Paintings' or x['objectName']!='Painting':return
    if not x['primaryImageSmall'].startswith('https://images.metmuseum.org/CRDImages/'):return
    if x['objectURL']!='https://www.metmuseum.org/art/collection/search/'+str(key):return
    if not x['artistEndDate'].isdigit() or int(x['artistEndDate'])>1925:return
    from .featured import WORKS
    entry=next((item for item in WORKS if item[0]==int(key)),None)
    if not entry or not x['artistDisplayName']:return
    note=' '.join(entry[-2:])
    return dict(title=x['title'],artist=x['artistDisplayName'],date=x['objectDate'],
        medium=x['medium'],page=x['objectURL'],note=note,image=x['primaryImageSmall'],
        rights=CC0,museum='The Metropolitan Museum of Art')
