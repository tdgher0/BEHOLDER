from .source import get,CC0

BASE='https://collectionapi.metmuseum.org/public/collection/'

def search():
    query='v1.1/search?isPublicDomain=true&hasImages=true&medium=Paintings&q=portrait&limit=100'
    return get(BASE+query)['objectIDs']

def lookup(key):
    x=get(BASE+'v1/objects/'+str(int(key)))
    if x['isPublicDomain'] is not True or x['rightsAndReproduction']:return
    if x['classification']!='Paintings' or x['objectName']!='Painting':return
    if not x['primaryImageSmall'].startswith('https://images.metmuseum.org/CRDImages/'):return
    if x['objectURL']!='https://www.metmuseum.org/art/collection/search/'+str(key):return
    if not x['artistEndDate'].isdigit() or int(x['artistEndDate'])>1925:return
    if not x['artistDisplayName'] or not x['dimensions'] or not x['creditLine']:return
    note=f"The artist used {x['medium'].lower()} for this portrait, which measures {x['dimensions']}. The Met records its acquisition as “{x['creditLine']}”."
    if 'portrait' not in x['title'].lower() or len(note)>212:return
    return dict(title=x['title'],artist=x['artistDisplayName'],date=x['objectDate'],
        medium=x['medium'],page=x['objectURL'],note=note,image=x['primaryImageSmall'],
        rights=CC0,museum='The Metropolitan Museum of Art')
