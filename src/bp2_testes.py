# P2: testes da formula candidata fora do dominio. Hash rolante duplo; inicio generico salvo indicado.
import numpy as np, math, itertools, time
exec(open('bp1_contador.py').read().split("def pn(")[0])
exec("def pn_hash"+open('bp1c_ngrande.py').read().split("def pn_hash")[1].split("phi=(1+5**.5)/2")[0])
def P(*a): print(*a, flush=True)
def plucker_l1(K):
    K=np.array(K); r=K.shape[0]; d=K.shape[1]
    return int(round(sum(abs(np.linalg.det(K[:,list(c)])) for c in itertools.combinations(range(d),r))))
r2,r3,r5=2**.5,3**.5,5**.5
rng=np.random.default_rng(21); t0=time.time()
ns=[10,20,30,40]
P("== d=3 posto 2, |k|1 maiores: previsto p=|k|1(n+1) ==")
for th,k in [((1,r2,3+5*r2),(3,5,-1)),((1,r2,1+4*r2),(1,4,-1)),((1,r2,2+3*r2),(2,3,-1)),((1,2*r2,5*r2),(0,5,-2)),
             ((1,r2,1.5+r2),(3,2,-2)),((1,r2,3-r2),(3,-1,-1)),((1,(1+r2)/2,r2),(1,-2,1)),((2,3,5*r3),(3,-2,0))]:
    th=np.array(th,float); assert abs(th@np.array(k))<1e-12
    m=rng.random(3); w,c=word(th,m,3_000_000); r=pn_hash(w,ns); s=sum(map(abs,k))
    P("  th=%s k=%s |k|1=%d  p(n)-|k|1(n+1): %s"%(np.round(th,3).tolist(),k,s,{n:r[n]-s*(n+1) for n in ns}))
P("== pontos iniciais especiais em (1,r2,2r2) (k=(0,2,-1)); invariante c = 2y - z mod 1 ==")
for m in [(0.3,0.25,0.5),(0.3,0.5,0.0+1e-7),(0.3,0.1,0.2),(0.3,0.123,0.246),(0.3,0.4,0.3)]:
    w,c=word((1,r2,2*r2),m,2_000_000); r=pn_hash(w,ns)
    P("  m=%s c=%.4f quinas=%d p(n)-3(n+1): %s"%(m,(2*m[1]-m[2])%1,c,{n:r[n]-3*(n+1) for n in ns}))
P("== d=4 posto 2 (duas relacoes): candidato = l1 dos menores 2x2 (Plucker) da base das relacoes ==")
for th,K in [((1,r2,2,2*r2),[(2,0,-1,0),(0,2,0,-1)]),((1,r2,1+r2,3),[(1,1,-1,0),(3,0,0,-1)]),
             ((1,r2,1+r2,2+r2),[(1,1,-1,0),(2,1,0,-1)]),((1,r2,3,2*r2+1),[(3,0,-1,0),(1,2,0,-1)]),
             ((1,r2,2*r2,3*r2),[(0,2,-1,0),(0,3,0,-1)]),((1,r2,1+r2,1+2*r2),[(1,1,-1,0),(1,2,0,-1)])]:
    th=np.array(th,float); assert all(abs(th@np.array(k))<1e-12 for k in K)
    m=rng.random(4); w,c=word(th,m,3_000_000); r=pn_hash(w,ns); s=plucker_l1(K)
    P("  th=%s Pl1=%d  p(n): %s  p-Pl1(n+1): %s"%(np.round(th,3).tolist(),s,{n:r[n] for n in ns},{n:r[n]-s*(n+1) for n in ns}))
P("== d=4 posto 3 (uma relacao k): p(n) - |k|1(n^2+n+1) ==")
for th,k in [((1,r2,r3,2),(2,0,0,-1)),((1,r2,r3,r2+r3),(0,1,1,-1)),((1,r2,r3,1+r2),(1,1,0,-1)),((1,r2,r3,3+r2),(3,1,0,-1)),((1,r2,r3,2*r2+r3),(0,2,1,-1))]:
    th=np.array(th,float); assert abs(th@np.array(k))<1e-12
    m=rng.random(4); w,c=word(th,m,3_000_000); r=pn_hash(w,[8,10,12,14]); s=sum(map(abs,k))
    P("  th=%s k=%s |k|1=%d  p-|k|1(n^2+n+1): %s"%(np.round(th,3).tolist(),k,s,{n:r[n]-s*(n*n+n+1) for n in [8,10,12,14]}))
P("total %.0fs"%(time.time()-t0))
