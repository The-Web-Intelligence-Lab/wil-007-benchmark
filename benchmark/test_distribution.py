# SPDX-License-Identifier: Apache-2.0
import json,unittest,tempfile,shutil
from score_response import base,score
import v2
class Distribution(unittest.TestCase):
    def test_full_fixture_set(self):
        keys=map(json.loads,(base.parent/'dataset/references.jsonl').read_bytes().splitlines())
        answers=[dict(id=k['id'],status='answer',raw_value=k['value'],row=k['row'],
                      column=k['column'],header_path=k['path']) for k in keys]
        self.assertEqual(score(answers,expanded=True)['joint'],500)
        answers[-1]['column']=None
        self.assertEqual(score(answers,expanded=True)['joint'],499)
        self.assertRaises(ValueError,score,answers)

    def test_submission(self):
        keys=json.loads((base/'data/keys.json').read_bytes())
        def answer(k):
            return dict(id=k['id'],status='answer',raw_value=k['value'],row=k['row'],column=k['column'],header_path=k['path'])
        self.assertEqual(score(list(map(answer,keys)))['joint'],30)
        r=answer(keys[8])
        for diff in [dict(raw_value='507.59'),dict(header_path=['Other']),dict(column=2),dict(column=None)]:
            self.assertEqual(score([dict(r,**diff)])['joint'],0)
        self.assertEqual(score([dict(answer(keys[6]),header_path=['Closing'])])['joint'],0)
        self.assertEqual(score([dict(answer(keys[1]),raw_value=keys[1]['value'][1:])])['joint'],0)
        self.assertFalse(score([dict(id=r['id'],status='abstain')])['joint'])
        for batch in [[],[r,r],[{}],[dict(r,column=True)],[dict(r,raw_value='x')],[dict(r,status='abstain')]]:
            self.assertRaises(ValueError,score,batch)
    def test_integrity(self):
        with tempfile.TemporaryDirectory() as t:
            src=base.__class__(t)/'data'
            shutil.copytree(base/'data',src)
            with (src/'rows.json').open('ab') as f:f.write(b' ')
            self.assertRaises(ValueError,v2.replay,src,src.parent/'out')
if __name__=='__main__':unittest.main()
