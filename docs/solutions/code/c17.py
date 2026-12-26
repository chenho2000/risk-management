"""Chapter 17. Bond calibration, asset swaps and Merton model.
Prices are per 100 face in the bond examples. Merton inputs are in millions.
"""
from math import exp, sqrt, log
import numpy as np
from scipy.special import ndtr
from scipy.optimize import root, brentq


def bond_losses(years, m, coupon, riskless, market, recovery, dates, continuous=True):
    """PV of losses for each possible default. At coupon dates default comes first."""
    t = np.arange(1, years*m+1) / m
    cash = coupon/m + 100*(t == years)

    def discount(y, time):
        if continuous:
            return np.exp(-y*time)
        return (1+y/m)**(-m*time)

    promised = cash*discount(riskless,t)
    b0 = promised.sum()
    b = cash @ discount(market,t)
    losses = np.array([promised[t>=v].sum() - recovery*discount(riskless,v) for v in dates])
    print(f'  Bond prices {b0:.8f}, {b:.8f}, difference {b0-b:.8f}')
    print('  Loss PV by possible default date', losses)
    return losses, b0-b


def merton(equity, equity_vol, face, maturity, rate):
    """Solve the equity valuation and volatility equations simultaneously."""
    riskless = face * exp(-rate*maturity)

    def thresholds(assets, vol):
        d1 = (log(assets/face)+(rate+vol**2/2)*maturity)/(vol*sqrt(maturity))
        return d1, d1-vol*sqrt(maturity)

    def equations(x):
        assets,vol = x
        d1,d2 = thresholds(assets,vol)
        return (assets*ndtr(d1) - riskless*ndtr(d2) - equity,
                assets*vol*ndtr(d1) - equity_vol*equity)

    guess = riskless+equity
    result = root(equations,[guess,equity_vol*equity/guess],tol=1e-12)
    np.testing.assert_allclose(result.fun,0,atol=1e-9)
    assets,vol = result.x
    d1,d2 = thresholds(assets,vol)
    pd = ndtr(-d2)
    debt = assets-equity
    loss_pv = riskless-debt
    recovery = 1-loss_pv/riskless/pd
    print(f'  Assets {assets:.8f}, asset vol {vol:.6%}, d1 {d1:.8f}, d2 {d2:.8f}')
    print(f'  Risk-neutral PD {pd:.6%}, conditional recovery {recovery:.6%}')
    print(f'  Debt values without and with default {riskless:.8f}, {debt:.8f}')
    print(f'  Expected loss PV {loss_pv:.8f}, fraction {loss_pv/riskless:.6%}')
    print(f'  Undiscounted expected loss {loss_pv*exp(rate*maturity):.8f}')


if __name__ == '__main__':
    print('17.3 Annual intensity', -log(.9666))
    print('17.4 Conditional PD and intensity', .0153/.9807, -log(.9654/.9807))
    print('17.9 Three-year average hazard', .005/.7)
    print('17.10 Years 4 and 5 average hazard', (5*.008-3*.007)/(2*.6))
    cumulative = np.array([.0051,.0049,.0076,.0227,.0889,.2099,.5075])
    print('17.13 Seven-year average hazards (%)', -100/7*np.log(1-cumulative))
    print('17.14')
    losses,gap = bond_losses(4,2,4,.03,.05,30,[1,2,3,4])
    print('  Annual unconditional PD', gap/sum(losses))
    print('17.15')
    losses,gap = bond_losses(3,1,4,.035,.045,40,[.5,1.5,2.5])
    q1 = gap/sum(losses)
    losses,gap = bond_losses(5,1,4,.035,.0475,40,[.5,1.5,2.5,3.5,4.5])
    q2 = (gap-q1*sum(losses[:3]))/sum(losses[3:])
    print(f'  Coefficients {sum(losses[:3]):.6f}, {sum(losses[3:]):.6f}')
    print(f'  Annual unconditional masses {q1:.6%}, {q2:.6%}')
    print('17.18')
    merton(2,.5,5,1,.04)
    annuity = sum(np.exp(-.06*np.arange(1,11)*.5))
    price = 2.5*annuity + 100*exp(-.30)
    print('17.22 Annuity, riskless price and spread', annuity,price,(price-90)/(50*annuity))
    print('17.23')
    losses,gap = bond_losses(3,2,7,.04,.05,45,np.arange(1,7)*.5,continuous=False)
    mass = gap/sum(losses)
    q = brentq(lambda p: sum(p*(1-p)**np.arange(6)*losses)-gap,0,.5)
    print(f'  Equal unconditional masses {mass:.6%}, cumulative {6*mass:.6%}')
    print(f'  Equal conditional probabilities {q:.6%}, cumulative {1-(1-q)**6:.6%}')
    print('17.24')
    losses,gap = bond_losses(1,1,8,.045,.06,35,[.5])
    q1 = gap/sum(losses)
    losses,gap = bond_losses(2,1,8,.045,.066,35,[.5,1.5])
    q2 = (gap-q1*losses[0])/losses[1]
    print(f'  Annual unconditional masses {q1:.6%}, {q2:.6%}')
    print(f'  Second-year conditional PD {q2/(1-q1):.6%}')
    print('17.25')
    merton(4,.6,15,2,.06)
