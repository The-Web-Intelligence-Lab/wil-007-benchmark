# SPDX-License-Identifier: Apache-2.0
"""Recount sealed decisions without inferring new answers."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import generate

here = Path(__file__).resolve().parent
benchmark = here.parent / 'benchmark'

def records(name):
    return [json.loads(line) for line in (here / name).read_bytes().splitlines()]

def recount(rows):
    totals = {'n': len(rows)}
    for name in ('A_answer','B_answer','both','joint_agree','abstain','region','invalid','A2_B1','A2_B2'):
        totals[name] = sum(r[name] for r in rows)
    for reader in 'AB':
        for field in ('value','column','header','joint'):
            totals[reader+'_'+field] = sum(r[field+'_'+reader] for r in rows)
    totals['same'] = sum(r['value_agree'] for r in rows)
    totals['same_wrong_index'] = sum(r['value_agree'] and r['column_agree'] and not r['column_A'] for r in rows)
    return totals

def main():
    if not __debug__: raise SystemExit('Enable assertions')
    with TemporaryDirectory() as d:
        generate.write(Path(d))
        for name in ('documents.jsonl','references.jsonl'):
            assert (Path(d)/name).read_bytes() == (here/name).read_bytes()
    docs, keys, flags = map(records, ('documents.jsonl','references.jsonl','flags.jsonl'))
    assert len(docs)==len(keys)==len(flags)==len({r['id'] for r in flags})==500
    images = records('image-keys.jsonl')
    assert len(images)==500
    complete = [k | im for k,im in zip(keys,images)]
    assert complete[:30]==json.loads((benchmark/'data/keys.json').read_bytes())
    for k,im in zip(keys,images):
        assert im['id']==k['id'] and im['clip']==[50,50,980,580]
        assert k['rows'][k['row']][k['column']]==k['value']
        bounds = [85,405,670,995] if len(k['head'])==3 else [85,375,590,693,995]
        c=k['column']
        y=237 if k['stratum']==6 else 212
        assert im['box']==[bounds[c]-50,y+68*(k['row']+1)-50,bounds[c+1]-bounds[c],68]
        assert all(len(bytes.fromhex(im[n]))==32 for n in ('full','crop'))
    original = json.loads((benchmark/'data/docs.json').read_bytes())
    assert len(original)==30 and original==[generate.markup(k) for k in keys[:30]]
    for i,(doc,k,r) in enumerate(zip(docs,keys,flags)):
        assert doc['id']==k['id']==r['id'] and k['stratum']==r['stratum']==i%10
        assert r.keys()==flags[0].keys()
        assert all(type(v) is bool for n,v in r.items() if n not in ('id','stratum'))
        assert r['both']==(r['A_answer'] and r['B_answer'])
        assert not r['value_agree'] or r['both']
        assert (r['A2_B1'] + r['A2_B2']) == (i%10==8)
    assert [recount(flags[i::10]) for i in range(10)] == json.loads((benchmark/'visual.json').read_bytes())
    print('500 fixture and key pairs regenerated. All ten flag summaries match.')

if __name__=='__main__': main()
