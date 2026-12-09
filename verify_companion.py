"""Check distributed file hashes and the twelve standalone Python examples."""
from pathlib import Path
import hashlib, os, re, subprocess, sys, math
ROOT = Path(__file__).resolve().parent
EXPECTED = {1:2550,2:300,3:220,4:890,5:161,6:900,7:58,8:91,10:37,12:84}
LABELS = {1:'Contribution',4:'Total cost',10:'Expected cost'}

def check_output(i, output):
    if i in (9,11):
        expected = {9:{80:(40,80),50:(52,50),40:(62,36),22:(72,22)},11:{0:(0,),1:(13,),1.5:(15,),2:(17,)}}[i]
        found = {}
        for line in output.splitlines():
            m=re.fullmatch(r'([\d.]+)\s+\[[^\]]*\]\s+([\d.]+)(?:\s+([\d.]+))?',line.strip())
            if m: found[float(m[1])]=tuple(float(x) for x in m.groups()[1:] if x is not None)
        return found == expected
    label = LABELS.get(i,'Cost')
    m=re.search(r'^'+re.escape(label)+r':\s*([-+\d.eE]+)',output,re.M)
    return bool(m and math.isclose(float(m[1]),EXPECTED[i],abs_tol=1e-7,rel_tol=1e-9))

def main():
    entries=(ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    for line in entries:
        digest, name=line.split('  ',1)
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise RuntimeError('Hash mismatch: '+name)
    print(f'Integrity: {len(entries)}/{len(entries)} PASS')
    for i in range(1,13):
        name=f'python/listing_{i:02}.py'
        p=subprocess.run([sys.executable,str(ROOT/name)],cwd=ROOT,text=True,capture_output=True,timeout=120,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
        if p.returncode or not check_output(i,p.stdout):
            raise RuntimeError(f'{name} failed:\n{p.stdout}\n{p.stderr}')
        print(name+': PASS')
    print('12/12 examples PASS; Excel Solver not executed.')

if __name__=='__main__': main()
