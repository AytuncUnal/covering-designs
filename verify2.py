# Copyright (c) 2026 Aytunç Ünal. Licence: PolyForm Noncommercial 1.0.0, https://polyformproject.org/licenses/noncommercial/1.0.0
# verify2: second, differently written check of a covering design (bit masks; walks every t-subset and looks for a block that holds it).
# Usage: verify2.py v k t file
import sys,itertools
v,k,t=map(int,sys.argv[1:4]); rows=[l.split() for l in open(sys.argv[4]) if l.strip()]
masks=[]
for r in rows:
    pts=[int(x) for x in r]
    assert len(pts)==k and len(set(pts))==k and min(pts)>=1 and max(pts)<=v, 'bad block: %s'%r
    m=0
    for p in pts: m|=1<<p
    masks.append(m)
assert len(set(masks))==len(masks),'repeated block'
bad=0;n=0
for T in itertools.combinations(range(1,v+1),t):
    m=0
    for p in T: m|=1<<p
    n+=1
    if not any(b&m==m for b in masks): bad+=1
print('%s: %d blocks of %d points out of %d; %d subsets of size %d checked, %d not covered'%('PASS' if bad==0 else 'FAIL',len(masks),k,v,n,t,bad))
sys.exit(0 if bad==0 else 1)
