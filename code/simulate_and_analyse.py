import numpy as np, pandas as pd, json

rng = np.random.default_rng(4071)
n = 400
fact_g0 = rng.normal(70, 12, n)
age     = rng.normal(65, 10, n)
A       = rng.binomial(1, 0.5, n)
# Mediator: HADS depression (0-21, higher=worse); intervention lowers by ~2.8
M = 8.5 - 2.8*A - 0.09*(fact_g0-70) + 0.02*(age-65) + rng.normal(0,3.0,n)
M = np.clip(M,0,21)
# Outcome: FACT-G (higher=better); direct A ~+3.9; depression ~-0.95/pt; NO true interaction
Y = 46 + 0.50*fact_g0 + 3.9*A - 0.95*M + 0.03*(age-65) + rng.normal(0,6.0,n)

df = pd.DataFrame(dict(id=np.arange(1,n+1), treat=A, hads_dep=M.round(1),
                       factg=Y.round(1), factg0=fact_g0.round(1), age=age.round(1)))
df.to_csv('/tmp/medtalk/palliative_mediation.csv', index=False)

def ols(X,y):
    Xi=np.linalg.inv(X.T@X); b=Xi@X.T@y; r=y-X@b
    return b, (r@r/(len(y)-X.shape[1]))*Xi
c1,c2=fact_g0.mean(),age.mean()

# ---------- PRIMARY: no-interaction ----------
Xm=np.column_stack([np.ones(n),A,fact_g0,age]);      bm,Vm=ols(Xm,M)   # b0,b1,bc1,bc2
Xy=np.column_stack([np.ones(n),A,M,fact_g0,age]);     ty,Vy=ols(Xy,Y)   # t0,t1,t2,tc1,tc2
b0,b1,bc1,bc2=bm; t0,t1,t2,tc1,tc2=ty
NDE=t1; NIE=b1*t2; TE=NDE+NIE; CDE=t1; PM=NIE/TE
V=np.zeros((9,9)); V[:4,:4]=Vm; V[4:,4:]=Vy
def se(g): g=np.array(g,float); return float(np.sqrt(g@V@g))
gNDE=np.zeros(9); gNDE[5]=1
gNIE=np.zeros(9); gNIE[1]=t2; gNIE[6]=b1
gTE=gNDE+gNIE
gPM=(TE*gNIE-NIE*gTE)/TE**2
from scipy import stats
def row(nm,e,g):
    s=se(g); z=e/s; p=2*(1-stats.norm.cdf(abs(z)))
    return dict(effect=nm,est=e,se=s,lcl=e-1.96*s,ucl=e+1.96*s,p=p)
prim=[row("CDE",CDE,gNDE),row("NDE",NDE,gNDE),row("NIE",NIE,gNIE),row("TE",TE,gTE)]
pm=row("PM",PM,gPM)

# ---------- interaction check (for the one interaction slide) ----------
Xyi=np.column_stack([np.ones(n),A,M,A*M,fact_g0,age]); tyi,Vyi=ols(Xyi,Y)
t3=tyi[3]; se3=np.sqrt(Vyi[3,3]); p3=2*(1-stats.norm.cdf(abs(t3/se3)))

print("n=%d  mean baseline FACT-G=%.1f  mean age=%.1f"%(n,c1,c2))
print("Mediator model  M~A+factg0+age  [b0,A,factg0,age] =",np.round(bm,3))
print("Outcome  model  Y~A+M+factg0+age [t0,A,M,factg0,age]=",np.round(ty,3))
print("\n%-8s %8s %7s %8s %8s %9s"%("Effect","Est","SE","LCL","UCL","p"))
for r in prim: print("%-8s %8.3f %7.3f %8.3f %8.3f %9.4g"%(r['effect'],r['est'],r['se'],r['lcl'],r['ucl'],r['p']))
print("%-8s %8.3f %7.3f %8.3f %8.3f"%("PM",pm['est'],pm['se'],pm['lcl'],pm['ucl']))
print("\nA*M interaction coef = %.4f (SE %.4f, p = %.3f)  -> negligible, drop it"%(t3,se3,p3))

json.dump(dict(n=n,c1=c1,c2=c2,bm=bm.tolist(),ty=ty.tolist(),tyi=tyi.tolist(),
     primary=prim,PM=pm,inter=dict(coef=t3,se=se3,p=p3)),
     open('/tmp/medtalk/estimates.json','w'),indent=2)
