import urllib.request,urllib.parse,re,json
from html.parser import HTMLParser
from pathlib import Path
BASE='https://pds-geosciences.wustl.edu/mex/urn-nasa-pds-mex_marsis_optim/'
class Links(HTMLParser):
    def __init__(self): super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        if tag=='a': self.links.extend(v for k,v in attrs if k=='href' and v)
def listing(url):
    with urllib.request.urlopen(url,timeout=20) as r: body=r.read(4_000_000).decode('utf-8','replace')
    p=Links();p.feed(body);return [urllib.parse.urljoin(url,l) for l in p.links]
def get_images(root,oid,kind):
    assert re.fullmatch(r'\d{5}',oid) and kind in ('wind','no-wind','clutter')
    folder=root/'website/cache'/oid/kind;folder.mkdir(parents=True,exist_ok=True)
    manifest=folder/'images.json'
    if manifest.exists(): return json.loads(manifest.read_text())
    sub='cluttergram' if kind=='clutter' else 'radargram_image'; url=f'{BASE}{sub}/{oid[:3]}xx/o_{oid}/'
    links=listing(url); candidates=[]
    for u in links:
        n=urllib.parse.unquote(u.rsplit('/',1)[-1]).lower()
        if not u.startswith(BASE) or not n.endswith('.png') or not n.startswith('o_'+oid+'_'): continue
        if kind=='clutter': match=n==f'o_{oid}_clutter.png'
        else: match='optim' in n and ('no-wind' in n if kind=='no-wind' else 'wind' in n and 'no-wind' not in n)
        if match: candidates.append(u)
    candidates.sort(key=lambda u: ('multilook' not in u.lower(), 'depth' in u.lower(), 'resamp' in u.lower(),len(u)))
    if not candidates: raise RuntimeError('官方目錄未找到符合條件的 PNG，請使用官方檔案頁面。')
    result=[]
    for u in candidates[:8]:
        n=urllib.parse.unquote(u.rsplit('/',1)[-1]); p=folder/n
        if not p.exists():
            with urllib.request.urlopen(u,timeout=40) as r: blob=r.read(40_000_001)
            if len(blob)>40_000_000 or not blob.startswith(b'\x89PNG\r\n\x1a\n'): raise RuntimeError('非有效 PNG 或檔案過大')
            p.write_bytes(blob)
        result.append({'name':n,'url':'/cache/'+oid+'/'+kind+'/'+urllib.parse.quote(n),'source':u})
    manifest.write_text(json.dumps(result));return result
