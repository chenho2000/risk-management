"""Chapter 15 option and hedge checks in Python, independent of the Excel add-in.
Vega and rho are per percentage point. Theta is per calendar day.
"""
from math import sqrt, exp, log
import numpy as np
from scipy.stats import norm


def fx_put(S=.75, K=.74, r=.05, q=.03, sigma=.14, T=.5, steps=100):
    """CRR tree with exercise permitted at every node. q is the foreign rate."""
    dt = T / steps
    u = exp(sigma * sqrt(dt))
    d = 1 / u
    p = (exp((r - q)*dt) - d) / (u - d)

    def spot(i):
        return S * u**(2 * np.arange(i+1) - i)

    v = np.maximum(K - spot(steps), 0)
    for i in range(steps-1, -1, -1):
        continuation = exp(-r*dt) * (p*v[1:] + (1-p)*v[:-1])
        v = np.maximum(K - spot(i), continuation)
        if i == 2:
            slopes = np.diff(v) / np.diff(spot(i))
            gamma = (slopes[1]-slopes[0]) / ((spot(i)[2]-spot(i)[0])/2)
            mid = v[1]
        if i == 1:
            delta = np.diff(v)[0] / np.diff(spot(i))[0]
    return np.array([v[0], delta, gamma, (mid-v[0])/(2*dt*365)])


def call(S=30, K=30, T=1, sigma=.25, r=.05):
    """Non-dividend European call with continuously compounded rates."""
    d1 = (log(S/K) + (r + sigma**2/2)*T) / (sigma*sqrt(T))
    d2 = d1 - sigma*sqrt(T)
    pv_strike = K * exp(-r*T)
    delta = norm.cdf(d1)
    price = S * delta - pv_strike * norm.cdf(d2)
    gamma = norm.pdf(d1) / (S*sigma*sqrt(T))
    vega = S * norm.pdf(d1) * sqrt(T) * .01
    theta = (-S*norm.pdf(d1)*sigma/(2*sqrt(T)) - r*pv_strike*norm.cdf(d2))/365
    rho = pv_strike * T * norm.cdf(d2) * .01
    return np.array([price, delta, gamma, vega, theta, rho])


def weekly_hedge():
    """Table 15.2. P&L excludes financing, which is printed separately."""
    prices = np.array([49,48.12,47.37,50.25])
    results = np.array([call(s, 50, (20-i)/52, .2) for i,s in enumerate(prices)])
    print('15.19 Price, delta, gamma, vega, daily theta, rho by week')
    print(results)
    ds = np.diff(prices)
    gamma = -100000 * results[:-1, 2]
    theta = -100000 * results[:-1, 4]
    exact = results[:-1, 1]
    rounded = np.round(exact, 3)
    for name,d in [('unrounded', exact), ('rounded', rounded)]:
        print('  Weekly P&L', name, 1e5*(d*ds-np.diff(results[:,0])))
    print('  Gamma and daily theta', gamma, theta)
    print('  Gamma-theta P&L', theta*365/52 + .5*gamma*ds**2)
    borrowing = rounded_debt = 0
    for i,change in enumerate(np.diff(1e5*rounded, prepend=0)):
        borrowing = borrowing * exp(.05/52) + change*prices[i]
        rounded_debt += round(rounded_debt*.05/52,-2) + round(change*prices[i],-2)
        print(f'  Week {i}, trade {change:.0f} shares, cost {change * prices[i]:,.0f}, '
              f'weekly interest {round(rounded_debt * .05/52,-2):,.0f}, borrowed {borrowing:,.0f}, '
              f'rounded each line {rounded_debt:,.0f}')


if __name__ == '__main__':
    np.set_printoptions(precision=9, suppress=True)
    base = fx_put()
    print('15.14 Price, delta, gamma, daily theta', base)
    print('  Reprice at 0.751', fx_put(.751)[0], 'change', fx_put(.751)[0]-base[0])
    print('  Value with domestic rate 6%, foreign rate 3%', fx_put(r=.06)[0])
    print('  Vega and rho from +1 point', fx_put(sigma=.15)[0]-base[0],
          fx_put(r=.06)[0]-base[0])
    print('15.15 Joint shock', .5*50*3**2 + 25*4)
    print('15.16 Price, delta, gamma, vega, daily theta, rho', call())
    print('  Spot 30.1', call(30.1)[:2], 'slopes', (call(30.1)-call())[:2]/.1)
    for name,f,scale in [('vega',call(sigma=.251),.1), ('theta',call(T=1-1/365),1),
                         ('rho',call(r=.051),.1)]:
        print('  New price', f[0], name, (f[0]-call()[0])/scale)
    greeks = np.array([[.5,2.2,1.8],[.8,.6,.2],[-.4,1.3,.7],[.7,1.8,1.4]])
    delta, gamma, vega = np.array([-1000,-500,-2000,-500]) @ greeks
    print('15.17 Delta, gamma, vega', delta, gamma, vega)
    for qty in [-gamma/1.5, -vega/.8]:
        print('  Long options and short sterling', qty, delta+.6*qty)
    x,y = np.linalg.solve([[1.5,.5],[.8,.6]], [-gamma,-vega])
    print('15.18 Long option one, option two and short sterling', x, y, delta+.6*x+.1*y)
    weekly_hedge()
    # Y = aZ + bZ^2. Standard-normal moments of orders 2, 4, 6 are 1, 3, 15.
    a, b = -6, -.1
    m1, m2, m3 = b, a**2+3*b**2, 9*a**2*b+15*b**3
    sd = sqrt(m2-m1**2)
    skew = (m3-3*m1*m2+2*m1**3)/sd**3
    z = norm.ppf(.01)
    print('15.20 Raw moments, SD and skewness', m1,m2,m3,sd,skew)
    print('  Normal and Cornish-Fisher VaR', -m1-sd*z, -m1-sd*(z+(z*z-1)*skew/6))
