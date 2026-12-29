# Copyright (c) 2026 Aytunç Ünal. Licence: PolyForm Noncommercial 1.0.0, https://polyformproject.org/licenses/noncommercial/1.0.0
# verify: independent check of a covering design. Usage: verify.py v k t file
# Checks: every block has k different numbers in 1..v, no block twice, and every t-subset of 1..v lies inside some block.
import sys,re,itertools,math
v,k,t=map(int,sys.argv[1:4]); nums=list(map(int,re.findall(r'\d+',open(sys.argv[4]).read())))
if len(nums)%k: sys.exit("FAIL: number count %d is not a multiple of k"%len(nums))
B=[tuple(sorted(nums[i:i+k])) for i in range(0,len(nums),k)]
for bl in B:
    if len(set(bl))!=k or bl[0]<1 or bl[-1]>v: sys.exit("FAIL: bad block %s"%(bl,))
if len(set(B))!=len(B): sys.exit("FAIL: repeated block")
if math.comb(k,t)*len(B) < 60_000_000:
    cov=set()
    for bl in B: cov.update(itertools.combinations(bl,t))
    missing=math.comb(v,t)-len(cov)
else:
    S=[frozenset(b) for b in B]; missing=sum(1 for T in itertools.combinations(range(1,v+1),t) if not any(S_.issuperset(T) for S_ in S))
print(("OK" if missing==0 else "FAIL")+": C(%d,%d,%d) with %d blocks, %d of %d subsets uncovered"%(v,k,t,len(B),missing,math.comb(v,t)))
sys.exit(0 if missing==0 else 1)
