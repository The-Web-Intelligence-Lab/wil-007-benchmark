"""Independent XPath checks on the captured, authored observations."""
from lxml import html
from pathlib import Path
import json,sys,hashlib,collections
def verify(src):
    def load(k):return json.loads((src/(k+'.json')).read_bytes())
    docs={r['id']:r for r in load('docs')}
    keys={r['id']:r for r in load('keys')}
    counts=collections.Counter()
    for r in load('rows'):
        k=keys[r['id']];s=docs[k['id']][r['variant']]
        assert hashlib.sha256(s.encode()).hexdigest()==r['input']
        assert type(r['cold'])==bool and r['ms']>0 and r['rssKiB']>0 and not r.get('error')
        tree=html.fromstring(r['dom']);ref=html.fromstring(s)
        def cells(root):
            return [[(x.tag,x.get('colspan','1'),x.get('rowspan','1'),x.text_content().strip()) for x in row.xpath('./td|./th')] for row in root.xpath('//tr')]
        assert cells(tree)==cells(ref)
        rows=tree.xpath('//tr[td]')
        label=k['rows'][k['row']][0]
        match=[tr for tr in rows if tr[0].text_content().strip()==label]
        assert len(match)==1 and match[0] is rows[k['row']]
        hdr=tree.xpath('//tr[th]')[-1]
        col=[i for i,x in enumerate(hdr) if x.text_content().strip()=='Closing']
        assert col==[k['column']] and match[0][col[0]].text_content().strip()==k['value']
        meta=[x.text_content() for x in tree.xpath('//h1|//p|//footer')]
        assert meta==([k['title'],k['meta'],k['note']] if r['variant']=='original' else [])
        counts[r['engine']+' '+r['variant']]+=1
    assert len(counts)==8 and set(counts.values())=={30}
    return dict(counts)
if __name__=='__main__':print(verify(Path(sys.argv[1])))
