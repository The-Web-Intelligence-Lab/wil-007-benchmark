# SPDX-License-Identifier: Apache-2.0
"""External-response exercise. No access to browser processes."""
import json,re,sys
from pathlib import Path
from v2 import amount,check
base=Path(__file__).resolve().parent
def score(records, expanded=False):
    if expanded:
        entries=map(json.loads,(base.parent/'dataset/references.jsonl').read_bytes().splitlines())
    else:
        entries=json.loads((base/'data/keys.json').read_bytes())
    keys={r['id']:r for r in entries}
    seen=set();out=[]
    for r in records:
        check(isinstance(r,dict) and isinstance(r.get('id'),str),'expected object with id')
        uid=r['id']
        check(uid in keys and uid not in seen,'unknown or repeated id')
        seen.add(uid);k=keys[uid]
        if r.get('status')=='abstain':
            check(set(r)=={'id','status'},'abstention fields')
            out.append(dict(id=uid,status='abstained',joint=False));continue
        check(set(r)==set('id status raw_value row column header_path'.split()) and r['status']=='answer','answer fields')
        h=r['header_path'];s=r['raw_value'];c=r['column']
        check(isinstance(s,str) and re.fullmatch(r'(?:[-−]?[0-9]+[.,][0-9]{2}|\([0-9]+[.,][0-9]{2}\))',s),'expected signed decimal string')
        check(isinstance(h,list) and h and all(isinstance(z,str) and z for z in h),'header path')
        check(type(r['row']) is int and r['row']>=0 and (c is None or type(c) is int and c>=0),'indices')
        flags=dict(value=amount(s)==amount(k['value']),header=h==k['path'],row=r['row']==k['row'],column=c==k['column'] if c!=None else None)
        out.append(dict(id=uid,status='unknown column' if c is None else 'scored',joint=all(flags.values()),**flags))
    check(bool(out),'empty response')
    return dict(submitted=len(out),omitted=len(keys)-len(out),joint=sum(x['joint'] for x in out),items=out)
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('answers',type=Path)
    parser.add_argument('--all',action='store_true',help='Use all 500 synthetic keys')
    args=parser.parse_args()
    try:print(json.dumps(score([json.loads(x) for x in args.answers.read_text().splitlines()],expanded=args.all),indent=2))
    except (ValueError,IndexError,OSError) as err:sys.exit(str(err))
