import numpy as np
exec(open('bp1_contador.py').read().split("def pn(")[0])
phi=(1+5**.5)/2
w,_=word((0.5,1/phi,1/phi**2),(0,0.1234567,0.7777777),2_000_000)
s=''.join('abc'[i] for i in w)
for n in (8,):
    F=sorted({s[i:i+n] for i in range(len(s)-n)})
    print("theta0, m=(0,0.1234567,0.7777777), n=%d: %d palavras distintas"%(n,len(F)))
    print(' '.join(F))
    # frequencia minima (para excluir palavras raras/espurias)
    from collections import Counter
    C=Counter(s[i:i+n] for i in range(len(s)-n)); print("ocorrencia minima:",min(C.values()), "max:",max(C.values()))
print("frequencias das letras:",{c:round(s.count(c)/len(s),4) for c in 'abc'})
