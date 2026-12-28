"""WIL-007 v2 for controlled, unnested, explicit table markup only."""
from html.parser import HTMLParser
from decimal import Decimal
from pathlib import Path
from collections import Counter
import hashlib,re,json,math,statistics,csv,sys
def check(ok,why):
    if not ok:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return ' '.join(s.split())
def amount(s):
    s=s.strip().replace('−','-').replace(',','.')
    if s.startswith('(') and s.endswith(')'):s='-'+s[1:-1]
    return Decimal(s) if re.fullmatch(r'-?\d+\.\d{2}',s) else None
class Grid(HTMLParser):
    def __init__(self,s):
        super().__init__();self.rows=[];self.groups=[];self.cell=None;self.group=None;self.block=None;self.ctx={};self.tables=0
        self.feed(s);self.close()
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=='table':self.tables+=1
        if t in ['thead','tbody','tfoot']:self.group=t
        if t in ['h1','p','footer']:self.block=t;self.ctx.setdefault(t,[])
        if t=='tr':self.rows.append([]);self.groups.append(self.group)
        if t in ['th','td']:
            self.cell=[t,a.get('rowspan','1'),a.get('colspan','1'),'']
            self.rows[-1].append(self.cell)
    def handle_data(self,s):
        if self.cell:self.cell[-1]+=s
        if self.block:self.ctx[self.block].append(s)
    def handle_endtag(self,t):
        if t in ['td','th']:self.cell=None
        if t==self.group:self.group=None
        if t==self.block:self.block=None
    def shape(self):
        return [[v[:3]+[not norm(v[-1])] for v in row] for row in self.rows]
    def metadata(self):return {k:norm(''.join(v)) for k,v in self.ctx.items()}
def status(b):return 'correct' if b else 'incorrect'
def bind(r,k,doc):
    check(r['id']==k['id']==doc['id'] and r['input']==sha(doc[r['variant']].encode()),'swapped input')
    check(r['variant'] in ['simple','original'] and r['engine'] in ['blood','lightpanda','chromium','firefox'],'unknown adapter')
    if r.get('error'):return
    check(all(r.get(f) for f in ['dom','rssKiB','ms']) and math.isfinite(r['ms']) and r['ms']>0,'incomplete trace')
    if r['engine'] in ('chromium','firefox'):
        check(all(f in r for f in ['ax','text']),'missing channel')
        if r['variant']=='original':
            check(len(r.get('boxes',[]))==len(k['head'])*len(k['rows']),'missing boxes')
            for box in r['boxes']:
                x,y,w,h=box
                check(all(math.isfinite(v) for v in box) and 0<=x<x+w<=1080 and 0<=y<y+h<=680,'invalid coordinates')
            for f in ['full','crop']+(['pdf'] if r['engine']=='chromium' else []):
                check(re.fullmatch('[0-9a-f]{64}',r.get(f,'')),'missing capture hash')
def locator(r,k,version):
    i=k['row'];j=k['column'];idx=i*len(k['head'])+j
    return dict(id=k['id'],version=version,engine=r['engine'],source=r['input'],variant=r['variant'],row=i,column=j,box=r.get('boxes',[None]*(idx+1))[idx],frame=r.get('full'))
