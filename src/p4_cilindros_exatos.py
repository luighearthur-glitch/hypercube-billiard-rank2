# p(n) EXATO por geometria: cada palavra w de comprimento n corresponde a um politopo de pontos iniciais
# (na face i0 = primeira letra; coordenadas livres x_j em [0,1), j != i0). A palavra existe (com medida > 0)
# sse o politopo tem interior nao vazio -> LP de centro de Chebyshev (raio r > 0).
import ctypes, sys, math, itertools, numpy as np
from scipy.optimize import linprog
try: ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x40)
except Exception: pass
def cheb(w, om):
    d=len(om); i0=w[0]; free=[j for j in range(d) if j!=i0]
    # tempo do c-esimo cruzamento (c>=1) da familia j, partindo de x (x_i0=0, tomado como cruzamento 0 da familia i0):
    # j!=i0: t=(c - x_j)/om_j ; j==i0: t=c/om_i0   (afim em x)
    def T(j,c):   # retorna (coef vetor sobre free, const)
        a=np.zeros(len(free))
        if j==i0: return a, c/om[j]
        a[free.index(j)]=-1/om[j]; return a, c/om[j]
    cnt=[0]*d; ev=[]
    for k,j in enumerate(w[1:]):
        cnt[j]+=1; ev.append(T(j,cnt[j]))
    A=[];b=[]
    for (a1,c1),(a2,c2) in zip(ev,ev[1:]):          # t_k < t_{k+1}
        A.append(a1-a2); b.append(c2-c1)
    last=ev[-1] if ev else (np.zeros(len(free)),0.0)
    for j in range(d):                                 # proximo cruzamento de cada familia depois do ultimo
        a2,c2=T(j,cnt[j]+1); A.append(last[0]-a2); b.append(c2-last[1])
    for idx in range(len(free)):                       # 0 < x < 1
        e=np.zeros(len(free)); e[idx]=-1; A.append(e); b.append(0.0)
        e=np.zeros(len(free)); e[idx]=1; A.append(e); b.append(1.0)
    A=np.array(A); b=np.array(b); nrm=np.linalg.norm(A,axis=1)
    # max r s.t. A x + r*||A_i|| <= b
    res=linprog(c=np.r_[np.zeros(len(free)),-1.0], A_ub=np.c_[A,nrm], b_ub=b, bounds=[(None,None)]*len(free)+[(0,None)], method='highs')
    return res.x[-1] if res.status==0 else 0.0
om=tuple(float(eval(s)) for s in sys.argv[1].split(','))
nmax=int(sys.argv[2]); tol=1e-12
d=len(om)
words={0:[()]}
for n in range(1,nmax+1):
    new=[]; rmin=1
    for w in (words[n-1] if n>1 else [()]):
        for j in range(d):
            ww=w+(j,)
            if n==1: new.append(ww); continue
            r=cheb(ww,om)
            if r>tol: new.append(ww); rmin=min(rmin,r)
    words[n]=new
    print('n=%d  p_exato=%d  menor raio de Chebyshev=%.3e'%(n,len(new),rmin if n>1 else float('nan')),flush=True)
