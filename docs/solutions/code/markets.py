"""Reproduce the data exercises in RMFI, 6th ed., chapters 8–13.
Usage: python3 markets.py /path/to/data (searches subdirectories too)
Dependencies: pip install numpy scipy xlrd openpyxl
Source: John C. Hull / Rotman FinHub, CC BY-NC 4.0 where applicable.
https://github.com/rotmanfinhub/john-hull-textbook-resources
Only the three files under Data for end of chapter questions, plus the
chapter 12 .xlsx file under VaR Example, are needed. No macros are run.
Losses in Chapters 12 and 13 below are USD THOUSANDS.
"""
from pathlib import Path
import sys
import math
import numpy as np
from scipy.optimize import minimize_scalar, minimize
from scipy.stats import genpareto, norm, t
from scipy.integrate import quad
import openpyxl
import xlrd

ROOT = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/"materials"
def source(name):
    return next(ROOT.rglob(name))

def returns(prices):
    p=np.asarray(prices,float)
    return p[1:]/p[:-1]-1

def variance(r, initial, omega, alpha, beta):
    """v[i] uses data through the previous day only. v[-1] is the next forecast."""
    v=np.empty((len(r)+1,)+r.shape[1:])
    v[0]=initial
    for i,sq in enumerate(r*r):
        v[i+1]=omega+alpha*sq+beta*v[i]
    return v

def ewma(r, lam, ddof=1):
    return variance(r,r.var(axis=0,ddof=ddof),0,1-lam,lam)

def forecast_error(r, horizon=25, centered=False):
    # One-day variance forecast vs realized variance of the next horizon returns.
    obs=np.lib.stride_tricks.sliding_window_view(r[1:],horizon)
    target=obs.var(axis=1,ddof=1) if centered else (obs**2).mean(axis=1)
    def sse(lam):
        pred=variance(r[1:],r[0]**2,0,1-lam,lam)
        return ((pred[:len(target)]-target)**2).sum()
    m=minimize_scalar(sse,bounds=(0,1),method='bounded',options={'xatol':1e-12})
    return m.x,m.fun,len(target)

def fit_vol(r):
    # Eq. 8.13. Parameterize GARCH with omega scaled for numerical stability.
    def neg_ll(omega,alpha,beta):
        if alpha+beta>1 or min(omega,alpha,beta)<0:return 1e10
        v=variance(r[1:],r[0]**2,omega,alpha,beta)[:-1]
        if v.min()<=0:return 1e10
        return np.sum(np.log(v)+r[1:]**2/v)
    m=minimize_scalar(lambda l:neg_ll(0,1-l,l),bounds=(.1,.999999),method='bounded',options={'xatol':1e-12})
    print('8.22 EWMA lambda, score',m.x,-m.fun)
    opts=[minimize(lambda p:neg_ll(p[0]*1e-5,*p[1:]),start,method='Nelder-Mead',options={'maxiter':10000,'xatol':1e-11,'fatol':1e-10})
          for start in [[.1,.05,.93],[.5,.1,.8],[.01,.04,.955]]]
    m=min(opts,key=lambda x:x.fun)
    print('8.22 GARCH omega, alpha, beta, score',m.x*np.array([1e-5,1,1]),-m.fun)

def ch8():
    w=xlrd.open_workbook(source('ForEx&IndexData.xls'))
    for k in ('Forex','Indices'):
        r=returns(w.sheet_by_name(k).col_values(1,1))
        print('8.20',k,'25d raw, 25d centered, 26d raw',forecast_error(r),forecast_error(r,25,True),forecast_error(r,26))
    w=xlrd.open_workbook(source('EURUSDExchangerates.xls'))
    s=w.sheet_by_index(0)
    print('8.22',*(xlrd.xldate_as_datetime(s.cell_value(i,0),w.datemode).date() for i in (2,s.nrows-1)))
    fit_vol(returns(s.col_values(1,2)))

def joint(u,v,rho):
    x,y=norm.ppf([u,v])
    # Integrate the conditional normal CDF. No stochastic integration error.
    return quad(lambda z:norm.pdf(z)*norm.cdf((y-rho*z)/(1-rho**2)**.5),-np.inf,x)[0]

def vasicek(pd,rho,c):
    return norm.cdf((norm.ppf(pd)+np.sqrt(rho)*norm.ppf(c))/np.sqrt(1-rho))

def ch9():
    for label,x,y,rho in [('9.8',np.arange(.25,.99,.25),np.arange(.25,.99,.25),.3),
                         ('9.17',1-np.exp(-np.arange(.25,1.51,.25)),1-np.exp(-np.arange(.5,3.01,.5)),-.2)]:
        print(label)
        for u in x:print(' '.join('%.5f'%joint(u,v,rho) for v in y))
    for label,data in [('9.15',[1,9,2,3,5,1,6,7,4,1]),('9.20',[2,4,7,12,6,5,8,14,10,2,3,2,6,7,9])]:
        z=norm.ppf(np.array(data)/100)
        rho=z.var()/(1+z.var())
        pd=norm.cdf(z.mean()*np.sqrt(1-rho))
        print(label,'m, v, PD, rho, WCDR(99.9%)',z.mean(),z.var(),pd,rho,vasicek(pd,rho,.999))
    print('9.19',[(r,float(vasicek(.012,r,.9997))) for r in (0,.05,.10,.15,.20,.30,.4,.5,.6,.7,.8,.9,.99)])
    print('9.18 t copula tail coefficient', 2*t.cdf(-np.sqrt(5/3),5))
    simulate()

