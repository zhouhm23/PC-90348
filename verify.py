"""Run from the materials directory. PLANE_SRC points to the pinned evaluator."""
from pathlib import Path
import os,sys,json,math,hashlib,csv,statistics as st
repo=Path(os.environ['PLANE_SRC']).resolve()
sys.path[:0]=[str(repo/'tools'),str(repo/'kit')]
import ranking,shape_guard,preflight
def check(name,source):
    p=Path(name)
    assert (p/'source.json').read_bytes()==Path(source).read_bytes()
    a=ranking.audit(p)
    assert a['status']=='ranked',a
    import subprocess
    g=json.loads(subprocess.check_output([sys.executable,str(repo/'tools'/'shape_guard.py'),source]))
    assert g['status']=='eligible' and g['source_sha256']==a['source_sha256']==hashlib.sha256(Path(source).read_bytes()).hexdigest()
    Path(name+'-shape.json').write_text(json.dumps(g,indent=2))
    print(name,a['source_sha256'],a['mean_m'],g['status'])
    xs=a['distances_m']
    assert len(xs)==10 and all(math.isfinite(x) for x in xs)
    return xs
if __name__=='__main__':
    print(preflight.check()['status'])
    b=check('baseline','reference.json')
    a=check('candidate','g02.json')
    delta=[x-y for x,y in zip(a,b)]
    m=st.mean(delta)
    half=ranking.t975(9)*st.stdev(delta)/math.sqrt(10)
    print('paired mean, SD and 95% interval',m,st.stdev(delta),m-half,m+half)
    print('tied:',ranking.tied(a,b))
    assert not ranking.tied(a,b) and m-half>0 and st.mean(a)>77.938
    with open('distances.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['k','reference_m','g02_m','gain_m'])
        w.writerows(zip(range(10),b,a,delta))

