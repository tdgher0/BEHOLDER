import re
from .story_questions import compose


def draft(key,x):
    if not x or len(x['title'])>44 or len(x['artist'])>32 or len(x['date'])>18:return
    if re.search(r'still[ -]life',x['title'],re.I):return
    if key.startswith(('collection:', 'linked:')):
        result=x['question'],x['answers'],x['story'],x['detail']
    else:
        record=dict(id=key,title=x['title'],description=x['note'])
        result=compose(record,x['title']+' '+x['artist'])
    if not result:return
    question,opts,lead,detail=result
    return dict(work=x['title'],artist=x['artist'],creator=x['artist'],method=x['medium'],
        date=x['date'],story=lead,detail=detail,title=x['title']),'narrative',question,opts
