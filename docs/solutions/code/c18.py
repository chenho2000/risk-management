"""Chapter 18 xVA checks. Dollar results per ounce or per option.
A one-million-ounce contract scales the gold amounts by one million.
"""
from scipy.special import ndtr
from scipy.optimize import brentq
import numpy as np


def gold_exposure():
    """Example 18.3 at monthly midpoints. Discount to zero only once."""
    t = (np.arange(24)+.5)/12
    f,k,r,sigma = 1600,1500,.05,.2
    d1 = (np.log(f/k)+sigma**2*t/2)/(sigma*np.sqrt(t))
    d2 = d1-sigma*np.sqrt(t)
    df = np.exp(-r*2)
    positive = df*(f*ndtr(d1)-k*ndtr(d2))
    negative = df*(k*ndtr(-d2)-f*ndtr(-d1))
    np.testing.assert_allclose(positive-negative, (f-k)*df)
    return positive,negative


def call(k):
    s,sigma,r = 52,.30,.05
    d1 = (np.log(s/k)+r+sigma**2/2)/sigma
    return s*ndtr(d1)-k*np.exp(-r)*ndtr(d1-sigma)


def deferred(premium, buyer_pd):
    """Deferred premium is specified at present value. Net payments at maturity."""
    clean = call(50)
    due = premium * np.exp(.05)
    # X = (S_T-50)^+ - due. Positive X is a call struck at 50+due.
    buyer_exposure = call(50+due)
    seller_exposure = buyer_exposure-clean+premium
    buyer_cva = .02*buyer_exposure
    seller_cva = buyer_pd*seller_exposure
    buyer_value = clean-premium-buyer_cva+seller_cva
    return due,buyer_exposure,seller_exposure,buyer_cva,seller_cva,buyer_value


if __name__ == '__main__':
    print('18.5 Fraction of clean quote and premium over adjusted value',
          np.exp(-.036), np.exp(.036)-1)
    v,u = gold_exposure()
    print('18.13 PV of bank exposures, first and last', v[0],v[-1])
    print('  Yearly sums', sum(v[:12]), sum(v[12:]))
    print('  CVA', .7*(.001667*sum(v[:12])+.0025*sum(v[12:])))
    print('18.14 PV of miner exposures, first, last, sum', u[0],u[-1],u.sum())
    print('  DVA', .6*.001*u.sum())
    clean = call(50)
    print('18.15 (a) Clean price',clean,'(b) Risky price and CVA',clean*.98,clean*.02)
    for premium in [clean,clean*.98]:
        print(f'  (c) Premium PV {premium:.8f}')
        due,ep,en,cva,dva,value = deferred(premium,.01)
        print(f'  At maturity {due:.8f}, exposure PV to each side {ep:.8f}, {en:.8f}')
        print(f'  Buyer CVA {cva:.8f}, saving {.02*clean-cva:.8f}')
        print(f'  (d) Seller CVA {dva:.8f}, buyer net value {value:.8f}')
    for pd in [0,.01]:
        pv = brentq(lambda p: deferred(p,pd)[-1],0,20)
        print(f'  Buyer PD {pd:.0%}, fair premium PV {pv:.8f}, at maturity {pv*np.exp(.05):.8f}')
    print('18.16 Option price', 4.1*np.exp(-.021*3))
