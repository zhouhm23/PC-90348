"""Parallel map of the fixed public ranking draws, audited by the unmodified kit."""
from pathlib import Path
import sys,os,json,time,shutil
from concurrent.futures import ProcessPoolExecutor
here=Path(__file__).resolve().parent
repo=Path(os.environ.get('PLANE_SRC',str(here.parent/'ref'))).resolve()
sys.path[:0]=[str(repo/'tools'),str(repo/'kit')]
import ranking
def one(arg):
    output,k=arg
    for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
    from preflight import check
    from protocol import VERSION
    from warm_session import ReplaySession,write,digest
    check()
    kit=ranking.KIT
    session=ReplaySession(kit/'runtime/baseline',adapter=kit/'origin_adapter.py',font_cache=output/('font-%s'%k))
    doc,h=session.engine.read(output/'source.json')
    session.runner.verify(doc)
    _,b,i,actual,noise=list(ranking.draws(doc))[k]
    dest=output/f'block-{b}'/str(i+1)
    dest.mkdir(parents=True)
    write(dest/'input.json',actual)
    write(dest/'draw.json',dict(protocol=VERSION,seed=ranking.block_seed(b),base_sha256=h,noise=noise,launch=actual['launch'],protocol_sha256=digest(kit/'protocol.py')))
    profile=session.run(dest/'input.json',dest/'flight')
    write(dest/'profile.json',profile)
    assert profile['status']=='completed-exploratory-flight' and profile['returncode']==0,profile
    print(k,profile['distance_m'],flush=True)
if __name__=='__main__':
    inp,out=map(lambda p:Path(p).resolve(),sys.argv[1:3])
    out.mkdir(exist_ok=True)
    if not (out/'source.json').exists():shutil.copyfile(inp,out/'source.json')
    assert inp.read_bytes()==(out/'source.json').read_bytes()
    tasks=[(out,k) for k in range(int(sys.argv[3]) if len(sys.argv)>3 else 0,10) if not (out/f'block-{k//5}'/str(k%5+1)/'profile.json').exists()]
    if tasks:
        with ProcessPoolExecutor(max_workers=min(len(tasks),10)) as p:list(p.map(one,tasks))
    if all((out/f'block-{k//5}'/str(k%5+1)/'profile.json').exists() for k in range(10)):
        print(ranking.audit(out))
