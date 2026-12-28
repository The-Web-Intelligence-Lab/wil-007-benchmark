# SPDX-License-Identifier: Apache-2.0
"""One drawing specification for the original SVG and PNG."""
from pathlib import Path
from xml.sax.saxutils import escape
import json,os
from PIL import Image,ImageDraw,ImageFont
from typeset import render
p=Path(__file__).resolve().parent
def figure(out,a):
    k=json.loads((p.parent/'benchmark/data/keys.json').read_bytes())[8]
    assert k['id']=='3f8634a8c5f66ed8' and k['column']==3 and k['row']==1
    assert k['rows'][1]==['Central','197.49','','507.58']
    w,h=1240,950
    im=Image.new('RGB',(w,h),'white');d=ImageDraw.Draw(im)
    ink='#103244';green='#006558';rust='#893913'
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc">','<title id="title">One amount, two ways to count</title>','<desc id="desc">Reconstructed Central row. Closing is visible at index two. A blank source cell puts it at physical index three.</desc>']
    def rect(x,y,width,height,color):
        s.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{color}"/>')
        d.rectangle((x,y,x+width-1,y+height-1),color)
    def label(x,y,t,size=36,c=ink,b=False):
        f=ImageFont.load_default(size=size)
        assert x+d.textlength(t,font=f)<w-20,t
        d.text((x,y),t,anchor='ls',font=f,fill=c,stroke_width=int(b),stroke_fill=c)
        s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-family="Arial, sans-serif" font-weight="{700 if b else 400}">{escape(t)}</text>')
    rect(0,0,w,h,'#f7f7ef')
    label(54,58,'WIL-007    /    RECONSTRUCTION     +     ZERO-BASED INDICES',26,green,True)
    label(52,132,'Where is the closing amount?',58,ink,True)
    label(55,191,'A   /   Visible text in the reader image',33,green,True)
    label(55,241,k['date']+'     '+k['currency']+' units',31)
    for j,y in enumerate([265,590]):
        rect(54,y,1130,71,'#dcebe8');rect(54,y+71,1130,80,'white')
        if j:rect(687,y,192,151,'#ffe3b3')
        for i,x in enumerate([77,434,707,904]):
            if j:
                if i:rect(x-21,y,2,151,'#7b9496')
                label(x,y+199,'Index '+str(i),29,rust if i==2 else green)
            label(x,y+49,k['head'][i],39,ink,True)
            label(x,y+126,k['rows'][1][i] or ('empty' if j else ''),40,rust if i==2 else ink)
    label(55,474,'OCR and vision model     507.58 USD     /     index 2',36,ink,True)
    label(55,563,'B   /   Authored grid with the empty cell revealed',33,green,True)
    rect(0,839,1240,111,ink)
    label(55,906,'Source     507.58 USD     /     index 3     /     same heading',36,'white',True)
    s.append('</svg>')
    (out/'central.svg').write_text('\n'.join(s)+'\n')
    im.save(out/'central.png')
def publish(out,a,metrics):
    figure(out,a)
    for name in ['manuscript','technical-note','summary-fr']:
        render(p/(name+'.md'),out/(name+'.pdf'),out)