def simulate():
    rng=np.random.default_rng(619)
    x,z=rng.standard_normal((2,5000))
    y=.5*x+np.sqrt(.75)*z
    scale=np.sqrt(4/rng.chisquare(4,5000))
    for a,b in [(x*scale,y*scale),(t.ppf(norm.cdf(x),4),t.ppf(norm.cdf(y),4))]:
        print('9.18 joint 1% low, joint 1% high', np.sum((a<t.ppf(.01,4))&(b<t.ppf(.01,4))),np.sum((a>t.ppf(.99,4))&(b>t.ppf(.99,4))))

def basic(loss,c=.99,*,rank=None):
    # Section 12.1 averages the losses strictly above the cutoff rank.
    # Use an explicit rank only for the 1,499-return sensitivity check below.
    k=rank if rank is not None else round((1-c)*len(loss))
    assert 1<k<=len(loss) and (rank is not None or np.isclose(k,(1-c)*len(loss)))
    s=np.sort(loss)[::-1]
    return [float(s[k-1]),float(np.mean(s[:k-1]))]

def weighted(loss,lam,tail=.01):
    weights=lam**np.arange(len(loss)-1,-1,-1,dtype=float)
    order=np.argsort(-loss)
    s=loss[order]
    w=weights[order]/weights.sum()
    cum=w.cumsum()
    i=cum.searchsorted(tail)
    es=(w[:i]@s[:i]+s[i]*(tail-w[:i].sum()))/tail
    return [float(s[i]),float(es)],i+1,order[:i+1]+1,cum[:i+1]

def risk_normal(loss,lam):
    sigma=loss.std() if lam is None else np.sqrt(ewma(loss,lam,0)[-1])
    z=norm.ppf(.99)
    return [float(sigma),float(sigma*z),float(sigma*norm.pdf(z)/.01)]

def evt(loss,u,x):
    excess=loss[loss>u]-u
    xi,_,beta=genpareto.fit(excess,floc=0,optimizer=fit_simplex)
    freq=len(excess)/len(loss)
    def risk(c):
        q=u+beta/xi*((freq/(1-c))**xi-1)
        return [float(q),float((q+beta-xi*u)/(1-xi))]
    print('u, count, shape, scale',u,len(excess),xi,beta,'99%',risk(.99),'99.9%',risk(.999),'P(> %g)'%x,freq*(1+xi*(x-u)/beta)**(-1/xi))
    if 1-freq<=.97:print('97%',risk(.97))

def fit_simplex(func,x0,args=(),disp=0):
    m=minimize(func,x0,args=args,method='Nelder-Mead',options={'maxiter':10000,'xatol':1e-9,'fatol':1e-10})
    if not m.success:raise RuntimeError(m.message)
    return m.x

def ch12_13():
    ws=openpyxl.load_workbook(source('Ch12_6e_Historical Simulation Calcs.xlsx'),data_only=True).worksheets[0]
    r=returns([[row[j] for j in (3,7,11,15)] for row in ws.iter_rows(min_row=4,max_row=504,values_only=True)])
    assert r.shape==(500,4)
    for a in ([4000,3000,1000,2000],[3000,3000,1000,3000],[2500]*4):
        print('\nPositions',a)
        loss=-r@a
        print('Chapter 13 normal: sigma, VaR, ES')
        for l in (None,.94,.97,.90):print(l,risk_normal(loss,l))
        print('Chapter 12 historical: VaR, ES')
        for c in (.95,.97,.99):print(c,basic(loss,c))
        ranked=np.sort(loss)[::-1]
        if a[0]==4000:
            print('12.4 sum of worst 24 and 14, mean of worst 25',
                  ranked[:24].sum(),ranked[:14].sum(),ranked[:25].mean())
        if a[0]==2500:
            print('12.5 worst five and their mean',ranked[:5],ranked[:5].mean())
            continue
        for l in (.995,.99):print('weighted',l,weighted(loss,l))
        for l in (.94,.96):
            v=ewma(loss,l)
            # Section 12.3.3 and worksheet 9 use the 500th scenario loss SD.
            adjusted=loss*np.sqrt(v[-2]/v[:-1])
            print('portfolio',l,basic(adjusted),'top 5',np.sort(adjusted)[-5:][::-1])
        evt(loss,160,400)
        if a[0]==4000:evt(loss,150,400)
        for l in (.94,.92):
            v=ewma(r,l)
            adjusted=-(r*np.sqrt(v[-1]/v[:-1]))@a
            print('individual',l,basic(adjusted),'top 5',np.sort(adjusted)[-5:][::-1])
            if l==.94 and a[0]==4000:
                for u in (250,350):evt(adjusted,u,600)
    rows=list(openpyxl.load_workbook(source('Nasdaq Data.xlsx'),data_only=True).worksheets[0].values)[1:]
    loss=-1e4*returns([r[1] for r in rows])
    print('12.17',rows[0][0],rows[-1][0],len(loss),basic(loss),weighted(loss,.995))
    print('12.17 before final close, rank 15 held fixed',len(loss)-1,
          basic(loss[:-1],rank=15),weighted(loss[:-1],.995)[0])
    print('worst 15 dates',[(rows[i+1][0].date().isoformat(),float(loss[i])) for i in np.argsort(-loss)[:15]])

if __name__=='__main__':
    ch8()
    ch9()
    ch12_13()
