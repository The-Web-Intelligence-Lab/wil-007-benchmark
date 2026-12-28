from v2 import *
import unittest
here=Path(__file__).parent
def legacy():
    p=here/'v1'
    sys.path.insert(0,str(p))
    from score import grade
    rows=json.loads((p/'rows.json').read_bytes());keys=json.loads((p/'study-keys.json').read_bytes())
    k=next(k for k in keys if k['raw']=='65.20')
    r=next(x for x in rows if x['variant']=='original' and x['id']==k['id'])
    return {a:grade(dict(r,dom=r['dom'].replace(a,b)),k) for a,b in [('Closing','Other'),('Central','West'),('65.20','65.21')]}
class Mutations(unittest.TestCase):
    def setUp(self):
        src=Path(sys.argv[1]) if len(sys.argv)>1 else here/'data'
        if src.is_dir() and (src/'keys.json').is_file():
            a=json.loads((src/'keys.json').read_bytes());b=json.loads((src/'docs.json').read_bytes())
        else:raise ValueError('missing public fixtures')
        self.ks=a;self.docs={r['id']:r for r in b}
    def fixture(self,n):
        k=self.ks[n];d=self.docs[k['id']];i=k['row'];j=k['column']
        r=dict(id=k['id'],engine='blood',variant='original',input=sha(d['original'].encode()),ms=1,rssKiB=1,dom=d['original'])
        return r,k,d,locator(r,k,'0.1.6')
    def test_v1(self):
        self.assertEqual(legacy(),{'Closing':'success','Central':'success','65.20':'wrong'})
    def test_mutations(self):
        for i in range(10):
            r,k,d,loc=self.fixture(i)
            def assess(s):
                return evaluate(dict(r,dom=s),k,d,'0.1.6',loc)
            t=r['dom'];self.assertEqual(assess(t)['joint'],'correct')
            for a,b,dim in [(k['date'],'1900-01-01','context'),(k['unit'],'dozens','context'),(k['currency'],'XXX','context'),(k['note'],'Other','context'),('Closing','Other','semantic'),(k['rows'][k['row']][0],'Other','semantic'),(k['value'],k['value'][:-1],'normalized'),('tbody','thead','structural')]:
                self.assertNotEqual(assess(t.replace(a,b))[dim],'correct',(i,a))
            if i in (1,2,7):self.assertEqual(assess(t.replace(k['value'],k['value'].strip('−-()')))['normalized'],'incorrect')
            if i in (4,8):self.assertEqual(assess(t.replace('<td></td>',''))['structural'],'incorrect')
            if i==3:
                self.assertEqual(assess(t.replace('Prior','Closing'))['semantic'],'ambiguous')
                self.assertEqual(evaluate(r,k,d,'0.1.6',dict(loc,column=1))['evidence'],'incorrect')
            if i==6:
                self.assertEqual(assess(t.replace('colspan="2"','colspan="1"'))['structural'],'incorrect')
                self.assertEqual(assess(t.replace('>Settlement<','>Other<'))['semantic'],'incorrect')
            for diff in [dict(id='wrong'),dict(version='bad'),dict(box=[0,0,9,9]),dict(source='bad')]:
                self.assertEqual(evaluate(r,k,d,'0.1.6',dict(loc,**diff))['evidence'],'incorrect')
            for diff in [dict(input='invalid'),dict(dom=''),dict(ms=None)]:
                self.assertRaises(ValueError,bind,dict(r,**diff),k,d)
            g=dict(r,engine='firefox',ax='x',text='x',boxes=[[-1,0,1,2]]*len(k['head'])*3)
            self.assertRaises(ValueError,bind,g,k,d)
            simple=dict(r,variant='simple',dom=d['simple'],input=sha(d['simple'].encode()))
            self.assertEqual(evaluate(simple,k,d,'0.1.6',locator(simple,k,'0.1.6'))['context'],'unavailable')
if __name__=='__main__':
    print('v1',legacy())
    unittest.main(argv=[sys.argv[0]])
