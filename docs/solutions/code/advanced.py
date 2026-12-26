"""Numerical checks for Hull, RMFI, 6e, Chapters 20–28. 运行方法见复算说明。"""
from math import exp,log,sqrt
from statistics import NormalDist
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import minimize
from scipy.stats import binom,poisson
z=NormalDist().inv_cdf
Phi=NormalDist().cdf

def operational():
    for rate in (3,4):
        print('20.11',rate,rate*exp(.08),sqrt(rate*exp(.32)))
    # Compare with Sheet1 of OPRISKSIMULATION.xls. The first 10 events are modeled.
    from xlrd import open_workbook
    book=open_workbook(str(Path(__file__).resolve().parents[2]/'materials'/'OPRISKSIMULATION.xls'))
    sheet=book.sheet_by_name('Sheet1')
    assert sheet.col_values(3,0,3)==[3,0,.4]
    saved=np.asarray(sheet.col_values(12,6,1006))
    assert np.allclose([saved.mean(),saved.std(ddof=1)],sheet.col_values(12,1008,1010))
    print('20.11 saved worksheet, mean and sample SD',saved.mean(),saved.std(ddof=1))
    for rate,m1,m2 in [(3,exp(.08),exp(.32)),(4,exp(.08),exp(.32)),(3,2.5,25/3)]:
        k=np.arange(11)
        mass=np.r_[poisson.pmf(k[:-1],rate),poisson.sf(9,rate)]
        nbar=mass@k
        var_n=mass@(k*k)-nbar**2
        print('20.11/16 ten slots, rate, severity mean, aggregate mean and SD',
              rate,m1,nbar*m1,sqrt(nbar*(m2-m1**2)+var_n*m1**2))
    for x,b in ((300,200),(15*875/10,795)):
        m=log(exp(1)-1+(x/b)**.8)
        print('SMA LC,BIC,ILM,capital',x,b,m,b*m)
    print('20.14',[10*(.01/.0003)**(1/a) for a in (.25,.5,.9,1)])
    rng=np.random.default_rng(2026)
    for lam,base in [(3,True),(4,True),(3,False)]:
        # 100k independent years. Index each severity by its simulated year.
        n=rng.poisson(lam,100000)
        a=rng.lognormal(0,.4,n.sum()) if base else rng.uniform(0,5,n.sum())
        y=np.bincount(np.repeat(np.arange(len(n)),n),weights=a,minlength=len(n))
        print('20.11/16 year mean,SD,95/99%',lam,base,y.mean(),y.std(),np.quantile(y,[.95,.99]))

def liquidity(V,n,a,b,c,sigma,p):
    # End-of-day inventory x after selling q at the start of each day.
    def components(q):
        x=V-np.cumsum(q)
        return q@(a+b*np.exp(c*q))/2, sigma**2*(x@x)
    def objective(q):
        spread,var=components(q)
        return spread+z(p)*sqrt(var)
    def grad(q):
        x=V-np.cumsum(q)
        return (a+b*np.exp(c*q)*(1+c*q))/2-z(p)*sigma*np.cumsum(x[::-1])[::-1]/np.linalg.norm(x)
    res=minimize(objective,np.full(n,V/n),jac=grad,method='SLSQP',bounds=[(0,V)]*n,
       constraints={'type':'eq','fun':lambda q:q.sum()-V,'jac':lambda q:np.ones(n)},
       options={'ftol':1e-11,'maxiter':1000})
    assert res.success,res.message
    q=res.x
    assert np.ptp(grad(q))<1e-4
    print('21.5/15',p, q.round(5),'spread,var',components(q),'objective',res.fun,'delay',q@np.arange(n)/V)

    if V==200 and n==8 and p==.99:
        # Sell an integer number of units while keeping the total exactly 200,000.
        units=np.rint(q*1000).astype(int)
        assert units.sum()==199999
        choices=units+np.eye(n,dtype=int)
        units=choices[np.argmin([objective(x/1000) for x in choices])]
        assert units.sum()==200000
        print('21.15 units, total, cost in USD, delay',units,units.sum(),
              objective(units/1000)*1000,units@np.arange(n)/units.sum())
    return q

