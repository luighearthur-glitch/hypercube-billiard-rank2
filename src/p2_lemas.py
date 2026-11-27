# Verifica lemas da prova do caso r=2: (L1) s(n)=p(n+1)-p(n); (L2) fatores especiais a direita: numero e grau;
# (L3) K = soma |menores 2x2| da base saturada de V = numero de "cantos" (intersecoes C_i ∩ C_j no 2-toro);
# (L4) n0 vs cruzamento min(P_{d-1}(n), K(n+1)).
import ctypes, math, sys, numpy as np
from fractions import Fraction as Fr
from math import gcd, comb, factorial
from itertools import combinations
try: ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x40)
except Exception: pass
exec(open('p1_bilhar.py',encoding='utf-8').read().split('s2,s3,s5')[0].split('import ctypes')[1].split('\n',3)[3])  # word(), pn()
def Pb(n,s): return sum(comb(n,i)*comb(s,i)*factorial(i) for i in range(min(n,s)+1))
def K_of(B):
    B=[[Fr(x) for x in row] for row in B]; d=len(B[0])
    mins=[B[0][i]*B[1][j]-B[0][j]*B[1][i] for i,j in combinations(range(d),2)]
    den=1
    for m in mins: den=den*m.denominator//gcd(den,m.denominator)
    ints=[int(m*den) for m in mins]; g=0
    for v in ints: g=gcd(g,abs(v))
    return sum(abs(v) for v in ints)//g, [v//g for v in ints]
s2=math.sqrt(2); X0=[0.1234567891,0.2718281828,0.3141592653,0.5772156649]
# direcao = P + sqrt2*Q  (B = [P,Q])
CASES=[((1,0),(0,1)),((1,0,0),(0,1,2)),((1,0,1),(0,1,1)),((1,0,2),(0,1,-1)),((1,0,1),(0,1,2)),((1,0,2),(0,1,1)),
       ((1,0,Fr(1,2)),(0,1,Fr(1,2))),((1,0,1),(0,1,3)),((1,0,2),(0,1,3)),((2,3,0),(0,0,1)),((1,0,3),(0,1,5)),
       ((1,0,1,1),(0,1,1,2)),((1,0,2,0),(0,1,0,2)),((1,0,1,3),(0,1,1,0))]
L=int(sys.argv[1]); NM=int(sys.argv[2]); out=open(sys.argv[3],'w',encoding='utf-8')
for P,Q in CASES:
    om=tuple(float(p)+s2*float(q) for p,q in zip(P,Q)); d=len(om)
    K,pl=K_of([P,Q]); w=word(om,L,X0[:d]); p=pn(w,d,NM+1)
    s=[p[i+1]-p[i] for i in range(NM)]
    # fatores especiais a direita de comprimento n: prefixos de (n+1)-gramas com >1 extensao
    rs=[]; code=np.zeros(len(w),dtype=np.int64)
    for n in range(1,NM+1):
        code[:len(w)-n+1]=code[:len(w)-n+1]*d+w[n-1:]
        c1=np.unique(code[:len(w)-n]*d+w[n:])          # (n+1)-gramas
        pref,cnt=np.unique(c1//d,return_counts=True)
        rs.append((int((cnt>1).sum()),int(cnt.max())))
    n0=next((n for n in range(1,NM+1) if all(p[m-1]==K*(m+1) for m in range(n,NM+1))),None)
    cross=next(n for n in range(1,200) if Pb(n,d-1)>=K*(n+1))
    print('omega=P+sqrt2*Q P=%s Q=%s d=%d  K=%d plucker=%s'%(P,Q,d,K,pl),file=out)
    print('  p(n)=',p[:NM],file=out)
    print('  s(n)=p(n+1)-p(n)=',s,file=out)
    print('  especiais a direita (numero, grau max)=',rs,file=out)
    print('  n0 (p=K(n+1) daqui em diante)=',n0,'  cruzamento P_{d-1}(n)>=K(n+1) em n=',cross,'  min-heuristica=',[min(Pb(n,d-1),K*(n+1)) for n in range(1,NM+1)],file=out,flush=True)
print('FIM',file=out,flush=True)
