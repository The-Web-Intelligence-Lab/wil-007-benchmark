# SPDX-License-Identifier: Apache-2.0
"""Small fixed-page typesetter for the supplied manuscript and note."""
from pathlib import Path
import os,sys,re
os.environ['SOURCE_DATE_EPOCH']='1798416000'
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit,ImageReader
from reportlab.lib.pagesizes import A4
from PIL import Image
ink='#15363d';teal='#006d62';muted='#455d60'
def render(source,out,images):
    w,h=A4
    c=canvas.Canvas(str(out),pagesize=A4,invariant=1,pageCompression=1)
    c.setAuthor('Jerry Davis NDJANA MENGUE | The Web Intelligence Lab')
    c.setTitle(source.read_text().splitlines()[0][2:])
    def text(x,y,s,f,n,col=ink):
        assert x+c.stringWidth(s,f,n)<w-39,(s,n)
        c.setFillColor(HexColor(col));c.setFont(f,n);c.drawString(x,y,s)
        for url in re.findall(r'https://[^ ]+',s):
            left=x+c.stringWidth(s.split(url)[0],f,n)
            c.linkURL(url,(left,y-1,left+c.stringWidth(url,f,n),y+n),relative=0,thickness=0)
    for no,page in enumerate(source.read_text().split('\n---\n'),1):
        text(53,h-49,'THE WEB INTELLIGENCE LAB     /     WIL-007', 'Helvetica-Bold',9,teal)
        text(409,h-49,'RESEARCH     /     PREPRINT', 'Helvetica',8,muted)
        c.setStrokeColor(HexColor('#afc9c4'));c.line(53,h-62,w-53,h-62)
        y=h-97
        for line in page.strip().splitlines():
            if not line:continue
            if line.startswith('!['):
                name=Path(line.split('](')[-1][:-1]).name;p=images/name
                with Image.open(p) as im:height=430*im.height/im.width
                c.drawImage(ImageReader(str(p)),82,y-height+6,width=430,height=height)
                y-=height+9;continue
            if line.startswith('|'):
                cells=[s.strip() for s in line.strip('|').split('|')]
                if cells[0].startswith('---'):continue
                header=cells[0] in ('Measure','Engine','Primary FX');cells[0]=cells[0].lstrip('*')
                c.setFillColor(HexColor(ink if header else '#eef4f1'))
                c.rect(53,y-6,488,20,stroke=0,fill=1)
                step=370/(len(cells)-1)
                for j,v in enumerate(cells):
                    font='Helvetica-Bold' if header or not j else 'Helvetica'
                    assert c.stringWidth(v,font,9.4)<(110 if j==0 else step-3),v
                    text(60 if j==0 else 174+(j-1)*step,y,v,font,9.4,'#ffffff' if header else ink)
                y-=21;continue
            if line.startswith('# '):s,f,n,lh,col=line[2:],'Helvetica-Bold',23,28,ink
            elif line.startswith('## '):y-=7;s,f,n,lh,col=line[3:],'Helvetica-Bold',13,17,teal
            elif line.startswith('> '):s,f,n,lh,col=line[2:],'Helvetica',9.7,13,muted
            else:s,f,n,lh,col=line,'Times-Roman',12,16.1,ink
            for row in simpleSplit(s,f,n,485):
                text(53,y,row,f,n,col);y-=lh
            y-=8
        print(source.stem,no,round(y))
        assert y>43,(source,no,y)
        c.line(53,51,w-53,51)
        text(53,32,'Jerry Davis NDJANA MENGUE     /     December 2026', 'Helvetica',9,muted)
        text(459,32,'WIL-007    /     %02d'%no,'Helvetica-Bold',9,teal)
        c.showPage()
    c.save()
