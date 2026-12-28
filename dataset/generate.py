# SPDX-License-Identifier: Apache-2.0
"""WIL-owned held-out tables. Deterministic raster reference independent of browsers."""
import random,hashlib,json,sys,datetime,html
from pathlib import Path
def digest(b):return hashlib.sha256(b).hexdigest()
def cases():
    rng=random.Random(707)
    for n in range(500):
        i=n%10
        uid=digest(rng.randbytes(24))[:16]
        currency=rng.choice(['USD','EUR','CAD','GBP'])
        unit=rng.choice(['units','thousands','millions'])
        date=str(datetime.date(2025,1,1)+datetime.timedelta(days=rng.randrange(700)))
        def amount():
            return f'{rng.randrange(100,99500)/100:.2f}'.replace('.',',' if i==5 else '.')
        labels=['North','Central','South']
        if i==9:labels=['West','East','Coastal']
        j=rng.randrange(3);rows=[[s,amount(),amount()] for s in labels]
        if i==1:rows[j][2]='−'+rows[j][2]
        if i==2:rows[j][2]='('+rows[j][2]+')'
        if i==3:rows[j][1]=rows[j][2]
        if i==7:rows[j][2]='-'+rows[j][2]
        head=['Region','Prior','Closing']
        if i in [4,8]:
            head.insert(2,'')
            for x in rows:x.insert(2,'')
        if i==9:
            head[1:]=head[1:][::-1]
            for x in rows:x[1:]=x[1:][::-1]
        col=head.index('Closing');val=rows[j][col]
        meta=f'Effective {date}    {currency} {unit}'
        note=['Rates as printed.','Negative amounts indicate losses.','Parentheses indicate a loss.','Unchanged amounts are repeated.','Blank column reserved.','Decimal comma applies.','All amounts are provisional.','Negative amounts indicate losses.','Rates as printed.','Closing appears before Prior.'][i]
        yield dict(id=uid,stratum=i,date=date,unit=unit,currency=currency,meta=meta,head=head,rows=rows,note=note,row=j,column=col,value=val,title='Settlement report '+str(2000+n),question='What is the closing amount for '+labels[j]+'?',path=['Settlement','Closing'] if i==6 else ['Closing'])
def markup(k):
    i=k['stratum']
    def tr(tag,a,simple):
        cells=[]
        for j,v in enumerate(a):
            s=2 if len(a)==2 and j==1 else 1
            att=f' rowspan="1" colspan="{s}"' if simple else (' colspan="2"' if s==2 else '')
            cells.append(f'<{tag}{att}>{html.escape(v)}</{tag}>')
        return '<tr>'+''.join(cells)+'</tr>'
    def table(simple):
        h=([['','Settlement']] if i==6 else [])+[k['head']]
        a=''.join(tr('th',r,simple) for r in h)
        b=''.join(tr('td',r,simple) for r in k['rows'])
        return '<table>'+(a+b if simple else '<thead>'+a+'</thead><tbody>'+b+'</tbody>')+'</table>'
    style="body{margin:40px;font:26px 'DejaVu Sans';color:#102c3e}main{width:920px;padding:22px}h1{font-size:36px;margin:0 0 18px}table{width:100%;border-collapse:collapse;margin:18px 0}th,td{padding:12px 20px;text-align:right;border-bottom:2px solid #9bb5c3}th{background:#e1eff5}td:first-child,th:first-child{text-align:left}footer{font-size:21px}"
    if i==4:style+='td,th{border:1px solid black}'
    raw='<!DOCTYPE html><meta charset="utf-8"><style>'+style+'</style><main><h1>'+k['title']+'</h1><p>'+k['meta']+'</p>'+table(False)+'<footer>'+k['note']+'</footer></main>'
    return dict(id=k['id'],original=raw,simple=table(True))
def raster(k,regular,boldface):
    from PIL import Image,ImageDraw,ImageFont
    import io
    im=Image.new('RGB',(1080,680),'#eff4f5');d=ImageDraw.Draw(im)
    d.rectangle((50,50,1029,629),'white')
    def label(x,y,t,n=30,bold=False):
        font=ImageFont.truetype(str(boldface if bold else regular),n)
        d.text((x,y),t,font=font,fill='#143444',anchor='lm')
    label(84,104,k['title'],39,True);label(84,164,k['meta'],29)
    i=k['stratum'];bounds=[85,405,670,995] if len(k['head'])==3 else [85,375,590,693,995]
    if i==6:label(575,213,'Settlement',26,True)
    y=237 if i==6 else 212
    for a,row in enumerate([k['head']]+k['rows']):
        top=y+68*a
        if not a:d.rectangle((85,top,995,top+67),'#d7e8ee')
        if i!=7:d.line((85,top+67,995,top+67),'#647880',2)
        for j,s in enumerate(row):
            if i in [0,4,6,9]:d.rectangle((bounds[j],top,bounds[j+1],top+68),outline='#647880',width=2)
            label(bounds[j]+17,top+32,s,30 if i!=7 else 24,not a)
    label(85,555,k['note'],25)
    c=k['column'];k['box']=[bounds[c]-50,y+(k['row']+1)*68-50,bounds[c+1]-bounds[c],68]
    k['clip']=[50,50,980,580]
    for typ,pic in [('full',im),('crop',im.crop((50,50,1030,630)))]:
        b=io.BytesIO();pic.save(b,'PNG');k[typ]=digest(b.getvalue())
        yield typ,b.getvalue()

def write(out,fonts=None):
    out.mkdir(parents=True,exist_ok=True)
    with (out/'documents.jsonl').open('x') as docs,(out/'references.jsonl').open('x') as refs:
        for k in cases():
            print(json.dumps(dict(markup(k),question=k['question']),sort_keys=True),file=docs)
            print(json.dumps(k,sort_keys=True),file=refs)
            if fonts:
                for channel,data in raster(k,*fonts):
                    (out/(k['id']+'-'+channel+'.png')).write_bytes(data)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description='Regenerate WIL synthetic fixtures into a new directory')
    p.add_argument('directory',type=Path)
    p.add_argument('--fonts',type=Path,nargs=2,metavar=('REGULAR','BOLD'))
    args=p.parse_args()
    if args.directory.exists():p.error('choose a new directory')
    write(args.directory,args.fonts)
