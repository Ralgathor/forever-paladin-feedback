import json,sys,subprocess,os
from concurrent.futures import ThreadPoolExecutor
jobs=json.load(open(sys.argv[1]))
def run(i):
    f=f'/tmp/ms/solo/{os.path.basename(sys.argv[1])}.{i}'
    json.dump([jobs[i]],open(f+'.in','w'))
    if os.path.exists(f+'.out'): os.remove(f+'.out')  # no old result after a failed run
    p=subprocess.run(['/tmp/ms/zzbatch',f+'.in',f+'.out'],capture_output=True,text=True)
    if p.returncode or not os.path.exists(f+'.out'):
        sys.exit(f'job {i}: zzbatch exit {p.returncode}: {p.stderr[-500:]}')
    return json.load(open(f+'.out'))[0]
with ThreadPoolExecutor(4) as ex: out=list(ex.map(run,range(len(jobs))))
json.dump(out,open(sys.argv[2],'w'))
