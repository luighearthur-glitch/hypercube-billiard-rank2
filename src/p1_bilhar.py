# p(n) do bilhar no hipercubo de dimensao d, direcao omega (componentes positivas), codificacao por familia de faces.
import ctypes, sys, math, time, numpy as np
try: ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x40)
except Exception: pass
def word(om, L, x0):
    d=len(om); k=[0]*d
    T=[(1-x0[i])/om[i] for i in range(d)]
    out=np.empty(L,dtype=np.uint8)
    for t in range(L):
        i=min(range(d),key=T.__getitem__); out[t]=i; k[i]+=1
        T[i]=(k[i]+1-x0[i])/om[i]          # tempo exato do proximo cruzamento (sem acumular erro)
    return out
def pn(w,d,nmax):
    res=[]; code=np.zeros(len(w),dtype=np.int64)
    for n in range(1,nmax+1):
        code[:len(w)-n+1]=code[:len(w)-n+1]*d+w[n-1:]
        res.append(len(np.unique(code[:len(w)-n+1])))
    return res
s2,s3,s5,c2=math.sqrt(2),math.sqrt(3),math.sqrt(5),2**(1/3)
X0=[0.1234567891,0.2718281828,0.3141592653,0.5772156649,0.6931471805]
CASES=[
 (2,1,'(1,3/2)',(1,1.5)),(2,2,'(1,sqrt2)',(1,s2)),
 (3,1,'(1,2,3)',(1,2,3)),
 (3,2,'(1,sqrt2,2sqrt2) razao racional',(1,s2,2*s2)),
 (3,2,'(1,2,sqrt2) razao racional',(1,2,s2)),
 (3,2,'(1,sqrt2,1+sqrt2) soma',(1,s2,1+s2)),
 (3,2,'(sqrt2,sqrt3,sqrt2+sqrt3) soma',(s2,s3,s2+s3)),
 (3,2,'(1,sqrt2,2-sqrt2) soma e inversos',(1,s2,2-s2)),
 (3,2,'(1,sqrt2,3+5sqrt2)',(1,s2,3+5*s2)),
 (3,3,'(1,sqrt2,sqrt3)',(1,s2,s3)),
 (3,3,'(1,c2,c2/(1+c2)) inversos: 1/w3=1/w1+1/w2',(1,c2,c2/(1+c2))),
 (3,2,'(1,sqrt2,1+2sqrt2) soma',(1,s2,1+2*s2)),
 (3,2,'(1,sqrt2,2+sqrt2) soma',(1,s2,2+s2)),
 (3,2,'(1,sqrt2,(1+sqrt2)/2)',(1,s2,(1+s2)/2)),
 (3,2,'(1,sqrt2,1+3sqrt2)',(1,s2,1+3*s2)),
 (3,2,'(1,sqrt2,2+3sqrt2)',(1,s2,2+3*s2)),
 (3,2,'(2,3,sqrt2) razao racional 2:3',(2,3,s2)),
 (3,2,'(1,sqrt2,sqrt2/(2+sqrt2)) inv: 1/w3=2/w1+1/w2',(1,s2,s2/(2+s2))),
 (3,3,'(1,c2,c2^2)',(1,c2,c2*c2)),
 (3,3,'(1,c2,c2/(c2-1)) inversos: 1/w3=1/w1-1/w2',(1,c2,c2/(c2-1))),
 (3,3,'(1,c2,2c2/(1+c2)) inversos: 2/w3=1/w1+1/w2',(1,c2,2*c2/(1+c2))),
 (3,3,'(1,sqrt2,sqrt2/(1+sqrt2)+sqrt3)',(1,s2,s2/(1+s2)+s3)),
 (4,1,'(1,2,3,5)',(1,2,3,5)),
 (4,2,'(1,sqrt2,2,2sqrt2)',(1,s2,2,2*s2)),
 (4,2,'(1,sqrt2,1+sqrt2,3)',(1,s2,1+s2,3)),
 (4,3,'(1,sqrt2,sqrt3,sqrt2+sqrt3)',(1,s2,s3,s2+s3)),
 (4,3,'(1,sqrt2,sqrt3,2)',(1,s2,s3,2)),
 (4,4,'(1,sqrt2,sqrt3,sqrt5)',(1,s2,s3,s5)),
]
L=int(sys.argv[1]); nmax=int(sys.argv[2]); out=open(sys.argv[3],'w')
for d,r,name,om in CASES:
    t=time.time(); w=word(om,2*L,X0[:d]); a=pn(w[:L],d,nmax); b=pn(w,d,nmax)
    print('d=%d r=%d %-45s L=%d:%s 2L:%s  %s  %.0fs'%(d,r,name,L,a,b,'OK' if a==b else 'NAO_CONVERGIU',time.time()-t),file=out,flush=True)
print('FIM',file=out,flush=True)
