import json,re,sqlite3
from pathlib import Path

def build(root):
    rows={}; count=0
    for line in (root/'data/catalog.txt').open(encoding='utf-8-sig'):
        if not line.startswith('MEX,'): continue
        r=line.rstrip('\n\r').split(',\t'); m=re.fullmatch(r'o_(\d+)_(.*)',r[4]); oid,kind=m.groups(); count+=1
        obj=rows.setdefault(oid,{'id':oid,'products':{},'lat':None,'lon':None,'time':''})
        obj['products'][kind]=[r[8],r[9]]
        if r[6] and r[7]: obj.update(lat=float(r[6]),lon=float(r[7])%360,time=r[5])
    data=list(rows.values()); assert all(len(o['products'])==4 for o in data)
    db=sqlite3.connect(root/'data/orbits.sqlite'); db.executescript('DROP TABLE IF EXISTS products; DROP TABLE IF EXISTS orbits; CREATE TABLE orbits(id TEXT PRIMARY KEY,lat REAL,lon REAL,time TEXT); CREATE TABLE products(orbit TEXT,kind TEXT,detail TEXT,files TEXT,PRIMARY KEY(orbit,kind));')
    db.executemany('INSERT INTO orbits VALUES(?,?,?,?)',[(o['id'],o['lat'],o['lon'],o['time']) for o in data]); db.executemany('INSERT INTO products VALUES(?,?,?,?)',[(o['id'],k,*v) for o in data for k,v in o['products'].items()]);db.commit();db.close()
    (root/'data/orbits.json').write_text(json.dumps(data,separators=(',',':')),encoding='utf-8'); return data,count
