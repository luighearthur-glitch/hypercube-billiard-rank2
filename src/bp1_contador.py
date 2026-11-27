# Contador independente de p(n) para palavras de bilhar no cubo (critico, fase P1).
# Metodo: desdobramento. Reta x(t)=m+t*theta em R^d; letra i quando a coordenada i cruza um inteiro.
# Tempos de cruzamento por coordenada = progressoes aritmeticas; junta-se por argsort (codigo independente do a9_check).
import numpy as np, math, sys, time
def P(*a): print(*a, flush=True)
def word(theta,m,L):
    theta=np.asarray(theta,float); m=np.asarray(m,float); d=len(theta)
    T=L/theta.sum()*1.05
    ts=[];ls=[]
    for i in range(d):
        k0=math.floor(m[i])+1
        K=int(T*theta[i])+2
        t=(k0+np.arange(K)-m[i])/theta[i]
        ts.append(t); ls.append(np.full(K,i,np.int8))
    t=np.concatenate(ts); l=np.concatenate(ls); o=np.argsort(t,kind='stable')
    t=t[o]; l=l[o]
    # aviso de cruzamento simultaneo (quina): tempos quase iguais
    close=np.sum(np.diff(t)<1e-9)
    return l[:L], int(close)
def pn(w,nmax,d):
    w=w.astype(np.int64); out=[]
    code=np.zeros(len(w)-nmax,np.int64)
    for n in range(1,nmax+1):
        code=code*d+w[n-1:n-1+len(code)]
        out.append(len(np.unique(code)))
    return out
phi=(1+5**.5)/2
L=400000; NM=12
t0=time.time()
cases=[
 ("BBC theta0=(1/2,1/phi,1/phi^2), m=(0,0.3141,0.2718) generico -> esperado 4n-1", (0.5,1/phi,1/phi**2),(0,0.3141592,0.2718281)),
 ("BBC theta0, m=(0,0.123,0.777) generico", (0.5,1/phi,1/phi**2),(0,0.1234567,0.7777777)),
 ("BBC theta0, m=(0,1/2,1/2) -> esperado 2n+3", (0.5,1/phi,1/phi**2),(0,0.5,0.5)),
 ("BBC theta0, m=(0,0,2-phi) -> esperado 2n+8 (n>=8)", (0.5,1/phi,1/phi**2),(0,1e-12,2-phi)),
 ("proponente (1,sqrt2,2sqrt2), m generico A", (1,2**.5,2*2**.5),(0.3141592,0.2718281,0.1618033)),
 ("proponente (1,sqrt2,2sqrt2), m generico B", (1,2**.5,2*2**.5),(0.05,0.61,0.37)),
 ("proponente (1,sqrt2,2sqrt2), m=(0,0,0)+eps", (1,2**.5,2*2**.5),(1e-9,2e-9,3e-9)),
 ("proponente (1,sqrt2,1+sqrt2), m generico", (1,2**.5,1+2**.5),(0.3141592,0.2718281,0.1618033)),
 ("controle posto 3 (1,sqrt2,sqrt3) -> n^2+n+1", (1,2**.5,3**.5),(0.3141592,0.2718281,0.1618033)),
]
for name,th,m in cases:
    w,c=word(th,m,L); p=pn(w,NM,3)
    dif=[p[i+1]-p[i] for i in range(len(p)-1)]
    P(name); P("   p(n) n=1..%d: %s"%(NM,p)); P("   diferencas: %s   (quinas suspeitas: %d)  t=%.0fs"%(dif,c,time.time()-t0))
P("total %.0fs"%(time.time()-t0))
