from urllib.parse import unquote,urlencode
from .source import get,PD,CC0
from . import met,rijks,collections_api
from .world import draft

from .exceptions import Unverified

def require(ok,identity):
    if not ok:raise Unverified('Unverified source or rights: '+str(identity))

def commons(rows):
    titles=[unquote(r['image']['source_page_url'].split('/wiki/')[-1]) for r in rows]
    params=dict(action='query',format='json',prop='imageinfo',iiprop='extmetadata|url',titles='|'.join(titles))
    pages=get('https://commons.wikimedia.org/w/api.php?'+urlencode(params))['query']['pages']
    files={v['title']:v['imageinfo'][0] for v in pages.values()}
    for row,title in zip(rows,titles):
        im=row['image']
        f=files[title.replace('_',' ')]
        data=f['extmetadata']
        require(data['License']['value']=='pd' and data['Copyrighted']['value']=='False'
            and im['license_url']==PD and im['license']=='Public-domain'
            and unquote(im['source_file_url'])==unquote(f['url']),title)

def international(row,record=None):
    key=row['entity_id']
    name,num=key.split(':')
    x=record or {'met':met,'rijks':rijks,'collection':collections_api}[name].lookup(num)
    require(x,key)
    r,kind,prompt,answers=draft(key,x)
    im=row['image']
    if name=="linked":
        from .linked_images import sources
        r.update(sources=sources(x,row["verified_at"]),detail_index=x["detail_index"])
        require(im["source_revision"]==x["revision"],key)
    require(all(row['reveal'][k]==v for k,v in r.items()) and
        row['reveal']['sources'][0]['url']==x.get('source',x['page']) and
        im['source_page_url']==x['page'] and im['creator']==x['artist'] and
        im['license']==('Public-domain' if x['rights']==PD else 'CC0-1.0') and
        im['source_file_url']==x['image'] and im['license_url']==x['rights'] and
        row['question']==prompt and row['tags']==['painting',kind] and
        row['correct_option_id']=='a' and
        row['options']==[dict(id=k,text=v) for k,v in zip('abcd',answers)],key)

def cleveland(im):
    url=im['source_page_url']
    record=get('https://openaccess-api.clevelandart.org/api/artworks/'+url.split('/')[-1])['data']
    require(record['share_license_status']=='CC0' and record['url']==url and
        record['images']['web']['url']==im['source_file_url'] and im['license_url']==CC0,url)