def evaluate(r,k,doc,version,citation):
    bind(r,k,doc)
    dims=['raw','normalized','structural','semantic','context','evidence','joint']
    if r.get('error'):return {**dict.fromkeys(dims,'unavailable'),'joint':'timeout' if r.get('timeout') else 'error'}
    p=Grid(r['dom']);q=Grid(doc[r['variant']]);j=k['column'];h=len(k['path']);i=k['row']+h
    simple=r['variant']=='simple'
    valid=p.tables==1 and not p.cell
    try:val=norm(p.rows[i][j][-1])
    except IndexError:val=''
    v=amount(val)
    num=status(v is not None and v==amount(k['value'])) if val else 'abstained'
    structural=valid and p.shape()==q.shape() and (p.groups==q.groups if not simple else len(set(p.groups))==1)
    try:
        labels=[norm(row[0][-1]) for row in p.rows[h:]]
        path=[]
        for row in p.rows[:h]:
            expanded=[norm(c[-1]) for c in row for _ in range(min(10,max(0,int(c[2]))))]
            if expanded[j]:path.append(expanded[j])
        label=k['rows'][k['row']][0]
        sem=status(labels[k['row']]==label and path==k['path'])
        if labels.count(label)>1 or [norm(c[-1]) for c in p.rows[h-1]].count('Closing')>1:sem='ambiguous'
    except (IndexError,ValueError):sem='incorrect'
    ctx='unavailable' if simple else status(p.metadata()==q.metadata() and len(q.metadata())==3)
    evidence=status(citation==locator(r,k,version) and valid and bool(val))
    a=dict(raw=status(val==k['value']) if val else 'abstained',normalized=num,structural=status(structural),semantic=sem,context=ctx,evidence=evidence)
    a['joint']='unavailable' if simple else ('correct' if all(t=='correct' for t in a.values()) else 'incorrect')
    a['pixel_locator']='not applicable' if not r.get('boxes') else evidence
    return a
def summarize(rows,keys,docs,versions):
    ks={k['id']:k for k in keys};ds={d['id']:d for d in docs}
    check(len(ks)==len(keys)==len(ds)==len(docs)==30 and ks.keys()==ds.keys(),'documents')
    seen=set();out=[];tally=[];timings=[]
    for r in rows:
        uid,e,v=[r[f] for f in ['id','engine','variant']]
        code=(uid,e,v);check(code not in seen and uid in ks,'duplicate or cross-document');seen.add(code)
        k=ks[uid];version=versions[e];bind(r,k,ds[uid])
        loc=None if r.get('error') else locator(r,k,version)
        scores=evaluate(r,k,ds[uid],version,loc)
        out.append(dict(id=uid,engine=e,version=version,variant=v,citation=loc,**scores,**{f:('unavailable' if f not in r else status(k['value'] in r[f])) for f in ['ax','text']}))
    check(len(seen)==240,'incomplete batch')
    for e in sorted(versions):
        for v in ['original','simple']:
            a=[r for r in out if r['engine']==e and r['variant']==v]
            for dim in ['raw','normalized','structural','semantic','context','evidence','joint','pixel_locator','ax','text']:
                counts=Counter(r.get(dim,'unavailable') for r in a)
                tally.append(dict(engine=e,variant=v,metric=dim,n=len(a),**{k:counts[k] for k in ['correct','incorrect','ambiguous','abstained','unavailable','not applicable','error','timeout']}))
        for cold in [True,False]:
            a=[r for r in rows if r['engine']==e and r['cold']==cold and not r.get('error')]
            t=sorted(r['ms'] for r in a)
            def pct(p):return round(t[math.ceil(p*len(t))-1],3) if t else None
            timings.append(dict(engine=e,mode='cold' if cold else 'warm',n=len(t),p50=pct(.5),p95=pct(.95) if len(t)>=20 else None,p99=pct(.99) if len(t)>=100 else None,peak_sample_kib=max((r['rssKiB'] for r in a),default=None),requests_per_service_second=round(len(t)*1000/sum(t),3) if t else None))
    return out,tally,timings
def replay(src,dest):
    src=Path(src);dest=Path(dest);dest.mkdir(parents=True,exist_ok=False)
    load=lambda f:json.loads((src/f).read_bytes())
    for f,s in load('inputs.lock').items():check(sha((src/f).read_bytes())==s,'input digest')
    out,a,b=summarize(*(load(n+'.json') for n in ['rows','keys','docs','versions']))
    for name,items in [('scores',out),('metrics',a),('timing',b)]:
        (dest/(name+'.json')).write_text(json.dumps(items,indent=1,sort_keys=True)+'\n')
        if name!='scores':
            with (dest/(name+'.csv')).open('w') as f:
                w=csv.DictWriter(f,list(items[0]),lineterminator='\n');w.writeheader();w.writerows(items)
    return a
if __name__=='__main__':replay(*sys.argv[1:])
