"""Python 3.12.16, standard library. Re-score sealed WIL controls."""
from html.parser import HTMLParser
import json,sys,math,csv,hashlib
from pathlib import Path
base=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
class Table(HTMLParser):
    def __init__(self):
        super().__init__();self.rows=[];self.cell=False
    def handle_starttag(self,t,a):
        if t=='tr':self.rows.append([])
        if t in ['td','th']:self.cell=True;self.rows[-1].append('')
    def handle_data(self,s):
        if self.cell:self.rows[-1][-1]+=s
    def handle_endtag(self,t):
        if t in ['td','th']:self.cell=False
def grade(x,k):
    if x.get('error'):return 'timeout' if x.get('timeout') else 'error'
    p=Table();p.feed(x['dom'])
    try:v=p.rows[k['gridrow']][k['column']].strip()
    except IndexError:return 'abstain'
    return 'success' if v==k['raw'] else 'wrong' if v else 'abstain'
def timing(rows):
    if not rows:return None
    t=sorted(x['ms'] for x in rows)
    return dict(n=len(t),p50_ms=t[math.ceil(.5*len(t))-1],p95_ms=t[math.ceil(.95*len(t))-1],p99_ms=t[math.ceil(.99*len(t))-1] if len(t)>=100 else None,peak_sample_kib=max(x['rssKiB'] for x in rows),service_rate_hz=1000*len(t)/sum(t))
def score(rows,docs,keys):
    engines=['blood','chromium','firefox','lightpanda']
    variants=['original','simple']
    index={(d['id'],e,v):sha(d[v].encode()) for d in docs for e in engines for v in variants}
    if len(index)!=48 or len(rows)!=48 or len(keys)!=6:raise ValueError('incomplete')
    k={x['id']:x for x in keys}
    for x in rows:
        if index.pop((x['id'],x['engine'],x['variant']),None)!=x['input']:raise ValueError('wrong input or duplicate')
        if not x.get('error') and (not x.get('dom') or not math.isfinite(x['ms']) or x['ms']<=0):raise ValueError('incomplete')
    summary=[];times={}
    for e in engines:
        group=[x for x in rows if x['engine']==e]
        times[e]={s:timing([x for x in group if x['cold']==c and 'ms' in x]) for s,c in [('cold',True),('warm',False)]}
        for v in variants:
            a=[x for x in group if x['variant']==v]
            status=[grade(x,k[x['id']]) for x in a]
            d=dict(engine=e,variant=v,n=len(a),**{s:status.count(s) for s in ['success','wrong','abstain','timeout','error']})
            for attr in ['text','ax']:
                d[attr+'_available']=sum(attr in x for x in a)
                d[attr+'_contains']=sum(k[x['id']]['raw'] in x.get(attr,'') for x in a)
            for attr in ['full','pdf']:d[attr]=sum(attr in x for x in a)
            summary.append(d)
    return dict(summary=summary,timing=times)
def main():
    if len(sys.argv)!=2:raise SystemExit('python3 score.py NEW_DIRECTORY')
    output=Path(sys.argv[1]);output.mkdir()
    for l in (base/'SHA256SUMS').read_text().splitlines():
        h,n=l.split('  ');p=base/n
        if p.is_symlink() or sha(p.read_bytes())!=h:raise ValueError(n)
    r=score(*(json.load(open(base/n)) for n in ['rows.json','study-inputs.json','study-keys.json']))
    for n,data in [('engines.json',r),('engines.csv',r['summary'])]:
        path=output/n
        if n.endswith('json'):path.write_text(json.dumps(data,indent=2)+'\n')
        else:
            with open(path,'w',newline='') as f:
                w=csv.DictWriter(f,list(data[0]),lineterminator='\n');w.writeheader();w.writerows(data)
        if path.read_bytes()!=(base/n).read_bytes():raise ValueError(n)
    print('Verified 6 documents, 48 paired-condition engine observations.')
if __name__=='__main__':main()
