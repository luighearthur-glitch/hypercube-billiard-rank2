# p(n) exato por LP (raio de Chebyshev), com restricao opcional ao subtoro da orbita: k.x == c (mod 1).
import ctypes, sys, math, numpy as np
from scipy.optimize import linprog
try: ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x40)
except Exception: pass
def cheb(w, om, rel, cvec):
    d=len(om); i0=w[0]; free=[j for j in range(d) if j!=i0]; F=len(free)
    def T(j,c):
        a=np.zeros(F)
        if j==i0: return a, c/om[j]
        a[free.index(j)]=-1/om[j]; return a, c/om[j]
    cnt=[0]*d; ev=[]
    for j in w[1:]:
        cnt[j]+=1; ev.append(T(j,cnt[j]))
    A=[];b=[]
    for (a1,c1),(a2,c2) in zip(ev,ev[1:]): A.append(a1-a2); b.append(c2-c1)
    last=ev[-1] if ev else (np.zeros(F),0.0)
    for j in range(d):
        a2,c2=T(j,cnt[j]+1); A.append(last[0]-a2); b.append(c2-last[1])
    for idx in range(F):
        e=np.zeros(F); e[idx]=-1; A.append(e); b.append(0.0)
        e=np.zeros(F); e[idx]=1; A.append(e); b.append(1.0)
    A=np.array(A); b=np.array(b)
    if not rel:
        Z=[(np.eye(F),np.zeros(F))]
    else:
        E=np.array([[k[j] for j in free] for k in rel],dtype=float)   # x_i0=0
        _,S,Vt=np.linalg.svd(E); rk=int((S>1e-12).sum()); N=Vt[rk:].T
        lo=[math.floor(sum(min(0,v) for v in row)) for row in E]; hi=[math.ceil(sum(max(0,v) for v in row)) for row in E]
        import itertools
        Z=[]
        for ms in itertools.product(*[range(l-1,h+2) for l,h in zip(lo,hi)]):
            f=np.array([cv+m for cv,m in zip(cvec,ms)])
            y0,*_=np.linalg.lstsq(E,f,rcond=None)
            if np.allclose(E@y0,f,atol=1e-12): Z.append((N,y0))
    best=0.0
    for N,y0 in Z:
        AN=A@N; bb=b-A@y0; nrm=np.linalg.norm(AN,axis=1); nz=N.shape[1]
        res=linprog(c=np.r_[np.zeros(nz),-1.0],A_ub=np.c_[AN,nrm],b_ub=bb,bounds=[(None,None)]*nz+[(0,None)],method='highs')
        if res.status==0: best=max(best,res.x[-1])
    return best
def run(name, om, rel, cvec, nmax, out):
    d=len(om); lvl=[(j,) for j in range(d)]
    print('== %s  relacoes=%s  c=%s'%(name,rel,cvec),file=out,flush=True)
    for n in range(2,nmax+1):
        new=[]; rmin=1; amb=0
        for w in lvl:
            for j in range(d):
                r=cheb(w+(j,),om,rel,cvec)
                if 0<r<1e-9: amb+=1
                if r>1e-12: new.append(w+(j,)); rmin=min(rmin,r)
        lvl=new
        print('  n=%2d p_exato=%4d  raio_min=%.3e  ambiguos(0<r<1e-9)=%d'%(n,len(new),rmin,amb),file=out,flush=True)
out=open(sys.argv[1],'w',encoding='utf-8')
s2,s3,s5=2**.5,3**.5,5**.5; X0=[0.1234567891,0.2718281828,0.3141592653,0.5772156649]; phi=(1+5**.5)/2
run('(1,sqrt2,sqrt3,sqrt5)',(1,s2,s3,s5),[],[],8,out)
run('(1,sqrt2,pi,e) generica',(1,s2,math.pi,math.e),[],[],8,out)
c4=(X0[1]+X0[2]-X0[3])%1
run('(1,sqrt2,sqrt3,sqrt2+sqrt3) inicio X0',(1,s2,s3,s2+s3),[(0,1,1,-1)],[c4],8,out)
for (y,z) in ((0.1234567,0.7777777),(0.3141592,0.2718281)):
    c=(-y-z)%1
    run('theta0 BBC inicio (0,%g,%g)'%(y,z),(0.5,1/phi,1/phi**2),[(2,-1,-1)],[c],15,out)
print('FIM',file=out,flush=True)
