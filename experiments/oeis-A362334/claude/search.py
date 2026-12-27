"""Direct search for OEIS A362334 (claude scout, 2026-12-26): a(n) = phi(n) + phi(n+2).
Checks a(2n) <= a(2n-1) and a(2n) < a(2n+1) for 2n+3 <= N (default 3*10^7, about 80 s and
~2 GB of memory for the Python list; pass a smaller N as argument). No failure below 3*10^7."""
import sys
import time
t=time.time()
N=int(sys.argv[1]) if len(sys.argv)>1 else 3*10**7
phi=list(range(N+3))
for p in range(2,N+3):
    if phi[p]==p:
        for m in range(p,N+3,p): phi[m]-=phi[m]//p
print("sieve %.1fs"%(time.time()-t))
a=lambda n: phi[n]+phi[n+2]
bad1=[];bad2=[]
for n in range(1,N//2):
    if not a(2*n)<=a(2*n-1): bad1.append(2*n)
    if not a(2*n)<a(2*n+1): bad2.append(2*n)
    if len(bad1)>5 and len(bad2)>5: break
print("first fails a(2n)<=a(2n-1):",bad1[:6]," a(2n)<a(2n+1):",bad2[:6],"range n<",N//2, "%.1fs"%(time.time()-t))