def mdp(fixed_quarters=8):
    # Rates in percentage points. Use zero fixed quarters to start after the teaser.
    histograms={}
    eps=np.random.default_rng(2409).standard_normal((500,16))
    for bp in (10,20,50):
        r=4+np.cumsum(eps*bp/100,axis=1)
        s=np.zeros(len(eps))
        payments=np.full_like(r,1.76)
        for i in range(fixed_quarters,16):
            x=r[:,i]
            s=np.maximum(0,s+2*np.maximum(2-x,0)+2*np.maximum(x-6,0)-.5*((x>=2)&(x<=6)))
            payments[:,i]+=s
        avg=payments.mean(axis=1)
        hist=np.histogram(avg,bins=[0,1.76000001,2,3,5,10,1000])[0]
        histograms[bp]=hist
        print('24.9 bp,mean,quantiles,counts',bp,avg.mean(),np.quantile(avg,[.5,.9,.95,.99,1]),hist)
    for R,rf,p in ((-.2,.03,.9),(-.25,.025,.975)):
        print('24 beta',(R-rf)/(.1245-rf+z(1-p)*.1688))

    return histograms

def irb():
    for pd,lgd,ead,m in ((.01,.7,200,0),(.003,.6,500,3)):
        corr=.12*(1+exp(-50*pd)) if m else .03+.13*exp(-35*pd)
        wcdr=Phi((z(pd)+sqrt(corr)*z(.999))/sqrt(1-corr))
        b=(.11852-.05478*log(pd))**2
        ma=(1+(m-2.5)*b)/(1-1.5*b) if m else 1
        K=ead*lgd*(wcdr-pd)*ma
        print('25 PD,rho,WCDR,b,MA,K,RWA,min Tier 1',pd,corr,wcdr,b,ma,K,K*12.5,K/2)
    print('25.18',binom.sf(4,250,.01))

def cascade():
    with (Path(__file__).resolve().parents[2]/'lab'/'indices_usd.csv').open() as handle:
        rows=list(csv.reader(handle))[1:]
    stop=[r[0] for r in rows].index('2020-04-30')+1
    v=np.array([r[1:] for r in rows],float)
    ret=v[stop-250:stop]/v[stop-260:stop-10]-1
    print('27.7 first base,first end,last end',*[rows[i][0] for i in [stop-260,stop-250,stop-1]])
    q=-ret*np.array([4,3,1,2])*1e6
    # Aggregate each scenario before ordering. ES integrates exactly 6.25 observations.
    losses=np.sort(np.column_stack([q.sum(axis=1),q[:,2:].sum(axis=1),q[:,2]]),axis=0)[::-1]
    print('27.7 extreme losses',losses[:7].round(2))
    for n in [6.25,6,7,5]:
        k=int(n)
        e=(losses[:k].sum(axis=0)+(n-k)*losses[k])/n
        print('ES',n,e,'cascade',np.sqrt(e**2@[1,1,2]))

    return losses

def capital():
    print('28.5 z,quantile,mean,capital',z(.9997),exp(.5+4*z(.9997)),exp(8.5),exp(.5+4*z(.9997))-exp(8.5))
    for u,v,h in [(9380,4080,1040),(3680,4400,730)]:
        t=sqrt(u+v+2*h)
        a=t-sqrt(v)
        b=t-sqrt(u)
        print('28 standalones, total, changes',sqrt(u),sqrt(v),t,a,b)
        print('incremental allocation',t*a/(a+b),t*b/(a+b),'Euler',(u+h)/t,(v+h)/t)
        print('bump',[sqrt(t*t+.010025*w+.01*h)-t for w in (u,v)])
    print('28.10',4*z(.99)*5*sqrt(10),5*z(.999)*sqrt(252+2*sum((252-k)*.05**k for k in range(1,252))))
    print('28.12',3.2/sqrt(198.4))
    print('28.13',3*z(.99)*sqrt(10),z(.9997)*sqrt(252))
if __name__=='__main__':
    operational()
    liquidity(60,10,.2,.1,.08,.1,.95)
    for p in (.5,.9,.95,.99,.999):liquidity(200,8,.2,.15,.1,1.5,p)
    mdp()
    print('24.9 alternative: new R=4 at end of second year, 16 spread resets')
    mdp(0)
    irb()
    cascade()
    capital()
