# SPDX-License-Identifier: Apache-2.0
"""Offline rebuild from the public inputs. Run without -O."""
from pathlib import Path
import sys,tempfile,subprocess,hashlib,json,random,statistics,collections,math
root=Path(__file__).resolve().parent
b=root/'benchmark'
sys.path[:0]=[str(b),str(root/'paper')]
import v2
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def verify_png(generated, reference):
    from PIL import Image
    with Image.open(generated) as actual, Image.open(reference) as expected:
        for img in (actual, expected):
            if (img.format, img.mode, getattr(img, 'n_frames', None)) != ('PNG', 'RGB', 1):
                raise ValueError('Expected a single RGB PNG: ' + str(img.filename))
        if actual.size != expected.size or actual.tobytes() != expected.tobytes():
            raise ValueError('PNG pixel mismatch: ' + generated.name)
    if digest(generated) != digest(reference):
        print('PNG pixels match; encoded bytes differ:', generated.name)

def aggregate():
    fx=load(b/'fx.json');visual=load(b/'visual.json')
    out={'visual':{k:sum(x[k] for x in visual) for k in visual[0]},'hidden':visual[8]}
    for grade in 'CD':
        g=[x for x in fx if x['grade']==grade]
        counts={k:sum(x[k] for x in g) for k in g[0] if k!="grade"}
        gains=[(x['win']-x['loss'])/x['n'] for x in g]
        rng=random.Random(707)
        dist=sorted(statistics.mean(rng.choices(gains,k=len(gains))) for _ in range(5000))
        out[grade]=dict(counts,groups=len(g),ties=counts['n']-counts['win']-counts['loss'],macro=statistics.mean(gains),micro=(counts['win']-counts['loss'])/counts['n'],interval=[dist[124],dist[4874]])
    return out
def run(*args):subprocess.run([sys.executable,'-B',*args],cwd=root,check=True)
def main():
    if not __debug__:sys.exit('Enable assertions')
    for line in (root/'CHECKSUMS').read_text().splitlines():
        p=root/line[66:]
        if p.is_symlink() or digest(p)!=line[:64]:sys.exit('Integrity error: '+p.name)
    run('dataset/verify.py')
    a=aggregate()
    assert a==load(b/'expected/aggregate.json')
    with tempfile.TemporaryDirectory() as tmp:
        dest=Path(tmp)
        run('benchmark/v1/test_score.py')
        run('benchmark/v1/score.py',dest/'legacy')
        run('benchmark/test_v2.py',b/'data')
        run('benchmark/test_distribution.py')
        run('benchmark/score_response.py',b/'example.jsonl')
        metrics=v2.replay(b/'data',dest/'scores')
        for f in (dest/'scores').iterdir():assert digest(f)==digest(b/'expected'/f.name)
        cols=a['hidden']
        print('Unmarked blanks: same wrong physical index',cols['same_wrong_index'],'of',cols['n'])
        print('FX: INCONCLUSIVE. Equal-publisher difference %.2f pp'%(100*a['C']['macro']))
        if '--full' in sys.argv:
            import independent,build
            print(independent.verify(b/'data'))
            output=Path(sys.argv[sys.argv.index('--full')+1])
            output.mkdir(parents=True,exist_ok=False)
            build.publish(output,a,metrics)
            figures = root/'paper/figures'
            if digest(output/'central.svg') != digest(figures/'central.svg'):
                raise ValueError('SVG digest mismatch')
            verify_png(output/'central.png', figures/'central.png')
    print('Offline checks passed.')
if __name__=='__main__':main()
