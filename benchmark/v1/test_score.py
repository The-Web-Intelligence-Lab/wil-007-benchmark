from score import *
import unittest,copy
class Checks(unittest.TestCase):
    def test_failures(self):
        rows,docs,keys=[json.loads((base/n).read_bytes()) for n in ['rows.json','study-inputs.json','study-keys.json']]
        for bad in [rows[:-1],rows[:-1]+rows[:1],[dict(rows[0],input='wrong')]+rows[1:],[dict(rows[0],dom='')]+rows[1:]]:
            self.assertRaises(ValueError,score,bad,docs,keys)
        for diff,status in [({'error':'Error'},'error'),({'error':'Error','timeout':True},'timeout'),({'dom':'<table></table>'},'abstain'),({'dom':rows[0]['dom'].replace(keys[0]['raw'],'777')},'wrong')]:
            self.assertEqual(grade(dict(rows[0],**diff),keys[0]),status)
if __name__=='__main__':unittest.main()
