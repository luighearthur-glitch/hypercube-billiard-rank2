# theta0 de Barro-Bedaride-Cassaigne, inicio generico: p(n) ate n=60 (hash rolante uint64, 2 hashes)
import numpy as np, math
exec(open('bp1_contador.py').read().split("def pn(")[0])
def pn_hash(w,ns):
    w=w.astype(np.uint64)+np.uint64(1); out={}
    M=len(w)-max(ns)
    h1=np.zeros(M,np.uint64); h2=np.zeros(M,np.uint64)
    a1=np.uint64(1000003); a2=np.uint64(0x9E3779B97F4A7C15)
    with np.errstate(over='ignore'):
        for n in range(1,max(ns)+1):
            h1=h1*a1+w[n-1:n-1+M]; h2=h2*a2+w[n-1:n-1+M]*np.uint64(7)
            if n in ns: out[n]=len(np.unique(h1^ (h2<<np.uint64(1))))
    return out
phi=(1+5**.5)/2
ns=[5,10,15,20,30,40,60]
for m in [(0,0.3141592,0.2718281),(0,0.1234567,0.7777777),(0.0,0.6180339*0.7,0.9)]:
    w,_=word((0.5,1/phi,1/phi**2),m,3_000_000)
    r=pn_hash(w,ns); print("m=",m, {n:(r[n],r[n]-4*n) for n in ns}, flush=True)
w,_=word((1,2**.5,2*2**.5),(0.31,0.27,0.16),3_000_000)
r=pn_hash(w,ns); print("prop (1,r2,2r2):", {n:(r[n],r[n]-3*n) for n in ns})
