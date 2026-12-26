# Copyright (c) 2026 Aytunç Ünal. Licence: PolyForm Noncommercial 1.0.0, https://polyformproject.org/licenses/noncommercial/1.0.0
# check_all: runs both checkers on every design file in this folder. Usage: python check_all.py
import glob, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); good = bad = 0
for f in sorted(glob.glob(os.path.join(here, 'C_*.txt'))):
    v, k, t, b = re.fullmatch(r'C_(\d+)_(\d+)_(\d+)_(\d+)\.txt', os.path.basename(f)).groups()
    lines = sum(1 for l in open(f) if l.strip())
    ok = lines == int(b) and all(subprocess.run([sys.executable, os.path.join(here, p), v, k, t, f], stdout=subprocess.DEVNULL).returncode == 0 for p in ('verify.py', 'verify2.py'))
    print('C(%s,%s,%s) %s blocks: %s' % (v, k, t, b, 'OK' if ok else 'FAIL')); good += ok; bad += not ok
print('%d correct, %d wrong' % (good, bad)); sys.exit(1 if bad else 0)
