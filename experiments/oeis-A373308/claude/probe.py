"""Probe (claude scout, 2026-12-26) for OEIS A373308: A(x) = prod_{k>=0} (1-x^(2^k))^3 = (1-x)^3 A(x^2).
Recurrence: a(2m) = a(m) + 3a(m-1), a(2m+1) = -3a(m) - a(m-1), a(-1)=0.
Checks the three conjectures of P. D. Hanna (Jun 2024) for n < N, and the recurrence
against a direct product expansion for n < 2000."""
import sys, time
N=int(sys.argv[1]) if len(sys.argv)>1 else 2*10**6  # about 3 s
t=time.time()
a=[0]*N; a[0]=1
for n in range(1,N):
    m=n//2
    am1=a[m-1] if m>=1 else 0
    a[n]= a[m]+3*am1 if n%2==0 else -3*a[m]-am1
# direct check
M=2000
poly=[1]+[0]*(M-1)
k=1
while k<M:
    for _ in range(3):
        poly=[poly[i]-(poly[i-k] if i>=k else 0) for i in range(M)]
    k*=2
assert poly==a[:M]
def tm(n): return bin(n).count('1')%2
c1=all((a[3*n]-(1 if tm(n)==0 else 2))%3==0 for n in range(N//3))
c2=all(a[3*n+1]%3==0 and a[3*n+2]%3==0 for n in range((N-3)//3))
zeros=[n for n in range(N) if a[n]==0]
def moser(n): # sums of distinct powers of 4: binary digits only in even positions
    return all(((n>>i)&1)==0 for i in range(1,n.bit_length(),2))
pred=[3*m-1 for m in range(1,N//3+2) if moser(m) and 3*m-1<N]
print("N=",N,"conj1:",c1,"conj2:",c2,"conj3:",zeros==pred, "num zeros",len(zeros), "%.1fs"%(time.time()-t))
if zeros!=pred: print(sorted(set(zeros)^set(pred))[:20])
